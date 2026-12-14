# mradermacher/Nemotron-Labs-Agent-Context-Aware-Rerank-4B-i1-GGUF

## Resumen

Nemotron-Labs-Agent-Context-Aware-Rerank-4B es un modelo reranker de tipo cross-encoder desarrollado por NVIDIA (publicado originalmente como `nvidia/Nemotron-Labs-Agent-Context-Aware-Rerank-4B`) y cuantizado a formato GGUF por mradermacher. Su funcion es reordenar (rerank) pares de consulta y documento, evaluando la relevancia de cada candidato en el contexto de una consulta dada, lo que lo hace especialmente util en pipelines de recuperacion aumentada por generacion (RAG) y en sistemas de agentes que necesitan seleccionar informacion relevante de entre multiples fuentes.

El modelo cuenta con aproximadamente 4.021 millones de parametros (4B) y esta disenado especificamente para tareas de reranking en entornos de agentes, incorporando consciencia del contexto de la conversacion o de la tarea. La version aqui descrita es una cuantizacion estatica y con imatrix generada por mradermacher, que permite ejecutar el modelo en hardware de consumo con un rango amplio de tamanos de cuantizacion (desde IQ1_S de 1,2 GB hasta Q6_K y superiores).

La relevancia actual de este modelo radica en la creciente necesidad de componentes de reranking eficientes y ligeros en arquitecturas RAG y agenticas, donde la precision en la seleccion de documentos es critica para la calidad de las respuestas finales. Al estar disponible en GGUF, puede desplegarse con llama.cpp y herramientas compatibles sin necesidad de GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder (transformer) para reranking |
| Parametros totales | 4.021.784.576 (~4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (ademas de fichero imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-nc-4.0 (no comercial) |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder de aproximadamente 4B parametros, lo que implica que procesa conjuntamente la consulta y el documento candidato para producir una puntuacion de relevancia, en lugar de generar embeddings independientes como haria un bi-encoder. Esta arquitectura permite capturar interacciones mas finas entre consulta y documento, a costa de un mayor coste computacional por par evaluado. El nombre del modelo indica que incorpora consciencia del contexto de agente, es decir, esta disenado para tener en cuenta el estado de la conversacion o de la tarea al evaluar la relevancia de un documento.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en la informacion proporcionada. La cuantizacion de mradermacher utiliza un fichero imatrix (importance matrix) para mejorar la calidad de las cuantizaciones de baja precision, y se ofrecen tanto cuantizaciones estaticas como con imatrix.

## Capacidades

- Reranking de pares consulta-documento: evalua la relevancia de cada candidato en el contexto de una consulta.
- Consciencia del contexto de agente: el modelo esta disenado para considerar el estado de la conversacion o la tarea al puntuar documentos.
- Soporte para pipelines RAG: integrable como etapa de reranking tras una recuperacion inicial.
- Procesamiento en ingles: el modelo esta entrenado y orientado al idioma ingles.
- Formato GGUF: compatible con llama.cpp y herramientas derivadas.
- No se dispone de informacion sobre soporte de tool calling, generacion de texto, vision u otras capacidades en la informacion proporcionada.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion inicial con un bi-encoder, el modelo reordena los documentos candidatos para seleccionar los mas relevantes antes de pasarlos al generador, mejorando la calidad de las respuestas.
- Sistemas de agentes con memoria: el modelo puede puntuar la relevancia de fragmentos de memoria o historial de conversacion en funcion del contexto actual del agente, ayudando a seleccionar la informacion adecuada en cada paso.
- Busqueda documental empresarial: en un corpus interno, se usa como segunda etapa de ranking para refinar los resultados de busqueda y presentar al usuario los documentos mas pertinentes.
- Atencion al cliente automatizada: integrado en un sistema de respuestas, permite seleccionar los articulos de ayuda o fragmentos de conocimiento mas relevantes para cada consulta del cliente.
- Filtrado de contexto en agentes multi-paso: en tareas de razonamiento multi-paso, el modelo puede evaluar que informacion recuperada es relevante para el paso actual, reduciendo el ruido en el contexto del agente.
- Evaluacion de calidad de recuperacion: utilizable como componente de evaluacion para medir la relevancia de un conjunto de documentos recuperados respecto a una consulta, en fase de desarrollo o monitorizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 1,2 GB (i1-IQ1_S) hasta aproximadamente 3,5-4 GB (i1-Q6_K) en funcion de la cuantizacion; las cuantizaciones intermedias (i1-Q4_K_M, i1-Q4_K_S) requieren alrededor de 2,5-2,6 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM puede ejecutar las cuantizaciones de mayor precision; para las cuantizaciones mas bajas basta con 2 GB. GPU de datacenter (A100, H100) no son necesarias para este modelo.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas (GTX 1060 6GB, RTX 3060, RTX 4060, RTX 4090, etc.), asi como en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con aceleracion por GPU.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs-Agent-Context-Aware-Rerank-4B (este) | ~4B | no disponible | cc-by-nc-4.0 | GGUF, safetensors | Reranker cross-encoder con consciencia de contexto de agente |
| BGE-reranker-v2-m3 | ~568M | 8192 | MIT | safetensors, GGUF | Reranker cross-encoder multilingue, mas ligero |
| Jina-reranker-v2-base-multilingual | ~278M | 1024 | cc-by-nc-4.0 | safetensors | Reranker multilingue, no comercial |
| Cohere Rerank | no disponible (API) | no disponible | propietaria | API | Servicio comercial, no desplegable localmente |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa con estos modelos.

## Limitaciones y advertencias

- Licencia cc-by-nc-4.0: el uso comercial esta restringido; es necesario contactar con el titular de los derechos para uso comercial.
- Idioma: el modelo esta orientado al ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como modelo de reranking, puede asignar puntuaciones de relevancia incorrectas, especialmente en dominios especializados o con documentos ambiguos.
- Sesgos: no se dispone de informacion sobre sesgos conocidos; al derivar de un modelo entrenado con datos web, puede heredar sesgos presentes en dichos datos.
- Limitaciones de contexto: no se dispone de la longitud maxima de contexto soportada, lo que es un caveat importante para documentos largos.
- Cuantizaciones de baja precision: las cuantizaciones IQ1 e IQ2 pueden degradar significativamente la calidad del reranking; se recomienda usar al menos IQ3 o Q4 para produccion.
- Modelo base no disponible en la informacion: las capacidades exactas del modelo base (formato de entrada, template de prompt, etc.) no estan detalladas en la informacion proporcionada.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/Nemotron-Labs-Agent-Context-Aware-Rerank-4B-i1-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Agent-Context-Aware-Rerank-4B
- Cuantizaciones estaticas (sin imatrix): https://huggingface.co/mradermacher/Nemotron-Labs-Agent-Context-Aware-Rerank-4B-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Nemotron-Labs-Agent-Context-Aware-Rerank-4B-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
