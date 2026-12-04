# mradermacher/Nemotron-3.5-Lightning-30B-A3B-DeepResearch-GGUF

## Resumen

Nemotron-3.5-Lightning-30B-A3B-DeepResearch es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Scale AI, especializado en tareas de investigación profunda (deep research), uso de herramientas (tool use) y razonamiento agéntico multi-paso. El modelo parte de la familia Nemotron 3.5 Lightning y ha sido ajustado mediante aprendizaje por refuerzo (RL) para mejorar su capacidad de planificar, buscar información y sintetizar respuestas complejas. Cuenta con aproximadamente 31.580 millones de parámetros totales, de los cuales unos 3.000 millones se activan por token (denominación A3B), lo que lo sitúa en la categoría de modelos MoE eficientes.

La ficha que nos ocupa corresponde a la versión cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El repositorio incluye cuantizaciones estáticas desde Q2_K hasta Q8_0, con tamaños que van de 18,0 GB a 33,7 GB. Existe además una variante con cuantización ponderada/imatrix en un repositorio separado del mismo autor.

El modelo está orientado a un público técnico que necesita desplegar agentes de investigación autónomos en local, con soporte para tool calling y razonamiento multi-paso. Su licencia OpenMDW-1.1 y su naturaleza MoE lo hacen relevante para quienes buscan alternativas eficientes a modelos densos de tamaño similar, aunque su soporte idiomático se limita al inglés según la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Nemotron 3.5 Lightning |
| Parametros totales | 31.577.940.288 (~31,6 B) |
| Parametros activos | ~3 B (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); variantes imatrix en repositorio separado |
| Idiomas soportados | en (inglés) |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |
| Tamano del repo | 258,0 GB |
| Pipeline | reinforcement-learning |
| Modelo base | ScaleAI/Nemotron-3.5-Lightning-30B-A3B-DeepResearch |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Transformer con Mixture of Experts, en la que aproximadamente 3.000 millones de parámetros se activan por token de un total de 31.580 millones. Esta configuración reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño total, manteniendo una capacidad de representación elevada. La familia Nemotron 3.5 Lightning de Scale AI está diseñada específicamente para cargas de trabajo agénticas, y la variante DeepResearch incorpora un ajuste por refuerzo orientado a tareas de investigación y uso de herramientas.

El entrenamiento incluye una fase de aprendizaje por refuerzo (RL) que, según las etiquetas del modelo, busca mejorar el razonamiento multi-paso, la planificación y la invocación de herramientas externas. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO más allá de la mención genérica a reinforcement-learning. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso orientado a tareas de investigación profunda (deep research).
- Uso de herramientas y function calling (tool use), adecuado para agentes que consultan APIs o fuentes externas.
- Planificación agéntica y descomposición de tareas complejas en pasos intermedios.
- Ajuste mediante aprendizaje por refuerzo para mejorar la calidad de las trayectorias de razonamiento.
- Capacidad de síntesis de información proveniente de múltiples fuentes durante un flujo de investigación.
- Soporte de conversaciones multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Agentes de investigación autónomos: el modelo puede planificar consultas, invocar herramientas de búsqueda y sintetizar hallazgos en un informe final, gracias a su ajuste específico en deep research y tool use.
- Asistentes de documentación técnica: integrado en un pipeline que recupera fragmentos de documentación vía RAG y genera respuestas citando fuentes, aprovechando su capacidad de razonamiento multi-paso.
- Automatización de análisis competitivo: el agente recorre fuentes públicas mediante llamadas a herramientas, extrae datos y produce comparativas estructuradas.
- Soporte a la investigación académica: búsqueda iterativa en repositorios, resumen de abstracts y generación de estados del arte preliminares.
- Despliegue local en estaciones de trabajo: al disponer de cuantizaciones GGUF desde 18 GB, puede ejecutarse con llama.cpp u Ollama en equipos con GPU de consumo de gama alta o con CPU y suficiente RAM.
- Prototipado de pipelines agénticos en CI/CD: su formato GGUF y compatibilidad con endpoints permiten integrarlo en flujos de prueba automatizados para validar agentes antes de pasar a modelos mayores.
- Generación de informes a partir de fuentes externas: combinado con conectores a APIs de noticias o bases de datos, el modelo orquesta la recogida de datos y redacta el informe final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~18 GB; Q4_K_M ~24,6 GB; Q5_K_M ~26,1 GB; Q6_K ~33,6 GB; Q8_0 ~33,7 GB. A estas cifras hay que sumar el espacio para el contexto KV, que depende de la longitud de contexto configurada (no documentada).
- GPU recomendadas: para Q4_K_M o Q5_K_M, una RTX 4090 (24 GB) puede quedarse justa; se recomienda A100 40 GB, H100 o configuraciones multi-GPU. Para Q2_K o IQ4_XS, una RTX 4090 de 24 GB es viable con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones Q2_K a Q4_K_S, y en GPUs de 32 GB (p. ej. RTX 5090) con Q6_K o Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser MoE con ~3 B activos, se espera un throughput superior al de un modelo denso de 31 B, pero no se aportan cifras verificables.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron-3.5-Lightning-30B-A3B-DeepResearch (esta ficha) | ~31,6 B | ~3 B | no disponible | openmdw-1.1 | GGUF / safetensors |
| Modelos MoE de ~30 B de la familia Nemotron 3.5 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas densas de ~30 B para deep research | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes para establecer una comparativa cuantitativa con modelos alternativos de la misma categoría. Se recomienda consultar la model card del modelo base en ScaleAI/Nemotron-3.5-Lightning-30B-A3B-DeepResearch para obtener referencias de rendimiento.

## Limitaciones y advertencias

- El modelo solo declara soporte para inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Al ser un modelo ajustado para deep research y tool use, puede generar trayectorias de razonamiento largas que incrementan el consumo de tokens y la latencia.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en tareas de síntesis de fuentes externas; se recomienda verificación humana en producción.
- No se documentan en la información disponible los sesgos conocidos del modelo; deben evaluarse empíricamente antes de un despliegue sensible.
- La licencia openmdw-1.1 debe revisarse en el archivo LICENSE del repositorio base para confirmar las condiciones de uso comercial.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; el autor recomienda Q4_K_S o Q4_K_M como equilibrio rapidez/calidad.
- No se dispone de información sobre la longitud de contexto soportada, lo que limita la planificación de despliegues con documentos largos.
- El repositorio tiene un volumen de descargas muy bajo (8) y ninguna valoración, por lo que la validación comunitaria es escasa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nemotron-3.5-Lightning-30B-A3B-DeepResearch-GGUF
- Modelo base: https://huggingface.co/ScaleAI/Nemotron-3.5-Lightning-30B-A3B-DeepResearch
- Variante imatrix: https://huggingface.co/mradermacher/Nemotron-3.5-Lightning-30B-A3B-DeepResearch-i1-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#Nemotron-3.5-Lightning-30B-A3B-DeepResearch-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
