# mradermacher/GPT-OSS-20B-PrismVerify-GGUF

## Resumen

GPT-OSS-20B-PrismVerify es un modelo de lenguaje de 20.914.757.184 parámetros (aproximadamente 20,9 mil millones) desarrollado por flintglass como un ajuste fino del modelo GPT-OSS-20B de OpenAI, especializado en la detección de alucinaciones y la evaluación de la fidelidad (groundedness y faithfulness) en sistemas de generación aumentada por recuperación (RAG). La versión aquí descrita es una cuantización GGUF estática producida por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo parte de una arquitectura de mezcla de expertos (MoE) heredada de GPT-OSS-20B, con 20,9 mil millones de parámetros totales. Su propósito es actuar como verificador: dado un contexto recuperado y una respuesta generada, determina si la respuesta está respaldada por el contexto o si contiene afirmaciones no fundamentadas. Para ello, el autor emplea técnicas de aprendizaje por refuerzo (GRPO y RLVR) orientadas a mejorar la capacidad de verificación.

Esta ficha se centra en la versión cuantizada GGUF, que ofrece múltiples niveles de compresión (desde Q2_K hasta Q8_0) con tamaños que van de 12,2 GB a 22,4 GB. Es relevante ahora porque permite desplegar un verificador de alucinaciones especializado en entornos locales y de bajo coste, integrándolo en pipelines de RAG sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), basada en GPT-OSS-20B |
| Parametros totales | 20.914.757.184 (aprox. 20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas; no se ofrecen cuantizaciones ponderadas/imatrix en el momento de la publicación) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base está en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es GPT-OSS-20B, un transformer con arquitectura de mezcla de expertos. El ajuste fino PrismVerify, realizado por flintglass, se orienta a tareas de detección de alucinaciones, groundedness y faithfulness, y emplea técnicas de aprendizaje por refuerzo: GRPO (Group Relative Policy Optimization) y RLVR (Reinforcement Learning with Verifiable Rewards), según las etiquetas de la model card. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni la configuración exacta del proceso de RL.

La versión GGUF aquí documentada es una conversión estática realizada por mradermacher con la herramienta de conversión a formato HF (convert_type: hf) y quantize_version 2. No se han publicado cuantizaciones ponderadas (imatrix) para este modelo en el momento de la publicación, según indica el propio autor. No se detalla ninguna innovación arquitectónica adicional más allá de la herencia del modelo base.

## Capacidades

- Detección de alucinaciones: evalúa si una respuesta generada está respaldada por el contexto proporcionado.
- Evaluación de groundedness y faithfulness en sistemas RAG.
- Verificación de afirmaciones (claim verification) contra fuentes recuperadas.
- Clasificación de respuestas como fundamentadas o no fundamentadas.
- Soporte de conversación multi-turno (etiqueta conversational).
- Compatible con endpoints (endpoints_compatible).
- Capacidad multilingüe limitada al inglés (único idioma declarado).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Evaluación de pipelines RAG: integrar el modelo como verificador final que recibe el contexto recuperado y la respuesta del generador, y emite un juicio de fidelidad para filtrar respuestas antes de mostrarlas al usuario.
- Control de calidad en atención al cliente automatizada: validar que las respuestas del chatbot están respaldadas por la base de conocimiento antes de enviarlas, reduciendo el riesgo de información inventada.
- Auditoría de respuestas en dominios regulados (legal, sanitario, financiero): usar el modelo como segunda capa de verificación que marca afirmaciones sin respaldo documental para revisión humana.
- Generación de datasets de evaluación: emplear el modelo para etiquetar pares (contexto, respuesta) como fundamentados o alucinados, alimentando benchmarks internos de fidelidad.
- Filtrado en producción de asistentes documentales: descartar o regenerar respuestas cuando el verificador detecta falta de soporte en los documentos recuperados, mejorando la fiabilidad del sistema.
- Investigación en RLVR y verificación: servir como modelo de recompensa o verificador en pipelines de entrenamiento por refuerzo con recompensas verificables.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_S (14,8 GB) y Q4_K_M (15,9 GB), puede ejecutarse en GPUs de consumo con 16-24 GB de VRAM para verificación en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K y Q3_K_S requieren aproximadamente 12,2 GB; IQ4_XS, 12,3 GB; Q3_K_M, 13,0 GB; Q3_K_L, 13,4 GB; Q4_K_S, 14,8 GB; Q4_K_M, 15,9 GB; Q5_K_S, 16,0 GB; Q5_K_M, 17,0 GB; Q6_K, 22,3 GB; Q8_0, 22,4 GB. A estos valores hay que añadir el espacio para el contexto KV cache.
- GPU recomendadas: para Q4_K_M en adelante, GPUs con 16-24 GB de VRAM como RTX 4090, RTX 4080, A10G o L4. Para Q6_K y Q8_0, se recomienda 24 GB o más (RTX 3090/4090, A100 40 GB, H100).
- Cabe en GPU de consumo: sí, las cuantizaciones Q2_K a Q5_K_M caben en GPUs de 16 GB (con contexto moderado); Q4_K_S y Q4_K_M son las recomendadas por el autor por su equilibrio velocidad/calidad. Q6_K y Q8_0 requieren 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base es compatible con transformers y endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismVerify (este) | 20,9 mil millones (MoE) | no disponible | Detección de alucinaciones y groundedness | Apache 2.0 | GGUF, safetensors |
| GPT-OSS-20B (base) | 20,9 mil millones (MoE) | no disponible | Propósito general | Apache 2.0 | safetensors |
| Otros verificadores de alucinaciones | no disponible | no disponible | Verificación de fidelidad | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y declarado únicamente para inglés; su rendimiento en castellano u otros idiomas no está garantizado.
- Es un modelo especializado en verificación, no un modelo generativo de propósito general; su uso fuera de tareas de detección de alucinaciones puede dar resultados pobres.
- Riesgo de alucinación inherente a todo modelo de lenguaje, incluso en tareas de verificación; no debe usarse como única barrera de seguridad en producción.
- No se han publicado datos de sesgos, evaluación de seguridad ni benchmarks de fidelidad, lo que limita la confianza en su comportamiento en dominios específicos.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar la calidad de la verificación; el autor recomienda Q4_K_S o superiores.
- No hay cuantizaciones imatrix/ponderadas disponibles, lo que puede reducir la calidad frente a alternativas con cuantización ponderada.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base GPT-OSS-20B de OpenAI por si imponen condiciones adicionales.
- El tamaño del repositorio (170,3 GB) incluye todas las cuantizaciones; la descarga de una sola variante es mucho menor.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/GPT-OSS-20B-PrismVerify-GGUF
- Modelo base: https://huggingface.co/flintglass/GPT-OSS-20B-PrismVerify
- Página de descargas del autor: https://hf.tst.eu/model#GPT-OSS-20B-PrismVerify-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
