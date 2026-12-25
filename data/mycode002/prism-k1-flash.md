# mycode002/prism-k1-flash

## Resumen

PRISM K1 Flash es un modelo neuronal de reconstruccion de iluminacion global (global illumination) residual disenado para integrarse en el renderizador `VK_CHROMA_prism` del proyecto Project-ChromaOS/Mesa-Chromaos. Lo desarrolla el usuario mycode002 y esta pensado para ejecutarse en GPU Qualcomm Adreno 830 bajo Linux ARM64 nativo, actuando sobre la senal de un trazador de caminos de baja calidad para aproximar el resultado de uno de mayor calidad.

Con apenas 401.052 parametros (0,77 MB en FP16), es un modelo muy ligero que supera al checkpoint anterior `multi_400k` en 0,34 dB de PSNR en las cuatro escenas de entrenamiento y supera al modelo profesor de 1,18M parametros (26,66 dB frente a 26,48 dB) con un tercio de los parametros. Su relevancia radica en que demuestra que una red UNet de 15 capas entrenada por destilacion dual (path tracing a 64 SPP con 6 rebotes mas AMD FSR 4.1.2) puede ofrecer calidad cercana a la de un trazador de alta calidad en hardware movil con presupuesto de VRAM minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `PRSN v5`, UNet de 15 capas (residual de GI / super-resolucion) |
| Parametros totales | 401.052 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 (publicado), BF16 (paridad verificada); INT8 mencionado para `EnhNet v2` en otros checkpoints del proyecto |
| Idiomas soportados | no disponible (modelo de vision, no textual) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | `prism_k1_flash_fp16.bin` (`PRSN v5` FP16, 802.480 B), `prism_k1_flash.pt` (PyTorch state dict, 1.613.953 B) |

## Arquitectura y entrenamiento

PRISM K1 Flash es un UNet de 15 capas con arquitectura interna `PRSN v5` que produce un delta de iluminacion global (`forward_gi_delta`) a partir de una imagen de baja resolucion (por ejemplo, 320x480) y la reescala a la resolucion de salida solicitada (hasta 1280x1920). No es un transformer: opera sobre tensores de imagen (RGB en FP16) y esta orientado a neural rendering, path tracing y super-resolucion.

El entrenamiento usa destilacion de doble profesor: por un lado una verdad de referencia generada con path tracing a 64 SPP y 6 rebotes, y por otro las salidas de AMD FSR 4.1.2. Los datos de entrenamiento consisten en cuatro escenas sinteticas ray-traced (`Solaris`, `CyberNeon`, `Crimson`, `Jade`). La model card indica que se verifico paridad numerica entre BF16 y FP16 (26,654 dB frente a 26,655 dB, delta de 0,001 dB), lo que facilita el despliegue en hardware con FP16 nativo como Adreno.

## Capacidades

- Reconstruccion de iluminacion global a partir de una senal de path tracing de baja calidad, reduciendo ruido y sesgo energetico.
- Super-resolucion espacio-temporal dentro de un pipeline hibrido (`PRISM-NN` con resolucion de entrada configurable, por ejemplo 480x320, y salida hasta 1280p).
- Operacion en FP16 y BF16 con pesos de 0,77 MB, adecuada para GPU integrada Qualcomm Adreno 830 en ARM64.
- Integracion con el backend grafico `VK_CHROMA_prism` sobre Vulkan (flag `--prism-nn` y parametros `--prism` / `--prism-track` / `--prism-fg` en `chromart-bench`).
- Carga directa en PyTorch mediante `PrismDLSS5UNet` y `load_prsn_fp16`, sin dependencias de DLL propietarias ni tablas de pesos de proveedor.
- No es un modelo de texto: no tiene capacidades de lenguaje, tool calling, agentes ni razonamiento simbolico.

## Casos de uso

- Renderizado en tiempo real de escenas interactivas en movil ARM64: el modelo se ejecuta como un pase adicional en `chromart-bench` con salida 1280p y resuelve el ruido de un trazador de baja calidad en Adreno 830, donde el presupuesto de VRAM (0,77 MB de pesos FP16) permite integrarlo sin evictar texturas.
- Comparacion de algoritmos de denoising en experimentacion: al exponer un delta de GI separado (`forward_gi_delta`), se puede aislar el efecto de la red frente a la senal base y medir PSNR/SSIM sobre escenas controladas como `Solaris` o `Crimson`.
- Prototipado de tecnicas de super-resolucion neural en Vulkan: el modelo se carga como `PRSN v5` y puede ejecutarse con distintas resoluciones de entrada y salida, usando el pipeline de `VK_CHROMA_prism` para validar el coste de un pase neuronal adicional.
- Investigacion de destilacion dual docentes: los cuatro escenarios validados permiten reproducir el protocolo de entrenamiento y comprobar la mejora del estudiante de 401K frente al profesor de 1,18M (26,66 dB frente a 26,48 dB).
- Base para adaptacion a nuevas escenas: el proyecto puede reentrenar los pesos `PRSN v5` sobre un dataset mas amplio de juegos comerciales, cuestión que la model card senala como necesaria para mejorar la generalizacion frente a escenas no vistas.
- Integracion en demos tecnicas de bajo presupuesto: el tamano (0,77 MB) y el formato FP16 permiten incrustar el modelo en un binario o paquete de demostracion sin infraestructura de inferencia adicional.

## Benchmarks y rendimiento

Evaluacion PC en FP16 frente a verdad de referencia de 64 SPP:

| Escena | Base hibrida | `v1.0` (`multi_400k`) | **PRISM K1 Flash (FP16)** | Delta vs `v1.0` |
|---|---:|---:|---:|---:|
| `Solaris` | 15,38 dB | 25,23 dB (0,9489 SSIM) | 25,74 dB (0,9513 SSIM) | +0,51 dB |
| `CyberNeon` | 21,22 dB | 24,63 dB (0,9313 SSIM) | 24,83 dB (0,9330 SSIM) | +0,20 dB |
| `Crimson` | 21,72 dB | 28,93 dB (0,9587 SSIM) | 29,20 dB (0,9596 SSIM) | +0,27 dB |
| `Jade` | 17,18 dB | 27,55 dB (0,9648 SSIM) | 27,77 dB (0,9667 SSIM) | +0,22 dB |
| **Media Seen-4** | 18,18 dB | 26,32 dB (0,9505 SSIM) | **26,66 dB (0,9524 SSIM)** | +0,34 dB |
| `Nordic` (100 % no vista) | 15,21 dB | 19,87 dB (0,9539 SSIM) | 19,71 dB (0,9538 SSIM) | -0,16 dB |

Paridad de precision: BF16 26,654 dB frente a FP16 26,655 dB (delta 0,001 dB). Comparado con el profesor de 1,18M, el modelo reporta 26,66 dB frente a 26,48 dB. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es de texto.

## Requisitos de hardware

- VRAM para inferencia: pesos de 0,77 MB en FP16 (0,80 MB de fichero) y 1,54 MB en el state dict PyTorch; el hueco de memoria depende principalmente de las activaciones del UNet y del tamano de salida (hasta 1280x1920).
- GPU objetivo: Qualcomm Adreno 830 en Linux ARM64 nativo (entorno de `VK_CHROMA_prism`); en evaluacion PC se ejecuta en FP16 sobre GPU de escritorio sin requerimientos especificados.
- Cabe con holgura en cualquier GPU consumer: los 401K parametros son ordenes de magnitud menores que los de una red de difusion convencional (por ejemplo, cientos de millones de parametros), por lo que no es un cuello de botella de VRAM en GPUs como RTX 4090 o tarjetas integradas.
- Opciones de despliegue: PyTorch (`PrismDLSS5UNet` y `load_prsn_fp16`) y el binario `chromart-bench` del proyecto Mesa-Chromaos; no se distribuyen backends de vLLM, llama.cpp o Ollama porque el modelo no es de lenguaje.
- Latencia y throughput: no disponible; la model card solo indica configuracion de despliegue (`PRISM_NN_RES=480x320`, `PRISM_NN_INTERVAL=2`) sin cifras de FPS ni microsegundos por fotograma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (media Seen-4 o equivalente) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| **PRISM K1 Flash** | 401.052 | Entrada 320x480 (ejemplo), salida hasta 1280x1920 | 26,66 dB / 0,9524 SSIM en Seen-4; 19,71 dB en `Nordic` | GPL-3.0-or-later | Hugging Face (`mycode002/prism-k1-flash`) |
| `multi_400k` (`v1.0`) | ~400K | Igual | 26,32 dB / 0,9505 SSIM en Seen-4 | GPL-3.0-or-later | Hugging Face (`mycode002/prism-neural-gi`) |
| Profesor PRISM de 1,18M | 1.180.000 (aproximado, segun model card) | No especificado | 26,48 dB | GPL-3.0-or-later | no disponible como fichero independiente en la model card |
| AMD FSR 4.1.2 | No disponible (solucion propietaria) | No disponible | Uso como profesor en destilacion | Propietaria | No redistribuible |

## Limitaciones y advertencias

- Generalizacion limitada: el entrenamiento cubre solo cuatro escenas sinteticas (`Solaris`, `CyberNeon`, `Crimson`, `Jade`). En la escena 100 % no vista `Nordic` el modelo rinde 19,71 dB, 0,16 dB por debajo del checkpoint anterior `v1.0`, lo que indica que la mejora no se traslada automaticamente a escenas fuera de dominio.
- Licencia GPL-3.0-or-later: su uso en un producto comercial cerrado obliga a cumplir las condiciones de copyleft de GPL, algo que puede ser incompatible con pipelines de videojuegos propietarios; conviene revisar la politica de licenciamiento antes de integrarlo en produccion.
- Dependencia del formato `PRSN v5`: los pesos solo se cargan con el codigo del proyecto (`modeling_prism` / `VK_CHROMA_prism`); no hay exportacion a GGUF, ONNX o TensorRT documentada.
- Riesgo de artefactos visuales: al ser un modelo de reconstruccion de luz global, puede introducir errores de color o energia en escenas con materiales no representados en entrenamiento, y el delta de GI se amplifica al reescalar a resoluciones mas altas (por ejemplo, de 320x480 a 1280x1920).
- Modelo especifico de vision: no procesa texto ni idiomas; las filas de contexto y de idiomas no aplican, por lo que no debe usarse como sustituto de un LLM en tareas de lenguaje.
- La model card declara no redistribuir DLL de proveedor, firmware ni tablas de pesos extraidas de AMD FSR 4; los pesos aqui descritos son un estudiante entrenado por el autor, no derivados directos de tablas propietarias.
- Documentacion de evaluacion limitada a PSNR y SSIM en cuatro escenas mas una de prueba; no hay metricas de latencia por fotograma ni de estabilidad temporal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mycode002/prism-k1-flash
- Repositorio del proyecto (Mesa-Chromaos): https://github.com/Project-ChromaOS/Mesa-Chromaos
- Checkpoints anteriores y modelos relacionados: https://huggingface.co/mycode002/prism-neural-gi
- Model card con seccion en chino simplificado y ficheros (`prism_k1_flash_fp16.bin`, `prism_k1_flash.pt`): misma URL de Hugging Face.
