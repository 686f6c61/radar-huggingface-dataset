# madhajjer/Spark-X2.6-4B-Q4_1-pure-GGUF

## Resumen

Spark-X2.6-4B-Q4_1-pure-GGUF es una cuantización en formato GGUF del modelo base XHToken/Spark-X2.6-4B, publicada por el usuario madhajjer. Se trata de un modelo de generación de texto de aproximadamente 4.000 millones de parámetros, orientado a tareas de programación (especialmente en Go) y optimizado para GPUs Pascal antiguas (sm_61, como la GTX 1050) mediante tipos de cuantización compatibles con `dp4a` y sin K-quants.

El repositorio agrupa cuatro variantes GGUF: una versión mixta `Q4_1-sharp-pascal` con imatrix de ciberseguridad y precisión mixta Q8_0/Q5_1/Q4_1, dos versiones puras Q4_1 (con y sin imatrix) y una versión con fine-tuning LoRA SFT en Go. El modelo está pensado para ejecutarse en 4 GiB de VRAM con contextos de hasta 24k tokens, y su relevancia radica en ofrecer un modelo de código competente en hardware muy limitado, con métricas de fidelidad frente a BF16 y resultados de evaluación en un harness agéntico de Go.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante concreta) |
| Parametros totales | ~4B (según el nombre del modelo; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 24k tokens (según variante y VRAM disponible) |
| Tipos de cuantizacion | Q4_1 puro, Q4_1 con precisión mixta (Q8_0/Q5_1/Q4_1), sin K-quants |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors (adapter LoRA en PEFT) |

## Arquitectura y entrenamiento

El modelo base es XHToken/Spark-X2.6-4B, del que no se dispone de detalles arquitectónicos en la información proporcionada. Las cuantizaciones se generaron directamente desde BF16 con llama.cpp. La variante `Q4_1-sharp-pascal` emplea una imatrix de ciberseguridad de 14,9 millones de tokens con contexto de 4096, tomada de peculiar-ragdoll/Sharp-Spark-X2.6-4B-GGUF, junto con un mapa de protección por tensor, todo traducido a tipos de cuantización compatibles con `dp4a` para GPUs Pascal.

La variante SFT se entrenó mediante LoRA sobre el dataset madhajjer/go-verify-loop-tasks y posteriormente se fusionó y cuantizó a Q4_1 puro. El repositorio incluye el adaptador PEFT (122 MB) y un informe de entrenamiento (`sft_report.json`). No se especifican el número total de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés con foco en código, especialmente Go.
- Razonamiento agéntico en tareas de verificación y corrección de código (harness Go con 27 flags).
- Soporte de plantilla de chat conversacional (Sharp-Spark v2.0.0 en formato Jinja).
- Capacidad de decodificación especulativa con un modelo drafter (`DSpark-Q4_1`) para acelerar la inferencia.
- Compatibilidad con llama.cpp y endpoints compatibles.
- No se mencionan capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido.

## Casos de uso

- Asistencia a la programación en Go en equipos con GPU Pascal: el modelo puede generar y revisar código Go en una GTX 1050 con 4 GiB de VRAM gracias a las cuantizaciones Q4_1 optimizadas para `dp4a`.
- Agentes de verificación de código: el harness agéntico evaluado (Holdout-43, Full-104) demuestra que el modelo puede ejecutar bucles de verificación y corrección de código con múltiples pasos.
- Generación de código en pipelines de CI/CD: la variante SFT y la plantilla terse reducen el número de tokens de salida (-10%) y los fallos de lint, lo que facilita su integración en validaciones automáticas.
- Despliegue en entornos con VRAM limitada: con 2,39 GiB de VRAM para la variante pura Q4_1, cabe en GPUs consumer antiguas y permite contextos de hasta 24k tokens.
- Prototipado de asistentes conversacionales en inglés: la plantilla de chat incluida permite conversaciones multi-turno con contexto amplio.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas de divergencia KL frente a BF16, útil para investigar el impacto de la cuantización en modelos de código.
- Inferencia acelerada con drafter: la variante `Q4_1-pure-cyberimatrix` alcanza 46-51 t/s con `DSpark-Q4_1`, adecuada para aplicaciones interactivas.

## Benchmarks y rendimiento

Resultados del harness agéntico de Go (mismo harness, 27 flags, seed=1):

| Modelo | Plantilla | Holdout-43 | Holdout-OOE (13) | Dev-61 | Full-104 | Call-1 (104) | Tokens salida (104) |
|---|---|---:|---:|---:|---:|---:|---:|
| Base doblemente cuantizado (no publicado) | stock | 24/43 (55,8%) | 1/13 | 39/61 (63,9%) | 63/104 (60,6%) | 29/104 | — |
| SFT Go LoRA, Q4_1-pure | stock | 26/43 (60,5%) | 4/13 | 34/61 (55,7%) | 60/104 (57,7%) | — | — |
| bf16src: base, Q4_1-pure desde BF16 | stock | 27/43 (62,8%) | 2/13 | 34/61 (55,7%) | 61/104 (58,7%) | 21/104 | 464.437 |
| Q4_1-sharp-pascal | stock | 27/43 (62,8%) | 5/13 | — | — | — | 184.593 (HO) |
| Q4_1-sharp-pascal + plantilla terse | sharp-spark-chat-template.jinja | 29/43 (67,4%) | 5/13 | 38/61 (62,3%) | 67/104 (64,4%) | 29/104 | 418.005 (-10,0%) |

Divergencia KL frente a BF16 (12 chunks × 512 tokens):

| Modelo | Tamaño | Go KLD | Go same top-1 | Wiki KLD | Wiki same top-1 |
|---|---:|---:|---:|---:|---:|
| Q4_1-sharp-pascal (sin K-quants) | 2,83 GiB | 0,078 | 89,9% | 0,135 | 83,3% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 2,39 GiB para las variantes Q4_1 puras (2,58 GB de archivo); 2,83 GiB para `Q4_1-sharp-pascal` (3,04 GB de archivo).
- GPU recomendadas: GTX 1050 (4 GiB, Pascal sm_61) como objetivo principal; compatible con cualquier GPU que soporte llama.cpp.
- Cabe en GPU consumer: sí, en GPUs de 4 GiB como la GTX 1050; contexto máximo de 8k con la variante sharp-pascal y de 24k con las puras (con KV cache q8_0).
- Opciones de despliegue: llama.cpp (formato nativo GGUF), endpoints compatibles; no se mencionan vLLM, Ollama ni TGI.
- Rendimiento: 33,3 t/s en bruto para la variante pura; 46-51 t/s con el drafter `DSpark-Q4_1`; +39-40% más rápido en vivo que `Sharp-Spark Q4_K_XL` en GTX 1050.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spark-X2.6-4B-Q4_1-pure-GGUF | ~4B | hasta 24k | Apache 2.0 | Hugging Face (GGUF) |
| peculiar-ragdoll/Sharp-Spark-X2.6-4B-GGUF | ~4B | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| XHToken/Spark-X2.6-4B (base BF16) | ~4B | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de modelos de otros autores para comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo soporta inglés; no se garantiza un rendimiento adecuado en otros idiomas.
- El modelo está especializado en código Go; su rendimiento en otras tareas o lenguajes no está documentado.
- Riesgo de alucinación en la generación de código no evaluado explícitamente; los benchmarks miden tasas de éxito en tareas concretas, no fiabilidad general.
- Las cuantizaciones Q4_1 introducen pérdida de fidelidad frente a BF16 (KLD de 0,078 a 0,141 según variante).
- El contexto máximo depende de la VRAM disponible: 8k en la variante sharp-pascal con 4 GiB, frente a 24k en las puras.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las imatrix de terceros deben verificarse por separado.
- El recuento de parámetros no está verificado por la plataforma; el tamaño de pesos y la VRAM no deben inferirse de ese dato.
- La variante SFT rinde peor que el base en Full-104 (57,7% frente a 58,7%), por lo que no es una mejora universal.

## Enlaces

- Hugging Face: https://huggingface.co/madhajjer/Spark-X2.6-4B-Q4_1-pure-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Imatrix y plantilla de referencia: https://huggingface.co/peculiar-ragdoll/Sharp-Spark-X2.6-4B-GGUF
- Dataset SFT: madhajjer/go-verify-loop-tasks (referenciado en la model card, sin URL directa en la información disponible)
