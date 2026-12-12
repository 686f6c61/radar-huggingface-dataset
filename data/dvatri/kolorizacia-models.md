# DVATRI/kolorizacia-models

## Resumen

`DVATRI/kolorizacia-models` es un repositorio de modelos ONNX en precisión mixta orientados a la colorización automática de fotografías en blanco y negro y a la restauración de rostros, pensados para ejecutarse directamente en el navegador mediante ONNX Runtime Web. No se trata de un modelo de lenguaje, sino de un paquete de dos redes convolucionales independientes: DDColor-T (colorización) y GFPGAN v1.4 (restauración facial), ambas convertidas desde sus versiones originales en fp32.

El problema que resuelve es la incompatibilidad numérica de las conversiones ingenuas a fp16 en el backend WebGPU: algunos tensores intermedios superan el rango máximo de fp16 (65 504), como la demodulación de pesos de GFPGAN, que alcanza aproximadamente 2,5 millones. El autor aplica una conversión mixta selectiva que mantiene en fp32 las operaciones numéricamente sensibles y los nodos cuyas salidas exceden 8000, logrando resultados correctos tanto en WebGPU como en WASM con archivos de aproximadamente la mitad de tamaño que los originales.

El repositorio, publicado bajo licencia Apache-2.0, ocupa 0,3 GB y contiene dos ficheros ONNX con sumas SHA-256 verificables. Es relevante para desarrolladores que quieran integrar colorización y restauración de caras en aplicaciones web sin depender de servidores, aunque el modelo no incluye información sobre idiomas, pipeline estándar ni benchmarks de calidad perceptual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes convolucionales independientes: DDColor-T (colorización) y GFPGAN v1.4 (restauración facial), exportadas a ONNX |
| Parametros totales | no disponible (tamaños de fichero: DDColor-T 122 949 322 B; GFPGAN v1.4 170 275 317 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión, entrada fija 512x512) |
| Tipos de cuantizacion | Precisión mixta fp16/fp32 (pesos y la mayoría de operaciones en fp16; operaciones sensibles y nodos con salidas >8000 en fp32) |
| Idiomas soportados | no disponible (no aplica, modelo de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`ddcolor_tiny_mixed.onnx`, `gfpgan_v1.4_mixed.onnx`) |

## Arquitectura y entrenamiento

DDColor-T es una red de colorización que recibe una imagen en escala de grises convertida a RGB con normalización ImageNet interna y predice los canales a y b del espacio CIE Lab, que se combinan con el canal L original para reconstruir la imagen en color. GFPGAN v1.4 es una red de restauración facial de Tencent ARC Lab entrenada sobre el dataset FFHQ, que recibe un rostro alineado a la plantilla FFHQ 512 y devuelve la imagen restaurada en el mismo espacio RGB normalizado a −1..1.

El proceso de conversión documentado en `convert_mixed.py` utiliza `onnxconverter_common.float16.convert_float_to_float16` con `keep_io_types=True`. Se mantienen en fp32 los tipos de operación Pow, ReduceMean, ReduceSum, Sqrt, Div, LayerNormalization, Softmax, Erf y Resize, además de todos los nodos cuya salida fp32 superase 8000 en fotos de muestra (5 nodos en DDColor y 22 en GFPGAN). No se modificó la arquitectura ni los pesos, solo la precisión numérica.

## Capacidades

- Colorización automática de fotografías en blanco y negro a resolución 512x512, generando colores plausibles (no históricos).
- Restauración de rostros: mejora de caras degradadas o de baja calidad alineadas al template FFHQ 512.
- Ejecución en navegador mediante ONNX Runtime Web con backend WebGPU (GPU) y WASM (CPU).
- Inferencia local sin servidor, apta para aplicaciones web con procesamiento en el cliente.
- Entrada y salida fijas: DDColor `[1,3,512,512]` float32; GFPGAN `[1,3,512,512]` float32.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Restauración de archivos fotográficos familiares en el navegador: el usuario sube una foto antigua en blanco y negro, DDColor la colorea y GFPGAN restaura las caras detectadas, todo sin enviar imágenes a un servidor.
- Aplicación web de edición fotográfica con privacidad por diseño: al ejecutarse en WebGPU o WASM en el cliente, las imágenes no salen del dispositivo, lo que resulta adecuado para material sensible.
- Digitalización de fondos documentales: procesamiento por lotes de fotografías históricas con colorización plausible para catálogos y exposiciones, asumiendo que los colores son aproximaciones.
- Herramienta educativa o demo interactiva: integración en talleres de visión por computador para mostrar colorización y restauración en tiempo real en el navegador.
- Preprocesado en pipelines de reconocimiento facial: GFPGAN puede mejorar rostros degradados antes de pasarlos a un detector o verificador, siempre que se respeten los términos del dataset FFHQ.
- Prototipado rápido de producto: al ser ONNX con precisión mixta y tamaño reducido (unos 293 MB en total), permite validar una funcionalidad de colorización sin infraestructura de GPU en servidor.
- Aplicaciones móviles o de escritorio basadas en web: al funcionar en WASM, puede desplegarse en entornos sin GPU dedicada, con la precisión WASM documentada.

## Benchmarks y rendimiento

El autor publica únicamente métricas de fidelidad numérica frente al modelo fp32 (diferencia absoluta media), no benchmarks de calidad perceptual ni de velocidad:

| Modelo | WebGPU | WASM |
|---|---|---|
| DDColor (unidades Lab a/b) | 0,090 | 0,014 |
| GFPGAN (escala 0–255) | 0,25 | 0,036 |

No se han publicado resultados de benchmarks estándar (PSNR, SSIM, FID) ni medidas de latencia o throughput en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los ficheros ocupan 122,9 MB (DDColor) y 170,3 MB (GFPGAN), por lo que la huella de pesos es modesta y cabe en GPUs de gama media.
- GPU recomendadas: el autor probó WebGPU en una GPU NVIDIA Ampere; cualquier GPU con soporte WebGPU (AMD, NVIDIA, Intel) debería poder ejecutar los modelos.
- Cabe en GPU de consumo: sí, por el tamaño de los pesos y la resolución fija 512x512.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WASM), y por extensión cualquier runtime compatible con ONNX (onnxruntime nativo, etc.), aunque la validación documentada es en navegador.
- Latencia y throughput: no disponibles; el autor solo indica que la precisión mixta mantiene resultados correctos en ambos backends.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `DVATRI/kolorizacia-models` (DDColor-T + GFPGAN mixto) | Colorización + restauración facial ONNX | 512x512 | Apache-2.0 | Hugging Face, ONNX |
| DDColor-T original (`piddnad/ddcolor_paper_tiny`) | Colorización | 512x512 | no disponible en la información | Hugging Face |
| GFPGAN v1.4 original (TencentARC) | Restauración facial | 512x512 | Apache-2.0 (según el autor) | Repositorio oficial |
| Conversiones fp32 ONNX de referencia (`asdfljku/ddcolor-tiny-onnx`, `neurobytemind/GFPGANv1.4.onnx`) | Mismas redes en fp32 | 512x512 | no disponible | Hugging Face |

La diferencia principal frente a los originales es el tamaño (aproximadamente la mitad) y la corrección numérica en WebGPU, no la arquitectura ni la calidad del modelo base. No se dispone de comparación de rendimiento perceptual con alternativas.

## Limitaciones y advertencias

- Los colores generados por DDColor son conjeturas plausibles, no el registro histórico real de la escena.
- GFPGAN fue entrenado sobre FFHQ; deben revisarse los términos de ese dataset antes de un uso comercial.
- La conversión a fp16 puro produce resultados incorrectos en WebGPU (valores intermedios superan 65 504); no deben sustituirse estos ficheros por conversiones ingenuas.
- La fidelidad numérica en WebGPU es menor que en WASM (0,090 frente a 0,014 en DDColor; 0,25 frente a 0,036 en GFPGAN), lo que puede introducir diferencias visibles menores.
- Entrada y salida fijas a 512x512: requiere redimensionado y alineación facial previa (template FFHQ 512) para GFPGAN.
- No hay información sobre sesgos, idiomas ni pipeline estándar; el repositorio tiene 0 descargas y 0 likes, por lo que no cuenta con validación de la comunidad.
- No es un modelo de lenguaje: no ofrece generación de texto, razonamiento, código ni tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DVATRI/kolorizacia-models
- DDColor-T original: https://huggingface.co/piddnad/ddcolor_paper_tiny
- ONNX fp32 de DDColor-T de referencia: https://huggingface.co/asdfljku/ddcolor-tiny-onnx
- ONNX fp32 de GFPGAN v1.4 de referencia: https://huggingface.co/neurobytemind/GFPGANv1.4.onnx
- GFPGAN (Tencent ARC Lab): https://github.com/TencentARC/GFPGAN
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
