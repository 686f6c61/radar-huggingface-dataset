# mradermacher/svera-0.8b-GGUF

## Resumen

svera-0.8b es un modelo de lenguaje de aproximadamente 772 millones de parámetros, afinado a partir de una base etiquetada como qwen3.5, y especializado en tareas de evaluación dentro de pipelines de generación aumentada por recuperación (RAG). Su propósito no es la generación abierta de texto, sino actuar como juez automático (llm-as-a-judge) y modelo de decisión: puntuar rúbricas, medir fidelidad de respuestas al contexto recuperado, evaluar el anclaje visual en escenarios multimodales y calibrar la confianza de sus veredictos. Está desarrollado por el usuario kaushik-harsh-99 y cuantizado a GGUF por mradermacher.

El modelo se distribuye bajo licencia Apache 2.0, con un tamaño de repositorio de 8,0 GB que incluye múltiples cuantizaciones GGUF más los suplementos multimodales (mmproj). Su ventana de contexto, composición del dataset de entrenamiento y detalles de arquitectura no están especificados en la información disponible, más allá de la referencia a la familia qwen3.5 y al dataset RAG-Eval-Decision-FineTuning.

Es relevante ahora porque cubre una necesidad creciente en sistemas RAG en producción: disponer de un evaluador ligero, desplegable en hardware modesto y con salida estructurada para puntuación por rúbricas, que pueda ejecutarse en local sin depender de APIs externas de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base qwen3.5, según etiquetas del autor); detalles no disponibles |
| Parámetros totales | 772.845.888 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en f16 y Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en transformers/safetensors |
| Tamaño del repositorio | 8,0 GB (incluye todas las cuantizaciones y mmproj) |

## Arquitectura y entrenamiento

La información disponible indica que svera-0.8b deriva de una base qwen3.5 y que fue afinado sobre el dataset kaushik-harsh-99/RAG-Eval-Decision-FineTuning. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La presencia de suplementos mmproj en las cuantizaciones confirma que el modelo incorpora capacidad multimodal (procesamiento de imagen junto a texto), coherente con las etiquetas de anclaje visual y evaluación multimodal.

La especialización declarada por el autor gira en torno a la puntuación por rúbricas, la evaluación de fidelidad (faithfulness) y la calibración de decisiones. No se detallan innovaciones técnicas como decodificación especulativa o atención lineal. Las cuantizaciones son estáticas; el autor de las mismas indica que no hay cuantizaciones ponderadas/imatrix disponibles en el momento de publicación.

## Capacidades

- Evaluación de respuestas RAG: puntuación de fidelidad al contexto recuperado y detección de afirmaciones no sustentadas.
- Puntuación por rúbricas (rubric scoring): emisión de valoraciones estructuradas según criterios predefinidos.
- LLM-as-a-judge: comparación y juicio de respuestas generadas por otros modelos.
- Evaluación multimodal: anclaje visual (visual grounding) mediante el suplemento mmproj, evaluando si el texto describe correctamente el contenido de una imagen.
- Modelo de decisión: clasificación y calibración de veredictos con señal de confianza.
- Procesamiento de entrada multimodal texto+imagen (según los ficheros mmproj incluidos).
- Conversacional (etiqueta conversational en el repositorio).
- Compatible con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades de agente multi-paso: no disponible en la información.
- Multilingüe: limitado a inglés según la model card.

## Casos de uso

- Evaluación automática de pipelines RAG: usar el modelo como juez que recibe la pregunta, el contexto recuperado y la respuesta generada, y emite una puntuación de fidelidad. Su tamaño reducido permite ejecutarlo en cada petición de un pipeline de control de calidad sin coste de API externa.
- Puntuación por rúbricas en sistemas de anotación: definir criterios (relevancia, corrección, completitud) y obtener veredictos estructurados y calibrados para agregar métricas de calidad por lote.
- Control de regresiones en CI/CD de sistemas LLM: integrar el modelo como evaluador en tests automáticos que comparen la salida de un cambio de prompt o de modelo contra un conjunto dorado, bloqueando despliegues si la fidelidad cae por debajo de un umbral.
- Evaluación de anclaje visual: en aplicaciones que generan descripciones de imágenes o responden preguntas sobre ellas, usar el modelo con mmproj para verificar que el texto se sustenta en la imagen.
- Filtrado de alucinaciones en producción: colocar el modelo como segunda pasada que marque respuestas no sustentadas por el contexto antes de mostrarlas al usuario final.
- Benchmarking interno de modelos: emplear el modelo como juez local para comparar candidatos de distinto tamaño en tareas de QA sobre documentos, evitando sesgos de proveedor y costes de evaluación externa.
- Selección de contexto en RAG: usar sus decisiones de calibración para descartar fragmentos recuperados que no contribuyen a respuestas fieles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,7 GB con cuantizaciones Q2_K a Q5_K_M; unos 0,9 GB con Q8_0; unos 1,7 GB con f16; añadir 0,2-0,3 GB si se usa el suplemento multimodal mmproj.
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 o superiores ofrecen margen amplio. En entornos de servidor, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas con 2 GB o más; también en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base puede servirse con transformers, y para producción con endpoints compatibles se puede usar vLLM o TGI con los pesos originales.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (menos de 800 millones de parámetros) se espera baja latencia en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la información proporcionada. La siguiente tabla recoge únicamente los datos verificables del modelo y marca como no disponible lo que no se conoce.

| Modelo | Parámetros | Contexto | Licencia | Especialización | Datos de rendimiento |
|---|---|---|---|---|---|
| svera-0.8b | 772.845.888 | no disponible | apache-2.0 | Evaluación RAG y multimodal, llm-as-a-judge | no disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está garantizado ni documentado.
- Especialización estrecha: está afinado para evaluación y decisión, por lo que no debe emplearse como modelo generativo generalista.
- Riesgo de alucinación: como todo modelo de lenguaje, puede emitir veredictos no sustentados; la propia tarea de evaluación exige validación humana en muestras de control.
- Sesgos: no se documentan sesgos conocidos; al derivar de una base qwen3.5 y entrenarse sobre un dataset específico, puede heredar sesgos de ambos.
- Contexto: la longitud de contexto no está especificada, lo que impide garantizar el manejo de documentos largos en RAG.
- Calibración: aunque el modelo se etiqueta como calibrado, no se aportan métricas de calibración publicadas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base qwen3.5 y del dataset de afinado antes de un despliegue en producción.
- Cuantizaciones: las versiones de baja precisión (Q2_K, Q3_K_S) pueden degradar la calidad de los veredictos; para evaluación se recomienda Q5_K_M o superior.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/svera-0.8b-GGUF
- Modelo base: https://huggingface.co/kaushik-harsh-99/svera-0.8b
- Dataset de afinado: https://huggingface.co/datasets/kaushik-harsh-99/RAG-Eval-Decision-FineTuning
- Página de resumen del cuantizador: https://hf.tst.eu/model#svera-0.8b-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
