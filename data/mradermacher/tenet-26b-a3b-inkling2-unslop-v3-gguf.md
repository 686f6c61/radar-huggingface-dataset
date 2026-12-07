# mradermacher/Tenet-26B-A3B-Inkling2-Unslop-v3-GGUF

## Resumen

Tenet-26B-A3B-Inkling2-Unslop-v3 es un modelo de lenguaje de tipo Mixture of Experts (MoE) con 26.070.385.152 parámetros totales y, según la nomenclatura "A3B", aproximadamente 3.000 millones de parámetros activos por token. Lo desarrolla mr-andrey-isachenko y esta versión concreta es una cuantización GGUF estática producida por mradermacher, un conocido creador de cuantizaciones del ecosistema Hugging Face. El modelo base se ha afinado con técnicas de RL (se menciona GRPO) y ajuste orientado a agentes, tool use y programación, bajo el paraguas de las etiquetas "tenet", "lancet" y "unslop".

La ficha del modelo base incluye referencias a tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un entrenamiento orientado a razonamiento contrastivo, evaluación de respuestas y tareas de tipo SQL/incidentes. La licencia es Apache 2.0 y los idiomas declarados son inglés, chino y ruso, aunque la model card solo lista explícitamente inglés.

El interés práctico de esta publicación es la disponibilidad de cuantizaciones GGUF listas para usar en llama.cpp y entornos de inferencia local, con un rango de 11 GB (Q2_K) a 27,9 GB (Q8_0), lo que permite desplegar un MoE de 26B en hardware de consumo medio-alto. La información pública sobre arquitectura interna, contexto y benchmarks es muy limitada, por lo que muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer; detalles internos no disponibles |
| Parametros totales | 26.070.385.152 |
| Parametros activos | Aproximadamente 3B (deducido de la nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 (multimodal) |
| Idiomas soportados | Inglés, chino, ruso (según tags de la model card); la ficha de HF solo lista inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible confirma que se trata de un modelo MoE con 26.070 millones de parámetros totales y una nomenclatura "A3B" que indica activación de aproximadamente 3.000 millones de parámetros por token. No se detalla el número de expertos, el mecanismo de enrutamiento ni la dimensión de las capas. El modelo base se ha sometido a un proceso de fine-tuning con GRPO (Group Relative Policy Optimization), una técnica de RL usada habitualmente para mejorar razonamiento y adherencia a instrucciones, y lleva etiquetas explícitas de "agentic", "tool-use" y "coding", lo que apunta a un entrenamiento orientado a tareas de agente y llamadas a herramientas.

Los datasets de entrenamiento declarados son Tenet-Contrast-TriAnchor (probablemente pares o tripletas de contraste para preferencias), Tenet-Unslop-Arena-Bench (evaluación tipo arena) y Tenet-Incident-SQL-RLVR (tareas SQL con RLVR, es decir, RL con recompensas verificables). No se especifica el número de tokens de entrenamiento, la composición exacta del corpus ni si hubo fases de SFT, DPO o RLHF adicionales. La presencia de un archivo mmproj en las cuantizaciones indica que el modelo base tiene capacidad multimodal (visión), aunque no se detalla la arquitectura del encoder visual.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de problemas, con especial énfasis en tareas de agente.
- Generación y análisis de código, con etiqueta explícita "coding".
- Tool calling / function calling, según la etiqueta "tool-use".
- Flujos agénticos de varios pasos ("agentic").
- Capacidad multimodal (visión) inferida de la presencia de archivos mmproj en las cuantizaciones.
- Capacidades multilingües limitadas a inglés, chino y ruso según los tags.
- Tareas de SQL y análisis de incidentes, derivadas del dataset Tenet-Incident-SQL-RLVR.
- No se documenta modo de razonamiento explícito con etiquetas think, ni soporte de audio.

## Casos de uso

- Agentes autónomos de automatización: el modelo está etiquetado como "agentic" y "tool-use", por lo que puede encadenar llamadas a APIs y herramientas en flujos multi-paso, integrándose en frameworks de agentes como LangChain o similares.
- Asistente de programación en local: con cuantizaciones Q4_K_M (17,6 GB) o Q5_K_M (20,0 GB) puede ejecutarse en una GPU de 24 GB y servir como copiloto de código sin depender de la nube, gracias a su etiqueta "coding".
- Análisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un afinado específico para diagnosticar incidentes y generar consultas SQL, útil en equipos de SRE o data engineering.
- Atención al cliente multilingüe: soporta inglés, chino y ruso, lo que permite desplegar un chatbot en esos idiomas con contexto conversacional; la longitud de contexto debe validarse empíricamente al no estar publicada.
- Procesamiento de documentos con imágenes: la presencia de mmproj permite usar el modelo para tareas de visión-lenguaje como extracción de información de capturas o formularios, siempre que se cargue el proyector multimodal adecuado.
- Evaluación y generación de respuestas contrastivas: el dataset Tenet-Contrast-TriAnchor apunta a un entrenamiento para distinguir respuestas de calidad, útil en sistemas de ranking o filtrado de contenido.
- Despliegue en hardware de consumo: las cuantizaciones Q2_K (11 GB) y Q3_K_M (13,8 GB) permiten ejecutar el modelo en GPUs de 12-16 GB, habilitando prototipado local sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11 GB (Q2_K) y 27,9 GB (Q8_0); Q4_K_M requiere unos 17,6 GB y Q5_K_M unos 20,0 GB, más overhead de contexto y del proyector multimodal (0,4-0,7 GB adicionales si se usa visión).
- GPU recomendadas: A100 40/80 GB o H100 para FP16/BF16 y Q8_0 con contexto largo; RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 4080/3090 (16-24 GB) para Q4_K_S e IQ4_XS.
- Cabe en GPU de consumo: sí, desde Q2_K (11 GB) en tarjetas de 12 GB, hasta Q5_K_M (20 GB) en tarjetas de 24 GB.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, text-generation-webui) para GGUF; vLLM y TGI para el modelo base en safetensors; el tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3B activos, el throughput esperado es superior al de un denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. A modo orientativo estructural, se puede comparar con otros MoE de tamaño similar, pero sin cifras de rendimiento verificadas:

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-26B-A3B-Inkling2-Unslop-v3 | 26,07B | ~3B | no disponible | Apache 2.0 | GGUF, safetensors |
| Alternativas MoE de ~20-30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información disponible modelos comparables con datos verificables; se recomienda evaluar directamente el modelo frente a alternativas del mismo rango antes de adoptarlo en producción.

## Limitaciones y advertencias

- Información pública muy escasa: no se documentan arquitectura interna, contexto máximo, composición del dataset ni proceso de alineación completo, lo que dificulta evaluar su robustez.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluaciones publicadas de fidelidad factual.
- Idiomas limitados a inglés, chino y ruso según los tags; el castellano no está declarado, por lo que su rendimiento en español es incierto.
- La cuantización Q2_K y Q3_K_M degradan la calidad de forma notable; para producción se recomienda Q4_K_M o superior.
- El modelo base es un fine-tune de un modelo no identificado en la información disponible; la cadena de licencias y procedencia debe verificarse antes de uso comercial.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base original y de los datasets de entrenamiento.
- No hay garantías de soporte ni mantenimiento por parte del autor de las cuantizaciones.
- El uso del proyector multimodal requiere cargar archivos mmproj adicionales; sin ellos, las capacidades de visión no están disponibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-26B-A3B-Inkling2-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tenet-26B-A3B-Inkling2-Unslop-v3-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Tenet-26B-A3B-Inkling2-Unslop-v3-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
