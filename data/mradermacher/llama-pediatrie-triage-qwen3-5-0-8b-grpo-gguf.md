# mradermacher/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO-GGUF

## Resumen

Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO-GGUF es la version cuantizada en formato GGUF del modelo Michiel1/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO, un ajuste fino orientado a triaje pediatrico en neerlandes (incluyendo variante flamenca). La cuantizacion la realiza mradermacher, un conocido proveedor de quants GGUF en Hugging Face, a partir del modelo base publicado por Michiel1.

El modelo parte de una base Qwen3.5 de 0.8B parametros (segun se desprende del identificador, aunque el dato exacto de parametros no esta verificado en la informacion proporcionada) y se ha entrenado mediante GRPO (Group Relative Policy Optimization) con adaptadores LoRA sobre un dataset especifico de triaje pediatrico en neerlandes (Michiel1/pediatrie-triage-nl). Su relevancia radica en ser un modelo pequeno, desplegable en hardware modesto, especializado en un dominio clinico concreto y con licencia Apache 2.0, lo que facilita su integracion en prototipos de asistencia sanitaria.

La ficha describe la version GGUF, que ofrece 12 variantes de cuantizacion desde Q2_K hasta f16, con tamanos que van de 0.5 GB a 1.6 GB, lo que permite ejecutarlo en CPU, GPUs de consumo o entornos embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5, segun identificador; detalles no disponibles) |
| Parametros totales | No disponible (el identificador indica 0.8B, dato no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Neerlandes (nl), incluyendo flamenco |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen3.5-0.8B mediante LoRA y entrenamiento con GRPO, una tecnica de optimizacion de politicas por refuerzo que agrupa respuestas para comparar y mejorar la calidad de las salidas sin necesidad de un modelo critico separado. El dataset de entrenamiento es Michiel1/pediatrie-triage-nl, orientado a tareas de triaje pediatrico en neerlandes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron fases adicionales de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas mas alla del uso de GRPO y LoRA. La cuantizacion GGUF la realiza mradermacher con quantize_version 2 y output_tensor_quantised 1, generando cuants estaticos (no se ofrecen cuants ponderados/imatrix en el momento de la publicacion).

## Capacidades

- Generacion de texto conversacional en neerlandes orientada a triaje pediatrico.
- Clasificacion y orientacion de casos clinicos pediatricos segun sintomas descritos.
- Capacidad de mantener conversaciones multi-turno (tag conversational).
- Entrenamiento especifico con GRPO para mejorar la calidad de respuestas en el dominio de triaje.
- Soporte de adaptadores LoRA en el modelo base (no en el GGUF final).
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento explicito.
- Capacidades multilingues: solo neerlandes (y flamenco) segun la model card.

## Casos de uso

- Triaje inicial en urgencias pediatricas: el modelo puede recibir una descripcion textual de sintomas en neerlandes y sugerir un nivel de prioridad o derivacion, ayudando a clasificar pacientes antes de la consulta medica.
- Asistente conversacional para padres: integrado en una aplicacion de salud infantil, puede hacer preguntas de seguimiento en neerlandes para recoger informacion relevante antes de recomendar consulta presencial.
- Prototipos de investigacion en NLP clinico: util como baseline ligero para experimentos de triaje automatizado en neerlandes, ejecutable en hardware modesto.
- Despliegue en entornos con recursos limitados: gracias a sus cuantizaciones de 0.5-0.9 GB, puede correr en CPUs, Raspberry Pi o GPUs de consumo para demos y pruebas de concepto.
- Formacion y evaluacion de profesionales: puede usarse como herramienta de simulacion de casos pediatricos en neerlandes para entrenamiento de personal sanitario.
- Integracion en pipelines de datos clinicos: para preprocesar y etiquetar descripciones de sintomas pediatricos en neerlandes antes de analisis posteriores.
- Evaluacion comparativa de tecnicas GRPO: como ejemplo reproducible de ajuste fino con GRPO y LoRA en un dominio especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0.5 GB (Q2_K) y 1.6 GB (f16) solo para pesos; anadir margen para contexto y overhead del runtime (tipicamente 0.5-1 GB adicional).
- GPU recomendadas: cualquier GPU con >= 2 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4090, A100 o H100 son mas que suficientes y permitiran contextos mayores y mayor throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (incluso integradas) con cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. El modelo base (no GGUF) puede servirse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (0.8B) se espera baja latencia en GPU y aceptable en CPU con cuants Q4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO-GGUF | ~0.8B (no verificado) | No disponible | Apache 2.0 | GGUF en HF | Especializado en triaje pediatrico en neerlandes |
| Qwen3.5-0.8B base | ~0.8B | No disponible | Segun Qwen | HF | Modelo generalista, sin especializacion clinica |
| Michiel1/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO | ~0.8B | No disponible | Apache 2.0 | HF (transformers) | Modelo base sin cuantizar del que deriva este GGUF |

No se dispone de datos de rendimiento comparativo ni de otros modelos especializados equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en un dominio clinico sensible: no debe usarse como sustituto de diagnostico o juicio medico profesional.
- Riesgo de alucinacion en descripciones de sintomas o recomendaciones clinicas, agravado por el tamano reducido del modelo (~0.8B).
- Solo soporta neerlandes (y flamenco); no hay evidencia de buen rendimiento en castellano u otros idiomas.
- El dataset de entrenamiento es especifico y probablemente de tamano limitado; puede presentar sesgos derivados de su composicion.
- La cuantizacion GGUF introduce perdida de calidad adicional, especialmente en cuants Q2_K y Q3_K; se recomienda Q4_K_M o superior para uso real.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas de triaje no esta cuantificado.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el dominio medico exige cumplimiento regulatorio adicional (MDR, RGPD, etc.) que no cubre la licencia.
- El modelo base usa LoRA; el GGUF final fusiona o no los adaptadores segun el proceso de mradermacher (no se detalla en la informacion).
- No se garantiza soporte de tool calling ni de agentes; no se documenta.

## Enlaces

- Hugging Face (modelo GGUF): https://huggingface.co/mradermacher/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO-GGUF
- Modelo base: https://huggingface.co/Michiel1/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO
- Dataset: https://huggingface.co/datasets/Michiel1/pediatrie-triage-nl
- Pagina de conveniencia de mradermacher: https://hf.tst.eu/model#Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO-GGUF
- FAQ de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuants: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
