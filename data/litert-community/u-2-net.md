# litert-community/U-2-Net

## Resumen

U-2-Net es un modelo de segmentacion de objetos salientes ("salient-object detection") y eliminacion de fondos, publicado originalmente por Xuebin Qin y convertido por la comunidad litert-community a formato LiteRT (`.tflite`) para su ejecucion en dispositivo. La arquitectura es una CNN pura con estructura U anidada ("U-net de U-nets") que produce una mascara de saliencia de un solo canal; el primer plano se compone sobre transparencia para recortar el sujeto de su fondo.

Esta version concreta es una conversion exacta de pesos del modelo original con cuantizacion a float16, sin reentrenamiento. El archivo `u2net_fp16.tflite` ocupa 88 MB (el repositorio completo, 0.1 GB) y ejecuta todos los operadores de forma nativa en la GPU de LiteRT `CompiledModel` (ML Drift), sin fallback a CPU ni operadores Flex. El modelo tiene 44 millones de parametros y una entrada fija de `[1, 3, 320, 320]` en formato NCHW.

Su relevancia actual radica en que permite eliminar fondos en tiempo real en Android y en dispositivos de borde (incluido Raspberry Pi 5 en CPU), con una correlacion de salida de ~0.9999 frente a la referencia PyTorch en FP32. En Snapdragon (Hexagon v81) la inferencia en NPU es 4,17 veces mas rapida que en GPU (8,82 ms frente a 36,80 ms).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con estructura U anidada (U²-Net), sin atencion ni componentes recurrentes |
| Parametros totales | 44 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija `[1, 3, 320, 320]`) |
| Tipos de cuantizacion | float16 |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (`.tflite`, archivo `u2net_fp16.tflite`, 88 MB) |

## Arquitectura y entrenamiento

U-2-Net es una red convolucional pura que anida bloques en forma de U dentro de una estructura U mayor, de ahi su nombre. Cada bloque interno aplica convoluciones con dilaciones crecientes para capturar contexto multi-escala sin perder resolucion espacial. La salida es una mascara de saliencia de un solo canal `[1, 1, 320, 320]` en el rango `[0, 1]` (sigmoid), que se reescala al tamano de la imagen de entrada y se usa como canal alfa del primer plano.

Esta version es una conversion exacta de pesos del modelo publico U-2-Net, sin entrenamiento adicional. El modelo original se entreno sobre el conjunto DUTS-TR (imagenes web con mascaras binarias de objeto saliente). La conversion se realizo con `litert-torch` (U2NET completo, 44 M de parametros) y se cuantizo a float16 con `ai-edge-quantizer`, sin reescrituras personalizadas. Se verifico que todos los operadores son nativos de GPU (374 de 374 en el delegado OpenCL) y que la correlacion de salida frente a la referencia PyTorch en FP32 es de ~0,9999.

## Capacidades

- Segmentacion de objetos salientes en imagenes RGB.
- Eliminacion de fondo mediante generacion de mascara de alfa y composicion sobre transparencia.
- Procesamiento de imagenes matting ("image-matting") a partir de la mascara de saliencia.
- Entrada fija de 320×320 píxeles con normalizacion ImageNet (`mean = [0.485, 0.456, 0.406]`, `std = [0.229, 0.224, 0.225]`) y division previa por el maximo por imagen.
- Ejecucion total en GPU LiteRT `CompiledModel` (ML Drift), sin fallback a CPU.
- Compatibilidad con delegado OpenCL `TfLiteGpuDelegateV2` y con NPU Hexagon en Snapdragon.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Eliminacion de fondo en aplicaciones Android: el modelo corre en el acelerador GPU de LiteRT con entrada de 320×320 y salida de mascara en `[0, 1]`; se integra en apps de galeria o edicion de fotos para recortar el sujeto y exportar PNG con transparencia.
- Recorte en tiempo real desde la camara: la version de Galaxy S26 con NPU Hexagon infiere en 8,82 ms, lo que permite procesar fotogramas en directo sin bloquear la interfaz.
- Generacion de miniaturas y productos de e-commerce: al separar el objeto saliente del fondo se pueden crear imagenes transparentes o recomponerlas sobre fondos neutros de forma automatizada.
- Edicion de fotos en dispositivo sin conectividad: al ser un `.tflite` en local, funciona en telefonos y dispositivos de borde sin depender de APIs en la nube, evitando subir imagenes personales a servidores externos.
- Procesamiento por lotes en Raspberry Pi 5: la version en CPU (XNNPACK, 4 hilos) permite procesar galerias de imagenes en un dispositivo de bajo consumo con 8 GB de RAM.
- Segmentacion auxiliar en pipelines de vision: la mascara de saliencia se puede usar como etapa previa de recorte o filtrado de regiones de interes antes de pasos posteriores de deteccion o clasificacion.
- Prototipado rapido con Python de escritorio: la muestra oficial con `ai_edge_litert.interpreter` permite verificar el recorte de imagenes localmente antes de llevarlo a Android.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo de segmentacion de imagen. Se incluyen las mediciones de rendimiento del model card:

| Dispositivo | Backend | Inferencia (mediana / min) | Carga |
|---|---|---:|---:|
| Samsung Galaxy S26 (Snapdragon 8 Elite Gen 5, Hexagon v81) | NPU | 8,82 ms / 8,77 ms | 146 ms |
| Samsung Galaxy S26 (Adreno) | GPU | 36,80 ms / 35,76 ms | 1619 ms |
| Pixel 8a (Tensor G3, Android 16) | GPU `CompiledModel` (`LITERT_CL`) | no disponible | no disponible |
| Pixel 8a (Tensor G3, Android 16) | GPU OpenCL (`TfLiteGpuDelegateV2`) | no disponible | no disponible |
| Pixel 8a (Tensor G3, Android 16) | CPU XNNPACK (4 hilos) | no disponible | no disponible |

Notas de las mediciones: en Pixel 8a se ejecuto `benchmark_model` con 374 de 374 operadores en GPU. En Galaxy S26 se usaron LiteRT `CompiledModel` 2.2.0, un acelerador por proceso, 5 ejecuciones de calentamiento y N=50 medidas, con estado termico `NONE` y headroom 0,82. El primer compilado JIT para Hexagon tardo 5,6 s; la carga indicada es la cacheada en ejecuciones posteriores. En Raspberry Pi 5 se midio con `benchmark_model` (valor no detallado en la informacion disponible).

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el archivo pesa 88 MB en float16; el peso en memoria al cargarlo es del orden de decenas de MB (no se detalla). No hay requisito de VRAM de GPU de escritorio porque el modelo esta pensado para ejecucion en dispositivo.
- GPU recomendadas: GPU Adreno en Android mediante LiteRT `CompiledModel` (medido 36,80 ms en Adreno de Galaxy S26) o delegado OpenCL `TfLiteGpuDelegateV2`; NPU Hexagon v81 con 8,82 ms en Snapdragon 8 Elite Gen 5.
- Cabe en dispositivo movil y en CPU de bajo consumo: Raspberry Pi 5 Model B Rev 1.1 con 8 GB y Raspberry Pi OS 64-bit (XNNPACK con 4 hilos).
- Opciones de despliegue: LiteRT `CompiledModel` (GPU/NPU), TFLite `benchmark_model` con delegado GPU OpenCL, `ai_edge_litert.interpreter` en Python para escritorio y CPU XNNPACK.
- Latencia y throughput: 8,82 ms (NPU Hexagon), 36,80 ms (GPU Adreno); carga cacheada 146 ms en NPU y 1619 ms en GPU; primer compilado JIT en NPU 5,6 s.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| U-2-Net (litert-community, TFLite FP16) | 44 M | imagen 320×320 | Apache 2.0 | Hugging Face (este repositorio) |
| U²-Net original (xuebinqin) | 44 M | imagen | Apache 2.0 | Hugging Face / GitHub |
| Alternativas de segmentacion saliente | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de segmentacion de imagen, no un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingues.
- La entrada esta fija a 320×320; las imagenes de mayor resolucion se reescalan y la mascara resultante se amplia, lo que puede perder detalle fino en bordes.
- La salida es una unica mascara de saliencia de un solo canal; imagenes con multiples sujetos o fondos complejos pueden producir mascaras mezcladas.
- Riesgo de errores de segmentacion en objetos poco contrastados o escenas con iluminacion adversa; no se dispone de datos de evaluacion detallados en la informacion proporcionada.
- Sesgos del conjunto de entrenamiento: DUTS-TR esta formado por imagenes web con mascaras binarias; puede contener personas y otros datos personales de forma incidental, y la conversion no lo atenua.
- Advertencia de PII: las imagenes web usadas en el entrenamiento pueden incluir personas; se recomienda aplicar filtrado propio de contenido y PII antes del despliegue.
- El modelo solo genera mascaras de saliencia y no realiza identificacion de personas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de las imagenes que se procesen.
- En produccion conviene validar la correlacion de salida frente a la referencia PyTorch y controlar la latencia en el dispositivo objetivo, especialmente en condiciones de carga termica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/U-2-Net
- Modelo base U²-Net: https://github.com/xuebinqin/U-2-Net
- LiteRT: https://ai.google.dev/edge/litert
- LiteRT samples (Android): https://github.com/google-ai-edge/litert-samples
- Herramienta de medicion LiteRT: https://ai.google.dev/edge/litert/models/measurement
- Guia de NPU Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md
- Guia de GPU Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-gpu.md
- ai-edge-torch: https://github.com/google-ai-edge/ai-edge-torch
