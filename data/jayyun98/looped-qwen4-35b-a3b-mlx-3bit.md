# jayyun98/Looped-Qwen4-35B-A3B-MLX-3bit

## Resumen

Looped-Qwen4-35B-A3B-MLX-3bit es una variante experimental del modelo Qwen4-35B-A3B de Alibaba (arquitectura Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token), adaptada para Apple Silicon mediante MLX y cuantizada a 3 bits. La modificacion principal, desarrollada por el usuario jayyun98, consiste en un bucle de profundidad recurrente (recurrent-depth): las capas 12 a 27 (indices basados en cero) se ejecutan dos veces compartiendo pesos pero manteniendo caches independientes, mientras que el resto se ejecuta una sola vez. El resultado es una suerte de "dos pasadas" sobre la mitad central de la red que incrementa el computo efectivo sin anadir parametros nuevos.

El paquete incluye los pesos base en 3 bits (24,32 GB en formato MLX safetensors), un overlay sin entrenar (`adapter.safetensors`) y un runner en Python (`run.py`) que lee el modelo base local sin descargar una segunda copia. Esta pensado exclusivamente para generacion de texto en Apple Silicon, con Python 3.12 y suficiente memoria unificada; el autor verifico su funcionamiento en un M5 Pro con 64 GiB.

La relevancia es doble: por un lado, explora tecnicas de profundidad recurrente sobre un MoE de gran tamano en hardware de consumo; por otro, documenta de forma transparente las limitaciones de la cuantizacion a 3 bits (errores de logits y dependencia del split de prefill). No es un modelo entrenado ni afinado: el overlay no ha recibido fine-tuning y el autor no reporta ninguna metrica de precision en benchmarks para esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con bucle de profundidad recurrente en capas 12-27 |
| Parametros totales | 35.000 millones (heredados de Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones por token (heredados del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos y overlay); runner bajo MIT |
| Formato de pesos | safetensors en formato MLX; overlay `adapter.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. Sobre esa base, esta variante introduce un mecanismo de profundidad recurrente: las capas 12 a 27 se ejecutan dos veces, compartiendo los mismos pesos pero con caches de atencion independientes para cada pasada. Las capas 0-11 y 28 en adelante se ejecutan una sola vez. El overlay (`adapter.safetensors`, SHA-256 `81d4efc1ccb19b3ae0a81e90e5505fb15d9c0daec1ee3c028dd3942cf7354b42`) no ha sido entrenado ni afinado; actua como capa de configuracion del bucle.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base en la documentacion proporcionada, ni sobre si hubo RLHF o DPO. La innovacion tecnica destacable es precisamente el bucle de profundidad recurrente sobre un MoE cuantizado a 3 bits, ejecutable en memoria unificada de Apple Silicon. El autor documenta que los pesos base y el overlay pasaron juntos las comprobaciones de generacion y cache en un M5 Pro con 64 GiB, y que en las seis comprobaciones de next-token greedy sobre el base completo en 3 bits, las ejecuciones con cache y con prefijo completo coincidieron, con un error absoluto medio de logits maximo de 0,442. En una prueba de previsualizacion a 3 bits, un prompt de dos pasadas supero el umbral de 0,35 MAE cuando cambio el split de prefill; con el mismo split (45 tokens de prompt y luego 1), una implementacion forward separada coincidio bit a bit con la ruta publicada en logits y en los 56 estados de cache.

## Capacidades

- Generacion de texto autoregresiva en Apple Silicon mediante el runner `run.py`.
- Razonamiento de dos pasadas sobre las capas centrales (12-27), que incrementa el computo efectivo por token sin anadir parametros.
- Soporte de modo de razonamiento configurable (`--reasoning-effort off` en el ejemplo de la model card).
- Comparacion directa con el modelo stock mediante `--passes 1`.
- Capacidades multilingues: no disponibles (no declaradas en la model card).
- Tool calling, function calling y comportamiento agentico: no disponibles (no documentados para esta variante).
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Experimentacion con profundidad recurrente en Apple Silicon: el paquete permite comparar directamente la salida con `--passes 1` (stock) frente a la de dos pasadas, lo que facilita estudiar el efecto del bucle sobre la calidad y la latencia en un mismo equipo.
- Investigacion en cuantizacion extrema: con 24,32 GB de pesos en 3 bits, sirve para analizar el impacto de la cuantizacion en la fidelidad de logits y en la estabilidad de la cache, tal como documenta el autor con sus comprobaciones de MAE.
- Desarrollo y depuracion local de pipelines de generacion de texto: el runner lee el modelo base local sin descargar una segunda copia, lo que agiliza iteraciones en un portatil o estacion de trabajo Mac con memoria unificada suficiente.
- Pruebas de portabilidad de mecanismos de bucle: dado que el autor senala que el bucle no es ejecutable en vLLM ni en SGLang sin portar la logica de cache, este paquete sirve como referencia para quien quiera implementar ese port.
- Evaluacion de viabilidad en hardware de consumo: con 64 GiB de memoria unificada verificados en un M5 Pro, permite medir si un MoE de 35B en 3 bits con bucle es utilizable en flujos interactivos.
- Docencia y formacion: como ejemplo reproducible de modificacion arquitectonica sobre un modelo abierto con licencia Apache 2.0, util para explicar MoE, cuantizacion y caches de atencion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta comprobaciones de runtime: coincidencia de next-token greedy en seis comprobaciones, MAE maximo de logits de 0,442, coincidencia bit a bit en logits y en los 56 estados de cache para un split de prefill concreto, y generacion de texto para tres prompts cortos. No hay cifras de MMLU, HumanEval, GSM8K ni similares para esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada: al menos 24,32 GB solo para los pesos base, mas el overhead de generacion; el autor verifico el conjunto completo en un M5 Pro con 64 GiB de memoria unificada.
- GPU recomendadas: Apple Silicon exclusivamente (MLX); no hay soporte documentado para GPU NVIDIA o AMD en este paquete.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (64 GiB verificados); no se especifica el minimo exacto.
- Opciones de despliegue: runner propio `run.py` sobre MLX con Python 3.12; no es ejecutable en vLLM ni en SGLang sin portar el bucle y su gestion de cache; no se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-MLX-3bit | 35B totales / 3B activos | no disponible | 3 bits MLX | Apache 2.0 (pesos), MIT (runner) | Hugging Face, solo Apple Silicon |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | completa | Apache 2.0 | Hugging Face |
| mlx-community/Qwen4-35B-A3B-3bit-text | 35B totales / 3B activos | no disponible | 3 bits MLX | Apache 2.0 | Hugging Face, Apple Silicon |
| Looped-Qwen4-35B-A3B-MLX (4 bits) | 35B totales / 3B activos | no disponible | 4 bits MLX | Apache 2.0 (pesos), MIT (runner) | Hugging Face, Apple Silicon |

El autor recomienda usar el bundle de 4 bits como opcion por defecto cuando se necesite el ajuste evaluado en el benchmark pareado; esta variante de 3 bits queda como previsualizacion experimental.

## Limitaciones y advertencias

- El overlay no ha sido entrenado ni afinado; el bucle es una modificacion de inferencia, no una mejora validada con metricas de calidad.
- Cuantizacion a 3 bits: el autor documenta un caso en el que un prompt de dos pasadas supero el umbral de 0,35 MAE al cambiar el split de prefill; la fidelidad depende del split y de la implementacion.
- Solo Apple Silicon: requiere MLX y Python 3.12; no funciona en vLLM ni en SGLang sin un port del bucle y de la gestion de cache.
- Sin benchmarks publicados: no hay evidencia de precision en tareas estandar para esta cuantizacion.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingue concreta.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documenta mitigacion especifica para esta variante.
- Sesgos: no documentados en la informacion disponible.
- Uso comercial: permitido por Apache 2.0 para pesos y overlay, y MIT para el runner; conviene revisar los terminos del modelo base de Qwen por si hubiera condiciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto experimental sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX-3bit
- Variante de 4 bits y overlay compartido: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX
- Modelo base original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos MLX 3 bits de mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-3bit-text/tree/4516e87f30a760cf71d80a71b3f36fbdd866242a
