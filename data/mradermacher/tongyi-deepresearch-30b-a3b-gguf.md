# mradermacher/Tongyi-DeepResearch-30B-A3B-GGUF

## Resumen

Tongyi-DeepResearch-30B-A3B es un modelo de lenguaje especializado en investigación profunda (deep research) y razonamiento multi-paso con uso de herramientas, desarrollado por el equipo Alibaba-NLP de Alibaba. Este repositorio concreto es una cuantización GGUF del modelo original, producida por el usuario mradermacher para permitir su ejecución en hardware de consumo mediante llama.cpp y derivados. El modelo emplea una arquitectura Mixture of Experts (MoE) con 30.532.122.624 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B), lo que reduce el coste computacional por inferencia manteniendo una capacidad de representación propia de un modelo de 30B.

El modelo está diseñado para tareas de investigación autónoma: descomposición de preguntas complejas, planificación de búsquedas, lectura de fuentes y síntesis de respuestas con trazabilidad. Su relevancia actual radica en que ofrece capacidades de agente de investigación en un tamaño que puede desplegarse localmente con cuantizaciones de 4 bits en GPUs de consumo con 24 GB de VRAM. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

Este repositorio GGUF incluye 11 cuantizaciones estáticas que van desde Q2_K (11,4 GB) hasta Q8_0 (32,6 GB), además de una variante con imatrix publicada en un repositorio separado. Los idiomas declarados en la model card se limitan al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (detalles de capas no disponibles) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | aproximadamente 3.000 millones (según sufijo A3B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); variantes imatrix en repositorio i1-GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts, tal como indica el sufijo A3B: 30.532 millones de parámetros totales con aproximadamente 3.000 millones activos por token. Esta configuración permite que la inferencia tenga un coste computacional comparable a un modelo denso de 3B, mientras que la memoria requerida para almacenar los pesos corresponde a un modelo de 30B. No se dispone en la información proporcionada de detalles sobre el número de capas, dimensión oculta, número de expertos, función de activación ni mecanismo de atención.

Tampoco se dispone de información sobre el dataset de entrenamiento (número de tokens, composición, proporción de código o multilingüe), ni sobre si se aplicaron fases de RLHF, DPO o entrenamiento con refuerzo orientado a tareas de investigación. El modelo está orientado a razonamiento multi-paso y uso de herramientas, lo que sugiere un entrenamiento específico para planificación y llamadas a funciones, pero los detalles no están disponibles en la información proporcionada. Esta ficha describe la cuantización GGUF, no el modelo original; para detalles de entrenamiento debe consultarse la model card de Alibaba-NLP/Tongyi-DeepResearch-30B-A3B.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso orientado a tareas de investigación.
- Planificación y descomposición de preguntas complejas en subconsultas.
- Uso de herramientas y function calling (capacidad inferida del propósito del modelo base; no confirmada explícitamente en la información disponible).
- Razonamiento de agente con múltiples pasos de búsqueda y síntesis.
- Capacidad de investigación profunda: lectura de fuentes, extracción de evidencia y composición de respuestas.
- Soporte multilingüe limitado al inglés según la model card.
- No se declaran capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Investigación automatizada de mercado: el modelo puede descomponer una pregunta amplia ("estado del sector de baterías de estado sólido en 2025") en subconsultas, ejecutar búsquedas mediante tool calling y sintetizar un informe con fuentes citadas.
- Asistente de revisión bibliográfica: dado un conjunto de documentos o resultados de búsqueda, el modelo planifica qué leer, extrae afirmaciones relevantes y compone un resumen estructurado, aprovechando su entrenamiento en tareas de research multi-paso.
- Agente de soporte técnico con acceso a documentación: integrado con una herramienta de búsqueda sobre la base de conocimiento interna, el modelo puede resolver consultas que requieren varias consultas encadenadas y razonamiento sobre los resultados.
- Automatización de due diligence: el modelo puede recorrer fuentes públicas, contrastar datos entre ellas y generar un informe con secciones y referencias, reduciendo el trabajo manual de analistas.
- Generación de informes competitivos en pipelines de CI de datos: ejecutado de forma programática vía llama.cpp o servidor compatible con la API de OpenAI (el tag endpoints_compatible lo indica), puede alimentar flujos periódicos de monitorización de competencia.
- Despliegue local para investigación confidencial: al caber en GPUs de consumo con cuantización Q4_K_M (18,7 GB), permite ejecutar tareas de research sobre datos sensibles sin enviarlos a APIs externas, algo relevante en entornos regulados.
- Prototipado de agentes de razonamiento: sirve como modelo de referencia para evaluar pipelines de agentes (planificación, tool use, reflexión) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto): Q2_K ~12-14 GB; Q3_K_M ~15-17 GB; IQ4_XS ~17-19 GB; Q4_K_M ~19-21 GB; Q5_K_M ~22-24 GB; Q6_K ~26-28 GB; Q8_0 ~33-36 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_S con contexto moderado; RTX 3090 (24 GB) similar; A100 40 GB o H100 para Q8_0 y contextos largos; configuraciones multi-GPU para contextos extensos.
- Cabe en GPU de consumo: sí, desde Q2_K hasta Q5_K_M en GPUs de 24 GB; Q4_K_M es la opción recomendada por el autor para equilibrio velocidad/calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI (el tag endpoints_compatible lo indica); vLLM y TGI requerirían los pesos safetensors del modelo base, no estas cuantizaciones GGUF.
- Latencia y throughput estimados: no disponibles. Al tener ~3B parámetros activos, el throughput esperado es notablemente superior al de un modelo denso de 30B, pero no se han publicado mediciones en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|---|
| Tongyi-DeepResearch-30B-A3B (esta ficha, GGUF) | 30,5B | ~3B | no disponible | Apache 2.0 | GGUF |
| Qwen3-30B-A3B | 30,5B | ~3B | 32K (extensible) | Apache 2.0 | safetensors, GGUF |
| DeepSeek-R1-Distill-Qwen-32B | 32B (denso) | 32B | 128K | MIT | safetensors, GGUF |
| GLM-4-32B | 32B (denso) | 32B | 128K | MIT | safetensors, GGUF |

Los datos de los modelos comparativos corresponden a conocimiento general y pueden no reflejar la versión más reciente. La comparación directa de rendimiento con Tongyi-DeepResearch-30B-A3B no está disponible por falta de benchmarks publicados en la información proporcionada.

## Limitaciones y advertencias

- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está garantizado y probablemente sea inferior.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar afirmaciones falsas, especialmente en tareas de investigación donde debe citar fuentes; no debe usarse como única verificación de hechos.
- Sesgos: no se documentan en la información disponible; se aplican los sesgos habituales de los datos de entrenamiento del modelo base.
- Contexto: la longitud de contexto no está disponible en la información proporcionada; conviene verificar la model card del modelo base antes de desplegar tareas que requieran ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero esta ficha describe una cuantización de terceros; conviene verificar la licencia y condiciones del modelo base.
- Cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad; para producción se recomienda Q4_K_M o superior.
- El modelo está orientado a research con tool use; sin herramientas externas configuradas, su utilidad se reduce a generación y razonamiento sin acceso a información actualizada.
- Las cuantizaciones estáticas pueden diferir de las variantes imatrix en calidad; el autor recomienda las imatrix para mejor relación calidad/tamaño.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/mradermacher/Tongyi-DeepResearch-30B-A3B-GGUF
- Modelo base: https://huggingface.co/Alibaba-NLP/Tongyi-DeepResearch-30B-A3B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tongyi-DeepResearch-30B-A3B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Tongyi-DeepResearch-30B-A3B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
