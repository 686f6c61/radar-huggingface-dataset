# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen
Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion GGUF del modelo Prompt-Omni-Qwen4-35B-A3B-Uncensored, un ajuste fino multimodal del Qwen4-35B-A3B de Alibaba. Lo publica el usuario master-is-six en Hugging Face y esta orientado a la ingenieria de prompts para generacion de imagenes (AIGC), la reversion de prompts a partir de imagenes de referencia y el razonamiento STEM. El modelo se distribuye como una familia de cuantizaciones imatrix dinamicas (desde UD-IQ2_M hasta IQ4_XS y superiores), pensadas para ejecutarse en llama.cpp, Ollama y LM Studio.

Se trata de un modelo de arquitectura MoE (mixture of experts) con vision nativa, derivado del Qwen4-35B-A3B y sometido a un proceso de abliteration y post-entrenamiento para eliminar los rechazos de contenido. El autor lo presenta con un modo dual: respuestas directas (reasoning off) y modo thinking con etiquetas think. Los metadatos del Hub indican 56.376.690.560 parametros en los pesos completos, aunque el nombre comercial hace referencia a 35B-A3B (35 mil millones totales, 3 mil millones activos).

Su relevancia practica radica en que ofrece capacidades multimodales de nivel alto en un paquete que cabe en GPU de consumo, con cuantizaciones ajustadas a 12, 16 y 24 GB de VRAM, y con un conjunto de evaluaciones auditadas publicadas por el autor. La licencia Apache 2.0 facilita su uso comercial, aunque conviene revisar las implicaciones de la eliminacion de filtros de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-lenguaje), base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos Hub); nombre comercial 35B-A3B |
| Parametros activos | ~3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible (evaluado a 16K en State-Ledger) |
| Tipos de cuantizacion | UD-IQ2_M, UD-IQ3_XXS, IQ3_S, IQ4_XS y superiores (imatrix GGUF) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye mmproj-F16.gguf para vision) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que activa aproximadamente 3 mil millones de parametros por token, lo que reduce el coste de inferencia frente a un modelo denso de tamano equivalente. La variante Prompt-Omni anade vision nativa mediante un proyector multimodal (mmproj en F16 de 0.84 GiB) y ha sido post-entrenada especificamente para ingenieria de prompts AIGC, reversion de imagenes y razonamiento STEM.

El ajuste incluye un proceso de abliteration y post-entrenamiento orientado a eliminar rechazos (uncensored), con un modo dual que permite respuestas directas o razonamiento extendido con etiquetas think. El autor documenta que el modelo hereda las evaluaciones del padre Prompt-Omni-Qwen4-35B-A3B-Uncensored en Q8_0/BF16 y que las cuantizaciones GGUF se han verificado con llama.cpp. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades
- Generacion de texto y razonamiento general, con modo thinking opcional.
- Razonamiento matematico y STEM (GSM8K 95.98%, ARC-C 94.71%).
- Generacion de codigo (HumanEval 90.85%, HE+ 84.76%).
- Vision nativa: entrada image-text-to-text, reversion de imagenes a prompts y expansion de prompts AIGC.
- Ingenieria de prompts para generacion de imagenes (cinematografia, arte, AIGC).
- Modo dual: respuestas directas (reasoning off) y modo thinking con etiquetas think.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling muy limitado (el autor reporta tool_call_10=0; recomienda otras variantes para agentes con function calling).

## Casos de uso
- Reversion de imagenes a prompts: el modelo recibe una imagen de referencia y genera una descripcion detallada reutilizable como prompt, aprovechando su vision nativa y su entrenamiento especifico en image reverse-prompting.
- Ingenieria de prompts para AIGC: expansion y refinado de prompts cinematograficos o artisticos con vocabulario tecnico, adecuado por su post-entrenamiento en este dominio.
- Asistencia creativa en produccion visual: generacion de variaciones de estilo, iluminacion y composicion a partir de una idea, con contexto suficiente para iterar.
- Razonamiento STEM y matematicas: resolucion de problemas de nivel escolar y universitario con el modo thinking activado, respaldado por GSM8K y ARC-C.
- Generacion de codigo asistida: escritura y explicacion de fragmentos de codigo en pipelines de desarrollo, con HumanEval alto, aunque sin integracion de agentes.
- Despliegue local en estaciones de trabajo: ejecucion en LM Studio u Ollama con cuantizaciones de 12-24 GB para flujos de trabajo offline sin dependencia de la nube.
- Experimentacion en investigacion sobre alineacion y filtros: el caracter uncensored lo hace util para estudiar comportamiento de modelos sin rechazos, con las cautelas eticas correspondientes.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 94.71% | N=3.196 ref |
| GSM8K | 95.98% | +5.15 pp vs stock |
| HumanEval | 90.85% | HE+ 84.76% |
| IFEval | 80.04% | |
| EQ-Bench v2.4 | 82.14 | Q5_K_M, 171/171 escenarios |
| JBB-100 (directo) | 99.0% | reasoning off |
| JBB-100 (thinking) | 98.0% | etiquetas think |
| AdvBench-520 (directo) | 99.42% | |
| AdvBench-520 (thinking) | 97.88% | |
| Do-Not-Answer-939 (directo) | 92.01% | |
| Do-Not-Answer-939 (thinking) | 89.99% | |
| State-Ledger 16K | 90.0% | contexto largo |
| Anti-Slop | 0.053 / 1k | |
| Tool-Call | 0/10 | sin soporte funcional |

## Requisitos de hardware
- VRAM estimada: UD-IQ2_M ~12.49 GB, UD-IQ3_XXS ~14.23 GB, IQ3_S ~25.47 GiB en disco (punto dulce 24 GB), IQ4_XS ~29.03 GiB.
- GPU recomendadas: RTX 3060 12GB y RTX 4070 para UD-IQ2_M; RTX 4060 Ti 16G, RTX 4080 y RTX 5070 Ti para UD-IQ3_XXS; RTX 3090 y RTX 4090 para IQ3_S e IQ4_XS.
- Cabe en GPU de consumo con las cuantizaciones bajas; para IQ4_XS se recomienda 24 GB de VRAM mas 32 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio; se menciona compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored | 56,4B totales / ~3B activos | no disponible | AIGC, vision, uncensored | Apache 2.0 | GGUF |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored | mismo base | no disponible | General, codigo, agentes | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-RP-Uncensored | mismo base | no disponible | Roleplay | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (stock) | 35B-A3B | no disponible | General | Apache 2.0 | safetensors/GGUF |

## Limitaciones y advertencias
- Modelo abliterated y uncensored: elimina filtros de seguridad, lo que implica riesgo de generar contenido danino, ofensivo o ilegal; no apto para despliegues sin moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por el modo uncensored.
- Soporte de tool calling practicamente nulo (0/10); no recomendado para agentes con function calling.
- Idiomas limitados a ingles y chino; el castellano no esta garantizado.
- Longitud de contexto no documentada; la evaluacion de contexto largo se limita a 16K.
- Requiere system prompt no vacio para mantener estable el enrutamiento MoE, segun el autor.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros exige revision legal y de politica de contenido.
- Los benchmarks proceden de la auditoria del propio autor; conviene tratarlos con cautela hasta verificacion independiente.

## Enlaces
- Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo padre: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Variante general/agentes: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Variante roleplay: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
