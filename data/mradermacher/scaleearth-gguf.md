# mradermacher/ScaleEarth-GGUF

## Resumen

ScaleEarth es un modelo de visión-lenguaje (VQA) especializado en teledetección y observación de la Tierra, desarrollado originalmente por ForeverBlue. Esta ficha corresponde a la versión cuantizada en formato GGUF publicada por mradermacher, que facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles. El modelo se construye sobre la arquitectura Qwen3-VL, según indican las etiquetas de la model card, con aproximadamente 8.190 millones de parámetros totales.

El problema que resuelve es la interpretación automatizada de imágenes satelitales y aéreas mediante lenguaje natural: responder preguntas sobre contenido visual geoespacial, describir escenas y asistir en tareas de análisis territorial. Su relevancia radica en la combinación de un modelo multimodal de base consolidada (Qwen3-VL) con un ajuste específico para el dominio de observación de la Tierra, disponible además en cuantizaciones que van desde 3,4 GB (Q2_K) hasta 16,5 GB (f16).

La versión GGUF incluye un proyector multimodal (mmproj) separado en dos precisiones (Q8_0 y f16), lo que permite ejecutar el modelo con entrada de imagen en llama.cpp. El repositorio ocupa 75,3 GB en total al alojar todas las variantes de cuantización. La licencia es MIT, lo que facilita su uso comercial y su integración en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3-VL (vision-lenguaje) |
| Parametros totales | 8.190.735.360 (~8,19 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base ForeverBlue/ScaleEarth emplea una arquitectura multimodal de tipo vision-lenguaje construida sobre Qwen3-VL, según las etiquetas declaradas en la model card. Esto implica un codificador visual que proyecta las imágenes a un espacio de embeddings que el modelo de lenguaje procesa junto con el texto, permitiendo preguntas y respuestas sobre contenido visual. El número de parámetros totales reportado en safetensors es de 8.190.735.360.

No se dispone de información detallada sobre el volumen de datos de entrenamiento, la composición del dataset de teledetección utilizado para el ajuste, ni sobre si se aplicaron técnicas de RLHF o DPO. La model card del repositorio GGUF es una ficha de cuantización estática generada por mradermacher y no incluye detalles del entrenamiento original. Tampoco se documentan innovaciones técnicas específicas más allá de las inherentes a la familia Qwen3-VL. Las cuantizaciones publicadas son estáticas (no ponderadas por imatrix), según indica el propio autor.

## Capacidades

- Generación de texto y razonamiento multimodal: responde preguntas en lenguaje natural sobre imágenes, incluyendo imágenes satelitales y aéreas.
- Visual question answering (VQA) especializado en teledetección y observación de la Tierra.
- Descripción de escenas geoespaciales y análisis de contenido visual territorial.
- Procesamiento de entrada de imagen mediante el proyector multimodal (mmproj) en llama.cpp.
- Conversación multi-turno (etiqueta conversational en Hugging Face).
- Capacidades heredadas de Qwen3-VL en cuanto a comprensión visual general, aunque el ajuste está orientado al dominio de observación de la Tierra.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Análisis de imágenes satelitales en pipelines de monitorización ambiental: el modelo puede recibir una imagen y responder preguntas sobre cobertura vegetal, cuerpos de agua o cambios en el uso del suelo, integrándose en flujos automatizados de teledetección.
- Asistencia a analistas GIS: un analista carga una captura aérea y formula preguntas en lenguaje natural para obtener descripciones rápidas antes de un análisis manual más profundo.
- Generación de metadatos descriptivos para catálogos de imágenes: el modelo produce descripciones textuales de escenas que pueden indexarse en bases de datos de imágenes geoespaciales.
- Educación y divulgación en ciencias de la Tierra: responder preguntas sobre imágenes de satélite en entornos de aprendizaje, con despliegue local gracias a las cuantizaciones pequeñas (Q4_K_S de 4,9 GB).
- Prototipado rápido en investigación: investigadores que necesitan evaluar un VQA de teledetección en local pueden usar la cuantización Q8_0 (8,8 GB) en una GPU de consumo sin infraestructura de servidor.
- Verificación visual en campo: con despliegue en estaciones de trabajo con GPU consumer, el modelo puede asistir en la interpretación de imágenes capturadas por drones o satélites en entornos con conectividad limitada.
- Integración en aplicaciones de escritorio: al estar en GGUF, puede embeberse en herramientas locales mediante llama.cpp u Ollama para consultas offline sobre imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (sin contar el proyector multimodal, que añade 0,9-1,3 GB):
  - Q2_K: ~3,4 GB de pesos, en torno a 4-5 GB de VRAM con overhead.
  - Q4_K_S / Q4_K_M: ~4,9-5,1 GB de pesos, en torno a 6-7 GB de VRAM.
  - Q5_K_M: ~6,0 GB de pesos, en torno a 7-8 GB de VRAM.
  - Q8_0: ~8,8 GB de pesos, en torno a 10-11 GB de VRAM.
  - f16: ~16,5 GB de pesos, en torno a 18-20 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4-Q5; RTX 4090 (24 GB) para Q8_0 y f16; A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, desde Q4_K_S en adelante en GPUs con 8 GB o más; Q8_0 requiere 12-16 GB.
- Opciones de despliegue: llama.cpp (soporte nativo de GGUF y mmproj), Ollama, y servidores compatibles con llama.cpp. vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| ScaleEarth (esta ficha) | ~8,19 B | no disponible | Teledetección / VQA | MIT | GGUF, safetensors |
| Qwen3-VL (modelo base de referencia) | no disponible | no disponible | VQA general | no disponible | safetensors |
| Otros VQA de teledetección | no disponible | no disponible | Teledetección | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- El modelo está entrenado y etiquetado únicamente para inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje: puede generar descripciones plausibles pero incorrectas de imágenes, especialmente en escenas ambiguas o de baja resolución.
- No se documentan sesgos específicos del dataset de entrenamiento; al ser un modelo de observación de la Tierra, puede heredar sesgos geográficos (sobrerrepresentación de ciertas regiones).
- La model card no detalla la longitud de contexto soportada, lo que limita la planificación de despliegues con ventanas largas.
- Las cuantizaciones estáticas (no imatrix) pueden degradar la calidad en los niveles más bajos (Q2_K, Q3_K_S) en comparación con cuantizaciones ponderadas.
- El proyector multimodal (mmproj) debe descargarse por separado; sin él, el modelo no procesa imágenes.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base ForeverBlue/ScaleEarth y de Qwen3-VL por si imponen restricciones adicionales.
- El repositorio tiene 75,3 GB; la descarga de todas las variantes no es necesaria, pero conviene seleccionar la cuantización adecuada al hardware.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ScaleEarth-GGUF
- Modelo base: https://huggingface.co/ForeverBlue/ScaleEarth
- Página de descargas del autor: https://hf.tst.eu/model#ScaleEarth-GGUF
- Paper referenciado (arXiv): https://arxiv.org/abs/2605.07562
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
