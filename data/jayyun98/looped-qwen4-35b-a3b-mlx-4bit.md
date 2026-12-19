# jayyun98/Looped-Qwen4-35B-A3B-MLX-4bit

## Resumen

Looped-Qwen4-35B-A3B-MLX-4bit es un paquete experimental publicado por el usuario jayyun98 que combina los pesos cuantizados a 4 bits en formato MLX del modelo Qwen4-35B-A3B (un transformer MoE de 35.000 millones de parametros totales y 3.000 millones activos, desarrollado por Qwen/Alibaba) con un adaptador denominado "overlay" que introduce ejecucion recurrente en profundidad (recurrent-depth). Concretamente, las capas 12 a 27 (indices base cero) se ejecutan dos veces compartiendo pesos pero manteniendo caches independientes, mientras que el resto de capas se ejecuta una sola vez.

El objetivo del proyecto es evaluar si un bucle de dos pasadas sobre un subconjunto de capas mejora el rendimiento en tareas de razonamiento y reparacion de codigo sin reentrenar el modelo base. El paquete esta pensado exclusivamente para generacion de texto en Apple silicon mediante un runner propio (`run.py`), y se distribuye bajo licencia Apache 2.0 (el codigo del runner es MIT). El autor recomienda, no obstante, su variante "Trained T2" frente a esta version "Cold T2" para uso practico.

La relevancia de esta ficha radica en que documenta un enfoque poco habitual (recurrent-depth sobre un MoE cuantizado) y en que advierte de limitaciones importantes de despliegue: el bucle no es ejecutable en motores estandar como vLLM o SGLang sin portar la logica de bucle y la gestion de caches.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con ejecucion recurrente en profundidad (capas 12-27 ejecutadas dos veces) |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el proyecto ofrece tambien variantes 3-bit, 6-bit, 8-bit, GGUF, FP8 y BF16 en releases separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos y overlay); MIT (codigo del runner) |
| Formato de pesos | safetensors (MLX), con adaptador `adapter.safetensors` (SHA-256 `81d4efc1ccb19b3ae0a81e90e5505fb15d9c0daec1ee3c028dd3942cf7354b42`) |

Datos adicionales relevantes: tamano del repositorio 31,3 GB; libreria `mlx`; modelo base `mlx-community/Qwen4-35B-A3B-4bit-text`; relacion con el modelo base: adapter.

## Arquitectura y entrenamiento

El modelo parte de los pesos originales de Qwen4-35B-A3B (Apache 2.0) y de la cuantizacion 4-bit en MLX publicada por `mlx-community`, sin modificaciones en los pesos base. Sobre esa base se aplica un overlay que altera el grafo de ejecucion: las capas 12 a 27 se ejecutan dos veces, compartiendo los mismos pesos pero manteniendo caches independientes por pasada, mientras que las capas 0-11 y 28 en adelante se ejecutan una sola vez. El autor indica explicitamente que el overlay no fue fine-tuned, es decir, no hubo entrenamiento adicional sobre el modelo base para esta variante "Cold T2".

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del paquete no los detalla. La innovacion tecnica destacable es precisamente el mecanismo de recurrent-depth: reutilizar un bloque de capas dos veces para aumentar la profundidad efectiva sin incrementar el numero de parametros, a costa de mayor tiempo de computo. El autor reporta que, en la pantalla de desarrollo emparejada, esta configuracion Cold T2 resolvio 6/8 tareas con 3.076 tokens generados, frente a 5/8 con 3.347 tokens del control "stock T1" (una sola pasada).

## Capacidades

- Generacion de texto autoregresiva en ingles (idiomas no confirmados en la model card).
- Razonamiento matematico basico y aritmetico (el ejemplo de la model card es un calculo de 17 x 24).
- Resolucion de problemas de programacion competitiva y reparacion de codigo, segun los benchmarks reportados por el autor.
- Modo de razonamiento configurable mediante el flag `--reasoning-effort` (por ejemplo, `off`).
- Ejecucion de una o dos pasadas sobre las capas 12-27 mediante `--passes 1` (control stock) o el comportamiento por defecto de dos pasadas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues en la informacion disponible.
- El paquete incluye un runner (`run.py`) para Cold T2 y otro (`run_trained.py`) para el adaptador entrenado T2, con modo `--preflight`.

## Casos de uso

- Evaluacion de investigacion sobre recurrent-depth: el paquete permite comparar directamente una pasada (`--passes 1`) frente a dos pasadas sobre el mismo checkpoint 4-bit, lo que resulta adecuado para medir el efecto del bucle en tareas de razonamiento sin cambiar los pesos.
- Experimentos de razonamiento matematico en local sobre Apple silicon: el modelo puede resolver problemas aritmeticos y de GSM8K en un M5 Pro con 64 GiB de memoria unificada, usando el runner incluido y el flag `--reasoning-effort`.
- Reparacion de codigo en entornos de investigacion: los benchmarks del autor reportan tareas de reparacion (31/32 para Trained T2, 28/32 para Titus v2.2 T3), por lo que el paquete sirve para prototipar pipelines de correccion automatica de fragmentos de codigo en un portatil Mac.
- Generacion de codigo para problemas tipo concurso: el autor reporta 16/24 tareas de concurso resueltas con Trained T2, lo que lo hace util como banco de pruebas para comparar adaptadores y configuraciones de pasadas.
- Prototipado de inferencia cuantizada en MLX: al estar empaquetado con el base 4-bit y el runner, es adecuado para desarrolladores que quieran experimentar con cuantizacion 4-bit en Apple silicon sin montar un stack completo de servidor.
- Comparacion de releases del proyecto: el paquete forma parte de una coleccion de 32 releases (GGUF para CPU, 8-bit MLX, FP8 y BF16 para NVIDIA), por lo que sirve para seleccionar la variante adecuada segun el hardware disponible.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card y enlaces asociados son los siguientes:

| Benchmark | Configuracion | Resultado |
|---|---|---|
| Pantalla de desarrollo emparejada (8 tareas) | Cold T2 (este paquete) | 6/8 resueltas, 3.076 tokens generados |
| Pantalla de desarrollo emparejada (8 tareas) | Stock T1 (control, una pasada) | 5/8 resueltas, 3.347 tokens generados |
| MBPP (pilot 4-bit, 16 tareas) | Stock vs. dos pasadas | 12/16 en ambas configuraciones |
| GSM8K (pilot 4-bit, 16 tareas) | Stock | 13/16 |
| GSM8K (pilot 4-bit, 16 tareas) | Dos pasadas | 14/16 |
| Tareas de concurso (limite 1.024 tokens) | Trained T2 sobre base 4-bit | 16/24 |
| Tareas de reparacion (limite 1.024 tokens) | Trained T2 sobre base 4-bit | 31/32 |
| Tareas de concurso (limite 1.024 tokens) | Titus v2.2 T3 | 11/24 |
| Tareas de reparacion (limite 1.024 tokens) | Titus v2.2 T3 | 28/32 |

Nota: los resultados de Trained T2 y Titus v2.2 T3 corresponden a benchmarks emparejados en Python con un limite de 1.024 tokens, segun el enlace `docs/BENCHMARKS.md` del proyecto. El autor senala que las dos pasadas tardaron mas que una sola en ambas tareas del pilot MBPP/GSM8K.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 31,26 GB para el base 4-bit, mas el overhead de generacion. El autor indica que se evaluo en un M5 Pro con 64 GiB de memoria unificada.
- GPU recomendadas: Apple silicon con memoria unificada suficiente (M5 Pro con 64 GiB segun la model card). No se documentan requisitos para NVIDIA en este paquete concreto; el proyecto ofrece variantes FP8 y BF16 para NVIDIA en releases separados.
- Cabe en GPU consumer: no hay datos para GPUs consumer NVIDIA; en Apple silicon depende de la memoria unificada disponible (64 GiB en la configuracion de referencia).
- Opciones de despliegue: exclusivamente el runner incluido (`run.py` para Cold T2 y `run_trained.py` para Trained T2) sobre la libreria `mlx`. El autor advierte que la cuantizacion de pesos no hace ejecutable el bucle en vLLM ni en SGLang, que necesitarian portar el bucle y la gestion de caches. Existe una variante GGUF de 17,43 GB para chat en CPU.
- Latencia y throughput: no se publican cifras concretas; solo se indica que dos pasadas tardaron mas que una en los benchmarks del pilot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-MLX-4bit (Cold T2) | 35B totales / 3B activos | no disponible | 6/8 en pantalla de desarrollo; 12/16 MBPP; 14/16 GSM8K (dos pasadas) | Apache 2.0 | MLX 4-bit en Apple silicon |
| Qwen4-35B-A3B (stock, una pasada) | 35B totales / 3B activos | no disponible | 5/8 en pantalla de desarrollo; 12/16 MBPP; 13/16 GSM8K | Apache 2.0 | MLX, GGUF, FP8, BF16 |
| Trained T2 (mismo proyecto) | 35B totales / 3B activos | no disponible | 16/24 concurso; 31/32 reparacion | Apache 2.0 | MLX 4-bit con adaptador entrenado |
| Titus v2.2 T3 (referencia del autor) | no disponible | no disponible | 11/24 concurso; 28/32 reparacion | no disponible | no disponible |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, etc.) para comparar con modelos de terceros fuera del ecosistema del proyecto.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como `experimental`, con 0 descargas y 0 likes en el momento de la consulta.
- El overlay no fue fine-tuned; el autor recomienda usar Trained T2 en lugar de esta variante Cold T2 para uso practico.
- El bucle de dos pasadas no es ejecutable en vLLM ni en SGLang sin portar la logica del bucle y la gestion de caches; el despliegue en produccion con motores estandar no es directo.
- Requiere Apple silicon con memoria unificada suficiente (64 GiB en la configuracion de referencia) y Python 3.12; no es un paquete portable a cualquier entorno.
- Mayor coste computacional: las dos pasadas tardaron mas que una sola en los benchmarks del pilot.
- Riesgo de alucinacion no cuantificado; no hay datos de evaluacion de sesgos ni de seguridad.
- Idiomas soportados no disponibles; no se confirma soporte multilingue.
- Longitud de contexto no disponible en la informacion proporcionada.
- Restricciones de licencia: pesos y overlay Apache 2.0 (permite uso comercial), runner MIT; sin embargo, el autor no ofrece garantias sobre el comportamiento del bucle en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX-4bit
- Repositorio compartido del overlay: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX
- Guia HOWTO (Trained T2): https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX/blob/main/docs/HOWTO.md#trained-t2
- Benchmarks: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX/blob/main/docs/BENCHMARKS.md#same-checkpoint-across-five-workloads
- Comparativa de adaptadores: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX/blob/main/docs/ADAPTER_COMPARISON.md
- Variante GGUF para CPU: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-GGUF
- Variante 8-bit MLX: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX-8bit
- Variante FP8 NVIDIA: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-FP8
- Variante BF16 NVIDIA: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-BF16
- Coleccion de todos los releases: https://huggingface.co/collections/jayyun98/looped-qwen4-35b-a3b-6b1b2aac0967d060769816f8
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos 4-bit MLX del base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text/tree/a273992c21ffb7ce7fdfd67c360a6497d5bb364f
