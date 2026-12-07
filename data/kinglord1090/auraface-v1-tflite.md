# Kinglord1090/auraface-v1-tflite

## Resumen

AuraFace v1 TFLite es una reconversión no oficial del modelo de reconocimiento facial fal/AuraFace-v1 a formato TensorFlow Lite, empaquetada con metadatos compatibles con MediaPipe Tasks `ImageEmbedder`. El modelo original, desarrollado por fal, genera un embedding de 512 dimensiones por cada rostro, lo que permite tareas de verificación e identificación facial mediante similitud coseno. Esta versión la publica el usuario Kinglord1090 y no procede de fal.

El repositorio incluye dos ficheros: una variante int8 de 66 MB y una variante float16 de 130 MB. La conversión int8 proviene del trabajo previo de eungsang, mientras que la float16 se obtuvo convirtiendo el `glintr100.onnx` oficial con onnx2tf. En ambos casos los pesos son los de fal y solo se ha modificado el formato de fichero y los metadatos de normalización de entrada.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue para entornos móviles y de borde (MediaPipe), no de un modelo de lenguaje ni de un modelo generativo. No hay información publicada sobre arquitectura interna, datos de entrenamiento ni benchmarks en la información disponible; el valor está en la facilidad de integración en pipelines de visión por computador con MediaPipe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento facial; se infiere red neuronal profunda, sin detalle publicado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | int8 (66 MB) y float16 (130 MB) |
| Idiomas soportados | no disponible (no aplica; modelo de imagen) |
| Licencia | apache-2.0 |
| Formato de pesos | TFLite (`.tflite`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo original fal/AuraFace-v1 en la documentación proporcionada. Se trata de un modelo de reconocimiento facial que produce un vector de embedding de 512 dimensiones por rostro, pensado para comparación mediante similitud coseno. El repositorio no documenta el número de parámetros, la composición del dataset de entrenamiento ni si hubo fases de ajuste fino supervisado o métricas de verificación.

El trabajo de este repositorio es exclusivamente de conversión y empaquetado. La variante int8 se tomó del repositorio de eungsang sin cambios en los pesos; la variante float16 se generó convirtiendo el `glintr100.onnx` oficial con onnx2tf. Sobre ambas se añadieron metadatos TFLite con normalización de entrada `(x - 127.5) / 127.5` en espacio RGB, de modo que MediaPipe `ImageEmbedder` puede ejecutar el modelo sin código adicional. No hubo reentrenamiento ni modificación de pesos.

## Capacidades

- Extracción de embeddings faciales de 512 dimensiones a partir de un rostro recortado y alineado.
- Comparación de identidades mediante similitud coseno entre embeddings.
- Ejecución en MediaPipe Tasks `ImageEmbedder` sin preprocesado adicional (normalización y espacio de color ya en metadatos).
- Variante int8 orientada a CPU y dispositivos de baja potencia; variante float16 orientada a GPU.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes.
- No es un modelo multilingüe ni tiene modo de razonamiento; sus capacidades son exclusivamente de representación facial.

## Casos de uso

- Verificación de identidad en aplicaciones móviles: cargar `auraface.tflite` con MediaPipe `ImageEmbedder`, extraer el embedding del selfi y compararlo por similitud coseno con el embedding registrado; la variante int8 de 66 MB es adecuada para despliegue en Android e iOS.
- Control de acceso en dispositivos de borde: ejecutar la variante int8 en una Raspberry Pi o cámara IP con CPU, comparando el embedding contra una base de plantillas almacenada localmente.
- Deduplicación de rostros en archivos fotográficos: procesar lotes de imágenes, extraer embeddings y agrupar por umbral de similitud coseno para eliminar duplicados.
- Etiquetado asistido en herramientas de gestión de medios: generar embeddings de rostros detectados y sugerir agrupaciones por persona para revisión humana.
- Kioscos de check-in o acceso a eventos: verificación rápida en el dispositivo con la variante float16 en GPU móvil, evitando enviar imágenes a un servidor.
- Filtrado previo en pipelines de moderación: comparar embeddings de rostros contra listas de referencia para marcar coincidencias y derivar a revisión manual.
- Prototipado rápido con MediaPipe: al incluir metadatos de normalización, se puede integrar el modelo en demos de MediaPipe sin escribir código de preprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que los embeddings de la variante float16 coinciden con los de la variante int8 dentro de 0.01 de similitud coseno en los rostros de prueba del autor; no se aportan métricas de precisión, FAR/FRR ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es pequeño (66 MB int8, 130 MB float16) y no requiere GPU dedicada para la variante int8.
- GPU recomendadas: no hay recomendación oficial; la variante float16 está pensada para GPU (móvil o de escritorio) vía delegados de TFLite.
- Cabe en GPU de consumo: sí, con margen amplio; cualquier GPU con soporte de delegado TFLite puede ejecutar la variante float16.
- Despliegue: MediaPipe Tasks `ImageEmbedder` (librería declarada), TFLite Runtime y delegados GPU/CPU de TFLite. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kinglord1090/auraface-v1-tflite | no disponible | no aplica | TFLite (int8, fp16) | apache-2.0 | Hugging Face |
| fal/AuraFace-v1 (original) | no disponible | no aplica | ONNX | apache-2.0 | Hugging Face |
| eungsang/auraface-v1-tflite | no disponible | no aplica | TFLite (int8) | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de parámetros para establecer una comparación cuantitativa con alternativas de reconocimiento facial como ArcFace, Facenet o InsightFace; la información proporcionada no los incluye.

## Limitaciones y advertencias

- Repositorio no oficial: no procede de fal y no cuenta con su validación; los pesos son de fal, pero el empaquetado y los metadatos son de terceros.
- Sin datos publicados de arquitectura, parámetros ni entrenamiento: no se puede evaluar sesgo demográfico, robustez ante pose, iluminación u oclusión a partir de esta ficha.
- Riesgo de sesgo: los modelos de reconocimiento facial suelen presentar diferencias de precisión entre grupos demográficos; no hay información en la model card que lo cuantifique.
- Riesgo de falsos positivos y negativos: la verificación por similitud coseno requiere calibrar el umbral para el caso de uso; no se documenta un umbral recomendado.
- Requiere recorte y alineación del rostro como el modelo original; sin ese preprocesado la calidad del embedding puede degradarse.
- La variante int8 puede diferir de la float16; la model card solo garantiza coincidencia dentro de 0.01 de similitud coseno en sus pruebas.
- Uso comercial: la licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y las obligaciones de atribución a fal y a eungsang.
- Consideraciones legales y éticas: el reconocimiento facial está sujeto a normativa de protección de datos (RGPD en la UE); su uso requiere base legal y evaluación de impacto.
- No apto para tareas de texto, razonamiento ni generación; su ámbito es exclusivamente la representación facial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kinglord1090/auraface-v1-tflite
- Modelo base: https://huggingface.co/fal/AuraFace-v1
- Conversión int8 previa: https://huggingface.co/eungsang/auraface-v1-tflite
