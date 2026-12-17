# google/gnm-expression-mapper-v4

## Resumen

El GNM OpenXR Expression Mapper v4.0 es una red neuronal ligera desarrollada por Google que convierte coeficientes PCA de expresion del modelo de cabeza GNM v4.0 (383 dimensiones) en 68 parametros de blendshape semanticos de Khronos OpenXR (`XR_ANDROID_face_tracking`), 63 faciales y 5 de lengua, acotados al rango [0.0, 1.0]. Su proposito es actuar como puente entre el espacio de expresiones PCA de GNM y el estandar de seguimiento facial de OpenXR, de modo que una aplicacion pueda animar avatares 3D en tiempo real sin implementar manualmente la conversion.

Se trata de un perceptron multicapa (MLP) exportado como un unico FlatBuffer TFLite en `float32` de 2,58 MiB, con tamano de lote estatico 1 y sin post-procesado dentro del grafo. La red se distribuye junto a un `metadata.json` (~12 KB) que declara el esquema GNM (`V4_0`, `HEAD`), las dimensiones de los tensores (383 y 68) y los nombres ordenados de entrada y salida.

Su relevancia radica en que resuelve un problema de interoperabilidad concreto en pipelines de avatares XR y animacion facial: permite reutilizar capturas de expresion GNM ya existentes para alimentar directamente blendshapes OpenXR, con una huella minima apta para inferencia en CPU y en dispositivo. El modelo se publica bajo licencia Apache 2.0 y forma parte del repositorio `google/GNM`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de mapeo, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es `float32` sin cuantizar |
| Idiomas soportados | no disponible (modelo de vision 3D, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite FlatBuffer (`model.tflite`, `float32`, 2,58 MiB) + `metadata.json` (~12 KB) |

Tensores expuestos por el FlatBuffer (sin `SignatureDef`, lote estatico 1):

| Direccion | Nombre | Forma | Dtype | Descripcion |
|---|---|---|---|---|
| Entrada | `input_expression` | `[1, 383]` | `float32` | Coeficientes PCA de expresion GNM v4.0 `HEAD` (sin acotar; rango tipico -3 a +3) |
| Salida | `Identity` | `[1, 68]` | `float32` | Blendshapes OpenXR en [0.0, 1.0] segun `XrFaceParameterIndicesANDROID` (indices 0-62 faciales, 63-67 lengua; 8 canales `eyes_look_*` enmascarados a 0.0) |

## Arquitectura y entrenamiento

La arquitectura es un MLP ligero que mapea directamente el vector de 383 coeficientes PCA de expresion GNM v4.0 `HEAD` a 68 parametros de blendshape OpenXR. El modelo se exporta como un unico FlatBuffer TFLite en `float32` con lote estatico 1 y sin operaciones de post-procesado en el grafo; el mapeo es una transformacion directa entre bases de expresion. Los 8 canales de mirada `eyes_look_*` se fuerzan a `0.0`, de modo que la estimacion de la direccion de la mirada queda fuera del ambito del modelo.

Los datos de entrenamiento combinan capturas de estudio sincronizadas multivista de participantes con consentimiento, de grupos demograficos diversos, realizando expresiones faciales variadas (203.852 fotogramas), junto con poses faciales OpenXR sinteticas curadas y datos sinteticos de articulacion de lengua 3D sin informacion personal identificable (PII). La evaluacion se realizo sobre un conjunto de estudio multivista balanceado de 7.282 muestras retenidas de 149 sujetos (75 mujeres, 74 hombres) a lo largo de 91 pasos de expresion, con verdad de referencia 3D GNM v4.0 reconstruida multivista, disjunta del entrenamiento y estratificada por genero, cohortes de edad, origenes etnicos y categorias de Monk Skin Tone. La metrica empleada es el RMSE de vertices 3D de cabeza completa en milimetros sobre los 17.821 vertices `HEAD` de GNM.

## Capacidades

- Mapeo de coeficientes PCA de expresion GNM v4.0 `HEAD` (383 dimensiones) a 68 blendshapes OpenXR `XR_ANDROID_face_tracking` acotados a [0.0, 1.0].
- Conversion de expresiones faciales (63 canales) y de lengua (5 canales, indices 63-67).
- Inferencia en tiempo real de baja latencia en CPU y en dispositivo gracias a su tamano (2,58 MiB) y formato TFLite.
- Soporte de dimensiones de lote arbitrarias en la API de Python: acepta entradas `(*batch_shape, 383)` y devuelve arrays NumPy `float32` de forma `(*batch_shape, 68)`.
- Carga remota desde Hugging Face (HTTP, `huggingface_hub` o `kagglehub`) y carga local desde disco (`ExpressionMapper.from_path`).
- Post-procesadores opcionales para animacion secuencial: `SelectiveSmoothingPostprocessor`, `TonguePostprocessor` y `EyeWinkPostprocessor`.
- No incluye estimacion de mirada: los 8 canales `eyes_look_*` salen siempre a `0.0`.
- No es un modelo de lenguaje: no tiene generacion de texto, codigo, tool calling ni capacidades multilingues.

## Casos de uso

- Telepresencia en cascos XR: el modelo convierte en tiempo real las expresiones GNM v4.0 capturadas en el dispositivo a blendshapes OpenXR, permitiendo animar la cara y la lengua de un avatar remoto con latencia minima gracias a su tamano de 2,58 MiB y ejecucion en CPU.
- Animacion de avatares en motores de juego: integracion directa con el modelo de cabeza GNM v4.0 para conducir blendshapes faciales y de lengua en motores como Unity o Unreal mediante la salida de 68 canales en [0.0, 1.0].
- Conversion por lotes para VFX y animacion: procesar grabaciones o actuaciones sinteticas de GNM v4.0 y generar secuencias de blendshapes OpenXR para pipelines de postproduccion, aprovechando el soporte de lotes arbitrarios de la API.
- Investigacion en graficos por computador: usar el mapeo como componente de referencia para comparar bases de expresion o para construir conjuntos de datos etiquetados en el espacio OpenXR a partir de capturas GNM.
- Desarrollo de aplicaciones de accesibilidad en XR: alimentar interfaces que respondan a expresiones faciales y movimientos de lengua estandarizados en OpenXR, con independencia de la identidad del sujeto.
- Prototipado rapido de pipelines de seguimiento facial: al cargarse desde Hugging Face o Kaggle sin SDK adicionales (fuente HTTP) y ofrecer carga local, sirve para validar flujos de conversion antes de integrar hardware o SDK de seguimiento especificos.

## Benchmarks y rendimiento

La model card menciona una evaluacion con RMSE de vertices 3D de cabeza completa en milimetros sobre los 17.821 vertices `HEAD` de GNM, pero el texto proporcionado se interrumpe antes de ofrecer las cifras concretas. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el artefacto `float32` ocupa 2,58 MiB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en memoria de CPU.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) o acelerador TFLite (GPU delegate, NNAPI, Core ML) es mas que suficiente.
- Cabe en GPU consumer: si, en cualquier modelo, y tambien en dispositivos moviles y cascos XR.
- Opciones de despliegue: runtime TFLite (Python, C++, Android, iOS), con soporte de delegados GPU/NNAPI/Core ML; la API de Python del paquete `gnm` carga el modelo desde Hugging Face, Kaggle o disco local. No aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card lo describe como apto para animacion en tiempo real de baja latencia en CPU y en dispositivo.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo es un mapeador especifico entre la base PCA de GNM v4.0 y los blendshapes OpenXR `XR_ANDROID_face_tracking`, y no se han encontrado alternativas equivalentes con especificaciones publicadas en las fuentes consultadas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GNM OpenXR Expression Mapper v4.0 | no disponible (TFLite fp32 de 2,58 MiB) | no aplica | RMSE de vertices 3D (cifras no disponibles) | Apache 2.0 | Hugging Face (`google/gnm-expression-mapper-v4`), GitHub `google/GNM` |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estimacion de mirada no soportada: los 8 canales `eyes_look_*` siempre devuelven `0.0`; la direccion de la mirada debe obtenerse de un sistema de seguimiento ocular dedicado o de las rotaciones de las articulaciones oculares de GNM.
- Entradas incompatibles: solo acepta vectores PCA de expresion GNM v4.0 `HEAD` de 383 dimensiones; entradas de otras versiones de GNM u otros modelos morfables 3D (FLAME, Basel) requieren conversion de base previa.
- No apto para identificacion biometrica: el modelo solo convierte entre bases de expresion y es independiente de la identidad del sujeto; el reconocimiento de identidad queda fuera de alcance.
- No apto para diagnostico medico: no esta certificado para diagnostico clinico, evaluacion de terapia del habla ni valoracion de paralisis facial.
- Sesgos: los datos de entrenamiento y evaluacion se estratificaron por genero, edad, origen etnico y tono de piel (Monk Skin Tone), pero no se han publicado cifras de error desagregadas en la informacion disponible, por lo que el impacto de posibles sesgos demograficos no puede cuantificarse.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; no se han identificado restricciones adicionales en la informacion disponible.
- Dependencia del esquema: el orden y la semantica de los 68 canales siguen `XrFaceParameterIndicesANDROID`; cambios en el estandar OpenXR o en el esquema GNM v4.0 pueden requerir actualizar el `metadata.json` o el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/google/gnm-expression-mapper-v4
- Repositorio GitHub de GNM: https://github.com/google/GNM
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
