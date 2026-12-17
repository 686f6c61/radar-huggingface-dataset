# Lucasgitguy-co/LvW-CoverSR

## Resumen

LvW-CoverSR es un modelo de superresolucion de imagen x4 especializado en portadas de album y arte grafico plano, desarrollado por Lucasgitguy-co. Se basa en la arquitectura SRVGGNetCompact de Real-ESRGAN (64 canales x 14 convoluciones) y cuenta con 547.440 parametros, lo que lo hace lo suficientemente ligero para ejecutarse en el navegador via WebGPU: convierte una portada de 300 px en 1200 px en 83 ms sobre un MacBook Air M4.

El modelo parte de los pesos de realesr-general-x4v3 y se entrena con posters, ilustraciones y tipografia bajo licencias CC0 y CC BY, ademas de portadas sinteticas, degradadas de forma realista (bloques JPEG, ruido, desenfoque y texto sobreenfocado). Su relevancia radica en el equilibrio entre calidad y velocidad: es aproximadamente el doble de rapido que realesr-general-x4v3 y mejora la tasa de error de caracteres OCR (5,22 % frente a 6,27 %), aunque queda ligeramente por detras en LPIPS sobre arte grafico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SRVGGNetCompact (Real-ESRGAN), 64 canales x 14 convoluciones |
| Parametros totales | 547.440 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | fp32, fp16, int8 (ONNX) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (2,2 MB), ONNX fp32 (2,2 MB), ONNX fp16 (1,1 MB), ONNX int8 (0,6 MB) |

## Arquitectura y entrenamiento

LvW-CoverSR emplea SRVGGNetCompact, una red convolucional compacta de 64 canales y 14 capas de convolucion derivada de Real-ESRGAN. El modelo se inicializa desde realesr-general-x4v3 y se afina con un conjunto de datos formado por 888 imagenes CC0 y 1.632 imagenes CC BY obtenidas de Openverse (Wikimedia Commons, Flickr, rawpixel, museos), filtradas por planitud y baja paleta de colores para excluir fotografias, mas 3.000 portadas sinteticas generadas con `synth.py` (bloques de color, degradados, semitonos, grano y tipografia en 172 fuentes de macOS).

Las imagenes de entrenamiento se degradan simulando el aspecto de portadas pequenas en linea: bloques JPEG, ruido, desenfoque y texto sobreenfocado. La particion se realiza por creador para evitar fugas y se eliminan duplicados por dHash. No se menciona el uso de RLHF ni DPO, al tratarse de un modelo de vision.

## Capacidades

- Superresolucion de imagen x4 sobre entradas RGB de cualquier resolucion (H y W arbitrarios), con salida `[1, 3, 4H, 4W]`.
- Especializacion en arte grafico plano: portadas de album, posters, ilustraciones y tipografia.
- Preservacion de texto: mejora la tasa de error de caracteres OCR frente a bicubico y frente al modelo base.
- Ejecucion en navegador mediante onnxruntime-web con WebGPU (archivo fp16 de 1,1 MB).
- Ejecucion en CPU o GPU mediante onnxruntime (archivos fp32 e int8).
- Integracion en Python con onnxruntime y PIL.
- No soporta tool calling, agentes, vision multimodal ni generacion de texto.

## Casos de uso

- Mejora de portadas en tiendas de musica digital: el modelo amplia portadas de 300 px a 1200 px en 83 ms en el navegador, permitiendo mostrar caratulas nitidas sin almacenar versiones de alta resolucion.
- Edicion de diseno grafico en el navegador: al ejecutarse en WebGPU con un archivo de 1,1 MB, puede integrarse en herramientas web de diseno para previsualizar posters o ilustraciones ampliados sin servidor.
- Digitalizacion de posters y flyers: su entrenamiento con degradaciones JPEG y ruido lo hace adecuado para recuperar material grafico escaneado o comprimido de baja calidad.
- Mejora previa a OCR: al reducir la tasa de error de caracteres (5,22 % frente a 9,24 % del bicubico), sirve como paso previo para extraer texto de portadas y posters.
- Procesado por lotes en CPU: la variante int8 de 0,6 MB permite ampliar colecciones de imagenes en entornos sin GPU.
- Aplicaciones offline en el cliente: el modelo puede empaquetarse en una extension o app web para ampliar imagenes localmente sin enviar datos a un servidor.
- Archivado y catalogacion: ampliacion de miniaturas de catalogo para vistas detalladas en bases de datos de arte grafico.

## Benchmarks y rendimiento

LPIPS (AlexNet, menor es mejor). Tasa de error de caracteres (CER) medida con tesseract 5.5.5 sobre lineas de texto leidas correctamente en el original de 1200 px (186 de 253). Entradas de 300 px generadas por degradacion fija.

| Modelo | Parametros | LPIPS portadas CC | LPIPS portadas texto | CER texto | Lineas leidas exactas | WebGPU 300 a 1200 |
|---|---|---|---|---|---|---|
| bicubico | - | 0,516 | 0,480 | 9,24 % | - | - |
| realesr-general-x4v3 | 1.213.296 | 0,228 | 0,184 | 6,27 % | 79,6 % | 167 ms |
| LvW-CoverSR (PyTorch) | 547.440 | 0,249 | 0,200 | 5,22 % | 83,9 % | - |
| LvW-CoverSR fp16 ONNX | - | 0,249 | 0,200 | 5,93 % | 82,8 % | 83 ms |
| LvW-CoverSR int8 ONNX | - | 0,255 | 0,245 | 6,84 % | 81,2 % | 498 ms |

Puertas de calidad declaradas por el autor: LPIPS frente a bicubico (superar 0,10 de mejora sobre 0,516): 0,249, superada. LPIPS frente a realesr-general-x4v3 (como maximo 0,228 + 0,01): 0,249, no superada. CER por debajo de bicubico (9,24 %) y base (6,27 %): 5,22 %, superada. Velocidad 300 a 1200 px en WebGPU bajo 100 ms: 83 ms, superada.

## Requisitos de hardware

- VRAM: minima; el archivo fp16 ocupa 1,1 MB y el int8 0,6 MB, por lo que cabe en cualquier GPU integrada o discreta.
- GPU recomendadas: funciona en WebGPU (MacBook Air M4 medido a 83 ms), GPUs de escritorio con soporte WebGPU y GPUs NVIDIA/AMD via onnxruntime.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con WebGPU o CUDA.
- Opciones de despliegue: onnxruntime (Python, CPU/GPU), onnxruntime-web con WebGPU (navegador). No hay soporte GGUF ni MLX.
- Latencia: 83 ms para 300 a 1200 px en fp16 sobre WebGPU en M4; 167 ms para realesr-general-x4v3 en el mismo entorno; 498 ms para int8 en WebGPU (lento por operadores de cuantizacion no ejecutados en GPU).
- Nota: la variante int8 esta pensada para CPU; en WebGPU es mas lenta que fp16.

## Comparativa con modelos similares

| Modelo | Parametros | LPIPS portadas CC | CER texto | WebGPU 300 a 1200 | Licencia |
|---|---|---|---|---|---|
| realesr-general-x4v3 | 1.213.296 | 0,228 | 6,27 % | 167 ms | BSD-3-Clause |
| LvW-CoverSR | 547.440 | 0,249 | 5,22 % | 83 ms | BSD-3-Clause |
| bicubico | - | 0,516 | 9,24 % | - | - |

Frente a realesr-general-x4v3, LvW-CoverSR usa menos de la mitad de parametros, es aproximadamente el doble de rapido en WebGPU y obtiene mejor CER en texto, a costa de un LPIPS 0,021 peor en arte grafico. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que la puerta de calidad frente al modelo base no se supero: 0,021 LPIPS por detras de realesr-general-x4v3 en arte grafico, frente a un margen permitido de 0,01.
- Es ligeramente mas suave en texturas finas que el modelo base; su ventaja esta en lineas, texto y velocidad.
- Entrenado solo con arte grafico plano (posters, ilustraciones, tipografia, portadas); no esta disenado para fotografias ni escenas naturales.
- La variante int8 degrada notablemente la calidad (LPIPS 0,255 en CC, 0,245 en texto) y es lenta en WebGPU; solo recomendable en CPU.
- El archivo fp16 mantiene entrada y salida en float32; la precision de salida debe gestionarse en el codigo de integracion.
- No se distribuyen imagenes ni fuentes en el repositorio; los manifiestos listan creador, licencia y origen de cada imagen.
- Riesgo de artefactos en entradas muy degradadas o fuera de la distribucion de entrenamiento (fotografias, texto en fuentes no vistas).
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endoso; revisar los terminos de las imagenes de entrenamiento CC BY si se redistribuye el modelo.
- No hay soporte GGUF ni MLX; el despliegue en local fuera de navegador requiere onnxruntime.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-CoverSR
- Repositorio GitHub: https://github.com/Gitguy268/lvw-coversr
