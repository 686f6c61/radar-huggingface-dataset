# mradermacher/LOGOSv1.5-Base-i1-GGUF

## Resumen

LOGOSv1.5-Base-i1-GGUF es la versión cuantizada en formato GGUF, generada por mradermacher, del modelo LOGOSv1.5-Base de LOGOS-Hub. Se trata de un modelo de lenguaje científico de 34.660.610.688 parámetros (aproximadamente 34,7 mil millones), de arquitectura mixta de expertos (MoE), autorregresivo y especializado en dominios científicos: ADN, ARN, proteínas, anticuerpos, moléculas, retrosíntesis y ciencia de materiales. El repositorio base pertenece a LOGOS-Hub y la cuantización lleva la firma técnica de mradermacher, conocida por sus cuantizaciones con imatrix.

La relevancia de esta publicación radica en que permite ejecutar un modelo científico de gran tamaño en hardware de consumo o en infraestructura modestamente equipada gracias a más de veinte niveles de cuantización disponibles, desde IQ1_S (7,7 GB) hasta Q6_K (28,6 GB). La cuantización con imatrix (método i1) busca preservar la calidad del modelo original reduciendo el tamaño de los pesos, lo que facilita su despliegue local con llama.cpp u Ollama.

La licencia CC-BY-4.0 y el soporte exclusivo del inglés condicionan su uso: es permeable a uso comercial con atribución, pero no cubre otros idiomas. La fecha de creación (24 de diciembre de 2026) indica que es una publicación muy reciente, con 27.742 descargas registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), autorregresiva, basada en transformers |
| Parametros totales | 34.660.610.688 (aproximadamente 34,7 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (imatrix i1); también existe versión estática GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en transformers/safetensors |
| Tamaño del repo | 372,1 GB |
| Modelo base | LOGOS-Hub/LOGOSv1.5-Base |

## Arquitectura y entrenamiento

La arquitectura indicada en los metadatos es una mezcla de expertos (MoE) autorregresiva, implementada dentro de la librería transformers. El número de parámetros activos por token no está disponible en la información proporcionada, aunque el total de parámetros (34,7 mil millones) y la etiqueta `mixture-of-experts` confirman esta topología. El modelo está optimizado para tareas de razonamiento científico y modelado de secuencias biológicas y químicas (ADN, ARN, proteínas, anticuerpos, moléculas, retrosíntesis y materiales).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card original del modelo base (LOGOS-Hub/LOGOSv1.5-Base) no se ha proporcionado en esta consulta, por lo que los detalles de innovaciones técnicas como decodificación especulativa o atención lineal no están disponibles. La cuantización i1 con imatrix es la única innovación documentada a nivel de ficha, orientada a mantener la calidad perceptual del modelo original en tamaños reducidos.

## Capacidades

- Generación de texto y razonamiento científico en dominios de biología molecular, química y ciencia de materiales.
- Modelado y generación de secuencias biomoleculares: ADN, ARN, proteínas, anticuerpos y moléculas pequeñas.
- Tareas de retrosíntesis química y razonamiento sobre materiales.
- Soporte de tool calling / function calling: no disponible (no se documenta en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés (idioma único declarado).
- Capacidades especiales: etiquetas de razonamiento (según la tag `conversational` y el formato base del modelo, no se detalla el modo de pensamiento; los archivos mmproj de visión, si existieran, se alojan en el repositorio estático, según indica la model card).

## Casos de uso

- Búsqueda y diseño de anticuerpos: el modelo puede generar y completar secuencias de anticuerpos con razonamiento asociado, útil en pipelines de triaje in silico antes de la validación experimental.
- Predicción de retrosíntesis: dado un producto objetivo, el modelo puede proponer rutas de síntesis y discutir intermedios, integrándose en herramientas de química computacional.
- Generación de secuencias de proteínas con condicionamiento funcional: adecuado para tareas de diseño de proteínas donde se necesita coherencia entre secuencia y función descrita en texto.
- Análisis de materiales: soporte a consultas de propiedades y estructura de materiales en un asistente de investigación, con salida textual y estructuración en JSON.
- Asistente de investigación científica: el modelo puede responder preguntas técnicas de biología y química con razonamiento encadenado, aunque siempre con verificación humana dada la ausencia de benchmarks publicados.
- Prototipado local en laboratorio: gracias a las cuantizaciones de 7,7 GB a 28,6 GB, un grupo de investigación puede ejecutar el modelo en una estación con GPU de consumo y hacer consultas privadas sin depender de APIs en la nube.
- Preprocesado y anotación de datasets biomédicos: extracción de entidades y generación de descripciones de secuencias para conjuntos de datos no públicamente visibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8 GB (IQ1_S, 7,7 GB) y 30 GB (Q6_K, 28,6 GB) de memoria, dependiendo de la cuantización. Para IQ3_M (15,6 GB) y Q4_K_M (21,3 GB) se recomienda reservar entre 16 y 24 GB de VRAM.
- GPU recomendadas: A100 40/80 GB o H100 para Q5_K_S y superiores; RTX 4090 (24 GB) para Q4_K_M o inferiores; RTX 3090/4080 (16 GB) para IQ3_M o Q3_K_L; GPUs de 8-12 GB solo con cuantizaciones IQ1/IQ2.
- Cabe en GPU de consumo: sí, en cuantizaciones IQ1 a IQ3 en GPUs de 8-16 GB; las cuantizaciones Q4-Q6 requieren 20-30 GB y caben en RTX 4090 o RTX 5090.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF; el modelo base en transformers permite vLLM o TGI si se dispone de hardware con 70 GB+ de VRAM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos directamente comparables en la información proporcionada (no se ofrecen resultados de benchmarks ni alternativas de referencia). Como referencia estructural, se trata de un MoE de aproximadamente 34,7 mil millones de parámetros, de licencia CC-BY-4.0 y solo en inglés, lo que lo sitúa en la categoría de modelos científicos de tamaño medio-grande.

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| LOGOSv1.5-Base-i1-GGUF | 34,7B (MoE) | no disponible | CC-BY-4.0 | Inglés | GGUF en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo inglés: no hay soporte declarado para otros idiomas, por lo que las consultas en castellano pueden degradar la calidad.
- Ausencia de benchmarks oficiales: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones específicas de biología o química; cualquier uso en producción debe ir precedido de evaluación propia.
- Riesgo de alucinación: al tratarse de un modelo científico, puede generar secuencias plausibles pero incorrectas (por ejemplo, secuencias de proteínas o rutas de síntesis inválidas). Requiere validación experimental o con herramientas externas.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario conservar la atribución a LOGOS-Hub y a mradermacher.
- Cuantizaciones IQ1/IQ2: la propia model card advierte de calidad baja ("for the desperate", "mostly desperate", "very low quality"); no se recomiendan para uso científico serio.
- Tamaño del repositorio (372,1 GB): descargar el conjunto completo no es práctico; conviene seleccionar un único archivo GGUF.
- Los archivos mmproj para visión, si existen, están en el repositorio estático, no en este repositorio i1.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/LOGOSv1.5-Base-i1-GGUF
- Modelo base: https://huggingface.co/LOGOS-Hub/LOGOSv1.5-Base
- Repositorio estático de cuantizaciones: https://huggingface.co/mradermacher/LOGOSv1.5-Base-GGUF
- Página de vista conveniente: https://hf.tst.eu/model#LOGOSv1.5-Base-i1-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de tipos de cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica de perplejidad de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
