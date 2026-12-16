# frameleaf/buffalo_s

## Resumen

`frameleaf/buffalo_s` es un repositorio de Hugging Face que redistribuye los archivos de modelo de InsightFace `buffalo_s`, un sistema de reconocimiento facial basado en redes neuronales convolucionales (familia ArcFace/RetinaFace) desarrollado por el proyecto InsightFace. El repositorio lo publica el usuario `frameleaf` como dependencia de su aplicación Frameleaf, y su contenido se limita a los ficheros de pesos en formato ONNX (tamaño del repo: 0,1 GB).

El modelo resuelve dos tareas clásicas de visión por computador: detección de rostros y extracción de embeddings faciales para verificación e identificación (reconocimiento 1:1 y 1:N). Es relevante porque `buffalo_s` es la variante compacta de la familia Buffalo, pensada para inferencia en CPU o GPUs modestas, lo que la hace adecuada para aplicaciones de escritorio, móviles o servidores sin aceleradores dedicados.

La información disponible en el repositorio es mínima: no se publican parámetros, longitud de contexto (no aplica, es un modelo de visión), idiomas ni resultados de benchmarks. La licencia declarada es la del zoo de modelos de InsightFace, restringida a investigación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (familia InsightFace: detector RetinaFace + reconocedor ArcFace) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; cuantización no documentada) |
| Idiomas soportados | no disponible (no aplica; procesa imágenes) |
| Licencia | InsightFace model zoo (investigación no comercial) |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB |
| Pipeline en Hugging Face | no disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

`buffalo_s` pertenece a la familia Buffalo de InsightFace, un conjunto de modelos de reconocimiento facial construidos sobre arquitecturas convolucionales con función de pérdida ArcFace (margen angular aditivo) para aprendizaje de embeddings discriminativos. La variante `_s` (small) reduce el número de capas y canales respecto a `buffalo_l` o `buffalo_m`, priorizando velocidad y tamaño de fichero frente a precisión.

No se dispone de datos sobre el número de tokens, composición del dataset de entrenamiento, uso de técnicas de aumento de datos o etapas de refinamiento en la información proporcionada. El repositorio redistribuye los ficheros ONNX sin documentación técnica adicional más allá de la atribución a InsightFace y la mención a la licencia del zoo de modelos.

## Capacidades

- Detección de rostros en imágenes (localización de bounding boxes y puntos clave faciales, según el pipeline estándar de InsightFace).
- Extracción de embeddings faciales para verificación 1:1 (comparación de dos caras) e identificación 1:N (búsqueda en base de datos de identidades).
- Procesamiento de imágenes en formato estándar mediante ONNX Runtime u otros runtimes compatibles con ONNX.
- Ejecución en CPU y GPU sin necesidad de frameworks pesados de deep learning, al distribuirse en ONNX.
- No soporta generación de texto, tool calling, agentes, razonamiento multilingüe ni capacidades de audio o vídeo más allá del procesamiento fotograma a fotograma.

## Casos de uso

- **Control de acceso en aplicaciones de escritorio**: el modelo permite verificar la identidad de un usuario comparando su embedding facial con el almacenado, con huella de memoria reducida (repo de 0,1 GB) y ejecución en CPU mediante ONNX Runtime, adecuado para portátiles sin GPU dedicada.
- **Organización de fototecas personales**: agrupar fotografías por persona extrayendo embeddings y aplicando clustering (por ejemplo, DBSCAN o similitud coseno), una tarea para la que `buffalo_s` es suficiente por su equilibrio entre precisión y velocidad.
- **Verificación de identidad en formularios o KYC ligero**: comparar la selfie del usuario con la foto de un documento de identidad en un flujo de onboarding, siempre que el uso cumpla con la licencia no comercial (en caso contrario, sería necesario un modelo con licencia permisiva).
- **Etiquetado automático en herramientas de gestión de medios**: detectar caras en catálogos de imágenes y asignar etiquetas de persona para búsqueda posterior, integrando el ONNX en un pipeline de procesamiento por lotes.
- **Prototipos de investigación en reconocimiento facial**: servir como línea base rápida para experimentos de verificación o comparación de algoritmos de matching, dado que InsightFace es una referencia habitual en la literatura.
- **Aplicaciones de asistencia para personas con discapacidad visual**: reconocer personas conocidas en tiempo real desde una cámara, ejecutando el modelo en dispositivos de bajo consumo gracias a la variante small.
- **Anonimización selectiva de imágenes**: detectar rostros para aplicar desenfoque automático antes de publicar contenido, usando el detector incluido en el pipeline de InsightFace.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de precisión (por ejemplo, LFW, IJB-C o MegaFace) ni comparativas con otras variantes de Buffalo.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada; por el tamaño del repositorio (0,1 GB) y la naturaleza de la variante small, es esperable que requiera menos de 1 GB de memoria, aunque no se confirma con datos oficiales.
- **GPU recomendadas**: no disponible. Al distribuirse en ONNX, puede ejecutarse con ONNX Runtime en GPUs NVIDIA (CUDA), DirectML en Windows o CoreML en Apple Silicon, sin requisitos documentados.
- **¿Cabe en consumer GPU?**: previsiblemente sí, dado el tamaño reducido, aunque no hay datos oficiales que lo confirmen.
- **Opciones de despliegue**: ONNX Runtime (CPU/GPU), y en general cualquier runtime compatible con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a modelos de visión de este tipo.
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|
| `frameleaf/buffalo_s` | Reconocimiento facial (ONNX) | 0,1 GB (repo) | InsightFace zoo (no comercial) | Hugging Face |
| InsightFace `buffalo_l` | Reconocimiento facial | Mayor que `buffalo_s` | InsightFace zoo (no comercial) | InsightFace model zoo |
| InsightFace `buffalo_m` | Reconocimiento facial | Intermedio | InsightFace zoo (no comercial) | InsightFace model zoo |
| ArcFace (implementaciones varias) | Reconocimiento facial | Variable | Varía según implementación | Repositorios públicos |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a tamaño y licencia. Las variantes `buffalo_l` y `buffalo_m` de InsightFace son las alternativas naturales dentro de la misma familia, con mayor precisión a costa de más cómputo.

## Limitaciones y advertencias

- **Licencia restrictiva**: la licencia del zoo de modelos de InsightFace limita el uso a investigación no comercial; cualquier uso comercial requiere permisos adicionales o un modelo alternativo con licencia permisiva.
- **Riesgo de sesgo**: los modelos de reconocimiento facial entrenados con datasets convencionales presentan sesgos conocidos de precisión según género, edad y tono de piel; no se documentan evaluaciones de sesgo en este repositorio.
- **Alucinación**: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la verificación de identidad, con implicaciones de seguridad si se usa como único factor de autenticación.
- **Privacidad y regulación**: el tratamiento de datos biométricos faciales está sujeto a normativas como el RGPD; su uso en producción exige base legal, consentimiento y medidas de seguridad adecuadas.
- **Documentación escasa**: el repositorio no incluye model card técnica con parámetros, métricas ni instrucciones de uso; el pipeline de Hugging Face no está disponible, por lo que la integración debe hacerse manualmente con ONNX Runtime.
- **Variante small**: al ser la versión compacta de la familia Buffalo, su precisión será inferior a la de `buffalo_l` o `buffalo_m` en escenarios difíciles (iluminación adversa, oclusiones, ángulos extremos).
- **Sin soporte multilingüe ni de texto**: no es un modelo de lenguaje; cualquier expectativa de generación de texto o razonamiento no aplica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/frameleaf/buffalo_s
- Aplicación Frameleaf (mencionada en la model card): https://frameleaf.app
- InsightFace (proyecto original y model zoo): https://github.com/deepinsight/insightface
