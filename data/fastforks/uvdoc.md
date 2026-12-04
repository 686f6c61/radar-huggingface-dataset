# fastforks/uvdoc

## Resumen

UVDoc es un modelo de aprendizaje profundo para el desenderezado (unwarping) de documentos fotografiados: recibe la imagen de una pagina de papel curvada, doblada o arrugada y devuelve la pagina aplanada. Lo desarrollan Verhoeven et al. y se presento en SIGGRAPH Asia 2023; la ficha que nos ocupa, `fastforks/uvdoc`, es un repositorio de tarjeta de modelo (no aloja pesos) que integra los pesos originales de los autores en el ecosistema de inferencia `fastforks`, con verificacion por SHA-256.

Arquitectonicamente es una ResNet dilatada con seis puentes dilatados en paralelo que observa la foto redimensionada a 488 x 712 y predice una rejilla gruesa de 31 x 45 posiciones de origen; esa rejilla se reescala al tamano de la foto y la imagen se remuestrea a traves de ella a resolucion completa. El resultado es una imagen restaurada del mismo tamano que la entrada, en RGB normalizado a [0, 1].

Es relevante para pipelines de digitalizacion de documentos (OCR, archivado, escaneo con movil) porque resuelve el paso previo al reconocimiento de texto: eliminar la deformacion geometrica del papel. El repositorio se marca como "experimental" y ofrece dos backends, `portable` y `kernels` (kernels CUDA propios), con mediciones de latencia y memoria publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet dilatada con seis puentes dilatados en paralelo (prediccion de rejilla de flujo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible; se ejecuta en fp32 y fp16 |
| Idiomas soportados | no aplica (procesamiento de imagen) |
| Licencia | MIT (codigo y pesos; uso comercial permitido) |
| Formato de pesos | `.pkl` (pesos originales de los autores, no alojados en el repo) |
| Entrada | una imagen RGB; cualquier H x W >= 8 (redimensionada o con padding interno) |
| Resolucion de red | 488 x 712 (fija internamente) |
| Rejilla de salida | 31 x 45 posiciones de origen, reescalada al tamano de entrada |
| Backends | `portable`, `kernels` (CUDA: `igev`, `cutlass_conv`, `cudnn_hacc`) |
| Pipeline | image-to-image (restauracion) |

## Arquitectura y entrenamiento

La red es una ResNet con convoluciones dilatadas y seis ramas dilatadas paralelas que procesan la imagen completa a 488 x 712. La salida es una rejilla gruesa de 31 x 45 posiciones de origen que codifica la deformacion; esa rejilla se interpola al tamano de la foto y se usa para remuestrear la imagen original a resolucion completa. No hay etapa generativa: el modelo predice una transformacion geometrica y aplica un remuestreo, lo que explica su bajo coste computacional (milisegundos por imagen de 512 x 512).

El entrenamiento combina dos conjuntos: Doc3D (documentos sinteticos renderizados con forma 3-D, de Stony Brook) y el dataset UVDoc (documentos deformados pseudo-fotorrealistas, de ETH Zurich IGL), segun el README y `train.py` del repositorio original. No se documentan en la informacion disponible el numero de tokens ni detalles de RLHF/DPO (no aplica a un modelo de imagen). La innovacion tecnica destacable es la prediccion de una rejilla de flujo de baja resolucion y su aplicacion mediante remuestreo a resolucion completa, que desacopla el coste del tamano de la imagen de entrada.

## Capacidades

- Desenderezado de documentos: aplana paginas de papel curvadas, dobladas o arrugadas fotografiadas con camara.
- Restauracion geometrica de imagen a imagen: salida del mismo tamano que la entrada, RGB en [0, 1].
- Procesamiento de imagenes grandes mediante `tile=` (aunque la tarjeta advierte que para esta tarea conviene ejecutar sin tiles).
- Dos backends de ejecucion: `portable` (PyTorch) y `kernels` (kernels CUDA propios), con seleccion automatica en `mode="auto"`.
- Ejecucion en fp16 y fp32; verificacion de paridad con el codigo original (CPU fp32: max |diff| <= 0.002; GPU fp16: mean |diff| <= 0.009, p99 <= 0.06).
- No soporta tool calling, agentes, texto, vision general ni audio: es un modelo especializado de restauracion de imagen.

## Casos de uso

- Digitalizacion de documentos con movil: el usuario fotografia una pagina curvada y el modelo la aplana antes de pasarla a OCR; es adecuado porque la red ve la foto completa y devuelve la pagina plana al tamano original.
- Preprocesado en pipelines de OCR: colocar `uvdoc` como primer paso (la tarjeta menciona que `ocr.scan` recorta la pagina primero) para mejorar la tasa de reconocimiento de texto en documentos deformados.
- Archivado y preservacion digital: normalizar geometricamente escaneos de libros y legajos con encuadernacion que deforma la pagina.
- Verificacion de calidad en captura documental: detectar y corregir fotos mal capturadas (curvatura, doblez) de forma automatica antes de almacenarlas.
- Procesamiento por lotes en servidor: con latencias de 4-5 ms por imagen de 512 x 512 en una RTX 5060 Ti, es viable procesar grandes volumenes de digitalizaciones.
- Integracion en aplicaciones de escritorio o moviles con backend `portable`: al no requerir kernels CUDA especificos, puede desplegarse en entornos PyTorch estandar.
- Investigacion en restauracion de documentos: servir como referencia reproducible (con SHA-256 y paridad verificada) para comparar metodos de unwarping.

## Benchmarks y rendimiento

Datos publicados en la tarjeta (RTX 5060 Ti 16 GB, sm_120):

| Metrica | Original fp32 | Original | Portable | Kernels |
|---|---|---|---|---|
| Tiempo 512x512 (ms) | 9,48 | 10,7 | 4,99 | 4,17 |
| Memoria pico (MiB, alloc/reserved) | 62 / 94 | — | 35 / 60 | 33 / 42 |
| Carga (s) | 0,28 | — | 0,16 | 0,29 |
| Primera llamada (s) | 0,38 | — | 0,25 | 0,12 |

| Configuracion adicional (512x512) | Tiempo | Memoria pico (alloc/reserved) |
|---|---|---|
| torch.compile (portable) | 1,98 ms | 61 / 80 MiB |
| TensorRT fp16 | 0,846 ms | 70 / 82 MiB |

Aceleracion de `kernels` frente al original: 2,3x; frente a `portable`: 1,2x. Preparacion: compilacion 8,84 s; build ONNX + engine 19,4 s. Tamano maximo probado: 3000x4000 en `portable` fp16 (0,5 GiB pico asignado, 0,6 reservado).

No se han publicado resultados de benchmarks de calidad (PSNR, SSIM, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: muy baja; 35-70 MiB de memoria pico para 512x512 segun backend y configuracion; 0,5 GiB pico para 3000x4000 en fp16.
- GPU: cualquier GPU NVIDIA compatible con PyTorch; el backend `kernels` requiere una arquitectura con kernel precompilado (probado en sm_120, RTX 5060 Ti 16 GB) y driver NVIDIA reciente.
- Cabe en cualquier GPU de consumo: la tarjeta mide en una RTX 5060 Ti 16 GB; por el uso de memoria, tambien en GPUs con mucha menos VRAM.
- Despliegue: paquete `fastforks` (`pip install fastforks`), backends `portable` y `kernels`; soporte de `torch.compile` y TensorRT (fp16). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia: 4-5 ms por imagen de 512x512 en `portable`/`kernels`; 0,846 ms con TensorRT fp16. Primera llamada entre 0,12 y 0,38 s segun backend.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos de unwarping (por ejemplo, variantes de DocUNet, DewarpNet o DocTr) para comparar parametros, contexto o rendimiento. La unica comparacion disponible es interna: el propio codigo original frente a los backends `portable` y `kernels` de `fastforks`, con las cifras de la tabla de benchmarks.

## Limitaciones y advertencias

- Espera una foto recortada a una sola pagina (`ocr.scan` la recorta primero); la salida conserva el tamano de la entrada, no la relacion de aspecto de la pagina.
- La red ve la foto completa redimensionada a 488 x 712: debe ejecutarse sin `tile=` (los tiles se desenderezan uno a uno).
- Marcado como "experimental" en la tarjeta; la licencia del paquete original se describe como "research-use package" y conviene revisarla antes de otros usos, aunque los pesos y el codigo figuran como MIT con uso comercial permitido.
- El repositorio no aloja pesos: la descarga se hace desde enlaces de los autores y se verifica por SHA-256; sin conexion a esos enlaces el modelo no es utilizable.
- El backend `kernels` exige un kernel precompilado para la arquitectura de GPU; si no existe, lanza `BackendUnavailableError` y no cae silenciosamente a `portable`.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma (no aplican al ser un modelo de imagen); no hay datos de calidad objetiva (PSNR/SSIM) publicados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/uvdoc
- Codigo del paquete fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Codigo original de UVDoc: https://github.com/tanguymagne/UVDoc (commit `4c9b82b53705`)
- Pesos originales: https://raw.githubusercontent.com/tanguymagne/UVDoc/4c9b82b537057aff2526e6dd118a847cdd072e82/model/best_model.pkl
- Licencia original: https://github.com/tanguymagne/UVDoc/blob/4c9b82b537057aff2526e6dd118a847cdd072e82/LICENSE
- README original: https://github.com/tanguymagne/UVDoc/blob/4c9b82b537057aff2526e6dd118a847cdd072e82/README.md
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
