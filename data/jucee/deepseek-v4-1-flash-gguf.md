# jucee/DeepSeek-V4.1-Flash-GGUF

## Resumen

DeepSeek-V4.1-Flash-GGUF es un repositorio de cuantizaciones GGUF del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario jucee y orientado al motor de inferencia Jucee para Apple Silicon (Metal). El modelo base lo desarrolla DeepSeek y la cuantización se ha realizado con las herramientas `ds4/gguf-tools` del proyecto Jucee, verificada byte a byte contra los safetensors originales. El checkpoint 1214 incluye pesos de texto y de visión actualizados respecto al anterior 1017.

El modelo es un transformer con arquitectura de mezcla de expertos (MoE) de gran escala: el repositorio menciona 15.360 expertos enrutados y tablas Engram de 94,4 GiB cada una, lo que sitúa el modelo en la categoría de modelos de cientos de miles de millones de parámetros. El contexto soportado llega al menos hasta 98K-110K tokens según las pruebas de prefill y decodificación publicadas. Su relevancia actual radica en que demuestra inferencia de un MoE de gran tamaño en hardware de consumo profesional (Mac Studio M5 Ultra de 256 GB y MacBook Pro M5 Max de 128 GB), incluyendo particionado asimétrico mediante Thunderbolt 5 RDMA entre dos máquinas.

La licencia declarada es MIT. El repositorio ocupa 1.744,6 GB y contiene dos niveles de cuantización: "Pure" (MXFP4 sin pérdida en expertos enrutados) y "Squeezed" (IQ2_XXS/Q2_K calibrado con imatrix).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con tablas Engram; no se detalla más en la información disponible |
| Parametros totales | No disponible (el repositorio menciona 15.360 expertos enrutados y tablas Engram de 94,4 GiB cada una, pero no cifra el total) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 110K tokens probados (prompts de 98K y 110.748 tokens en las evaluaciones); máximo oficial no disponible |
| Tipos de cuantizacion | MXFP4 (Pure, expertos sin pérdida), IQ2_XXS + Q2_K con imatrix (Squeezed); Q8_0 en atención, expertos compartidos y cabeza de salida; FP8 + E8M0 en tablas Engram |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (9 shards en la variante Pure; variante Squeezed también en GGUF) |

## Arquitectura y entrenamiento

La información disponible describe un transformer de mezcla de expertos con 15.360 expertos enrutados, expertos compartidos, capa de atención y cabeza de salida, además de dos tablas Engram de 94,4 GiB cada una almacenadas en FP8 + E8M0. La cuantización "Pure" (`ds41f-mxfp4`) conserva los expertos enrutados en MXFP4 nativo sin recuantizar, mientras que la variante "Squeezed" (`ds41f-q2`) aplica IQ2_XXS a las proyecciones gate/up y Q2_K a down, calibrada con un imatrix de 32.768 tokens estratificado en 9 dominios (agent, algorithms, eval_reasoning, general, language, long_context, programming, source, translation) en modos think y nothink, con una cobertura observada del 98,53 % de los expertos (15.134 de 15.360) sobre 7,86 millones de rutas.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El repositorio destaca el uso de decodificación especulativa con un drafter DFly2 (hasta 69,5 de 128 borradores aceptados por texto en decodificación corta) y la capacidad de streaming de las tablas Engram desde disco, lo que permite cargar en memoria solo los pesos activos (278 GiB en la variante Pure, 152 GiB residentes en la variante Q2).

## Capacidades

- Generación de texto y razonamiento, con modos diferenciados de pensamiento (etiquetas think) y sin pensamiento (`thinking: false` en las evaluaciones).
- Capacidades de visión: el repositorio incluye un codificador de visión y la etiqueta `vision`.
- Soporte de contexto largo: evaluado con prompts de hasta 98K y 110.748 tokens.
- Capacidades multilingües: el imatrix incluye el dominio `translation`, aunque no se detallan los idiomas soportados.
- Uso en tareas de agente: el imatrix cubre el dominio `agent` y el repositorio menciona casos de estrés de router.
- No se menciona explícitamente soporte de tool calling o function calling en la información disponible.

## Casos de uso

- Inferencia local de un MoE de gran escala en Apple Silicon: ejecutar el modelo en un Mac Studio M5 Ultra de 256 GB con la variante Q2 (152 GiB residentes) permite decodificación de 68-77 tok/s y prefill de 1.860-2.844 tok/s, adecuado para prototipado y uso personal sin depender de la API.
- Procesamiento de documentos largos: con contexto de hasta 110K tokens y prefill de 2.844 tok/s en prompts de 110K, el modelo puede analizar contratos, informes o bases de código extensas en una sola pasada.
- Asistencia de programación en local: el imatrix incluye los dominios `programming` y `source`, y el modelo mantiene una fidelidad de +0,0171 nats/token respecto a la API oficial en la variante Pure, lo que lo hace apto para generación y revisión de código con calidad cercana a la API.
- Tareas de razonamiento y evaluación: los dominios `eval_reasoning` y `algorithms` del imatrix indican uso previsto en problemas de razonamiento y algorítmica; el modo think permite activar cadenas de razonamiento explícitas.
- Traducción y tareas multilingües: el dominio `translation` del imatrix sugiere uso en traducción, aunque la lista de idiomas no está documentada y habría que validarla.
- Despliegue distribuido entre dos Macs: la variante MXFP4 (278 GiB) puede ejecutarse con particionado asimétrico TB5 RDMA entre un Mac Studio de 256 GB y un MacBook Pro de 128 GB, obteniendo 50,9-64,8 tok/s en decodificación con prompts de 16K-32K.
- Análisis de imágenes combinado con texto: la inclusión del codificador de visión permite tareas de descripción de imágenes o preguntas visuales, aunque no se detallan benchmarks específicos de visión.

## Benchmarks y rendimiento

Fidelidad frente a la API oficial de DeepSeek `1214` (256 continuaciones, 14.773 tokens puntuados, hasta 98K de contexto, `thinking: false`, `temperature: 1`):

| Modelo / Referencia | Mean NLL | Perplexity | p50 | p90 | Max | Delta vs API oficial |
|---|---:|---:|---:|---:|---:|---:|
| API oficial DeepSeek `1214` (`deepseek-flash`) | 0,2520 | 1,2866 | 0,2227 | 0,4273 | 1,0116 | baseline |
| Pure (`ds41f-mxfp4`, MXFP4 sin pérdida) | 0,2691 | 1,3088 | 0,2325 | 0,4324 | 1,0238 | +0,0171 nats/tok |
| Squeezed (`ds41f-q2`, imatrix 32K) | 0,3826 | 1,4661 | 0,3421 | 0,6198 | 1,2435 | +0,1305 nats/tok |

Rendimiento en Mac Studio M5 Ultra (256 GB) con `ds41f-q2` y decodificación especulativa DFly2, KV cache en frío, 128 tokens de salida:

| Carga de trabajo | Velocidad | Notas |
|---|---:|---|
| Decodificación corta (48 textos) | 77,1 tok/s | Paso de 28,90 ms; 69,5/128 borradores aceptados |
| Prefill 12K | 2.680 tok/s | Mediana de 3 ejecuciones |
| Prefill 110K | 2.844 tok/s | Prompt de 110.748 tokens |
| Decodificación 110K (3 textos) | 68,4 tok/s | Paso de 27,60 ms; 59,7/128 borradores aceptados |

Escalado en Mac Studio M5 Ultra y MacBook Pro M5 Max (128 GB), Jucee con DFly2 frente a DwarfStar:

| Cuantización / Modo / Prompt | Jucee | Comparación |
|---|---|---|
| Q2 · 1x Mac Studio · 20.319 tokens | 70,2 tok/s dec · 2.193 PF | DwarfStar: 57,4 tok/s dec · 1.406 PF |
| Q2 · 1x Mac Studio · 4K / 16K / 32K | 68,8 / 70,8 / 71,5 tok/s dec · 1.860 / 2.339 / 2.769 PF | 152 GiB residentes (Engram en streaming desde disco) |
| MXFP4 (278 GiB) · TB5 Tensor · 16K / 32K | 64,8 / 50,9 tok/s dec · 2.209 / 2.446 PF | Particionado asimétrico TB5 RDMA entre Studio y MBP de 128 GB |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Variante Pure (`ds41f-mxfp4`): 467,16 GiB de descarga en 9 shards, 278 GiB en memoria. Requiere un par de Macs de 256 GB + 128 GB (Tensor o Pipeline), 384 GB o más repartidos entre Macs, o un Mac de 512 GB.
- Variante Squeezed (`ds41f-q2`): 152 GiB residentes en memoria (las tablas Engram de 189 GiB se leen desde disco en streaming). Cabe en un Mac Studio de 256 GB.
- Ambas variantes descargan más de lo que cargan en memoria: se recomienda SSD local rápido para las tablas Engram.
- GPU recomendadas: Apple Silicon (M5 Ultra de 256 GB, M5 Max de 128 GB). No se mencionan GPU NVIDIA ni AMD en la información disponible.
- Cabe en consumer GPU: no hay datos para GPU de consumo; el objetivo declarado es Apple Silicon con Metal.
- Opciones de despliegue: Jucee (app gratuita y open source para macOS 15 o superior, con soporte de multi-Mac mediante Thunderbolt 5 RDMA) y DwarfStar (usado como comparación con el mismo GGUF). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: paso de decodificación de 27,60-28,90 ms; 68,4-77,1 tok/s en decodificación y 1.860-2.844 tok/s en prefill según longitud y configuración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | No disponible | Hasta 110K probados | Referencia: NLL 0,2520, PPL 1,2866 | MIT (según este repo) | Hugging Face (deepseek-ai) y API `deepseek-flash` |
| DeepSeek-V4.1-Flash-GGUF Pure (este repo) | No disponible | Hasta 110K probados | +0,0171 nats/tok vs API; 77,1 tok/s dec en M5 Ultra | MIT | Hugging Face (jucee), 467,16 GiB |
| DeepSeek-V4.1-Flash-GGUF Squeezed (este repo) | No disponible | Hasta 110K probados | +0,1305 nats/tok vs API; 68,4-77,1 tok/s dec | MIT | Hugging Face (jucee), 152 GiB residentes |
| DwarfStar (motor alternativo, mismo GGUF) | No disponible | No disponible | 57,4 tok/s dec · 1.406 PF (20.319 tokens) | No disponible | No disponible |

No se dispone de datos de otros modelos comparables (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- La variante Squeezed pierde 0,1305 nats/token frente a la API oficial, con un p90 de 0,6198 frente a 0,4273 y un máximo de 1,2435 frente a 1,0116; para tareas sensibles a la fidelidad conviene usar la variante Pure.
- Las tablas Engram (189 GiB) se leen desde disco en streaming: el rendimiento depende de la velocidad del SSD local y del ancho de banda de memoria.
- La variante Pure requiere hardware de gama muy alta (256 GB + 128 GB, 384 GB repartidos o 512 GB); no es viable en un solo Mac de consumo.
- La información no detalla sesgos conocidos, riesgo de alucinación ni limitaciones de idioma; la lista de idiomas soportados no está disponible.
- La licencia MIT se declara en este repositorio, pero no se ha verificado en la información disponible la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`; conviene comprobarla antes de uso comercial.
- El repositorio está orientado exclusivamente a Apple Silicon con Metal y al motor Jucee; no se documentan rutas de despliegue alternativas.
- El tamaño del repo (1.744,6 GB) implica requisitos de almacenamiento considerables y tiempos de descarga elevados.
- No se han publicado benchmarks académicos estándar (MMLU, HumanEval, GSM8K) que permitan comparar el modelo con alternativas de la misma categoría.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jucee/DeepSeek-V4.1-Flash-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Jucee (web): https://jucee.ai
- Jucee (código fuente): https://github.com/bitnautlabs/jucee
- Jucee (releases): https://github.com/bitnautlabs/jucee/releases/latest
