# florian862-art/Qwen4-35B-A3B-STQ-Basalt

## Resumen

Qwen4-35B-A3B-STQ-Basalt es una cuantización de tercera generación (STQ, Structured Trellis Quantization) del modelo Qwen4-35B-A3B, un transformer de arquitectura MoE (Mixture of Experts) desarrollado por el equipo Qwen. La versión distribuida por florian862-art aplica codificación trellis estructurada sobre bloques de pesos rotados con Hadamard, asignación de precisión mixta por experto y compensación de error consciente de activaciones, con el objetivo de reducir el espacio en disco y en VRAM sin degradar la calidad del modelo original en BF16.

El modelo resuelve un problema concreto de despliegue local: un MoE de 35.000 millones de parámetros totales no cabe en GPUs de consumo de 8, 12 o 16 GB en precisión completa. La cuantización STQ reduce el tamaño de los expertos un 32,5% (-5,5 GiB) respecto a NVFP4, manteniendo entre el 97,8% y el 100% de los expertos residentes en VRAM en una RTX 5070 Ti de 16 GB, lo que se traduce en velocidades de decodificación de hasta 789,2 tok/s en modo estructurado.

Es relevante ahora porque demuestra que la cuantización avanzada (trellis + rotación Hadamard + calibración Hessian) puede superar a los formatos escalares convencionales (GGUF IQ/Q_K) en relación calidad/tamaño, y porque el soporte está integrado en el motor Basalt v0.7.3+, con kernels CUDA y AVX2 optimizados manualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | 262.144 tokens (256K, segun benchmark con `--max-context 262144`) |
| Tipos de cuantizacion | STQ Trellis `PAIR1` v8, con asignacion de bitrate mixto por experto; tres variantes: 3.000 bpw (16 GB), 2.750 bpw (12 GB), y una tercera para 8 GB |
| Idiomas soportados | Ingles (en), aleman (de), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt); modelo base en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE: 35.000 millones de parametros totales de los cuales 3.000 millones se activan por token. Esta relacion de activacion (~8,6%) permite que el coste computacional por token sea el de un modelo de 3B, mientras que la capacidad de representacion corresponde a un modelo de 35B. El pipeline es `image-text-to-text`, lo que indica soporte multimodal de entrada (imagen y texto).

La cuantizacion STQ aplicada por florian862-art parte directamente de los pesos oficiales en BF16 de `Qwen/Qwen4-35B-A3B`, sin pasar por una requantizacion intermedia en GGUF, lo que elimina la perdida acumulada de ese paso. El pipeline de cuantizacion es calibrado con Hessian y utiliza: (1) codificacion trellis estructurada sobre bloques de pesos rotados con Hadamard, (2) asignacion de bitrate mixto por experto (los expertos de mayor impacto reciben mayor precision, los expertos "frios" se compactan), y (3) compensacion de error consciente de activaciones de extremo a extremo. El autor afirma que este enfoque opera cerca del limite teorico de compresion de Shannon. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de contexto de hasta 262.144 tokens.
- Procesamiento multimodal de entrada imagen-texto (pipeline `image-text-to-text`).
- Capacidades multilingues en ingles, aleman y chino, con soporte multilingue adicional.
- Razonamiento de codigo: el autor reporta resultados en una suite de 76 tareas de deep-coding ejecutable, con 62/76 aciertos y 0 bucles, empatando con NVFP4 oficial.
- Decodificacion especulativa mediante `DFlash 2` (mencionado en los benchmarks del autor).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo de 16 GB: el pack de 3.000 bpw mantiene el 97,8% de los expertos en VRAM en una RTX 5070 Ti, permitiendo ejecutar un MoE de 35B en hardware de escritorio con velocidades de 740,6 tok/s en modo estructurado y 333,8 tok/s en modo conversacional.
- Estaciones de trabajo con 12 GB de VRAM: el pack de 2.750 bpw (25,62 GiB, 10,46 expertos por archivo) esta disenado para GPUs de 12 GB, con un 100% de ajuste en 16 GB, lo que permite reutilizar tarjetas de gama media para inferencia de un modelo de 35B.
- Generacion de codigo en produccion local: la suite de deep-coding ejecutable (62/76 tareas, 0 bucles) y el rendimiento en modo `struct` (740,6 tok/s) lo hacen adecuado para asistentes de codigo con salida estructurada en entornos sin conexion a la nube.
- Procesamiento de documentos largos: con 262.144 tokens de contexto, el modelo puede analizar contratos, informes o bases de codigo extensas en una sola pasada, sin fragmentacion ni perdida de contexto entre segmentos.
- Atencion al cliente multilingue: el soporte de ingles, aleman y chino permite gestionar conversaciones multi-turno en esos idiomas con contexto largo, aunque la calidad por idioma no esta cuantificada en la informacion disponible.
- Analisis de imagenes con texto asociado: el pipeline `image-text-to-text` habilita tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados, y respuesta a preguntas sobre contenido visual.
- Investigacion y evaluacion de tecnicas de cuantizacion: el modelo sirve como caso de estudio reproducible para comparar STQ Trellis frente a NVFP4 y GGUF en terminos de KLD, Top-1 y velocidad de decodificacion.

## Benchmarks y rendimiento

Datos medidos por el autor en 1x RTX 5070 Ti 16 GB, Linux, Basalt v0.7.2+, KV en int8 a 256K, con DFlash 2:

| Metrica | STQ 3.000 bpw (16 GB) | NVFP4 oficial (~4,5 bpw) |
|---|---|---|
| BF16 Top-1 | 91,22% | 93,71% |
| BF16 KLD (mediana) | 0,1330 (0,0009) | no disponible |
| Diferencia Top-1 vs NVFP4 | -2,49 pp | referencia |
| Suite deep-coding (76 tareas) | 62/76, 0 bucles | 62/76, 0 bucles |
| Expertos en VRAM (16 GB) | 97,8% | 65% (35% en RAM) |
| Decode `struct` | 740,6 tok/s | 725,6 tok/s |
| Decode `conv` | 333,8 tok/s | 335,4 tok/s |
| Prefill `pp16384` | 10.656 tok/s | no disponible |

El pack de 2.750 bpw reporta BF16 KLD de 0,1707 (mediana no disponible en el fragmento). El pack de 3.000 bpw alcanza 789,2 tok/s en `struct` y 388,5 tok/s en `conv` en el rango reportado por el autor (+2,1% a +8,8% sobre NVFP4). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16 GB para el pack de 3.000 bpw (97,8% de expertos en VRAM); 12 GB para el pack de 2.750 bpw; 8 GB para el tercer pack.
- RAM del sistema: los tres packs caben en 32 GB de RAM con `--ple-io direct`.
- GPU recomendadas: RTX 5070 Ti 16 GB (medido por el autor); GPUs de 12 GB y 8 GB para los packs correspondientes; el autor menciona soporte multi-GPU con `--gpu-mode peer`.
- Cabe en GPU de consumo: si, en tarjetas de 8, 12 y 16 GB segun el pack elegido.
- Opciones de despliegue: motor Basalt v0.7.3+ (obligatorio; versiones <= v0.7.2 no cargan estos archivos). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 10.656 tok/s en `pp16384`; decodificacion de 333,8 a 789,2 tok/s segun modo (`conv`, `struct`, `prose`) en 1x RTX 5070 Ti 16 GB.
- Kernels: CUDA y AVX2 optimizados manualmente, con decodificacion ancha AVX2 y control adaptativo de bus.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-STQ-Basalt (3.000 bpw) | 35B totales / 3B activos | 262.144 | `.basalt` (STQ Trellis) | Apache 2.0 | Hugging Face, motor Basalt v0.7.3+ |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B NVFP4 oficial | 35B totales / 3B activos | no disponible | NVFP4 (~4,5 bpw) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-STQ-Basalt (2.750 bpw) | 35B totales / 3B activos | 262.144 | `.basalt` (STQ Trellis) | Apache 2.0 | Hugging Face, motor Basalt v0.7.3+ |

Frente a NVFP4 oficial, el pack STQ de 3.000 bpw ocupa menos espacio (2,999 bpw frente a ~4,5 bpw), pierde 2,49 puntos porcentuales de Top-1 pero empata en la suite de deep-coding (62/76) y es mas rapido en `struct` (+2,1% a +8,8%) gracias a una mayor residencia de expertos en VRAM. Frente al modelo base BF16, el pack STQ reduce el tamano de 164,5 GB del repositorio a 26,56 GiB por archivo de expertos, a costa de una KLD de 0,1330. No se dispone de comparativas con otros modelos de la misma categoria (por ejemplo, alternativas MoE de otros fabricantes) en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del motor Basalt v0.7.3+: las versiones <= v0.7.2 no pueden cargar estos archivos, lo que limita la portabilidad frente a formatos como GGUF.
- Formato propietario `.basalt`: no es compatible con ecosistemas estandar (llama.cpp, vLLM, Ollama, TGI), lo que restringe las opciones de despliegue.
- Perdida de calidad medible: el pack de 3.000 bpw alcanza 91,22% de Top-1 frente al 93,71% de NVFP4 oficial (-2,49 pp); el pack de 2.750 bpw empeora la KLD a 0,1707.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como cualquier modelo de lenguaje, existe riesgo, especialmente en contextos largos o dominios especializados.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Cobertura idiomatica desigual: solo se declaran ingles, aleman y chino; el rendimiento en espanol no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el formato `.basalt` y el motor Basalt pueden tener condiciones propias no detalladas en la informacion disponible.
- Los benchmarks reportados son del autor y se midieron en una unica configuracion (1x RTX 5070 Ti 16 GB, Linux); no hay validacion independiente.
- El repositorio ocupa 164,5 GB, por lo que la descarga completa requiere espacio en disco considerable aunque solo se use un pack.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Release Basalt v0.7.3: https://github.com/jesdga95/basalt/releases/tag/v0.7.3
- PR #1887 (soporte STQ-Trellis): https://github.com/jesdga95/basalt/pull/1887
- PR #1793 (integracion STQ PAIR1): https://github.com/jesdga95/basalt/pull/1793
- PR #2215 (multi-GPU peer mode): https://github.com/jesdga95/basalt/pull/2215
- PR #2422 (kernels AVX2 y routing VRAM): https://github.com/jesdga95/basalt/pull/2422
- Contribuciones del autor: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Perfil del autor: https://huggingface.co/florian862-art
- Licencia: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt/blob/main/LICENSE
- Ko-fi del autor: https://ko-fi.com/florian862art
