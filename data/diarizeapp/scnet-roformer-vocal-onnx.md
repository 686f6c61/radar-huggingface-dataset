# diarizeapp/scnet-roformer-vocal-onnx

## Resumen

`diarizeapp/scnet-roformer-vocal-onnx` es un conjunto de artefactos ONNX optimizados para hardware que implementan un modelo de separacion de fuentes de audio (audio-to-audio), concretamente orientado al aislamiento de la pista vocal. El modelo base combina las arquitecturas SCNet (semi-convolutional network) y RoFormer (rotary positional transformer), y ha sido empaquetado y cuantizado por el proyecto `diarize` para su despliegue eficiente en multiples backends de ejecucion.

El repositorio no contiene pesos de entrenamiento en formato clasico ni una model card descriptiva del entrenamiento original: se trata de artefactos de inferencia derivados (FP16, INT8, INT4, FP8) con un manifiesto de cuantizacion (`quant_manifest.json`) que permite el enrutamiento automatico segun el hardware disponible. Los pesos FP32 heredados han sido eliminados del repositorio.

Su relevancia practica reside en el tamano reducido de los artefactos (entre 33,8 MiB y 36,4 MiB por variante FP16) y en la seleccion automatica de precision por Execution Provider (CUDA, TensorRT, DirectML, CPU SIMD, NPU Hexagon), lo que facilita el despliegue en entornos de produccion con recursos limitados. El repo ocupa 0,3 GB en total y la licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SCNet + RoFormer (separacion de fuentes de audio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de audio; variantes b128f, b256f, b474f) |
| Tipos de cuantizacion | fp16, fp8_e4m3fn, int8_qdq, int4_w4a16_nbits, w4a16_qnn_ctx, w8a16_qnn_ctx |
| Idiomas soportados | no disponible (modelo de audio, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (artefactos cuantizados; FP32 eliminado) |

## Arquitectura y entrenamiento

La arquitectura subyacente combina SCNet, una red convolucional pensada para separacion de fuentes musicales, con RoFormer, un transformer con embeddings posicionales rotatorios (rotary positional embeddings) que modela dependencias de largo alcance en el espectrograma. El resultado es un modelo de audio-a-audio que recibe una mezcla y devuelve la pista vocal aislada.

El repositorio no documenta el dataset de entrenamiento, el numero de tokens o horas de audio, ni si hubo fases de RLHF o ajuste fino supervisado. Lo que si documenta es el proceso de cuantizacion posterior: tres variantes FP16 monoliticas (`scnet_xl_b128f`, `scnet_xl_b256f`, `scnet_xl_b474f`) con similitud coseno frente a FP32 de 0,999986 a 0,999997 y relaciones senal-ruido de 44,01 a 51,59 dB. La politica de auto-seleccion elige FP8 en Ada/Blackwell con TensorRT, INT8 o INT4 en Turing/Ampere, INT4/FP16/INT8 en DirectML y CPU, y binarios EPContext precompilados para NPU Hexagon.

## Capacidades

- Separacion de fuentes de audio orientada al aislamiento de la pista vocal a partir de una mezcla musical.
- Inferencia en multiples Execution Providers de ONNX Runtime: CUDA, TensorRT, DirectML, CPU SIMD y NPU Qualcomm Hexagon.
- Enrutamiento automatico de precision segun el hardware detectado (FP8, INT8, INT4, FP16).
- Procesamiento por ventanas de audio con tres tamanos de bloque disponibles (b128f, b256f, b474f).
- Ejecucion ligera: artefactos de 33-36 MiB en FP16, aptos para dispositivos con VRAM limitada.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es un modelo puramente de audio.

## Casos de uso

- Karaoke y eliminacion de voz: se pasa la mezcla musical por el modelo y se obtiene la instrumental o la voz aislada, util para generar pistas de acompanamiento en tiempo casi real gracias al reducido tamano del artefacto.
- Preprocesado para reconocimiento de voz (ASR): aislar la vocal antes de transcribir mejora la precision en grabaciones con musica de fondo, como podcasts musicales o videos.
- Produccion musical y remezclas: extraer la pista vocal para reutilizarla en remixes, samples o edicion, con variantes INT8/INT4 que permiten ejecucion en portatiles sin GPU dedicada.
- Limpieza de archivos de audio de archivo: separar voz de musica en grabaciones historicas o entrevistas con fondo musical para su conservacion y catalogacion.
- Despliegue en dispositivos edge: la variante `int4_w4a16_nbits` y los binarios EPContext para NPU Hexagon permiten ejecutar el modelo en moviles o sistemas embebidos Qualcomm sin conexion.
- Pipelines de diarizacion: integrado en el ecosistema `diarize`, el aislamiento vocal previo mejora la segmentacion por hablante en reuniones o grabaciones multiusuario con ruido musical.
- Servicios de transcripcion en la nube con GPU: usar la variante FP8 en GPUs Ada/Blackwell con TensorRT para maximizar throughput en lotes de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica objetiva proporcionada es la fidelidad de la cuantizacion frente a FP32:

| Artefacto | Precision | Coseno vs FP32 | SNR (dB) | Tamano |
|---|---|---|---|---|
| `scnet_xl_b128f.fp16.onnx` | fp16 | 0,999996 | 46,43 | 33,8 MiB |
| `scnet_xl_b256f.fp16.onnx` | fp16 | 0,999997 | 51,59 | 34,5 MiB |
| `scnet_xl_b474f.fp16.onnx` | fp16 | 0,999986 | 44,01 | 36,4 MiB |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las variantes FP16 (artefactos de 33-36 MiB); las variantes INT4 reducen aun mas el consumo.
- GPU recomendadas: NVIDIA con SM >= 7.5 (Turing, Ampere, Ada, Blackwell) para CUDA/TensorRT; cualquier GPU compatible con DirectML en Windows.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 16xx en adelante, RTX 20xx/30xx/40xx) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime con CUDAExecutionProvider, TensorrtExecutionProvider, DmlExecutionProvider, CPUExecutionProvider y QNN EP para NPU Hexagon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables (Demucs, Spleeter, MDX-Net u otros separadores) ni sus parametros, contexto o licencias.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; riesgo legal en produccion.
- No hay model card del modelo original: se desconoce el dataset de entrenamiento, los sesgos y las condiciones de uso previstas.
- Orientado exclusivamente al aislamiento vocal: no separa bateria, bajo u otros instrumentos de forma individual.
- Riesgo de artefactos audibles en mezclas muy densas o con voces superpuestas; la SNR de cuantizacion (44-51 dB) no equivale a la calidad de separacion real.
- Los pesos FP32 han sido eliminados del repositorio, por lo que no es posible reproducir la inferencia de referencia sin recuperarlos de otra fuente.
- Sin garantias de mantenimiento: 0 descargas y 0 likes en el momento de la consulta; proyecto de nicho.
- La seleccion automatica de precision depende del manifiesto `quant_manifest.json` (schema v1), que puede cambiar entre versiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/diarizeapp/scnet-roformer-vocal-onnx
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales.
