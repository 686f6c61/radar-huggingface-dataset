# ai-forever/SMITH-Exp

## Resumen

SMITH-v1 (publicado inicialmente como SMITH-Exp el 17 de septiembre de 2026 y actualizado a v1 el 28 de noviembre de 2026) es un agente de búsqueda especializado en tareas de pregunta-respuesta multihop y de investigación profunda (DeepResearchQA). Lo desarrolla el equipo ai-forever y se distribuye con licencia Apache 2.0. El modelo no es un LLM generalista: está afinado para orquestar llamadas repetidas a una herramienta de búsqueda (`search_index`) y devolver después una respuesta con los identificadores del corpus de soporte (`supporting_corpus_ids`).

Arquitecturalmente se apoya en GigaChat 3.1 Lightning (ai-sage/GigaChat3.1-10B-A1.8B-bf16), un transformer de mezcla de expertos (MoE) con 10.672.535.616 parámetros totales y 1,8 mil millones de parámetros activos. El checkpoint se publica en bf16 y safetensors, con una ventana de contexto máxima de 262.144 tokens; según la model card, esa configuración de servicio en bf16 consume 31,2 GiB de VRAM incluyendo la caché KV.

Su relevancia actual radica en que ataca un cuello de botella concreto de los sistemas RAG agénticos: la recuperación en preguntas con topologías complejas (varias entidades encadenadas, evidencia distribuida en varios saltos). Además, al ser un MoE compacto en parámetros activos, puede convivir en la misma GPU que el embedder y el enrutador, lo que abarata su despliegue como subagente de un agente principal de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), derivado de GigaChat 3.1 Lightning; tag `deepseek_v3` en Hugging Face |
| Parametros totales | 10.672.535.616 |
| Parametros activos | 1,8 mil millones (1.8B) |
| Longitud de contexto | 262.144 tokens (máximo en la configuración de servicio bf16 indicada) |
| Tipos de cuantizacion | No disponible (el checkpoint publicado es bf16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); librería transformers |
| Memoria de servicio bf16 | 31,2 GiB de VRAM con caché KV incluida para 262.144 tokens |
| Modelo base | ai-sage/GigaChat3.1-10B-A1.8B-bf16 |
| Tamaño del repositorio | 42,7 GB |
| Descargas / likes (a fecha de la información) | 1.245 / 7 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de GigaChat 3.1 Lightning: 10,67B de parámetros totales con 1,8B activos por token, lo que sitúa el coste computacional de inferencia en el orden de un modelo denso de menos de 2B pese a la capacidad nominal de 10B. El tag `deepseek_v3` sugiere que la implementación de referencia en transformers reutiliza la clase de atención y enrutamiento de expertos de la familia DeepSeek-V3, aunque la model card no detalla la configuración exacta de expertos por capa ni la función de enrutamiento. El contexto declarado llega a 262.144 tokens.

Sobre el entrenamiento, la información disponible es limitada: se sabe que parte del preentrenamiento a gran escala en ruso del modelo base (de ahí su rendimiento en benchmarks rusos de MultiHopQA) y que el ajuste posterior convierte el modelo en un agente de recuperación con un bucle de tool calling específico. La model card no publica el número de tokens de entrenamiento, la composición del dataset de afinado ni si se emplearon RLHF o DPO. Sí se documenta una innovación operativa relevante: la integración con vLLM mediante `gigachat3_guided_decoding.py` y una plantilla de chat propia, que fuerza la estructura de las llamadas a herramientas. En las evaluaciones reportadas, el modelo ve en cada turno su presupuesto de búsqueda restante, lo que condiciona la política de parada.

## Capacidades

- Recuperación iterativa: llama repetidamente a `search_index` y cierra con `answer` aportando `supporting_corpus_ids`, es decir, devuelve evidencia trazable además de la respuesta.
- Razonamiento multihop: diseñado para preguntas de dos, tres y cuatro saltos con topologías complejas (encadenadas, comparativas, de intersección).
- Tool calling / function calling: el bucle agéntico se apoya en un harness de recuperación con `HarnessConfig(final_response_strategy="custom_tool_strategy_corpus_ids_only")`.
- Modo subagente: puede operar como agente autónomo o como subagente al que un agente principal delega preguntas difíciles, liberando capacidad del modelo grande.
- Enrutamiento asistido: se integra con FRIDA-Decisions, que decide si una pregunta va a SMITH-v1 o al agente principal según una probabilidad de "sí" con umbral 0,75.
- Multilingüe: ruso e inglés, con ventaja declarada en benchmarks rusos por el preentrenamiento del modelo base.
- Contexto largo: hasta 262.144 tokens, útil para acumular documentos recuperados a lo largo de muchos turnos de búsqueda.
- Decodificación guiada: plugin para vLLM que restringe la salida a la estructura esperada de llamadas a herramientas.

## Casos de uso

- Investigación profunda sobre la web abierta: el modelo encadena búsquedas para preguntas del estilo BrowseComp-Plus, donde la respuesta exige localizar y combinar evidencia de varias fuentes; su Recall@10 de 41,3 en el conjunto completo de 830 preguntas lo sitúa por encima de un embedder de un solo disparo (20,7).
- Subagente de recuperación en un sistema multiagente: un agente principal grande (por ejemplo, DeepSeek V4.1 Flash servido en ocho H100) delega las preguntas difíciles a SMITH-v1 alojado en una novena H100 junto al embedder y el enrutador; con enrutamiento FRIDA-Decisions la media sube de 68,1 a 68,6 y el benchmark interno de 67,3 a 71,4.
- Preguntas multihop en ruso: casos de TRuST (324 preguntas sobre información de la web rusa) y RUMBA (157 preguntas duras de memoria conversacional), donde obtiene 27,7 y 90,5 de Recall@10 respectivamente; adecuado para asistentes en ruso que necesitan verificación factual con fuentes.
- Atención al cliente con base documental: el bucle de búsqueda con presupuesto controlado y respuesta con identificadores de corpus permite auditar de qué documento sale cada afirmación, algo crítico en soporte técnico y compliance.
- Verificación de afirmaciones y fact-checking: la obligación de devolver `supporting_corpus_ids` convierte al modelo en un recuperador de evidencia más que en un generador libre, lo que reduce el riesgo de respuestas sin respaldo.
- Automatización de revisiones bibliográficas o due diligence: consultas de cuatro saltos sobre corpus internos (como el benchmark interno y DRAGON, con 72,7 y 63,2 de Recall@10) para localizar cadenas de hechos entre documentos.
- Enrutador de consultas en pipelines RAG: combinado con FRIDA-Decisions, decide qué preguntas merecen un agente caro y cuáles resuelve un recuperador compacto, optimizando coste por consulta.

## Benchmarks y rendimiento

Recall@10 (%) según la model card. En la columna de DeepSeek con enrutamiento, los porcentajes entre paréntesis indican la proporción de preguntas derivadas a SMITH-v1.

| Modelo | Media | BrowseComp-Plus (830) | TRuST (324) | MuSiQue (300) | DRAGON (100) | Bench interno | RUMBA (157) |
|---|---:|---:|---:|---:|---:|---:|---:|
| DeepSeek V4.1 Flash | 68,1 | 65,4 | 46,3 | 77,1 | 61,5 | 67,3 | 90,8 |
| DeepSeek V4.1 Flash + FRIDA-Decisions + SMITH-v1 | 68,6 (44,2 %) | 61,2 (18,1 %) | 44,3 (17,6 %) | 78,8 (21,3 %) | 65,7 (82,0 %) | 71,4 (81,0 %) | 90,5 (100 %) |
| SMITH-v1 | 62,5 | 41,3 | 27,7 | 79,5 | 63,2 | 72,7 | 90,5 |
| SMITH-Exp | 58,1 | 27,6 | 19,9 | 79,7 | 64,5 | 67,8 | 89,2 |
| Embedder single-shot | 42,5 | 20,7 | 13,1 | 54,6 | 32,0 | 58,1 | 76,4 |

Notas: la media pondera igual los seis conjuntos; la proporción de enrutamiento se calcula sobre las 2.383 preguntas totales (1.054 derivadas a SMITH-v1). La actualización a v1 mejora el Recall@10 en modo agente autónomo en 14,13 puntos porcentuales en BrowseComp-Plus y 7,75 puntos en TRuST respecto al checkpoint anterior. El baseline de embedder usa Qwen3-Embedding-8B en BrowseComp-Plus y TRuST, Qwen3-Embedding-4B en MuSiQue, DRAGON y el bench interno, y ai-forever/FRIDA en RUMBA.

## Requisitos de hardware

- VRAM: 31,2 GiB en bf16 con caché KV para 262.144 tokens, según la configuración de servicio reportada.
- GPU recomendadas: una H100 de 80 GB permite alojar simultáneamente el embedder Qwen3-Embedding-4B, SMITH-v1 y el enrutador, tal como describe la model card en el ejemplo de despliegue.
- GPU de consumo: no se documenta soporte para GPU de consumo; con 31,2 GiB de VRAM en bf16 no cabe en tarjetas de 24 GB sin cuantización, y no se publican pesos cuantizados.
- Despliegue: vLLM con el plugin `gigachat3_guided_decoding.py` y la plantilla de chat suministrada; también es compatible con text-generation-inference y endpoints según los tags del repositorio.
- Latencia y throughput: no disponibles. El coste por token se aproxima al de un modelo denso de 1,8B de parámetros activos, pero el número de turnos de búsqueda depende del presupuesto configurado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Recall@10 medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SMITH-v1 | 10,67B totales / 1,8B activos | 262.144 | 62,5 | Apache 2.0 | Hugging Face, pesos abiertos |
| SMITH-Exp | 10,67B totales / 1,8B activos | 262.144 | 58,1 | Apache 2.0 | Hugging Face (tag `exp`) |
| DeepSeek V4.1 Flash | No disponible | No disponible | 68,1 | No disponible | No disponible en la información |
| Baseline embedder single-shot (Qwen3-Embedding-8B/4B, FRIDA) | 8B / 4B / no disponible | No disponible | 42,5 | No disponible | Hugging Face |

La comparación relevante no es de tamaño sino de función: SMITH-v1 compite contra embedders de un solo disparo (a los que supera en 20 puntos de media) y contra agentes generalistas grandes como DeepSeek V4.1 Flash, que gana en media global (68,1 frente a 62,5) pero pierde en MuSiQue (77,1 frente a 79,5) y en el bench interno (67,3 frente a 72,7). Con enrutamiento selectivo, la combinación de ambos supera al agente grande en solitario en cuatro de los seis conjuntos.

## Limitaciones y advertencias

- Especialización estrecha: es un agente de recuperación, no un modelo de propósito general; usarlo como generador directo sin harness de búsqueda degrada su comportamiento.
- Sensibilidad al harness: la propia model card advierte que cambios en prompts, herramientas, parseo o lógica de parada afectan a la calidad de recuperación.
- Dependencia del presupuesto de búsqueda: el modelo fue evaluado viendo su presupuesto restante en cada turno; sin esa señal, la política de parada puede divergir de la reportada.
- Idiomas: solo ruso e inglés; no hay evidencia de rendimiento en castellano.
- Alucinación: aunque devuelve identificadores de corpus, la selección de evidencia puede ser incorrecta en preguntas donde la entidad debe inferirse a partir de pistas; por eso se recomienda enrutar esos casos con FRIDA-Decisions.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad o robustez adversarial.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base (GigaChat 3.1 Lightning) debe verificarse por separado en cuanto a sus propios términos.
- Producción: no hay pesos cuantizados publicados ni cifras de latencia o throughput, lo que complica el dimensionamiento previo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-forever/SMITH-Exp
- Checkpoint v1: https://huggingface.co/ai-forever/SMITH-Exp/tree/v1
- Checkpoint experimental original: https://huggingface.co/ai-forever/SMITH-Exp/tree/exp
- Modelo base GigaChat 3.1 Lightning: https://huggingface.co/ai-sage/GigaChat3.1-10B-A1.8B-bf16
- Repositorio y harness: https://github.com/ai-forever/SMITH
- Documentación del harness (v1): https://github.com/ai-forever/SMITH/blob/v1/AGENTS.md
- Harness experimental: https://github.com/ai-forever/SMITH/tree/exp
- Enrutador FRIDA-Decisions: https://huggingface.co/ai-forever/FRIDA-Decisions
- Embedder FRIDA: https://huggingface.co/ai-forever/FRIDA
- Paper de FRIDA: https://arxiv.org/html/2607.21447v1
- Dataset BrowseComp-Plus: https://huggingface.co/datasets/Tevatron/browsecomp-plus
- Dataset TRuST: https://huggingface.co/datasets/t-tech/TRuST
- Dataset MuSiQue: https://github.com/StonyBrookNLP/musique
- Dataset DRAGON: https://huggingface.co/datasets/ai-forever/hist-rag-bench-private-qa/tree/1.15.0
- Dataset RUMBA: https://huggingface.co/datasets/ai-forever/RUMBA
- Embedder Qwen3-Embedding-8B: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Embedder Qwen3-Embedding-4B: https://huggingface.co/Qwen/Qwen3-Embedding-4B
