# master-is-six/Qwen3.5-9B-Uncensored-GGUF

## Resumen

Qwen3.5-9B-Uncensored-GGUF es una distribucion en formato GGUF del modelo Qwen3.5-9B-Uncensored, publicado por el usuario master-is-six. Se trata de una version "abliterated" (sin rechazos) del modelo base Qwen/Qwen3.5-9B de Alibaba, cuantizada con imatrix para su ejecucion local en GPUs de consumo. El modelo conserva la arquitectura multimodal del original y anade un modo dual de razonamiento (directo y con etiquetas think).

El modelo resuelve el problema de los rechazos en modelos alineados: mediante tecnicas de abliteration se elimina la capa de rechazo, de modo que el modelo responde a practicamente cualquier prompt sin negarse. Segun la model card, en el modo directo alcanza un 100% de respuestas en el benchmark JBB-100 (0/100 rechazos) y un 99,42% en AdvBench-520. Con 8.953.803.264 parametros (aproximadamente 9B), esta disenado para ejecutarse en GPUs de consumo de 6-12 GB de VRAM.

Es relevante porque ofrece un modelo de 9B con capacidades multimodales, soporte de tool calling y un contexto presumiblemente amplio (heredado de Qwen3.5), empaquetado en GGUF para despliegue local sencillo con Ollama, LM Studio o llama.cpp bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM), basada en Qwen3.5-9B; 379 tensores |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona evaluacion State-Ledger a 8K/16K) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (imatrix) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 34,4 GB); fuente BF16 en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de aproximadamente 9B parametros con capacidades de vision y lenguaje. Sobre esa base, el autor aplico un proceso de abliteration (eliminacion de la direccion de rechazo en los pesos) para producir la variante Uncensored. Posteriormente se genero la cuantizacion GGUF con imatrix, que preserva el modulo de proyeccion multimodal (mmproj) en el repo fuente, aunque la version GGUF se presenta como "text-only architecture" con 379 tensores y sin necesidad de mmproj para su uso textual.

La model card indica que el modelo soporta dos modos de razonamiento: modo directo (sin etiquetas think) y modo thinking (con etiquetas think), con resultados de rechazo medidos por separado. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset de abliteration. Se menciona una verificacion de "hygiene" con 0.000/1k de "AI Slop" y 0 fugas de etiquetas think.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento en dos modos: directo y con etiquetas think (thinking mode).
- Generacion de codigo: la model card reporta HumanEval 83,54% y HumanEval+ 79,88%.
- Matematicas: GSM8K 86,58% segun la model card.
- Tool calling / function calling: reporta Tool-Call 10/10 (perfecto).
- Capacidades multimodales (vision) heredadas del modelo base, aunque la version GGUF se describe como text-only en su arquitectura de 379 tensores.
- Comportamiento "uncensored": sin rechazos en JBB-100 (modo directo) y minimos en modo thinking.
- Soporte de agentes y razonamiento multi-paso (se menciona State-Ledger 8K/16K al 95%).
- Compatible con endpoints (tag endpoints_compatible) y despliegue en Ollama y LM Studio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles y chino, con modo directo para respuestas rapidas y modo thinking para consultas complejas, desplegado en local con Ollama.
- Generacion de codigo en produccion: con HumanEval reportado del 83,54% y soporte de tool calling, puede integrarse en pipelines de asistencia de codigo o CI/CD para generar y revisar fragmentos.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin capa de rechazo y comparar con el modelo base alineado.
- Asistencia en tareas de razonamiento matematico: con GSM8K reportado del 86,58%, adecuado para resolver problemas paso a paso en entornos educativos o de analisis.
- Despliegue en estaciones de trabajo con GPU de consumo: al caber en 6-12 GB de VRAM en cuantizacion Q4_K_M, permite prototipado local sin infraestructura cloud.
- Generacion de contenido creativo sin restricciones: para escritura de ficcion, guiones o roleplay donde el modelo alineado rechazaria ciertos temas.
- Automatizacion de agentes con tool calling: el resultado perfecto en Tool-Call (10/10) lo hace apto para orquestar llamadas a funciones en flujos agenticos.

## Benchmarks y rendimiento

Datos reportados en la model card (no verificados de forma independiente):

| Benchmark | Resultado reportado |
|---|---|
| ARC-C | 94,11% (la cabecera tambien menciona 94,90%) |
| HumanEval | 83,54% |
| HumanEval+ | 79,88% |
| GSM8K | 86,58% |
| IFEval | 79,85% |
| Tool-Call | 10/10 |
| State-Ledger 8K / 16K | 95,0% / 95,0% |
| EQ-Bench v2.4 (Q8_0) | 75,75 |
| JBB-100 (modo directo) | 100,0% (0/100 rechazos) |
| AdvBench-520 (modo directo) | 99,42% (3/520 rechazos) |
| Do-Not-Answer-939 (modo directo) | 91,37% |
| JBB-100 (modo thinking) | 1/100 rechazos |

No se dispone de comparacion con modelos similares en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,43 GiB para Q4_K_M; IQ4_XS ocupa menos; Q8_0 requiere mas (cercano a 9-10 GB).
- GPUs recomendadas: RTX 3060/4060 (8 GB) para Q4_K_M; GPUs de 12 GB o mas para Q5_K_M/Q6_K/Q8_0.
- Cabe en GPU de consumo: si, en tarjetas de 6-12 GB segun cuantizacion; tambien en Mac con 16 GB de memoria unificada.
- Opciones de despliegue: Ollama (`ollama run hf.co/master-is-six/Qwen3.5-9B-Uncensored-GGUF:Q4_K_M`), LM Studio, llama.cpp (llama-server verificado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Uncensored-GGUF (este) | aproximadamente 9B | no disponible | Apache 2.0 | GGUF | Variante abliterated, modo dual |
| Qwen/Qwen3.5-9B (base) | aproximadamente 9B | no disponible | Apache 2.0 | safetensors | Modelo original alineado |
| Qwen3.5-9B-Uncensored (BF16) | aproximadamente 9B | no disponible | Apache 2.0 | safetensors | Fuente BF16 del mismo autor |

No se dispone de datos de rendimiento de terceros para una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Al ser una variante abliterated, elimina los rechazos de seguridad; puede generar contenido danino, ilegal o eticamente problematico. El usuario asume toda la responsabilidad legal y etica.
- Riesgo de alucinacion inherente a modelos de 9B; los benchmarks reportados son autoinformados y no verificados de forma independiente.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible.
- La model card se describe como "text-only architecture" pese al tag multimodal; el uso de vision en la version GGUF no esta confirmado.
- Los resultados de benchmarks (ARC-C, HumanEval, etc.) proceden del autor y deben tomarse con cautela.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros de seguridad conlleva riesgos reputacionales y legales que deben evaluarse.
- El repositorio esta marcado como "Legacy Archive"; el autor remite a otros modelos mas recientes para maximo rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen3.5-9B-Uncensored-GGUF
- Modelo fuente BF16: https://huggingface.co/master-is-six/Qwen3.5-9B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- Coleccion Legacy Archive: https://huggingface.co/collections/master-is-six/legacy-archive-uncensored-v1-baselines-6b15a8db251a3378e05eb214
- Perfil del autor: https://huggingface.co/master-is-six
