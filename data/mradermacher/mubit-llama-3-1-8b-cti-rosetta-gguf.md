# mradermacher/Mubit-Llama-3.1-8B-CTI-Rosetta-GGUF

## Resumen
Mubit-Llama-3.1-8B-CTI-Rosetta es un modelo de lenguaje especializado en ciberseguridad y threat intelligence, desarrollado por MubitLabs a partir de Llama 3.1 8B de Meta. El modelo ha sido sometido a una edicion directa de pesos (direct weight edit), una tecnica que modifica los parametros del modelo base sin un reentrenamiento completo, para inyectar conocimiento especifico del dominio CTI (cyber threat intelligence) y del framework MITRE ATT&CK. Esta version GGUF ha sido cuantizada por mradermacher para facilitar su despliegue en entornos con recursos limitados.

El modelo resuelve el problema de adaptar un LLM generalista a un dominio tecnico altamente especializado manteniendo un tamano manejable de 8.030 millones de parametros. Su relevancia radica en que permite ejecutar tareas de analisis de amenazas, mapeo a MITRE ATT&CK y comprension de informes de inteligencia en hardware de consumo, algo poco habitual en modelos de ciberseguridad.

La ficha documenta la version cuantizada en formato GGUF, que incluye desde cuantizaciones Q2_K de 3,3 GB hasta f16 de 16,2 GB, lo que permite elegir el equilibrio entre calidad y requisitos de memoria segun el hardware disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.1 8B) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1, tipicamente 128K, sin confirmar) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones), modelo base en safetensors |
| Tamano del repo | 67,3 GB |
| Dataset de entrenamiento | AI4Sec/cti-bench |
| Tecnica de adaptacion | direct weight edit |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura transformer decoder-only de Llama 3.1 8B, con 8.030 millones de parametros. La adaptacion al dominio de ciberseguridad se realizo mediante edicion directa de pesos (direct weight edit) sobre el modelo base MubitLabs/Mubit-Llama-3.1-8B-CTI-Rosetta, una tecnica que modifica selectivamente los parametros para incorporar conocimiento del dominio sin necesidad de un ciclo completo de preentrenamiento o fine-tuning supervisado clasico. El dataset de referencia asociado es AI4Sec/cti-bench, orientado a la evaluacion de modelos en tareas de threat intelligence.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens utilizados, la composicion exacta del dataset de adaptacion, ni si se aplicaron fases de RLHF o DPO. La model card del repositorio GGUF es una ficha de cuantizacion generada por mradermacher y no incluye informacion sobre el proceso de entrenamiento del modelo original.

## Capacidades
- Generacion de texto en ingles orientada a dominios de ciberseguridad.
- Analisis de inteligencia de amenazas (CTI): interpretacion de informes, indicadores de compromiso y tacticas de adversarios.
- Mapeo a MITRE ATT&CK: identificacion de tecnicas y tacticas a partir de descripciones de incidentes.
- Razonamiento sobre conceptos de seguridad y evaluacion de riesgos.
- Conversacion multi-turno (tag conversational en el repositorio).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso
- Analisis de informes de threat intelligence: el modelo puede procesar descripciones textuales de incidentes y extraer tacticas, tecnicas y procedimientos (TTPs) relevantes, aprovechando su adaptacion al dominio CTI.
- Mapeo automatico a MITRE ATT&CK: dado un informe de incidente, el modelo identifica las tecnicas ATT&CK correspondientes, lo que acelera la clasificacion en plataformas SOC.
- Asistencia en triaje de alertas: puede resumir y contextualizar alertas de seguridad en lenguaje natural para analistas de nivel 1, reduciendo el tiempo de clasificacion.
- Generacion de resumenes de inteligencia: sintetiza fuentes abiertas (OSINT) sobre amenazas en informes concisos para equipos de seguridad.
- Formacion y concienciacion: responde preguntas sobre conceptos de ciberseguridad y tecnicas de ataque en entornos controlados de aprendizaje.
- Despliegue en entornos air-gapped: gracias a las cuantizaciones GGUF de 3,3 a 8,6 GB, puede ejecutarse en estaciones de trabajo sin conexion, algo critico en entornos de seguridad que no permiten acceso a APIs externas.
- Enriquecimiento de pipelines de CTI: integrado mediante llama.cpp u Ollama para clasificar y etiquetar automaticamente feeds de inteligencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El dataset AI4Sec/cti-bench esta asociado al modelo, pero no se proporcionan puntuaciones numericas en la model card del repositorio GGUF.

## Requisitos de hardware
- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,3 GB; Q3_K_S ~3,8 GB; Q3_K_M ~4,1 GB; Q3_K_L ~4,4 GB; Q4_K_S ~4,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB (mas overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB o superior para cuantizaciones Q4-Q8; RTX 4090 24 GB para Q8_0 o f16 con contexto amplio; A100/H100 para despliegues de alta concurrencia.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con Q2_K/Q3_K_S hasta 12-16 GB con Q6_K/Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos de rendimiento comparativos en la informacion proporcionada. Como alternativas de la misma categoria (LLM de 8B especializado en ciberseguridad) podrian considerarse modelos generalistas de 8B como Llama 3.1 8B (base del modelo, licencia Llama 3.1 Community License) o variantes especializadas en seguridad, pero no se dispone de sus especificaciones ni resultados en esta informacion para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mubit-Llama-3.1-8B-CTI-Rosetta (GGUF) | 8,03B | no disponible | apache-2.0 | Hugging Face |
| Alternativas de 8B especializadas en seguridad | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Modelo entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a los LLM, especialmente critico en dominios de seguridad donde una tecnica ATT&CK mal atribuida puede llevar a decisiones erroneas.
- La edicion directa de pesos puede producir comportamientos impredecibles en tareas fuera del dominio CTI; no se recomienda como modelo generalista.
- No se han publicado evaluaciones de sesgo ni de robustez frente a prompts adversarios.
- Aunque la licencia es apache-2.0, conviene verificar las condiciones del modelo base Llama 3.1 de Meta, ya que la cadena de licencias puede imponer restricciones adicionales.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; para tareas de seguridad se recomienda Q6_K o superior.
- No hay informacion sobre el contexto maximo efectivo tras la edicion de pesos; verificar antes de usarlo con documentos largos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Mubit-Llama-3.1-8B-CTI-Rosetta-GGUF
- Modelo base: https://huggingface.co/MubitLabs/Mubit-Llama-3.1-8B-CTI-Rosetta
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Mubit-Llama-3.1-8B-CTI-Rosetta-GGUF
- Dataset AI4Sec/cti-bench: https://huggingface.co/datasets/AI4Sec/cti-bench
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
