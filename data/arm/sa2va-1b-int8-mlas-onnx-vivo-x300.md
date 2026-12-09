# Arm/sa2va-1b-int8-mlas-onnx-vivo-x300

## Resumen

Sa2VA-1B INT8 para Arm es una version optimizada y cuantizada del modelo multimodal ByteDance/Sa2VA-1B, desarrollada por Arm para su despliegue en telefonos inteligentes de gama alta con procesadores Arm. El modelo resuelve la tarea de segmentacion por expresion referencial (referring-expression segmentation): dado un texto que describe un objeto y una imagen, el modelo genera la mascara de segmentacion del objeto descrito. Combina un codificador visual, un decodificador de texto y un cabezal de mascaras inspirado en SAM, todo exportado a ONNX Runtime y dividido en cinco grafos independientes.

La relevancia de esta version radica en que demuestra que un modelo multimodal de segmentacion de 1.000 millones de parametros puede ejecutarse en un dispositivo movil de consumo, con una reduccion de tamano de 3,61x (de 4.426 MB a 1.227 MB) y una mejora de latencia de 1,39x respecto al baseline FP32, manteniendo una precision practicamente identica (mIoU 79,95 frente a 80,19 en RefCOCO validation). El modelo esta pensado para inferencia en el dispositivo (on-device) mediante el backend CPU de ONNX Runtime con aceleracion MLAS y KleidiAI.

La ficha se centra en la version INT8 ONNX distribuida por Arm, no en el modelo original de ByteDance. La licencia es Apache-2.0, lo que permite uso comercial, aunque el rendimiento medido corresponde a un unico dispositivo de referencia (Vivo X300) y no debe extrapolarse sin validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal: codificador visual + decodificador de texto + codificador de imagen SAM + decodificador de mascaras SAM (exportado como 5 grafos ONNX) |
| Parametros totales | 1B (heredado de ByteDance/Sa2VA-1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 post-training dynamic quantization (pesos simetricos per-channel, escalas de activacion calculadas en inferencia); decodificador de mascaras y todas las convoluciones en punto flotante |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX Runtime (`.onnx` con sidecars `.onnx.data`) |
| Tamano del modelo | 1.226,82 MB (INT8) frente a 4.426,49 MB del baseline |
| Resolucion de entrada | 1024x1024 |
| Runtime | onnxruntime 1.26.0, execution provider CPU (MLAS, KleidiAI) |
| Dispositivo de referencia | Vivo X300 (8 nucleos C1-Ultra/C1-Premium/C1-Pro, Android 16 / OriginOS 6) |
| Pipeline | image-segmentation |

## Arquitectura y entrenamiento

El modelo es una adaptacion del Sa2VA-1B de ByteDance, un modelo multimodal que combina comprension de lenguaje e imagen con segmentacion guiada por texto. La version de Arm no reentrena el modelo: parte de los pesos originales y los transforma mediante un flujo de conversion y validacion hardware-aware. La arquitectura se descompone en cinco grafos ONNX: `vision_encoder.onnx` (codificador visual INT8), `token_embedding.onnx` (grafo de embeddings de tokens), `text_decoder_genai/model.onnx` (decodificador de texto con la cache clave-valor expuesta como entrada/salida del grafo), `sam_image_encoder.onnx` (codificador de imagen del cabezal de mascaras) y `sam_mask_decoder.onnx` (decodificador de mascaras). Un `manifest.json` conecta los cinco grafos y define los ids de tokens necesarios en tiempo de ejecucion.

El entrenamiento original del modelo base corresponde a ByteDance; Arm no aporta informacion sobre el numero de tokens, la composicion del dataset ni el uso de RLHF/DPO. La innovacion tecnica de esta version es la cuantizacion dinamica INT8 con pesos simetricos por canal y sin datos de calibracion, combinada con la preservacion en punto flotante de las capas mas sensibles a la precision (decodificador de mascaras y convoluciones). El resultado es un modelo 3,61x mas pequeno con una perdida de precision de solo 0,24 puntos porcentuales de mIoU.

## Capacidades

- Segmentacion por expresion referencial: genera la mascara del objeto descrito por un texto sobre una imagen de entrada.
- Comprension multimodal texto-imagen: el decodificador de texto procesa la instruccion junto con las representaciones visuales.
- Inferencia on-device en smartphones Arm: ejecucion completa en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Soporte de cache clave-valor en el decodificador de texto, expuesta como entrada/salida del grafo para generacion autoregresiva.
- Cuantizacion INT8 dinamica sin calibracion, lo que simplifica el pipeline de despliegue.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Modo thinking, vision general, audio: no disponible; el modelo esta especializado en segmentacion referencial, no en VQA generica segun la informacion disponible.

## Casos de uso

- Edicion fotografica en el dispositivo: el usuario escribe "la taza roja" y el modelo devuelve la mascara del objeto para recortarlo o aplicar efectos, sin enviar la imagen a la nube. La latencia p50 de 22,3 s en el Vivo X300 limita su uso a operaciones no interactivas o en segundo plano.
- Asistencia a la accesibilidad: seleccion de objetos por descripcion textual para usuarios con dificultades motoras, ejecutando el modelo localmente y preservando la privacidad de las imagenes.
- Preprocesado en pipelines de vision por computador: generacion de mascaras de referencia para tareas posteriores (reconocimiento, seguimiento, inpainting) en aplicaciones moviles.
- Anotacion semiautomatica de datasets: el modelo puede proponer mascaras a partir de descripciones textuales, reduciendo el trabajo manual en la creacion de datos de segmentacion.
- Demostracion de inferencia multimodal en hardware movil: util para equipos que evaluan la viabilidad de modelos de 1B parametros en telefonos de gama alta con ONNX Runtime.
- Investigacion en cuantizacion: el repositorio incluye registros de benchmark FP32 e INT8 y scripts de ejemplo, lo que permite reproducir el flujo de optimizacion y comparar tecnicas de cuantizacion en plataformas Arm.
- Aplicaciones de realidad aumentada: segmentacion de objetos descritos por texto para superponer elementos virtuales, siempre que la latencia de decenas de segundos sea aceptable en el flujo de la aplicacion.

## Benchmarks y rendimiento

Resultados medidos en Vivo X300 con onnxruntime 1.26.0, backend CPU, batch 1, resolucion 1024x1024, 30 ejecuciones con 6 de calentamiento (10/2 pasadas sobre 3 prompts).

| Metrica | Baseline | Arm-optimized | Mejora |
|---|---:|---:|---:|
| Tamano del modelo (MB) | 4.426,49 | 1.226,82 | 3,61x menor |
| Latencia end-to-end p50 (ms) | 30.860,45 | 22.254,28 | 1,39x mas rapido |
| Latencia end-to-end p90 (ms) | 31.047,68 | 22.459,36 | 1,38x mas rapido |
| Latencia end-to-end p99 (ms) | 31.203,98 | 22.521,17 | 1,39x mas rapido |
| Memoria pico (MB) | 7.334,05 | 5.810,07 | 1,26x menos |
| Frames por segundo | 0,03 | 0,04 | 1,39x |

Precision en RefCOCO validation (750 muestras, metrica mIoU):

| Metrica | Baseline | Arm-optimized | Cambio |
|---|---:|---:|---:|
| mIoU | 80,19 | 79,95 | -0,24 pp |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 5.810 MB de memoria pico en el dispositivo de referencia; el modelo ocupa 1.226,82 MB en disco.
- GPU recomendadas: no aplica; el modelo esta optimizado para CPU Arm con MLAS y KleidiAI. No se mencionan rutas GPU en la informacion disponible.
- Cabe en consumer GPU: el modelo esta pensado para CPU de smartphone; su ejecucion en GPU de consumo no esta documentada.
- Dispositivo de referencia: Vivo X300 (8 nucleos C1-Ultra, C1-Premium, C1-Pro), Android 16 / OriginOS 6.
- Opciones de despliegue: ONNX Runtime 1.26.0 con execution provider CPU; el repositorio incluye `example.py`, `pyproject.toml` y `uv.lock` con dependencias fijadas.
- Latencia y throughput: p50 de 22.254 ms, p90 de 22.459 ms, p99 de 22.521 ms; 0,04 FPS en el Vivo X300. No se garantiza el mismo rendimiento en otros sistemas Arm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mIoU RefCOCO val | Licencia | Formato / disponibilidad |
|---|---|---:|---:|---|---|
| Sa2VA-1B INT8 (Arm) | 1B | no disponible | 79,95 | Apache-2.0 | ONNX INT8, Hugging Face |
| Sa2VA-1B (ByteDance, baseline) | 1B | no disponible | 80,19 | Apache-2.0 | Pesos originales, Hugging Face |
| Otros modelos de segmentacion referencial de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y su version optimizada, ya que la informacion proporcionada no incluye datos de modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- La latencia de 22,3 s por inferencia en el Vivo X300 es elevada para interacciones en tiempo real; el modelo es adecuado para procesamiento en segundo plano o por lotes.
- El rendimiento se ha medido en un unico dispositivo de referencia; no se garantiza en otros sistemas Arm ni en otras versiones de Android u ONNX Runtime.
- La precision se ha evaluado solo en RefCOCO validation (750 muestras); se recomienda reevaluar con datos propios antes de usar en produccion.
- La cuantizacion INT8 introduce una perdida de 0,24 pp de mIoU; en dominios distintos a RefCOCO la degradacion podria ser mayor.
- El modelo esta especializado en segmentacion por expresion referencial; no se documentan capacidades de VQA, generacion de texto libre ni tool calling.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de esta version.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden tener condiciones adicionales que deben verificarse en la model card original de ByteDance.
- Los grafos ONNX requieren sus sidecars `.onnx.data` correspondientes; ambos archivos deben estar presentes para cargar cada grafo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arm/sa2va-1b-int8-mlas-onnx-vivo-x300
- Model card en Arm AI Portal: https://developer.arm.com/ai/models/hugging-face/Arm/sa2va-1b-int8-mlas-onnx-vivo-x300/sa2va-1b-int8-onnx
- Modelo base ByteDance/Sa2VA-1B: https://huggingface.co/ByteDance/Sa2VA-1B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
