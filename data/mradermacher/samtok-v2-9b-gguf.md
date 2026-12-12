# mradermacher/SAMTok-v2-9B-GGUF

## Resumen

SAMTok-v2-9B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal SAMTok-v2-9B, desarrollado originalmente por el laboratorio MSALabPKU y cuantizado por mradermacher. Se trata de un modelo visión-lenguaje especializado en tareas de segmentación de imágenes, segmentación referida (referring segmentation), subtitulado denso con anclaje visual (dense-grounded captioning) y subtitulado de regiones, con capacidad para aceptar indicaciones visuales (visual prompts). El modelo resuelve la necesidad de ejecutar localmente tareas de segmentación y descripción visual guiadas por lenguaje natural, algo que habitualmente requiere infraestructura en la nube.

Con 8.985.383.424 parámetros (aproximadamente 9B), el modelo se distribuye en múltiples niveles de cuantización que van desde Q2_K (4,1 GB) hasta f16 (18,1 GB), lo que permite desplegarlo en hardware de consumo. La versión GGUF incluye además ficheros mmproj (proyector multimodal) en Q8_0 y f16, necesarios para el procesamiento de imágenes. Está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial.

La relevancia actual del modelo radica en su combinación de tareas de segmentación y captioning en un único modelo de ~9B parámetros ejecutable localmente mediante llama.cpp u otras herramientas compatibles con GGUF, con soporte declarado para inglés, chino y multilingüe. Está entrenado sobre los datasets DenseWorld-v2 y Honey-Data-1M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language multimodal (transformers); detalles internos no disponibles |
| Parametros totales | 8.985.383.424 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base SAMTok-v2-9B es un modelo visión-lenguaje de ~9B parámetros orientado a tareas de segmentación y captioning con anclaje visual. La información disponible no detalla la arquitectura interna (tipo de transformer, mecanismo de atención, codificador visual empleado ni configuración de capas). La versión aquí descrita es una cuantización estática del modelo base realizada por mradermacher, que conserva la arquitectura original y solo modifica la precisión de los pesos.

Según la model card, el entrenamiento del modelo base empleó los datasets MSALabPKU/DenseWorld-v2 y Open-Bee/Honey-Data-1M. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La cuantización incluye un proyector multimodal (mmproj) separado, imprescindible para procesar imágenes en llama.cpp.

## Capacidades

- Segmentación de imágenes a partir de indicaciones textuales o visuales.
- Segmentación referida (referring segmentation): localizar y segmentar objetos descritos en lenguaje natural.
- Subtitulado denso con anclaje visual (dense-grounded captioning): generar descripciones detalladas vinculadas a regiones de la imagen.
- Subtitulado de regiones (region-captioning): describir áreas concretas de una imagen.
- Soporte de indicaciones visuales (visual prompts) para guiar la segmentación.
- Procesamiento multimodal imagen-texto mediante el proyector mmproj incluido.
- Capacidades multilingües declaradas: inglés, chino y multilingüe.
- Naturaleza conversacional según las etiquetas del repositorio.

## Casos de uso

- Anotación automática de datasets de visión: el modelo puede generar máscaras de segmentación y subtítulos densos anclados para acelerar el etiquetado de imágenes en pipelines de investigación, reduciendo el trabajo manual.
- Segmentación referida en herramientas de edición de imagen: un usuario describe un objeto ("el coche rojo a la izquierda") y el modelo devuelve la región segmentada, integrándose en aplicaciones de retoque o recorte asistido.
- Descripción de regiones para accesibilidad: generar descripciones detalladas de zonas concretas de una imagen para lectores de pantalla o sistemas de asistencia visual.
- Análisis de imágenes médicas o industriales asistido: segmentación guiada por lenguaje natural de regiones de interés en flujos de inspección, siempre con supervisión humana.
- Procesamiento local en el borde: gracias a las cuantizaciones Q4_K_M (5,8 GB) y Q5_K_M (6,6 GB), puede ejecutarse en estaciones de trabajo con GPU de consumo para tareas de segmentación sin enviar imágenes a la nube.
- Enriquecimiento de catálogos de comercio electrónico: generar descripciones de regiones de producto y segmentar objetos para fondos transparentes o fichas de producto automatizadas.
- Investigación en visión-lenguaje: servir como modelo de referencia cuantizado para reproducir experimentos de segmentación referida en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo principal): Q2_K ~4,1 GB; Q4_K_M ~5,8 GB; Q5_K_M ~6,6 GB; Q6_K ~7,5 GB; Q8_0 ~9,7 GB; f16 ~18,1 GB.
- Hay que sumar el proyector multimodal: mmproj-Q8_0 ~0,7 GB o mmproj-f16 ~1,0 GB.
- GPU recomendadas: para Q4_K_M o Q5_K_M, una RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB es suficiente; para Q8_0 se recomienda RTX 4090 (24 GB) o A100/H100 en entornos de servidor; f16 requiere al menos 24 GB y es más adecuado para A100/H100.
- Cabe en GPU de consumo: sí, en cuantizaciones Q2_K a Q6_K con GPUs de 8-12 GB; Q8_0 requiere 12-16 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, así como servidores compatibles con GGUF; el modelo base puede servirse con transformers/vLLM en formato safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Formato |
|---|---|---|---|---|---|
| SAMTok-v2-9B-GGUF | ~9B | no disponible | Segmentación referida y captioning anclado | Apache 2.0 | GGUF |
| SAMTok-v2-9B (base) | ~9B | no disponible | Segmentación referida y captioning anclado | Apache 2.0 | safetensors |
| Alternativas de segmentación referida de propósito general | no disponible | no disponible | Segmentación | no disponible | no disponible |

No se dispone de información sobre modelos comparables directos en la documentación proporcionada; la comparativa se limita al modelo base frente a su versión cuantizada.

## Limitaciones y advertencias

- No se documentan evaluaciones de sesgo; al entrenarse con datasets no descritos en detalle, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación en las tareas de captioning: las descripciones generadas pueden incluir objetos o atributos no presentes en la imagen.
- La longitud de contexto no está documentada, lo que impide planificar con precisión conversaciones multi-turno largas.
- El soporte idiomático declarado (en, zh, multilingual) no especifica el nivel de calidad en castellano; conviene validarlo antes de usarlo en producción en español.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad; para tareas de segmentación precisa se recomienda Q5_K_M o superior.
- Es imprescindible cargar el fichero mmproj junto con los pesos para que el procesamiento de imágenes funcione.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias de los datasets de entrenamiento originales.
- No se ofrecen garantías de precisión en dominios especializados (médico, industrial); se recomienda supervisión humana.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/SAMTok-v2-9B-GGUF
- Modelo base: https://huggingface.co/MSALabPKU/SAMTok-v2-9B
- Página de descargas del cuantizador: https://hf.tst.eu/model#SAMTok-v2-9B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Dataset DenseWorld-v2: https://huggingface.co/datasets/MSALabPKU/DenseWorld-v2
- Dataset Honey-Data-1M: https://huggingface.co/datasets/Open-Bee/Honey-Data-1M
