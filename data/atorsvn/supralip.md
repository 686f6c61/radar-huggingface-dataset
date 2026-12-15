# atorsvn/SupraLip

## Resumen

SupraLip es un modelo de generacion de video talking-head (sincronizacion labial) de tipo estudiante destilado, desarrollado por el usuario atorsvn. Se trata de una red UNet con convoluciones separables en profundidad de 268.000 parametros, destilada del profesor Wav2Lip GAN (Prajwal et al., ACM MM 2020). A diferencia de otros estudiantes como SophiaTinyNet, que estan especializados en un unico sujeto, SupraLip es agnostico a la identidad: el codificador de cara se condiciona con la cara de entrada, lo que le permite generalizar a cualquier rostro.

El modelo resuelve el problema de generar movimiento labial plausible a partir de un audio (representado como mel-espectrograma) y un fotograma de cara, con una huella extremadamente reducida (268K parametros) pensada para ejecucion en dispositivo (ANE de Apple, via CoreML). La entrada es un mel de forma (B,1,80,16) y una cara de forma (B,6,96,96) que combina la mitad inferior enmascarada con una referencia en BGR/255; la salida es una prediccion de (B,3,96,96) con activacion sigmoide.

Su relevancia actual reside en la combinacion de tamano minimo, soporte de formatos de despliegue en dispositivo (PyTorch, ONNX, CoreML) y un proceso de destilacion en dos etapas con un discriminador estilo SyncNet entrenado especificamente para mejorar la sincronizacion labial. No obstante, el repositorio tiene 0 descargas, 0 likes y un tamano de 0.0 GB, lo que sugiere que es un proyecto experimental de nicho mas que un modelo consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet con convoluciones separables en profundidad (depthwise-separable), estudiante destilado de Wav2Lip GAN |
| Parametros totales | 268.000 (268K) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de vision/audio, no de texto) |
| Tipos de cuantizacion | FP32, FP16, INT8 (via CoreML) |
| Idiomas soportados | no disponible (el modelo procesa audio/mel, no texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt), ONNX (.onnx + .data), CoreML (.mlpackage); TFLite no exportado |

## Arquitectura y entrenamiento

SupraLip es una UNet ligera con convoluciones separables en profundidad y 268K parametros, disenada como estudiante del generador Wav2Lip GAN. La interfaz de entrada/salida es identica a la del profesor: mel-espectrograma (B,1,80,16) y cara (B,6,96,96) como entrada, y prediccion (B,3,96,96) con sigmoide como salida. El codificador de cara se condiciona con la cara de entrada, lo que confiere al modelo su caracter agnostico a la identidad.

El entrenamiento se realizo en tres fases. La etapa 1 uso pseudo-etiquetas del profesor, 6 fuentes de caras en dispositivo con aumento de pseudo-identidades, 14.000 pares y un corpus de mel de Pocket-TTS. La version v2 empleo pares sinteticos generados por el profesor a partir de 131 identidades reales extraidas de un subconjunto de EngineeringAI-LAB/3DTalkingDataset (videos RAVDESS/VoxCeleb2/MEAD), con 22.800 pares etiquetados por el profesor en ~50 segundos sobre ANE y 15 identidades reservadas para validacion; la L1 de boca en identidades de holdout frente al profesor mejoro de 0.0263 a 0.0215. La etapa 2 (preferencia/sincronizacion) entreno un pequeno discriminador estilo SyncNet a partir de pares del profesor (precision de pares 0.72) y ajusto el estudiante con perdida de sincronizacion mas un ancla L1; la puntuacion de sincronizacion subio de 0.468 a 0.571 (el profesor obtiene 0.460) mientras la L1 de boca se mantuvo (0.0330 a 0.0333). El checkpoint de la ultima epoca se perdio por un bloqueo de MPS, por lo que los pesos exportados corresponden al mejor checkpoint de v2.

## Capacidades

- Generacion de video talking-head a partir de audio y un fotograma de cara, con salida de 96x96.
- Sincronizacion labial guiada por mel-espectrograma, con puntuacion de sincronizacion de 0.571 tras la etapa 2.
- Generalizacion agnostica a la identidad: el codificador de cara se condiciona con la cara de entrada, por lo que no requiere entrenamiento por sujeto.
- Ejecucion en dispositivo: exportacion a CoreML con lotes de 8, compatible con ANE (Apple Neural Engine), en variantes FP16 (584K) e INT8 (356K).
- Exportacion a ONNX con lote dinamico y verificacion de correctitud.
- No es un modelo de texto: no tiene capacidades de generacion de lenguaje, razonamiento, codigo, tool calling, agentes ni multilingues en el sentido de LLM.

## Casos de uso

- Reconstruccion y animacion de rostros en aplicaciones de video en tiempo real sobre dispositivos Apple: el modelo, al ser agnostico a la identidad y ejecutarse en ANE via CoreML, permite animar la boca de cualquier cara de entrada sin reentrenamiento por sujeto.
- Generacion de avatares talking-head en aplicaciones moviles: con 268K parametros y un mlpackage de 356K en INT8, puede integrarse en apps iOS/macOS como componente de sincronizacion labial para avatares o asistencia visual.
- Prototipado rapido de dubbing y doblaje: dado un audio y un fotograma, se genera una secuencia sincronizada; la salida de 96x96 es adecuada para pruebas de concepto y pipelines de investigacion antes de escalar a un modelo mayor.
- Investigacion en destilacion de modelos de generacion de video: el repositorio incluye checkpoints de etapa 1, el discriminador estilo SyncNet y scripts de modelo, lo que lo convierte en material de estudio para tecnicas de destilacion con perdida de sincronizacion.
- Evaluacion comparativa de destilacion profesor-estudiante: al compartir interfaz de E/S con Wav2Lip GAN y SophiaTinyNet, permite medir el coste de reducir el modelo a 268K parametros frente al profesor.
- Generacion de datos sinteticos de sincronizacion labial: los pares generados por el profesor y el estudiante pueden servir para entrenar o validar otros modelos de sincronizacion labial en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas de entrenamiento:

| Metrica | Valor |
|---|---|
| L1 de boca en identidades de holdout frente al profesor (v1 -> v2) | 0.0263 -> 0.0215 |
| Puntuacion de sincronizacion (antes -> despues de etapa 2) | 0.468 -> 0.571 |
| Puntuacion de sincronizacion del profesor (referencia) | 0.460 |
| L1 de boca tras etapa 2 (antes -> despues) | 0.0330 -> 0.0333 |
| Precision de pares del discriminador estilo SyncNet | 0.72 |
| Tiempo de etiquetado del profesor (22.800 pares) | ~50 s en ANE |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 268K parametros y entradas de 96x96, el modelo es extremadamente ligero y cabe en cualquier GPU consumer y en memoria de dispositivo movil.
- GPU recomendadas: no disponible; el diseno apunta a ejecucion en ANE (Apple Neural Engine) via CoreML, y es viable en GPU consumer (RTX 4090, etc.) y en CPU.
- Cabe en GPU consumer: si, dado el tamano minimo del modelo.
- Opciones de despliegue: PyTorch (.pt FP32/FP16), ONNX (lote dinamico), CoreML (.mlpackage FP16/INT8, lote 8, ANE-ready). TFLite no esta exportado.
- Latencia y throughput estimados: no disponible; la model card menciona ~50 s para etiquetar 22.800 pares en ANE durante el entrenamiento, pero no reporta latencia de inferencia por fotograma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SupraLip | 268K | no aplica | Estudiante destilado, agnostico a identidad | no disponible | Hugging Face (0 descargas) |
| Wav2Lip GAN (profesor) | no disponible | no aplica | Generador GAN de sincronizacion labial | no disponible (LRS2 gated, research-only) | Referencia academica |
| SophiaTinyNet | no disponible | no aplica | Estudiante destilado, un solo sujeto | no disponible | Mencionado en la model card |

## Limitaciones y advertencias

- Salida de 96x96, mas suave que la del profesor; el rendimiento es mejor en caras casi frontales.
- Entrenado sobre salidas del profesor, por lo que hereda sus artefactos y sesgos.
- El checkpoint de la ultima epoca se perdio por un bloqueo de MPS; los pesos exportados son el mejor checkpoint de v2, no el resultado final del entrenamiento.
- El conjunto de entrenamiento (subconjunto de EngineeringAI-LAB/3DTalkingDataset, con videos RAVDESS/VoxCeleb2/MEAD) tiene licencia apache-2.0 en la tarjeta del dataset, pero las fuentes originales tienen sus propios terminos; se recomienda uso en investigacion.
- LRS2, el conjunto de entrenamiento de Wav2Lip, esta restringido via solicitud a Oxford VGG y es solo para investigacion; el pipeline acepta la estructura `~/datasets/lrs2_preprocessed` si se obtiene.
- La licencia del propio modelo no esta disponible, lo que impide confirmar condiciones de uso comercial.
- El repositorio tiene 0 descargas, 0 likes y 0.0 GB de tamano, lo que indica un proyecto experimental sin validacion externa conocida.
- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento, codigo ni soporte multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/atorsvn/SupraLip
- Referencia del profesor Wav2Lip (Prajwal et al., ACM MM 2020): no disponible en la informacion proporcionada.
- Dataset mencionado: EngineeringAI-LAB/3DTalkingDataset (subconjunto RAVDESS/VoxCeleb2/MEAD): no disponible enlace directo en la informacion proporcionada.
