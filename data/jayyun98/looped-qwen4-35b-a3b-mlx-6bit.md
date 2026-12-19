# jayyun98/Looped-Qwen4-35B-A3B-MLX-6bit

## Resumen

Looped-Qwen4-35B-A3B-MLX-6bit es un paquete experimental publicado por el usuario jayyun98 que combina los pesos en 6 bits para MLX del modelo Qwen4-35B-A3B (un transformer MoE de Qwen con 35.000 millones de parametros totales y 3.000 millones activos) con un adaptador de tipo overlay que introduce un bucle de profundidad recurrente: las capas 12 a 27 (indice cero) se ejecutan dos veces compartiendo pesos pero manteniendo caches independientes, mientras el resto se ejecuta una sola vez.

El objetivo del paquete es explorar la denominada "recurrent depth" o ejecucion en dos pasadas sobre Apple Silicon, ofreciendo una variante "Cold T2" (bucle sin ajuste fino) y un adaptador entrenado sobre la base de 4 bits que se transfiere de forma experimental a esta base de 6 bits. Es relevante porque demuestra una tecnica de aumento de capacidad efectiva sin anadir parametros, y porque documenta de forma transparente las limitaciones de la transferencia entre cuantizaciones.

El repositorio ocupa 45,2 GB e incluye la base completa en `base/`, el adaptador `adapter.safetensors` y scripts de ejecucion (`run.py`, `run_trained.py`). El propio autor recomienda para uso practico la variante de 4 bits entrenada (Trained T2), y advierte de que no se ha establecido ninguna ventaja de precision del paquete de 6 bits frente al de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de profundidad recurrente (capas 12-27 ejecutadas dos veces, pesos compartidos, caches independientes) |
| Parametros totales | 35B (heredados de Qwen4-35B-A3B) |
| Parametros activos | 3B (heredados de Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits MLX (pesos base); adaptador en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos y adaptador); runner bajo MIT (`LICENSE-code`) |
| Formato de pesos | MLX safetensors (base en `base/`, overlay en `adapter.safetensors`) |

## Arquitectura y entrenamiento

La base es Qwen4-35B-A3B en su version original Apache-2.0 de Qwen, cuantizada a 6 bits por `mlx-community` (revision `fecea25b27ab18ee40217e20f1e5277ec10cf472`) y orientada a generacion de texto. Sobre esa base se aplica un overlay de adaptador (`adapter.safetensors`, SHA-256 `81d4efc1ccb19b3ae0a81e90e5505fb15d9c0daec1ee3c028dd3942cf7354b42`) que modifica el grafo de ejecucion para repetir las capas 12 a 27, produciendo una pasada adicional de computo sin incrementar el numero de parametros. El bucle no fue ajustado en esta base de 6 bits: el adaptador entrenado se desarrollo sobre la variante de 4 bits y su transferencia a 6 bits se describe como experimental y pendiente de validacion completa de generacion y precision.

La validacion publicada es de tipo runtime: en seis comprobaciones sobre la base completa de 6 bits, las ejecuciones con cache y con prefijo completo coincidieron en el siguiente token greedy, con un error absoluto medio maximo de logits de 0,335, y el bucle de dos pasadas genero texto para tres prompts cortos. No se aportan datos sobre el dataset de entrenamiento del adaptador, el numero de tokens vistos ni si hubo RLHF o DPO. Tampoco se detalla la innovacion de gestion de cache mas alla de que las dos ejecuciones de cada capa mantienen caches independientes.

## Capacidades

- Generacion de texto autoregresiva en modo chat o instruccion mediante los scripts incluidos.
- Razonamiento de tipo "thinking" controlable mediante el parametro `--reasoning-effort off` en el runner.
- Ejecucion en dos pasadas (bucle de profundidad recurrente) sobre las capas 12-27, activable o desactivable con `--passes 1` para comparar con el modelo stock.
- Soporte de adaptador entrenado experimental (`run_trained.py`) sobre enunciados de problema en UTF-8.
- Capacidades heredadas de Qwen4-35B-A3B (generacion, codigo, matematicas) sujetas al comportamiento de la base; no se documentan tool calling, function calling, agentes ni multimodalidad en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Evaluacion de investigacion sobre profundidad recurrente: el paquete permite comparar directamente `--passes 2` frente a `--passes 1` sobre los mismos pesos de 6 bits, midiendo el efecto del bucle en tareas de razonamiento sin reentrenar la base.
- Experimentos de resolucion de problemas tipo concurso en Apple Silicon: el autor reporta con la variante entrenada de 4 bits 16/24 tareas de concurso y 31/32 de reparacion a 1.024 tokens; este paquete de 6 bits sirve para comprobar si la transferencia mantiene esos resultados.
- Reproduccion de resultados en hardware Apple: el runner incluido (`run.py`) usa la base empaquetada y evita depender de descargas externas, lo que facilita la replicacion en un M5 Pro con 64 GiB de memoria unificada.
- Pruebas de consistencia de cache y logits: las comprobaciones documentadas (coincidencia de token greedy y error maximo de logits de 0,335) permiten usar el paquete como banco de pruebas para validar implementaciones de cache con capas repetidas.
- Generacion de texto local en macOS con memoria unificada: con 45,14 GB de base y overhead de generacion, es viable en equipos con 64 GiB o mas, para tareas de chat y razonamiento moderado sin GPU dedicada.
- Comparacion entre cuantizaciones (4 bits, 6 bits, 8 bits MLX, FP8 y BF16 en NVIDIA): el ecosistema de releases del autor permite medir el compromiso entre huella de memoria y precision en el mismo modelo y adaptador.
- Portabilidad a motores de inferencia: los pesos y el adaptador sirven como referencia para portar el bucle y su gestion de cache a vLLM o SGLang, que actualmente no lo soportan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este paquete de 6 bits. Los unicos datos numericos citados corresponden a la variante Trained T2 sobre base de 4 bits en benchmarks de Python con limite de 1.024 tokens: 16/24 tareas de concurso y 31/32 de reparacion, frente a 11/24 y 28/32 de Titus v2.2 T3. El autor indica explicitamente que no se ha establecido ninguna ventaja de precision del paquete de 6 bits sobre el de 4 bits.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 45,14 GB solo para los pesos base de 6 bits, mas overhead de generacion; el repo completo ocupa 45,2 GB en disco.
- Hardware validado: Apple Silicon M5 Pro con 64 GiB de memoria unificada, donde base y overlay pasaron las comprobaciones de generacion y cache.
- GPU consumer: no aplica directamente, ya que el formato MLX esta pensado para Apple Silicon; para NVIDIA existen previews separadas del autor en FP8 y BF16.
- Opciones de despliegue: scripts propios `run.py` y `run_trained.py` con Python 3.12 y `huggingface-hub==1.33.0`; no es ejecutable en vLLM ni SGLang sin portar el bucle y su gestion de cache.
- Alternativas de menor huella del mismo autor: GGUF de 17,43 GB para chat en CPU, MLX de 4 bits (recomendado para uso practico) y preview de 8 bits MLX.
- Latencia y throughput: no disponibles; el autor solo documenta que el paquete paso comprobaciones de generacion y cache, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-MLX-6bit | 35B totales / 3B activos, capas 12-27 en bucle | no disponible | Sin benchmarks propios; validacion de runtime (error maximo de logits 0,335) | Apache-2.0 (MIT el runner) | MLX en HF, 0 descargas, 1 like |
| Looped-Qwen4-35B-A3B-MLX (4 bits, Trained T2) | 35B / 3B, mismo bucle | no disponible | 16/24 concurso y 31/32 reparacion a 1.024 tokens (recomendado por el autor) | Apache-2.0 | MLX en HF |
| Qwen4-35B-A3B (original) | 35B / 3B | no disponible | no disponible en la informacion | Apache-2.0 | Pesos originales en HF |
| Looped-Qwen4-35B-A3B-GGUF | 35B / 3B, mismo bucle | no disponible | no disponible | Apache-2.0 | GGUF de 17,43 GB para CPU |

## Limitaciones y advertencias

- Paquete experimental: el propio autor lo etiqueta como tal y no ha establecido ninguna ventaja de precision frente a la variante de 4 bits.
- El adaptador entrenado se desarrollo sobre la base de 4 bits; su transferencia a 6 bits esta pendiente de validacion completa de generacion y precision.
- El overlay no fue ajustado fino sobre esta base; el rendimiento del bucle en 6 bits puede diferir del observado en 4 bits.
- Requiere Apple Silicon con al menos 64 GiB de memoria unificada para la base completa mas overhead; no cabe en GPU consumer convencionales en este formato.
- No es ejecutable en vLLM ni SGLang sin portar el bucle y la gestion de cache, lo que limita su uso en infraestructura de produccion estandar.
- Repositorio con 0 descargas y 1 like: no hay evidencia comunitaria de uso ni validacion independiente.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue mas alla de la base Qwen4.
- Riesgo de alucinacion y sesgos inherentes a la base Qwen4-35B-A3B, no evaluados en este paquete.
- Restricciones de licencia: pesos y adaptador Apache-2.0 permiten uso comercial; el runner es MIT, pero debe verificarse la licencia de la base Qwen original para usos derivados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX-6bit
- Repositorio del overlay compartido: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX
- Guia HOWTO (Trained T2): https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX/blob/main/docs/HOWTO.md
- Benchmarks: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX/blob/main/docs/BENCHMARKS.md
- Comparativa de adaptadores: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX/blob/main/docs/ADAPTER_COMPARISON.md
- GGUF para CPU: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-GGUF
- Preview MLX 8 bits: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX-8bit
- Preview FP8 NVIDIA: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-FP8
- Preview BF16 NVIDIA: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-BF16
- Coleccion de releases: https://huggingface.co/collections/jayyun98/looped-qwen4-35b-a3b-6b1b2aac0967d060769816f8
- Base original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos base 6 bits MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-6bit-text
