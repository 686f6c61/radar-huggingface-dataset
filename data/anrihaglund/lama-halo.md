# anrihaglund/lama-halo

## Resumen

LaMa-Halo es un modelo de inpainting especializado en manga y comic, desarrollado por anrihaglund como un fine-tuning de `mayocream/lama-manga`. Su proposito es resolver un problema concreto del pipeline de limpieza de texto y SFX en manga: cuando la mascara de texto es imperfecta o demasiado ajustada, quedan halos de texto exterior que los modelos de inpainting estandar no eliminan, y las alternativas habituales (dilatar la mascara) sobrepintan arte limpio y anaden tinte de color a los screentones monocromos.

El modelo anade una cabeza de pre-mascarado `HaloDetectorUNet` de 3 niveles (0,40M parametros en FP32) acoplada a un backbone Big-LaMa `FFCResNetGenerator` de 18 bloques (51,06M parametros), con un bloqueo determinista de monocromo dentro del grafo. El resultado son 51,45M parametros totales y un unico grafo ONNX dinamico de 99,5 MiB que cubre las cuatro formas de recorte de despliegue (512x512, 512x768, 768x512 y 768x768).

Su relevancia es practica: reduce el texto residual en mascaras con fugas del 46,9% al 17,1% y en recortes reales de manga del 35,7% al 23,3% frente a `mayocream/lama-manga` con 0 px de dilatacion, editando solo el 12,4% de la banda exterior `ring-6` (frente al 68,8% de una dilatacion de +4 px) y manteniendo la deriva de croma en 0,00 en paginas en blanco y negro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `HaloDetectorUNet` de 3 niveles (pre-mascarado) + backbone Big-LaMa Fast Fourier Convolution (FFC) de 18 bloques + bloqueo determinista de monocromo en grafo |
| Parametros totales | 51,45M (0,40M FP32 en `HaloDetectorUNet` + 51,06M en Big-LaMa `FFCResNetGenerator`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); formas de recorte soportadas: 512x512, 512x768, 768x512, 768x768 |
| Tipos de cuantizacion | FP32 (checkpoint de 196,4 MiB, 1.024 tensores); ONNX dinamico de precision mixta (99,5 MiB: cabeza de halo y DFT ortogonales en FP32, backbone FFC en FP16 con BN plegado); motor TensorRT-RTX de 113,4 MiB |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32), ONNX (dinamico, precision mixta), TensorRT-RTX (motor compilado) |

## Arquitectura y entrenamiento

El modelo sigue un diseno en dos etapas desacopladas. Primero, `HaloDetectorUNet` procesa una entrada de 5 canales (RGB enmascarado, mascara binaria y distancia euclidea con signo normalizada) en FP32 para detectar halos de texto exterior filtrados dentro de la banda `ring-6`, con umbrales `thr_pre = 0.50` y `thr_comp = 0.50`. La mascara expandida resultante alimenta al backbone Big-LaMa FFC de 18 bloques en FP16, que realiza el inpainting. Los pixeles fuera de la region pintada se conservan exactos, y un bloqueo de monocromo en el grafo mantiene la deriva de croma en 0,00 en paginas B&W.

La innovacion tecnica clave es el uso de la distancia con signo como canal de entrada y la separacion de precisiones: la cabeza de deteccion y las DFT ortogonales se mantienen en FP32 para no perder exactitud en la deteccion de halos, mientras el backbone pesado se ejecuta en FP16 con BatchNorm plegado. El checkpoint FP32 tiene 1.024 tensores y 196,4 MiB; el ONNX dinamico comprime todo a 99,5 MiB en un unico grafo. No se dispone de informacion sobre el numero de tokens, la composicion del dataset de fine-tuning ni sobre si se uso RLHF o DPO (no aplica en un modelo de imagen).

## Capacidades

- Inpainting de imagen a imagen sobre recortes RGB con mascara binaria y distancia con signo como entradas adicionales.
- Deteccion integrada de halos de texto exterior en mascaras imperfectas o ajustadas, sin necesidad de dilatar la mascara manualmente.
- Limpieza de texto y SFX (efectos de sonido) en manga y comic, tanto en paginas en blanco y negro como en color.
- Preservacion exacta de los pixeles fuera de la region pintada.
- Bloqueo determinista de monocromo: deriva de croma de 0,00 en paginas B&W, evitando el tinte de color en screentones.
- Soporte de cuatro formas de recorte dinamicas en un unico grafo ONNX (512x512, 512x768, 768x512, 768x768).
- Ejecucion sin PyTorch mediante ONNX Runtime o TensorRT-RTX (runner Torch-free en el repositorio Koharu).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Limpieza automatizada de paginas de manga en pipelines de traduccion: el modelo elimina texto y SFX originales antes de reinsertar la traduccion, y su cabeza de deteccion de halos evita que queden restos de texto cuando la mascara OCR es imperfecta, un escenario frecuente en globos de dialogo con bordes irregulares.
- Escaneo y restauracion de comic historico: al preservar exactamente los pixeles fuera de la region pintada y bloquear el monocromo, es adecuado para digitalizar paginas B&W sin introducir tinte de color ni alterar el arte limpio.
- Integracion en la aplicacion Koharu: el modelo esta disenado especificamente para el runner TensorRT-RTX de Koharu, con padron de espejo simetrico al recorte mas pequeno que encaje, transformada de distancia euclidea exacta e inferencia en un solo grafo.
- Procesamiento por lotes en GPU de consumo: con 24,2-56,2 ms de latencia mediana en caliente en una RTX 3080 y 17,8-41,3 recortes por segundo segun forma, permite limpiar capitulos completos en minutos en hardware consumer.
- Despliegue en produccion con ONNX Runtime: el grafo dinamico de 99,5 MiB con proveedores CUDA o CPU permite servir el modelo sin dependencias de PyTorch, simplificando el empaquetado en contenedores.
- Preprocesado para modelos de traduccion automatica de manga: generar imagenes limpias de texto como entrada a pipelines de OCR y traduccion, reduciendo el ruido que confunde a los modelos posteriores.
- Edicion interactiva de mascaras: al editar solo el 12,4% de la banda exterior frente al 68,8% de una dilatacion de +4 px, es adecuado para herramientas donde el usuario ajusta mascaras a mano y no quiere sobrepintar arte limpio.

## Benchmarks y rendimiento

Evaluacion frente a `mayocream/lama-manga` sobre un benchmark held-out disjunto por artista, equilibrado entre las cuatro formas de recorte y paginas B&W y color (1.600 recortes emparejados: 800 mascaras limpias y 800 con fugas; 1.200 recortes reales de manga con dialogo y SFX):

| Modelo | Clean ring-6 L1 ↓ | Clean VGG ↓ | Leaky VGG ↓ | Leaky seam ↓ | Leaky flat RMS ↓ | Leaky residual text ↓ | Real residual text ↓ | Real ring edited ↓ | B&W chroma p99 ↓ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **LaMa-Halo** | **0,011** | **0,1725** | **0,2923** | **12,32** | **11,49** | **17,1%** | **23,3%** | 12,4% | **0,00** |
| `mayocream/lama-manga` (0 px) | **0,000** | 0,2250 | 0,4328 | 20,75 | 24,01 | 46,9% | 35,7% | 0,0% | 4,69 |
| `mayocream/lama-manga` (+4 px) | 5,177 | 0,2941 | 0,3463 | 15,19 | 16,33 | 21,4% | 23,5% | 68,8% | **0,00** |

Rendimiento ONNX / TensorRT-RTX FP16 dinamico medido con `onnx/lama-halo-dynamic.onnx` (99,5 MiB, TensorRT-RTX 1.8.2.18, motor de 113,4 MiB, scratch de 343,1 MiB) en una NVIDIA GeForce RTX 3080 sobre 80 recortes reales:

| Forma de recorte | Latencia mediana en caliente | Throughput | Max rel L2 vs. FP32 | NaNs | B&W chroma p99 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 512 x 512 | **24,24 ms** | 41,3 recortes/s | 0,0057 | 0 | 0,00 |
| 768 x 512 | **35,95 ms** | 27,8 recortes/s | 0,0029 | 0 | 0,00 |
| 512 x 768 | **37,25 ms** | 26,8 recortes/s | 0,0060 | 0 | 0,00 |
| 768 x 768 | **56,15 ms** | 17,8 recortes/s | 0,0090 | 0 | 0,00 |

## Requisitos de hardware

- VRAM estimada para inferencia: el motor TensorRT-RTX ocupa 113,4 MiB y requiere 343,1 MiB de scratch, ademas de la memoria del ONNX Runtime y los tensores de entrada/salida; el checkpoint FP32 completo pesa 196,4 MiB. En la practica, el modelo cabe con holgura en cualquier GPU con 2 GB o mas de VRAM.
- GPU recomendadas: NVIDIA GeForce RTX 3080 (mediciones oficiales); cualquier GPU NVIDIA con soporte CUDA y TensorRT-RTX; el grafo ONNX tambien admite `CPUExecutionProvider`.
- Cabe en GPU consumer: si, en cualquier GPU NVIDIA con CUDA; los benchmarks oficiales se realizaron en una RTX 3080.
- Opciones de despliegue: ONNX Runtime (`CUDAExecutionProvider` o `CPUExecutionProvider`), TensorRT-RTX (runner Torch-free de Koharu en `koharu/src/koharu/models/lama_halo.py`); no se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de imagen).
- Latencia y throughput estimados: 24,24 ms (512x512, 41,3 recortes/s), 35,95 ms (768x512, 27,8 recortes/s), 37,25 ms (512x768, 26,8 recortes/s) y 56,15 ms (768x768, 17,8 recortes/s) en RTX 3080 con TensorRT-RTX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / formas | Rendimiento (leaky residual text) | Licencia | Disponibilidad |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **LaMa-Halo** | 51,45M | 4 formas dinamicas (512x512 a 768x768) | 17,1% | MIT | Hugging Face (`anrihaglund/lama-halo`) |
| `mayocream/lama-manga` (0 px) | no disponible en la informacion | no disponible | 46,9% | no disponible | Hugging Face (`mayocream/lama-manga`) |
| `mayocream/lama-manga` (+4 px) | no disponible en la informacion | no disponible | 21,4% | no disponible | Hugging Face (`mayocream/lama-manga`) |

La comparativa se limita al modelo base `mayocream/lama-manga` en sus dos configuraciones de dilatacion, que son las referencias usadas en los benchmarks oficiales. No se dispone de datos de otros modelos de inpainting de manga en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos en la model card.
- Riesgo de alucinacion: el modelo puede generar arte plausible en lugar de reconstruir el fondo original cuando la region enmascarada es grande o el contexto es ambiguo; los benchmarks muestran errores residuales de texto del 17,1% en mascaras con fugas y del 23,3% en recortes reales, es decir, no elimina todos los halos.
- Limitaciones de contexto o idioma: solo admite las cuatro formas de recorte especificadas (512x512, 512x768, 768x512, 768x768); las imagenes deben rellenarse con padron de espejo simetrico al recorte mas pequeno que encaje. No se documentan idiomas (no aplica).
- Restricciones de licencia: licencia MIT, que permite uso comercial; el autor remite a un archivo `NOTICE` para detalles adicionales.
- Caveats para produccion: las mediciones de latencia y throughput corresponden a una RTX 3080 con TensorRT-RTX 1.8.2.18 y pueden variar en otro hardware; el modelo es un fine-tuning del base `mayocream/lama-manga`, por lo que hereda sus posibles limitaciones no documentadas; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se creo el 30 de diciembre de 2026, lo que indica que es un modelo muy reciente y poco validado por la comunidad.
- El ONNX dinamico usa precision mixta (FP16 en el backbone) con una desviacion maxima relativa L2 de 0,0090 frente a FP32; para aplicaciones que exijan exactitud numerica estricta, conviene usar el checkpoint FP32.

## Enlaces

- Hugging Face: https://huggingface.co/anrihaglund/lama-halo
- Modelo base: https://huggingface.co/mayocream/lama-manga
- Repositorio Koharu: https://github.com/perennialtech/koharu
- Runner TensorRT-RTX de Koharu: https://github.com/perennialtech/koharu/blob/master/src/koharu/models/lama_halo.py
- Referencia alternativa del ONNX en el codigo de ejemplo: `perennialtech/lama-halo` (ruta `onnx/lama-halo-dynamic.onnx` en Hugging Face)
