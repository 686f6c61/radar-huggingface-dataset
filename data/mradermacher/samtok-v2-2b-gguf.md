# mradermacher/SAMTok-v2-2B-GGUF

## Resumen

SAMTok-v2-2B es un modelo multimodal vision-language desarrollado por MSALabPKU (Universidad de Pekín) y cuantizado a formato GGUF por mradermacher. Está especializado en tareas de segmentación de imagen, segmentación referida (referring segmentation), captioning denso con anclaje visual (dense-grounded captioning) y captioning por regiones, además de admitir indicaciones visuales (visual prompts). Con 2.406.174.528 parámetros, se posiciona como una alternativa compacta para pipelines de visión por computador que requieren comprensión semántica de regiones de imagen junto con generación de texto.

La relevancia de esta ficha radica en que la versión GGUF permite ejecutar un modelo multimodal de 2B parámetros en hardware de consumo mediante llama.cpp y herramientas compatibles, algo que el modelo original en transformers requiere más recursos para mover. El modelo base (MSALabPKU/SAMTok-v2-2B) se entrenó sobre los datasets DenseWorld-v2 y Honey-Data-1M, y soporta inglés, chino y otros idiomas.

Esta cuantización está publicada bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en productos. El repositorio ocupa 23,7 GB e incluye múltiples niveles de cuantización, desde Q2_K (1,3 GB) hasta f16 (4,9 GB), más los suplementos multimodales mmproj en Q8_0 y f16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language multimodal (transformer; detalles internos no disponibles) |
| Parametros totales | 2.406.174.528 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (modelo base original en transformers/safetensors) |

## Arquitectura y entrenamiento

SAMTok-v2-2B es un modelo multimodal vision-language que combina un codificador visual con un modelo de lenguaje para realizar tareas de segmentación y captioning anclado. La información disponible no detalla la arquitectura interna exacta (tipo de vision encoder, mecanismo de fusión, número de capas o dimensión oculta), por lo que esos datos deben considerarse no disponibles. El modelo está diseñado específicamente para producir tokens o representaciones que permiten segmentación de imagen y captioning denso con anclaje a regiones, lo que sugiere un diseño orientado a la alineación entre regiones visuales y texto.

El entrenamiento se realizó sobre los datasets DenseWorld-v2 (MSALabPKU) y Honey-Data-1M (Open-Bee), orientados a captioning denso y datos multimodales a gran escala. No se especifica en la información proporcionada el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La cuantización GGUF fue realizada por mradermacher con versión de quantize_version 2, output_tensor_quantised 1 y convert_type hf, generando cuantizaciones estáticas (no se han publicado cuantizaciones con imatrix/weighted por el autor de la cuantización).

## Capacidades

- Segmentación de imagen (image segmentation) a partir de indicaciones textuales o visuales.
- Segmentación referida (referring segmentation): localizar y segmentar objetos descritos en lenguaje natural.
- Captioning denso con anclaje (dense-grounded captioning): generar descripciones detalladas vinculadas a regiones de la imagen.
- Captioning por regiones (region-captioning): describir regiones específicas de una imagen.
- Soporte de indicaciones visuales (visual prompts) para guiar la segmentación o el captioning.
- Comprensión multimodal vision-language en inglés, chino y otros idiomas (multilingual).
- Generación de texto conversacional en el contexto de tareas visuales.
- No se dispone de información sobre soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio u otras capacidades especiales.

## Casos de uso

- Anotación automática de datasets de visión: el modelo puede generar captioning denso y segmentaciones para etiquetar imágenes a escala, reduciendo el esfuerzo manual en la construcción de datasets de entrenamiento.
- Segmentación referida en herramientas de edición de imagen: un usuario describe un objeto ("el coche rojo a la izquierda") y el modelo devuelve la máscara de segmentación correspondiente, integrándose en editores o pipelines de retoque.
- Generación de descripciones accesibles: producir descripciones detalladas de regiones de una imagen para sistemas de accesibilidad o alt-text automático en plataformas web.
- Análisis de imágenes médicas o industriales asistido: segmentar y describir regiones de interés en imágenes técnicas, siempre con supervisión humana dada la naturaleza crítica del dominio.
- Moderación y análisis de contenido visual: identificar y describir regiones concretas de imágenes para clasificación o revisión de contenido en plataformas.
- Integración en pipelines de visión por computador con llama.cpp: al estar en GGUF, puede desplegarse en entornos con recursos limitados para tareas de segmentación y captioning en tiempo casi real.
- Preprocesamiento para sistemas RAG multimodales: generar descripciones ancladas a regiones que luego se indexan junto con las imágenes para búsqueda semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB (Q2_K) hasta 2,7 GB (Q8_0) para los pesos del modelo, más 0,5-0,8 GB para el suplemento mmproj; la f16 requiere unos 4,9 GB más el mmproj.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M o Q5_K_M con el mmproj; para f16 se recomienda 8 GB o más. GPU de datacenter (A100, H100) no son necesarias para este tamaño, aunque pueden usarse para mayor throughput.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4090, entre otras, usando cuantizaciones Q4_K_M o superiores.
- Opciones de despliegue: llama.cpp y frontends compatibles con GGUF (por ejemplo, Ollama o LM Studio, siempre que soporten modelos multimodales con mmproj); el modelo base puede ejecutarse con transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware, la cuantización y la resolución de imagen de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Formato |
|---|---|---|---|---|---|
| SAMTok-v2-2B (esta ficha) | 2,4B | no disponible | Segmentación referida y captioning denso | Apache 2.0 | GGUF, safetensors |
| SAM 2 (Meta) | no disponible en la información | no disponible | Segmentación de imagen y vídeo | Apache 2.0 | safetensors |
| Florence-2 (Microsoft) | ~0,23B-0,77B | no disponible | Vision-language unificada (detección, captioning, segmentación) | MIT | safetensors |
| Qwen2-VL-2B | ~2B | no disponible | Vision-language general | Apache 2.0 | safetensors, GGUF |

Nota: los datos de los modelos comparativos no provienen de la información proporcionada en esta ficha y pueden requerir verificación; se incluyen como referencia de categoría.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo; como todo modelo entrenado con datos web, es probable que herede sesgos presentes en los datasets DenseWorld-v2 y Honey-Data-1M.
- Riesgo de alucinación en la generación de captions: las descripciones pueden incluir objetos o atributos no presentes en la imagen, especialmente en regiones ambiguas o de baja resolución.
- La longitud de contexto no está documentada, lo que limita la planificación de despliegues con entradas largas o múltiples imágenes.
- El soporte idiomático declarado es inglés, chino y multilingüe, pero no se especifica el nivel de calidad en castellano; conviene validar el rendimiento en español antes de usarlo en producción.
- Aunque la licencia es Apache 2.0, deben revisarse las licencias de los datasets de entrenamiento y del modelo base para confirmar el uso comercial sin restricciones adicionales.
- Las cuantizaciones estáticas de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad de segmentación y captioning; se recomienda Q4_K_M o superior para producción.
- No se han publicado cuantizaciones con imatrix/weighted por el autor de la cuantización, lo que puede afectar la calidad relativa frente a otras alternativas cuantizadas.
- El modelo está especializado en tareas visuales concretas; no debe asumirse un rendimiento generalista en razonamiento textual o código.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SAMTok-v2-2B-GGUF
- Modelo base: https://huggingface.co/MSALabPKU/SAMTok-v2-2B
- Página de descargas del cuantizador: https://hf.tst.eu/model#SAMTok-v2-2B-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de comparación de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset DenseWorld-v2: https://huggingface.co/datasets/MSALabPKU/DenseWorld-v2
- Dataset Honey-Data-1M: https://huggingface.co/datasets/Open-Bee/Honey-Data-1M
