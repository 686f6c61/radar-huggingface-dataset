# frameleaf/buffalo_l

## Resumen

`frameleaf/buffalo_l` es una redistribución de los ficheros del paquete `buffalo_l` de InsightFace, publicada por el proyecto Frameleaf (frameleaf.app) en formato ONNX. No es un modelo de lenguaje: es un conjunto de modelos de visión por computador orientados al reconocimiento facial (detección, alineación y extracción de embeddings de identidad), empaquetados para su uso en pipelines de inferencia.

El repositorio tiene un tamaño de 0,8 GB y contiene únicamente artefactos ONNX, sin código de entrenamiento ni documentación técnica propia más allá de una línea de atribución y licencia. El autor declara haber adquirido la licencia comercial de InsightFace para redistribuir estos ficheros.

Su relevancia es acotada: sirve como espejo o dependencia de despliegue para la aplicación Frameleaf, no como modelo evaluable en tareas de generación, razonamiento o agentes. No hay información pública sobre arquitectura interna, parámetros, contexto ni benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (paquete de modelos ONNX de InsightFace para reconocimiento facial) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de visión) |
| Tipos de cuantizacion | no disponible (los ficheros se distribuyen en ONNX; cuantizaciones derivadas no documentadas) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | insightface (licencia comercial de InsightFace, según el autor adquirida) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura. Por el nombre del paquete (`buffalo_l`, el pack "large" de InsightFace) se trata de una colección de redes neuronales convolucionales para detección de caras, estimación de landmarks y reconocimiento facial mediante embeddings, exportadas a ONNX. No se especifica en la información proporcionada el número de parámetros, la resolución de entrada, el tamaño de los embeddings ni la composición del dataset de entrenamiento.

Tampoco hay datos sobre el proceso de entrenamiento, funciones de pérdida, aumentos de datos o técnicas de optimización. La única información técnica verificable es el formato de exportación (ONNX) y el tamaño del repositorio (0,8 GB).

## Capacidades

- Detección de rostros en imágenes (según el propósito conocido del paquete buffalo_l de InsightFace).
- Extracción de embeddings de identidad facial para comparación y verificación.
- Estimación de puntos clave faciales y alineación (según el propósito conocido del paquete).
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento ni de procesamiento de audio.

## Casos de uso

- Verificación de identidad en aplicaciones de acceso: el modelo se usaría para extraer un embedding de la cara capturada y compararlo por similitud coseno con el embedding registrado del usuario, integrándolo en un flujo de autenticación.
- Control de asistencia y fichaje: detección y reconocimiento en una cámara fija para registrar entradas y salidas, con umbral de similitud configurable para reducir falsos positivos.
- Etiquetado y organización de fototecas: agrupación de imágenes por identidad mediante clustering de embeddings extraídos por el modelo.
- Moderación de contenido con personas: detección de rostros para anonimizar (desenfoque) antes de publicar imágenes en una plataforma.
- Procesos de KYC en aplicaciones móviles: comparación entre la selfie del usuario y la foto del documento de identidad, usando los landmarks para alinear ambas caras antes de la comparación.
- Análisis de aforo y presencia en espacios comerciales: detección de caras para contar personas en una escena, sin identificación individual, como paso previo a métricas de ocupación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el paquete ocupa 0,8 GB en disco y los modelos ONNX de reconocimiento facial de este tipo suelen ejecutarse en CPU, pero no hay cifras confirmadas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al ser ONNX, puede ejecutarse con ONNX Runtime en CPU o con proveedores de ejecución CUDA/TensorRT si están disponibles.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), y cualquier runtime compatible con ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| frameleaf/buffalo_l | Paquete ONNX de reconocimiento facial (InsightFace) | no disponible | no aplica | insightface (comercial) | Hugging Face |
| InsightFace buffalo_l (original) | Paquete de reconocimiento facial | no disponible | no aplica | Licencia InsightFace (uso no comercial por defecto; comercial bajo licencia) | Repositorio oficial de InsightFace |
| Alternativas de reconocimiento facial (ArcFace, AdaFace) | Modelos de embeddings faciales | no disponible | no aplica | Variable según implementación | Repositorios académicos y Hugging Face |

No se dispone de datos comparativos de rendimiento (precisión, TAR/FAR) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; los sistemas de reconocimiento facial presentan habitualmente sesgos por demografía, iluminación y calidad de imagen.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos y falsos negativos en la comparación de identidades.
- Limitaciones de contexto o idioma: no aplica; el modelo opera sobre imágenes, no sobre texto.
- Restricciones de licencia: la licencia `insightface` es comercial y el autor declara haberla adquirido. Cualquier uso por parte de terceros requiere verificar los términos de la licencia de InsightFace, que restringe el uso comercial sin licencia expresa.
- Caveats para producción: el repositorio no incluye documentación técnica, umbrales recomendados ni métricas de precisión; además, el tratamiento de datos biométricos está sujeto a normativa como el RGPD, por lo que su uso en producción requiere base legal y evaluación de impacto.
- El repositorio no contiene código de inferencia ni ejemplos de uso, solo los ficheros del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/frameleaf/buffalo_l
- Frameleaf: https://frameleaf.app
- InsightFace (proyecto original, referenciado en la model card): no se proporciona URL en la información disponible.
