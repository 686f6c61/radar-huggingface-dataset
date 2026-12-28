# Lumonopolis/lipsync-2d

## Resumen

lipsync-2d es un modelo de predicción de visemas y sincronización labial 2D para audio en tiempo real, desarrollado por Lumonopolis. Su función es convertir una señal de audio de 16 kHz en una secuencia temporal de 50 Hz de formas de boca (visemas Oculus de 15 clases y formas Rhubarb de 9 clases) más tres curvas continuas de apertura de mandíbula, redondeo y cierre de labios. Está diseñado para animación 2D en Blender, Krita y entornos web (WebGPU/WASM), donde el coste computacional y la latencia importan.

El modelo es especialmente compacto: 3,41 millones de parámetros, con pesos FP16 de 6,55 MB e INT8 de 3,57 MB en formato ONNX. Su arquitectura es una red convolucional causal pura (10 bloques CausalConvNeXt-TCN) sin operaciones recurrentes, lo que permite ejecución offline en plugins nativos y en navegador con una ventana de miras adelante acotada de 40 ms (2 frames de lookahead).

Su relevancia actual radica en que ofrece precisión de segmentación fonética superior al estándar de facto Rhubarb v1.14.0 (macro-F1 de 9 formas Rhubarb de 0,615 frente a 0,432 en TIMIT) en un modelo 100× más pequeño, con licencia Apache-2.0 y entrenado solo con corpus de licencia permisiva (LibriSpeech, FLEURS, Common Voice, Zeroth-Korean).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 10 bloques Pure Causal ConvNeXt-TCN (channels=288, kernel_size=5, dilations=(1,2,4,8,16,1,2,4,8,16), campo receptivo 5,0 s, lookahead=2 frames / 40 ms) |
| Parametros totales | 3,41 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Campo receptivo efectivo de 5,0 s; lookahead acotado de 40 ms en streaming |
| Tipos de cuantizacion | FP16 (6,55 MB) e INT8 (3,57 MB) |
| Idiomas soportados | en, es, fr, de, ko, zh, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (offline y streaming), NumPy `.npz` (pure-NumPy) |

## Arquitectura y entrenamiento

El modelo emplea una pila de 10 bloques `CausalConvNeXt` con 288 canales, kernel de 5 y dilataciones cíclicas `(1,2,4,8,16,1,2,4,8,16)`. No contiene operaciones GRU ni RNN, lo que elimina las dependencias secuenciales durante la inferencia y permite portar los mismos pesos FP16 a plugins nativos (Blender, Krita) con paridad inferior a 1e-5 respecto al ONNX FP32, sin `pip`, sin `onnxruntime` y sin descargas de red. La entrada es audio mono a 16 kHz sometido a normalización RMS con puerta de voz (objetivo -18 dBFS, puerta a -46 dBFS, tope de +20 dB) y convertido a un espectrograma Log-Mel Slaney causal de 80 bins (ventana Hann periódica de 25 ms, hop de 10 ms, FFT de 512, banda 64–7800 Hz, escalado fijo `(logMel + 6.0) / 4.0`). La salida se emite a 50 Hz (paso de 20 ms) con tres cabezas: `viseme15_logits` (15 visemas Oculus), `rhubarb9_logits` (9 formas Rhubarb, con `/l/` mapeada a `H`) y `mouth_curves` (tres sigmoides en [0,1]: jawOpen, lipRound, lipClose).

El entrenamiento es de destilación de un modelo maestro: `facebook/wav2vec2-xlsr-53-espeak-cv-ft` proporciona las etiquetas IPA (392 tokens) mapeadas tras auditoría completa al espacio de 15 visemas y 9 formas Rhubarb. Se usaron 27.427 enunciados de entrenamiento y 3.481 de validación con muestreo balanceado de idiomas por raíz inversa y aumento de datos (warp de pitch de ±4,5 semitonos en Mel, ganancia, ruido, SpecAugment y un 12% de segmentos sintéticos de silencio/ruido de sala). La evaluación se realiza sobre particiones `test` oficiales disjuntas por hablante. No se documenta RLHF ni DPO.

## Capacidades

- Predicción de visemas Oculus de 15 clases (`sil, PP, FF, TH, DD, kk, CH, SS, nn, RR, aa, E, ih, oh, ou`) a 50 Hz.
- Predicción de 9 formas bucales Rhubarb (`X, A, B, C, D, E, F, G, H`) compatibles con el flujo estándar de Rhubarb.
- Salida de tres curvas continuas (`jawOpen`, `lipRound`, `lipClose`) en rango [0,1] para animación interpolada.
- Streaming causal en tiempo real con lookahead acotado de 40 ms y estado (`h_in`, `conv_cache_in`) para WebGPU/WASM.
- Inferencia offline en plugins nativos sin dependencias Python (Blender 4.3–5.2+ y Krita 5.x).
- Mapeo directo a DCC: keyframes CONSTANT sobre Grease Pencil Time Offset, Mesh Shape Keys, propiedades 2D, Pose Bones, o pistas de boca con librería de 9 boca (`X, A–H` o Preston Blair).
- Soporte multilingüe en 7 idiomas (en, es, fr, de, ko, zh, ja).
- No dispone de generación de texto, razonamiento, tool calling ni capacidades de visión o audio más allá de la extracción de visemas.

## Casos de uso

- Doblaje y animación 2D en Blender: el plugin nativo lee tiras de audio del Video Sequencer o archivos WAV/MP3/OGG/FLAC y hornea keyframes escalonados sobre Grease Pencil v3/v2 (`Time Offset`), Shape Keys o Pose Bones, eliminando la necesidad de exportar audio a herramientas externas.
- Edición de personajes en Krita: el Docker `krita-lipsync-2d` detecta automáticamente el audio de la línea de tiempo o del archivo `.kra`, lee una librería de 9 bocas y escribe keyframes sobre la capa `Mouth (LipSync)` sin instalar NumPy.
- Avatares web interactivos: la variante streaming FP16 ejecuta 1,82 ms por frame (11,0× tiempo real en WASM a 48 kHz), adecuada para avatares talkative en el navegador con WebGPU o WASM y latencia inferior a la percibida en conversación.
- Localización de contenido multilingüe: el modelo cubre en, es, fr, de, ko, zh, ja con macro-F1 de 9 formas Rhubarb por idioma entre 0,611 (ja) y 0,791 (es), útil para pipelines de doblaje que deban reanclar animación sobre audio en varios idiomas.
- Producción de vídeo con presupuesto limitado: los pesos ONNX de 3,57 MB (INT8) permiten ejecutar el modelo en CPU de portátil o en Raspberry Pi en pipelines de renderizado por lotes.
- Sincronización de boca para contenidos de enseñanza o e-learning: la baja tasa de falsos positivos en silencio (1,93% global, 0,00% en silencio dedicado) evita parpadeos de mandíbula durante pausas, un problema habitual de enfoques basados en energía.
- Sustitución de Rhubarb en pipelines existentes: la salida Rhubarb de 9 clases permite migrar sin reescribir la capa de animación, con ganancias de precisión en bilabiales y laterales (F1 de 0,733 y 0,685 frente a 0,131 y 0,064 del baseline MFCC).

## Benchmarks y rendimiento

### TIMIT anotado manualmente (90 hablantes, 45 M / 45 F, zero-shot)

| Metrica | lipsync-2d raw / Viterbi | Rhubarb v1.14.0 (`-r phonetic`) |
|---|---|---|
| Macro-F1 9-Rhubarb | 0,615 / 0,616 | 0,432 |
| F1 bilabial `A` (p/b/m) | 0,557 / 0,555 | 0,323 |
| F1 labiodental `G` (f/v) | 0,565 / 0,568 | 0,583 |
| F1 lateral `H` (l) | 0,589 / 0,615 | 0,283 |
| MAE de onset de frontera | 19,07 ms / 25,22 ms | 44,55 ms |
| Falsos positivos en silencio (jaw-flap) | 5,36% / 5,70% | 32,53% |
| Macro-F1 femenino / masculino | 0,611 / 0,619 | 0,427 / 0,438 |
| Macro-F1 con pitch +4 semitonos | 0,496 | 0,344 |

### Split oficial test disjunto por hablante (7 idiomas, 3.600 enunciados)

| Metrica | lipsync-2d | Baseline MFCC tipo uLipSync |
|---|---|---|
| Macro-F1 9-Rhubarb | 0,736 | 0,271 |
| Weighted-F1 9-Rhubarb | 0,859 | 0,542 |
| Macro-F1 15-Oculus | 0,718 | no disponible |
| Weighted-F1 15-Oculus | 0,829 | no disponible |
| F1 bilabial `A` | 0,733 | 0,131 |
| F1 labiodental `G` | 0,656 | 0,054 |
| F1 lateral `H` | 0,685 | 0,064 |
| MAE onset de frontera | 11,49 ms | 21,63 ms |
| Caída relativa Macro-F1 a +4 semitonos | 4,59% | no disponible |
| FP en silencio/ruido dedicados | 0,00% | no disponible |
| FP en silencio global | 1,93% | 8,25% |

Macro-F1 por idioma en el test: es=0,791, en=0,756, fr=0,702, de=0,683, zh=0,672, ko=0,668, ja=0,611.

## Requisitos de hardware

- Inferencia completa en CPU: los pesos ONNX FP16 (6,55 MB) e INT8 (3,57 MB) caben en cualquier procesador moderno; la ejecución en WASM de 48 kHz reporta 1,82 ms por frame en streaming (11,0× tiempo real).
- GPU: al no usarse operaciones RNN y emplearse convoluciones 1D con kernel pequeño, el modelo corre en GPUs muy modestas; funciona en WebGPU de cualquier portátil y en GPUs integradas. No se especifican requisitos mínimos de VRAM, pero por tamaño de pesos (menos de 7 MB) es despreciable.
- Consumo en GPUs de gama alta (A100, H100, RTX 4090): sobredimensionado; el modelo no está pensado para estas GPU.
- Blender 4.3–5.2+ con Python 3.13 + NumPy + `aud` para el plugin nativo.
- Krita 5.x (probado en 5.3.3); el Docker incluye una librería C11 de 66 KB que no requiere NumPy.
- Opciones de despliegue: ONNX Runtime (Python, JS/WASM), pesos `.npz` para NumPy puro, npm `lipsync-2d-web`, Blender Extension ZIP (~6,3 MB), Krita Docker ZIP (~6,4 MB) y CLI `pip install "lipsync-2d[onnx]"`.
- Throughput: `1.82 ms/frame` en streaming WASM a 48 kHz, equivalente a 11,0× tiempo real; la ratio se mide por frame de 20 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| lipsync-2d | 3,41 M | 5,0 s campo receptivo, lookahead 40 ms | Apache-2.0 | HF, GitHub, plugins Blender/Krita, npm | Macro-F1 9-Rhubarb 0,736 (test 7 idiomas) |
| Rhubarb v1.14.0 (`-r phonetic`) | No disponible | No aplica | Herramienta propietaria (gratuita para uso no comercial) | Binario de escritorio | Macro-F1 9-Rhubarb 0,432 en TIMIT |
| Baseline MFCC tipo uLipSync | No disponible | No disponible | No disponible | Basado en energía/MFCC | Macro-F1 0,271 en el mismo test |

## Limitaciones y advertencias

- El rendimiento cae notablemente en chino y japonés (macro-F1 0,672 y 0,611) y con voces de pitch alto: la caída relativa a +4 semitonos es del 4,59% en el test multilingüe y del 19,36% en TIMIT, con F1 femenino de 0,611 frente a 0,619 masculino en TIMIT.
- La ventana de miras adelante es de solo 40 ms (2 frames), por lo que puede existir coarticulación entre visemas no modelada en transiciones rápidas.
- No es un modelo de generación de texto ni de razonamiento; cualquier uso fuera de predicción de visemas no está soportado.
- Los 15 visemas Oculus y las 9 formas Rhubarb tienen granularidad fonética limitada: la salida no distingue fonemas individuales dentro de una clase (por ejemplo, `/s/` y `/z/` comparten categoría).
- El entrenamiento se realizó solo con corpus de licencia permisiva, pero la evaluación no cubre hablantes en entornos ruidosos fuera de los conjuntos de validación; el rendimiento en condiciones acústicas adversas no está documentado más allá del 12% de silencio/ruido sintético.
- La licencia Apache-2.0 permite uso comercial sin restricciones de redistribución, pero se recomienda revisar la atribución requerida en plugins redistribuidos.
- El número de descargas en el repositorio de Hugging Face es 0 y el repo ocupa 0,0 GB en el momento de la consulta; el modelo se distribuye principalmente desde GitHub y espacios de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/Lumonopolis/lipsync-2d
- Live Browser Studio (Space): https://huggingface.co/spaces/Lumonopolis/lipsync-2d-studio
- GitHub: https://github.com/Lumonopolis/lipsync-2d
- Releases (plugins Blender y Krita): https://github.com/Lumonopolis/lipsync-2d/releases
