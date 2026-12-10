# fastforks/oneformer

## Resumen

OneFormer es un modelo de segmentación universal presentado por Jain et al. en 2023 (paper "OneFormer: One Transformer to Rule Universal Image Segmentation"). Se trata de un modelo de tipo Mask2Former con backbone Swin que unifica segmentación semántica, de instancias y panóptica mediante un token de tarea que condiciona la predicción. Este repositorio concreto, `fastforks/oneformer`, no aloja pesos: es una model card de infraestructura que apunta a los pesos originales de `shi-labs/oneformer_ade20k_swin_large` y los verifica mediante SHA-256.

El modelo resuelve el problema de la segmentación de imágenes con un único conjunto de pesos, evitando mantener tres arquitecturas separadas para las tres tareas de segmentación. La variante publicada aquí corresponde al checkpoint entrenado sobre ADE20K (150 clases) con backbone Swin-Large, ejecutado en modo semántico.

La relevancia de esta ficha es doble: por un lado documenta el modelo original de Shi Labs; por otro, describe el envoltorio `fastforks`, una librería de inferencia con backend portable y backend de kernels optimizados que reporta mejoras de velocidad de hasta 1,9x frente al código original y reducciones de memoria de aproximadamente 4x en fp16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone Swin-Large y cabecera tipo Mask2Former, condicionada por token de tarea |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de cualquier resolucion H x W >= 1) |
| Tipos de cuantizacion | fp32 y fp16 documentados; otras cuantizaciones no disponibles |
| Idiomas soportados | no aplica (modelo de segmentacion de imagenes) |
| Licencia | MIT (pesos); codigo original Apache-2.0 |
| Formato de pesos | PyTorch `.bin` (state dict) y `config.json`; no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

OneFormer sigue el diseno de Mask2Former: un backbone Swin-Large extrae caracteristicas multi-escala, un transformer decoder con attention enmascarada procesa queries aprendidas y una cabeza de prediccion genera mascaras y logits por clase. La innovacion clave es el token de tarea: una representacion aprendida que se inyecta en las queries y que permite al mismo conjunto de pesos resolver segmentacion semantica, de instancias y panoptica segun el token seleccionado. En este repositorio la variante se ejecuta en modo semantico con 150 clases de ADE20K.

El entrenamiento se realizo sobre ImageNet-21k/22k (release completa de otono de 2011) y ADE20K SceneParsing. No se documenta en la informacion disponible el numero exacto de tokens de imagen, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de vision). El modelo acepta entradas de cualquier resolucion H x W mayor o igual a 1, redimensionando o rellenando internamente; se ha probado hasta 1988x2880 en fp16 sobre una RTX 5060 Ti de 16 GB con 8,4 GiB de pico asignado.

## Capacidades

- Segmentacion semantica de imagenes RGB con 150 clases de ADE20K.
- Salida de logits por pixel; la etiqueta final se obtiene por argmax.
- Soporte de resoluciones arbitrarias, incluyendo imagenes de alta resolucion (probado hasta 1988x2880).
- Backend portable (PyTorch puro) y backend kernels optimizado para CUDA.
- Compatibilidad con `torch.compile` y exportacion a TensorRT (fp16) documentada.
- Verificacion de integridad de pesos mediante SHA-256 contra los ficheros del autor original.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual de segmentacion.

## Casos de uso

- Segmentacion semantica de escenas urbanas: el modelo clasifica cada pixel de una imagen de calle en las 150 clases de ADE20K (carretera, edificio, arbol, persona, etc.), util para pipelines de conduccion autonoma o analisis de imagenes de trafico.
- Preprocesado para modelos generativos con control espacial: las mascaras semanticas producidas pueden alimentar pipelines de edicion de imagen (inpainting, recoloreado por region) que necesitan una separacion fiable de objetos.
- Analisis de imagenes satelitales o aereas: con resoluciones de hasta 1988x2880 y un pico de 8,4 GiB en fp16, el modelo puede procesar ortofotos de alta resolucion para inventariado de cubierta vegetal o edificaciones.
- Automatizacion de tareas de anotacion: generacion de mascaras previas para acelerar el etiquetado humano en proyectos de vision por computador, reduciendo el coste de anotacion por imagen.
- Control de calidad industrial: deteccion y delimitacion de defectos o componentes en imagenes de inspeccion, aprovechando que el modelo acepta cualquier resolucion de entrada.
- Investigacion en segmentacion universal: el checkpoint sirve como referencia para comparar variantes semantica, de instancias y panoptica con el mismo backbone, dado que el token de tarea permite cambiar de modo sin recargar pesos.
- Despliegue en produccion con latencias ajustadas: el backend kernels reporta 106 ms por imagen de 1024x2048 en una RTX 5060 Ti, y 59 ms a 480x640, lo que permite procesar en tiempo casi real en GPU de gama media.

## Benchmarks y rendimiento

Resultados reportados por el autor del repositorio `fastforks` sobre una RTX 5060 Ti 16 GB (sm_120), torch 2.14.1+cu130.

Precision en ADE20K val (cada 4a imagen, mIoU / aAcc %):

| Variante | fp32 original | fp16 original | portable | portable fp32 | kernels | portable + compile |
|---|---|---|---|---|---|---|
| oneformer-swinl-ade20k | 54,49 / 85,06 | 54,26 / 85,05 | 54,37 / 85,05 | 54,46 / 85,05 | 54,38 / 85,14 | no disponible |

Precision en ADE20K val (50 imagenes, 1024x2048 fijo, mIoU / aAcc %):

| Variante | portable | portable + compile |
|---|---|---|
| oneformer-swinl-ade20k | 50,54 / 88,27 | 50,11 / 88,25 |

Velocidad y memoria en segmentacion sintetica (1024x2048):

| Variante | Tiempo (ms) | Pico asignado / reservado (MiB) |
|---|---|---|
| original fp32 | 307 | 7395 / 7792 |
| original | 205 | no disponible |
| portable | 145 | 1768 / 1994 |
| kernels | 106 | 1768 / 1914 |
| TensorRT fp16 | 83,3 | 4524 / 4576 (motor + torch) |

Rendimiento a resoluciones fijas (tiempo ms / pico asignado / reservado MiB):

| Modo | 480x640 | 720x1280 | 1080x1920 | 12 MP (3000x4000) |
|---|---|---|---|---|
| portable | 86,2 / 1295 / 1940 | 120,8 / 2220 / 3960 | 138,9 / 3772 / 6702 | OOM |
| kernels | 59,0 / 1295 / 1858 | 85,4 / 2222 / 3854 | 103,3 / 3772 / 6642 | OOM |

Tiempos de arranque y primera llamada (512x512):

| Variante | Carga (s) | Primera llamada (s) |
|---|---|---|
| original | 5,08 | 0,81 |
| portable | 6,95 | 0,50 |
| kernels | 4,46 | 0,49 |

Paridad con el codigo original: en CPU float32 la diferencia maxima absoluta es <= 0,002; en GPU float16 la media es <= 0,001 y el p99 <= 0,01 sobre los logits de salida.

## Requisitos de hardware

- VRAM estimada: 1768 MiB asignados (1994 reservados) para 1024x2048 en fp16 con backend portable o kernels; 1295 MiB a 480x640; 3772 MiB a 1080x1920. En fp32 el original consume 7395 MiB para la misma entrada.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia), RTX 4090, A100, H100. Cualquier GPU con al menos 4 GB de VRAM puede ejecutar resoluciones moderadas en fp16.
- Cabe en GPU de consumo: si, con 8 GB o mas para resoluciones de hasta 1080x1920; 16 GB permite alcanzar 1988x2880.
- Opciones de despliegue: libreria `fastforks` (backends portable y kernels), PyTorch nativo, `torch.compile`, exportacion ONNX + TensorRT. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentacion).
- Latencia y throughput: 106 ms por imagen 1024x2048 con kernels (145 ms portable, 83,3 ms TensorRT fp16); 59 ms a 480x640 con kernels. El tiempo de compilacion con `torch.compile` es de 85,8 s en frio y la construccion de motor ONNX + TensorRT de 140 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | ADE20K mIoU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneFormer (Swin-L, este repo) | no disponible | cualquier H x W | 54,49 (fp32 original, subconjunto val) | MIT | Hugging Face (shi-labs) + fastforks |
| Mask2Former (Swin-L) | no disponible | cualquier H x W | no disponible en esta informacion | no disponible | Hugging Face |
| SegFormer (MiT-B5) | no disponible | cualquier H x W | no disponible en esta informacion | no disponible | Hugging Face |

No se dispone de datos comparativos de benchmarks de Mask2Former o SegFormer en la informacion proporcionada; la comparativa se limita a la categoria (segmentacion universal con backbone Swin) y a la licencia MIT del checkpoint de OneFormer.

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo model card y verificacion SHA-256. La inferencia requiere descargar los ficheros de `shi-labs/oneformer_ade20k_swin_large`.
- Entrenado exclusivamente sobre ADE20K (150 clases); las clases fuera de ese vocabulario no se segmentan correctamente.
- En resoluciones de 12 MP (3000x4000) el modelo produce OOM en la GPU de referencia de 16 GB; para imagenes mayores hay que trocear o reducir resolucion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos en clases poco representadas del dataset.
- Sesgos heredados de ImageNet y ADE20K: posible infrarrepresentacion de escenas no occidentales, clases minoritarias o condiciones de iluminacion atipicas.
- La model card indica "research-use package" en las cadenas de licencia del codigo original; aunque los pesos son MIT, conviene revisar los terminos antes de uso comercial en produccion.
- No soporta otras tareas de segmentacion (instancias, panoptica) en esta variante concreta, aunque la arquitectura las contemple con el token de tarea adecuado.
- El backend kernels esta ligado a CUDA sm_120 en los benchmarks; el rendimiento en otras arquitecturas puede diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/oneformer
- Pesos originales: https://huggingface.co/shi-labs/oneformer_ade20k_swin_large
- Codigo de la libreria fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Codigo original en transformers (commit c4c4605f9618): https://github.com/huggingface/transformers
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Card TOML con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/segmentation/models/oneformer/card.toml
- Evidencia de licencia del autor: https://huggingface.co/shi-labs/oneformer_ade20k_swin_large/blob/4a5bac8e64f82681a12db2e151a4c2f4ce6092b2/README.md
