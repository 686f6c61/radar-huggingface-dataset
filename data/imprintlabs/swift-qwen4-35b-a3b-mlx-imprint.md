# imprintlabs/Swift-Qwen4-35B-A3B-MLX-Imprint

## Resumen

Swift-Qwen4-35B-A3B-MLX-Imprint es una cuantizacion mixta de precision calibrada en formato MLX del modelo ukisai/Swift-Qwen4-35B-A3B, a su vez derivado de Qwen/Qwen4-35B-A3B. Lo publica imprintlabs y esta disenado especificamente para Macs con Apple Silicon de 32 GB de RAM, ofreciendo calidad cercana a 4 bits con el tamano y la velocidad de un modelo de 3 bits.

El modelo resuelve un compromiso habitual en hardware Apple: los GGUF de 4 bits (32,9 GB) son lentos por el uso de tablas de busqueda y dejan poco contexto en RAM, mientras que el MLX oficial de 4 bits (34,8-35,2 GB) no cabe completo con contexto largo. Esta build ocupa 27,0 GB y logra 548K de contexto en RAM (434K con vision) mediante streaming de la tabla Per-Layer Embedding (PLE) de 8,5 GiB desde SSD, manteniendo unos 16,5 GiB de pesos en memoria.

Es relevante porque combina tres ventajas: fidelidad de 4 bits (PPL 1,541, mejor que UD-IQ4_XS con 1,553), contexto muy largo en 32 GB y el razonamiento conciso de la variante Swift, que reduce la longitud de las etiquetas think entre un 40% y un 68,5%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mezcla de expertos) con Per-Layer Embedding (PLE) y atencion Swift |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B, aproximadamente 3B activos (segun nombre del modelo) |
| Longitud de contexto | 548K en RAM en modo solo texto; 434K con vision (en 32 GB) |
| Tipos de cuantizacion | 3-bit mixta calibrada (mixed-precision, imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 27,0 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 35B de parametros totales y unos 3B activos por token. Incorpora una tabla Per-Layer Embedding (PLE) de 8,5 GiB que, en esta build, se transmite bajo demanda desde SSD mediante el motor Splash, lo que permite mantener solo unos 16,5 GiB de pesos en RAM (de los cuales 14,7 GiB corresponden a expertos enrutados, 100% residentes).

La variante Swift de ukisai introduce deltas de atencion orientados a un razonamiento mas conciso, que reducen la longitud de las etiquetas think entre un 40% y un 68,5% sin penalizacion de tamano ni velocidad. La cuantizacion de imprintlabs es una mezcla de precision calibrada con imatrix: segun el autor, el 3-bit sin calibrar produce una deriva de logits 12 veces peor que esta build. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto, razonamiento y matematicas con modo de pensamiento (etiquetas think) configurable en niveles low, high y xhigh.
- Generacion de codigo, incluidas ediciones multi-bug (3/3 resueltas en 12,8 s segun el autor).
- Soporte de vision (pipeline image-text-to-text), con contexto en RAM reducido a 434K en 32 GB.
- Tool calling y salida en JSON, evaluado en el benchmark propio del autor.
- Razonamiento multi-paso y agentes, con 0/8 bucles de razonamiento en una prueba xhigh de 55K de contexto.
- Capacidades multilingues: no disponible (los idiomas no estan documentados).
- Decodificacion especulativa mediante el modelo draft incoai/Qwen4-35B-A3B-DFlash2 en Splash.

## Casos de uso

- Asistente de codigo local en MacBook Air de 32 GB: con 548K de contexto en RAM y cache persistente, las sesiones multi-turno de 20K repiten contexto 19,5 veces mas rapido (261 s a 13,4 s) con salidas identicas bit a bit.
- Razonamiento matematico y de codigo con presupuesto de tokens ajustado: el modo high resuelve 11 de 12 tareas de una suite de estres con 49,6 s por tarea resuelta, frente a 71,2 s de UD-IQ4_XS.
- Edicion de codigo en repositorios grandes: el contexto de 548K permite cargar varios ficheros completos sin truncar, adecuado para refactorizaciones y revisiones.
- Agentes con tool calling: la salida JSON y el soporte de function calling lo hacen apto para pipelines de agentes locales sin depender de la nube.
- Procesamiento de documentos extensos con vision: con 434K de contexto y entrada de imagen, puede analizar documentos escaneados o capturas largas.
- Evaluacion e investigacion en Apple Silicon: sirve como referencia reproducible para comparar cuantizaciones de Qwen4-35B-A3B con el motor Splash 1.8.0.
- Despliegue de servidor local multiusuario: la configuracion de Splash admite hasta 4 peticiones concurrentes con cache en disco de 8G.

## Benchmarks y rendimiento

Datos publicados por el autor en un M4 MacBook Air de 32 GB, con Splash 1.8.0 y el draft model incoai/Qwen4-35B-A3B-DFlash2 (media de N=5, 30 prompts por categoria):

| Configuracion | Velocidad estandar | Velocidad thinking (high) | Contexto en RAM | PPL |
|---|---:|---:|---:|---:|
| llama.cpp + unsloth/UD-IQ4_XS | 21,4 tok/s (n=1) | no disponible | 16K | 1,553 |
| Splash + unsloth/UD-IQ4_XS | 72,6 tok/s | 64,0 tok/s | 295K | 1,553 |
| Splash + Imprint (base Qwen4) | 83,7 tok/s | 76,1 tok/s | 548K | 1,551 |
| Splash + Swift-Imprint (este repo) | 85,8 tok/s | 77,4 tok/s | 548K | 1,541 |

En la suite de estres propia del autor (12 tareas de codigo y matematicas): modo high con 11/12 aprobadas y 49,6 s por tarea resuelta, frente a 8/12 y 71,2 s de UD-IQ4_XS; modo low con 8/12 y 40,4 s por tarea resuelta; modo xhigh con 0/8 bucles en 55K de contexto. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el repo ocupa 27,0 GB en disco; en 32 GB de RAM quedan unos 16,5 GiB de pesos residentes y 10+ GiB libres para cache KV int8, lo que permite 548K de contexto en modo texto.
- GPU recomendadas: Apple Silicon M3 o superior con macOS 26.4+ para Splash 1.8.0; M1 y M2 no estan soportados por Splash.
- Cabe en consumer GPU: si, en Macs de 32 GB (M4 MacBook Air es el hardware de referencia del autor). No hay datos para GPUs NVIDIA.
- Opciones de despliegue: Splash 1.8.0 (motor Metal 4); otros motores MLX requieren soporte de qwen4_moe y grupos mixtos por capa, no disponible en mlx-lm 0.31.3; oMLX sin probar.
- Latencia y throughput: 85,8 tok/s estandar y 77,4 tok/s en thinking high en el M4 MacBook Air de 32 GB; llama.cpp con UD-IQ4_XS solo alcanza 21,4 tok/s.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto en RAM (32 GB) | Velocidad thinking | PPL | Licencia |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-MLX-Imprint (este) | 27,0 GB | 548K | 77,4 tok/s | 1,541 | Apache 2.0 |
| Qwen4-35B-A3B-MLX-Imprint | 27,0 GB | 548K | 76,1 tok/s | 1,551 | Apache 2.0 |
| unsloth/UD-IQ4_XS (GGUF) | 32,9 GB | 295K | 64,0 tok/s | 1,553 | Apache 2.0 (base) |
| ukisai/Swift-Qwen4-35B-A3B-MLX-4bit | 34,8-35,2 GB | no disponible | no disponible | no disponible | Apache 2.0 |
| MLX 3-bit estandar | 25,2 GB | no disponible | no disponible | no disponible | Apache 2.0 |

## Limitaciones y advertencias

- Requiere Apple Silicon M3 o posterior y macOS 26.4+ para Splash 1.8.0; no funciona en M1/M2 con ese motor.
- mlx-lm 0.31.3 no soporta qwen4_moe ni grupos mixtos por capa, por lo que la portabilidad a otros motores MLX no esta garantizada.
- El contexto de 548K depende de que la tabla PLE se transmita desde SSD; el rendimiento puede degradarse con almacenamiento lento.
- Con vision activada el contexto en RAM baja a 434K.
- Los benchmarks son del propio autor, en un unico equipo M4 de 32 GB y con N=5; no hay validacion independiente ni datos de MMLU, HumanEval o GSM8K.
- El recuento de parametros no esta verificado y los datos de entrenamiento, sesgos e idiomas no estan documentados.
- Riesgo de alucinacion no cuantificado; en modo xhigh con presupuestos de tokens bajos el rendimiento puede empeorar frente a high.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos base (Qwen/Qwen4-35B-A3B y ukisai/Swift-Qwen4-35B-A3B).

## Enlaces

- Hugging Face: https://huggingface.co/imprintlabs/Swift-Qwen4-35B-A3B-MLX-Imprint
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante base Imprint: https://huggingface.co/imprintlabs/Qwen4-35B-A3B-MLX-Imprint
- Motor Splash: https://github.com/incoai/splash
- Modelo draft DFlash2: incoai/Qwen4-35B-A3B-DFlash2 (referenciado en la model card)
