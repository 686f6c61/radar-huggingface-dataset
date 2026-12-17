# jayyun98/Qwen4-35B-A3B-Looped

## Resumen

Looped-Qwen4-35B-A3B-MLX es un adaptador experimental publicado por el usuario jayyun98 que modifica el modelo base Qwen/Qwen4-35B-A3B (un modelo MoE de 35.000 millones de parametros totales) para convertirlo en un transformer con profundidad recurrente ("looped transformer"). La innovacion consiste en aplicar dos veces las capas 12 a 27 con pesos compartidos, de modo que el modelo ejecuta un nucleo de 16 capas en dos pasadas sucesivas en lugar de una sola, incrementando la profundidad efectiva sin anadir parametros nuevos.

El adaptador esta empaquetado en formato MLX para Apple Silicon y se distribuye bajo licencia Apache 2.0. El autor lo presenta como una release experimental orientada a Mac con memoria unificada, y advierte de que el ejemplo generico de carga de MLX no aplica el bucle: es necesario usar los runners especificos enlazados en la model card. El repositorio ocupa 0,1 GB y contiene varios adaptadores (Trained T2, Cold T2, Complete Answer T2, Contrast T2) mas documentacion de benchmarks y comparativas entre 32 releases de la misma familia.

La relevancia actual radica en que explora tecnicas de profundidad recurrente sobre un MoE grande con el objetivo de mejorar el razonamiento y la generacion de codigo con menos tokens generados, y en que el autor publica resultados emparejados frente a otras variantes de la misma familia, algo poco habitual en adaptadores experimentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con profundidad recurrente (looped): capas 12-27 ejecutadas dos veces con pesos compartidos |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos, segun la nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (release principal); existen previews en 8-bit MLX, FP8 y BF16; GGUF MaxQ de 17,43 GB en release separada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); GGUF en release separada para CPU |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Relacion con el base | adapter |
| Libreria | mlx |
| Tamano del repo | 0,1 GB |
| Hardware probado | Apple M5 Pro, 64 GiB de memoria unificada, base de texto de 31,26 GB |

## Arquitectura y entrenamiento

El adaptador convierte el modelo base en un transformer con profundidad recurrente: las capas 12 a 27 se ejecutan dos veces compartiendo los mismos pesos, de forma que el modelo realiza dos pasadas por ese nucleo de 16 capas. Segun la model card, el adaptador Trained T2 se ha entrenado especificamente para este esquema y se compara con Titus v2.2 T3 (otra variante de la misma familia) en pruebas emparejadas con el mismo checkpoint y cuantizacion 4-bit MLX.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se describe la innovacion de decodificacion especulativa ni attention lineal. El autor distingue varios adaptadores dentro de la misma release: Trained T2 (orientado a Python directo), Cold T2 (overlay original configurable), Complete Answer T2 y Contrast T2, cada uno con un caso de uso recomendado en la documentacion.

## Capacidades

- Generacion de texto en formato MLX para Apple Silicon.
- Generacion y reparacion de codigo Python: la model card reporta 16/24 en tareas de contest Python y 31/32 en HumanEvalFix con un limite de 1.024 tokens de respuesta.
- Seguimiento de instrucciones: evaluado con IFEval estricto (19/40 en el panel emparejado).
- Seleccion de herramientas (tool selection): evaluado con BFCL v3 (13/16).
- Planificacion de estado: evaluado en un panel de 6 casos (5/6) y en un panel separado de 24 casos.
- Capacidad de razonamiento multi-paso mediante la profundidad recurrente (dos pasadas por el nucleo de capas).
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Generacion de codigo Python en local sobre Mac: el adaptador Trained T2 esta entrenado para tareas de programacion y se ejecuta en 4-bit MLX sobre Apple Silicon, lo que permite generar y reparar codigo sin depender de la nube en un equipo con 64 GiB de memoria unificada.
- Reparacion automatica de codigo (code repair): con 31/32 en HumanEvalFix y un consumo de 3.101 tokens generados, es adecuado para pipelines de correccion de funciones Python donde importa el coste en tokens.
- Asistentes de chat en navegador con CPU: la release GGUF asociada (17,43 GB MaxQ) permite ejecutar el modelo en CPU para chat local en navegador, con un adaptador entrenado para ese entorno.
- Seleccion de herramientas en agentes: con 13/16 en BFCL v3, puede integrarse en flujos de function calling donde el modelo elige que herramienta invocar a partir de la descripcion de la tarea.
- Planificacion de tareas multi-paso: el panel de planificacion de estado (5/6 y 24 casos) sugiere uso en agentes que descomponen objetivos en pasos intermedios.
- Evaluacion e investigacion de tecnicas de profundidad recurrente: el repositorio incluye comparativas de 32 releases y benchmarks emparejados, util para investigadores que estudian looped transformers sobre MoE.
- Seguimiento de instrucciones en entornos controlados: aunque IFEval estricto es inferior a Titus v2.2 T3 (19/40 frente a 22/40), el modelo puede usarse en tareas de instruccion con prompts bien acotados.

## Benchmarks y rendimiento

Resultados emparejados en 4-bit MLX con el mismo checkpoint (Trained T2 frente a Titus v2.2 T3), segun la model card:

| Workload | Trained T2 | Titus v2.2 T3 |
|---|---:|---:|
| Contest Python | 16/24 · 9.872 tokens | 11/24 · 14.839 tokens |
| HumanEvalFix Python | 31/32 · 3.101 tokens | 28/32 · 3.578 tokens |
| IFEval strict | 19/40 · 12.478 tokens | 22/40 · 13.237 tokens |
| BFCL v3 tool selection | 13/16 · 2.535 tokens | 13/16 · 2.472 tokens |
| State planning | 5/6 · 4.431 tokens | 6/6 · 4.652 tokens |

Ambos workloads de Python usan un limite de 1.024 tokens. En las tareas de contest que ambos resolvieron, Trained T2 uso 948 tokens visibles frente a 2.935 de Titus T3. Titus lidero IFEval estricto y el panel de planificacion de 6 casos; Trained T2 lidero el panel separado de planificacion de 24 casos. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el autor probo con Apple M5 Pro y 64 GiB de memoria unificada sobre una base de texto de 31,26 GB; la release 4-bit MLX reduce ese requisito, pero no se especifica el minimo exacto.
- GPU recomendadas: Apple Silicon (M5 Pro probado); existen previews para NVIDIA en FP8 y BF16, sin requisitos detallados.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente; no se confirma compatibilidad con RTX 4090 u otras GPU consumer NVIDIA.
- Opciones de despliegue: runners MLX especificos del repositorio (el ejemplo generico de carga de MLX no aplica el bucle), GGUF para CPU (17,43 GB MaxQ), y previews FP8/BF16 para NVIDIA.
- Latencia y throughput: no disponibles; la model card solo reporta conteos de tokens generados, no velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B (Trained T2) | 35B MoE (A3B) | no disponible | 16/24 contest Python, 31/32 HumanEvalFix | Apache 2.0 | MLX, GGUF, FP8, BF16 |
| Titus v2.2 T3 (sliderforthewin) | 35B MoE (A3B) | no disponible | 22/40 IFEval strict, 11/24 contest Python | no disponible | MLX |
| rapid-mlx Adaptive 4-bit | 35B MoE (A3B) | no disponible | 6/8 en screen emparejado; 2,21 pasadas de decodificacion por token | no disponible | MLX 4-bit |
| Loop4-HC v3.0 | 35B MoE (A3B) | no disponible | 8/12 casos de desarrollo, menos tokens en tool subset | no disponible | MLX, H200 |

## Limitaciones y advertencias

- Modelo experimental: el autor lo etiqueta como "experimental" y advierte de que requiere runners especificos; el ejemplo generico de carga de MLX no aplica el bucle.
- Sesgos conocidos: no se documentan en la informacion disponible; al derivar del modelo base Qwen4-35B-A3B, hereda los sesgos de este.
- Riesgo de alucinacion: no evaluado en la model card; los benchmarks publicados se centran en codigo, instrucciones y herramientas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles; los benchmarks son en ingles y Python.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen4-35B-A3B, cuyos terminos deben verificarse por separado.
- Caveats para produccion: el rendimiento es inferior a Titus v2.2 T3 en IFEval estricto y en el panel de planificacion de 6 casos; el adaptador Trained T2 esta orientado a Python y no hay evidencia de rendimiento general fuera de los workloads publicados.
- El repositorio tiene 0 descargas y 2 likes, por lo que la validacion comunitaria es minima.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jayyun98/Qwen4-35B-A3B-Looped
- GGUF para chat en CPU: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-GGUF
- Preview 8-bit MLX: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX-8bit
- Preview FP8 NVIDIA: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-FP8
- Preview BF16 NVIDIA: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-BF16
- Coleccion de releases: https://huggingface.co/collections/jayyun98/looped-qwen4-35b-a3b-6b1b2aac0967d060769816f8
- Titus v2.2 T3: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- rapid-mlx Adaptive 4-bit: https://huggingface.co/rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX
- Loop4-HC v3.0: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B
- Filmier: https://huggingface.co/ModelsLab/Filmier-Qwen4-35B-A3B-Looped
- Pi T4: https://huggingface.co/xdannys9/Qwen4-35B-A3B-looped-pi-adapted
- Arrosam oMLX: https://huggingface.co/Arrosam/Looped-Qwen4-35B-A3B-oQ6e-mtp-max-context
- Stage2: https://huggingface.co/jayasuryajsk/Looped-Qwen4-35B-A3B-Stage2
- Strata (desktop GGUF): https://github.com/Niko1221/Strata/releases/tag/v0.2.28
