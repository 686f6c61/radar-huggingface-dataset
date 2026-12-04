# mradermacher/Disease_Detection-GGUF

## Resumen

Disease_Detection-GGUF es una cuantización en formato GGUF del modelo dz-osamu/Disease_Detection, publicada por mradermacher, un conocido creador de cuantizaciones estáticas para la comunidad de llama.cpp. El modelo base es un transformer de aproximadamente 1.777 millones de parámetros (1,78 mil millones), orientado a tareas conversacionales y etiquetado para detección de enfermedades, aunque la model card original no documenta la naturaleza exacta de la tarea ni el dataset de entrenamiento. El repositorio proporciona únicamente los pesos cuantizados y un suplemento multimodal (mmproj-fp16), lo que sugiere que el modelo base podría aceptar entradas de imagen, si bien no se detalla la arquitectura de visión.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo de 1,78 mil millones de parámetros en hardware de consumo gracias a cuantizaciones que van desde 0,9 GB (Q2_K) hasta 3,7 GB (f16); por otro, ejemplifica el flujo habitual de la comunidad open source, donde un tercero (mradermacher) publica versiones GGUF de un modelo base (dz-osamu) sin que exista documentación técnica exhaustiva del modelo original. Esto implica que muchos datos clave —licencia, contexto, composición del dataset, benchmarks— no están disponibles y deben tratarse con cautela antes de un uso en producción.

El modelo está etiquetado con el idioma inglés y la librería transformers, y es compatible con endpoints. Su tamaño contenido lo hace apto para prototipado rápido, despliegue en entornos con recursos limitados y experimentación con pipelines multimodales, pero la ausencia de información sobre el entrenamiento y de resultados de evaluación limita seriamente su uso en aplicaciones clínicas o de alto riesgo sin una validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; el modelo base no documenta la arquitectura exacta) |
| Parametros totales | 1.777.088.000 (1,78 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-fp16 (suplemento multimodal) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |
| Tamano del repo | 17,5 GB |
| Libreria | transformers |
| Pipeline | no disponible |
| Modelo base | dz-osamu/Disease_Detection |
| Cuantizador | mradermacher |
| Descargas | 105 |
| Fecha de creacion | 2025-03-26 |
| Ultima actualizacion | 2026-12-04 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base dz-osamu/Disease_Detection más allá de que se trata de un transformer de 1,78 mil millones de parámetros. La model card del repositorio GGUF no incluye detalles sobre el número de capas, dimensión de los embeddings, mecanismo de atención ni tipo de tokenizador. Tampoco se documenta si el modelo emplea técnicas como atención lineal, decodificación especulativa o mezcla de expertos; el recuento de parámetros y la ausencia de la etiqueta MoE sugieren una arquitectura densa convencional.

Respecto al entrenamiento, no hay información sobre el número de tokens utilizados, la composición del dataset, la existencia de fases de RLHF o DPO, ni el proceso de alineación. El nombre del modelo ("Disease_Detection") sugiere un ajuste orientado a la identificación de enfermedades, probablemente mediante instrucciones o conversaciones, pero no se especifica si se trata de un modelo afinado sobre un base generalista o entrenado desde cero. La presencia de un archivo mmproj-fp16 en el repositorio indica que el modelo base incorpora alguna capacidad multimodal (posiblemente visión), aunque no se detalla qué codificador visual utiliza ni cómo se integra con el transformer de lenguaje. El cuantizador indica que las cuantizaciones son estáticas y que no hay versiones con imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como "conversational" y orientado a diálogo multi-turno.
- Detección de enfermedades: el nombre y el ajuste del modelo base apuntan a tareas de clasificación o identificación de patologías a partir de texto, aunque no se especifica el formato exacto de entrada/salida.
- Procesamiento multimodal: la presencia del archivo mmproj-fp16 sugiere soporte para entradas de imagen, probablemente en el contexto de análisis de imágenes médicas o documentos clínicos, si bien no se detalla la naturaleza de esta capacidad.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo de razonamiento explícito (thinking mode): no disponible.
- Capacidades de código o matemáticas: no documentadas.

## Casos de uso

- Prototipado de asistentes clínicos en inglés: el modelo puede emplearse para generar respuestas conversacionales en un contexto de triaje o información sanitaria, aprovechando su tamaño reducido para iterar rápidamente en local antes de escalar a modelos mayores.
- Clasificación preliminar de síntomas en texto: dado el nombre del modelo, puede usarse para etiquetar descripciones de síntomas y sugerir posibles enfermedades, siempre como herramienta de apoyo y nunca como sustituto del diagnóstico médico.
- Análisis de documentos clínicos con componente visual: gracias al suplemento mmproj-fp16, es posible experimentar con pipelines que combinen texto e imagen (por ejemplo, informes escaneados) en entornos de investigación.
- Despliegue en dispositivos con recursos limitados: las cuantizaciones Q4_K_S y Q4_K_M (1,2 GB) permiten ejecutar el modelo en portátiles o mini-PC sin GPU dedicada, útil para demos y pruebas de concepto.
- Generación de datos sintéticos para aumento de datasets médicos: el modelo puede producir descripciones de casos clínicos en inglés que sirvan para aumentar corpus de entrenamiento, con revisión humana posterior.
- Educación y formación sanitaria: puede integrarse en chatbots educativos que expliquen conceptos básicos de enfermedades en inglés, con un alcance limitado y siempre bajo supervisión.
- Investigación en cuantización: el repositorio ofrece 12 variantes de cuantización, lo que permite estudiar el impacto de la compresión en la calidad de las respuestas de un modelo de 1,78B en tareas de dominio sanitario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~0,9 GB
  - Q3_K_S / Q3_K_M: ~1,0 GB
  - Q3_K_L / IQ4_XS: ~1,1 GB
  - Q4_K_S / Q4_K_M: ~1,2 GB
  - Q5_K_S / Q5_K_M: ~1,4 GB
  - Q6_K: ~1,6 GB
  - Q8_0: ~2,0 GB
  - f16: ~3,7 GB
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM puede ejecutar las cuantizaciones Q4; una RTX 3060 (12 GB) o superior permite ejecutar f16 con contexto amplio. Para despliegues en servidor, una A100 o H100 no aportan ventaja significativa dado el tamaño del modelo, salvo por el mayor ancho de banda de memoria.
- Cabe en GPU consumer: sí, en todas las cuantizaciones; incluso en iGPU y CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con PyTorch.
- Latencia y throughput estimados: no disponibles; para un modelo de 1,78B en Q4_K_M sobre una RTX 4090 se puede esperar un throughput del orden de decenas a cientos de tokens por segundo, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Disease_Detection-GGUF (este) | 1,78B | no disponible | no disponible | GGUF | Ajustado a detección de enfermedades, multimodal (mmproj) |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Modelo generalista con buen rendimiento en tareas conversacionales |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Generalista, multilingüe, con soporte de tool calling |
| SmolLM2-1.7B-Instruct | 1,71B | 8.192 tokens | Apache 2.0 | safetensors, GGUF | Generalista, entrenado con foco en eficiencia |

La comparación es aproximada: los tres modelos alternativos son generalistas y cuentan con documentación técnica completa, mientras que Disease_Detection carece de datos públicos sobre contexto, licencia y evaluación, lo que dificulta una comparación rigurosa. Para tareas sanitarias específicas, ninguno de los generalistas está validado clínicamente, por lo que la elección dependerá de la disponibilidad de licencia y de la documentación.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor del modelo base antes de cualquier despliegue en producción.
- Falta de documentación técnica: no se especifican contexto, dataset, proceso de entrenamiento ni evaluación, lo que impide estimar su fiabilidad.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar información médica incorrecta o inventada; en un dominio sanitario esto es especialmente crítico.
- Sesgos desconocidos: al no documentarse la composición del dataset, no se pueden identificar sesgos demográficos, geográficos o lingüísticos.
- Limitación idiomática: solo se declara soporte de inglés; su uso en castellano no está garantizado.
- Capacidad multimodal no documentada: el archivo mmproj-fp16 sugiere visión, pero se desconoce qué tipos de imagen admite y con qué precisión.
- No apto para diagnóstico clínico: no debe utilizarse como herramienta médica sin validación regulatoria y supervisión profesional.
- Cuantizaciones estáticas sin imatrix: el cuantizador indica que no hay versiones con imatrix, lo que puede reducir la calidad en comparación con cuantizaciones ponderadas.
- Modelo de nicho con pocas descargas (105): la comunidad de usuarios es muy reducida, por lo que el soporte y la retroalimentación son limitados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Disease_Detection-GGUF
- Modelo base: https://huggingface.co/dz-osamu/Disease_Detection
- Página de descargas del cuantizador: https://hf.tst.eu/model#Disease_Detection-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
