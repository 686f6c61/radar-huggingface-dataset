# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-051

## Resumen
Este repositorio contiene un checkpoint intermedio (paso 51) de la serie `qwen3-4b_dense_impl-verl_s11` publicada por el grupo `hyu-nlp-eva5` el 28 de diciembre de 2026. Deriva del modelo base Qwen3-4B-Instruct-2507 de Alibaba/Qwen y corresponde a un ajuste fino orientado al dominio de medicina mediante una tecnica de "rubricas online" (online rubrics) implementada sobre el framework de entrenamiento RLHF de veRL. El objetivo del modelo es asistir en tareas clinicas y biomedicales de generacion de texto.

El modelo es un transformer denso de aproximadamente 4.410 millones de parametros totales con arquitectura Qwen3, del que no se publican detalles sobre contexto ampliado ni sobre parametros activos (no es un modelo MoE). Se trata de un artefacto de investigacion con 0 descargas y 0 me gusta en el momento de redactar esta ficha. La relevancia principal es el interes de seguimiento experimental: un checkpoint crudo de un entrenamiento de RL sobre razo-rubricas aplicado a un modelo instruct pequeno de 4B, distribuido en BF16 y en formato veRL original.

La licencia Apache 2.0 del modelo base se mantiene en el artefacto, aunque la model card del autor anota explicitamente "Research use only".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); checkpoints originales de veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen3 densa del modelo base Qwen3-4B-Instruct-2507, un transformer autoregresivo con atencion tipo causual, sin mezcla de expertos. Tiene 4.411.424.256 parametros en pesos completos, lo que se situa en el rango habitual de la serie Qwen3-4B.

El ajuste fino se realizo sobre el framework veRL (Volcano Engine Reinforcement Learning for LLMs), segun indica el sufijo `impl-verl` y la carpeta `original_checkpoint/` con pesos de veRL. El nombre del run, `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, sugiere una primera fase de entrenamiento por refuerzo con rubricas generadas en linea, aplicada al dominio medico, con semilla 11. No se dispone de informacion publicada sobre numero de tokens de entrenamiento, composicion del corpus, si hubo fases previas de SFT o DPO, ni sobre detalles del bucle de recompensa. El checkpoint publicado corresponde al paso 51 del entrenamiento, por lo que no representa el estado final del run.

## Capacidades
- Generacion de texto conversacional en espanol e ingles, heredada del modelo base Qwen3-4B-Instruct-2507, con especializacion esperada en contenido medico.
- Razonamiento de multiples pasos y tareas de comprension lectora clinica, segun la orientacion del corpus de entrenamiento.
- Respuesta a prompts instructivos y dialogos multi-turno.
- No se documenta soporte de tool calling, function calling, agentes o modo de pensamiento (etiquetas think) en la informacion disponible.
- Capacidades multilingues no disponibles; los metadatos del Hub indican "no disponibles" en idiomas.
- Sin capacidades de vision, audio o multimodalidad confirmadas.

## Casos de uso
- Educacion medica: el modelo puede generar explicaciones sobre patologias, pruebas diagnosticas o guias clinicas a partir de preguntas de estudiantes, aprovechando el ajuste sobre corpus medico para formulaciones tecnicas en epidemiologia y farmacologia basica.
- Resumen de articulos biomedicos: dado un texto de estudios o revisiones, puede condensar hallazgos y metodologia, un caso comun en investigacion clinica con modelos instruct de este tamano.
- Apoyo a la redaccion de informes de caso: como borrador de notas clinicas o resumenes estandarizados para revision humana posterior, reduciendo tiempo de documentacion.
- Preguntas frecuentes sanitarias para pacientes: generacion de explicaciones en lenguaje llano sobre procedimientos, medicacion o prevencion, validables por un profesional antes de publicar.
- Investigacion sobre RLHF en dominio biomedico: el checkpoint (paso 51) sirve para estudiar la evolucion de la politica durante un entrenamiento veRL con rubricas online, comparandolo con estados anteriores y el modelo base.
- Evaluacion de dominancia por rubricas: este checkpoint puede usarse para validar pipelines de evaluacion automatica con rubricas en el dominio sanitario sobre bases publicas tipo MedQA o PubMedQA.
- Asistente de estudio para residentes: generacion de preguntas tipo test y explicaciones razonadas sobre material de estudio, con supervision medica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los metadatos del Hub no aportan puntuaciones de MMLU, MedQA, PubMedQA, HumanEval ni de otras evaluaciones.

## Requisitos de hardware
- En BF16 (pesos publicados) el modelo ocupa aproximadamente 8,8 GB de pesos mas overhead de KV cache y activaciones; se recomiendan 12-16 GB de VRAM para inferencia viable.
- Cabe en GPU de consumo como RTX 4090 (24 GB) o RTX 4080 (16 GB) en BF16; tambien en RTX 3090/3080 en cuantizacion a 8 bits o 4 bits.
- En GPU profesional, una A100 40 GB o H100 80 GB permite ajustar batch grande y contexto largo, aunque el modelo es pequeno para esas tarjetas.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (tag `text-generation-inference` en el Hub), vLLM, llama.cpp/GGUF (previa conversion a GGUF) y Ollama (previa conversion a GGUF).
- Latencia y throughput estimados no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| este checkpoint (Qwen3-4B + RL de medicina) | 4,41 B | no disponible | apache-2.0 | Hugging Face, uso de investigacion |
| Qwen/Qwen3-4B-Instruct-2507 | 4,41 B | no disponible en la ficha | apache-2.0 | Hugging Face, muy extendido |
| Llama-3.2-3B-Instruct | 3,21 B | 128K (segun documentacion oficial) | Llama community license | Hugging Face y ecosistema amplio |
| Phi-3.5-mini-instruct | 3,82 B | 128K (segun documentacion oficial) | MIT | Hugging Face y ecosistema amplio |

No hay datos de benchmarks reproducidos en este repositorio que permitan comparar rendimiento con esos modelos; la comparativa es de metadatos y licencia.

## Limitaciones y advertencias
- El autor indica explicitamente "Research use only"; pese a la licencia Apache 2.0, no se recomienda su uso en entornos de produccion sanitaria sin validacion adicional.
- Checkpoint intermedio (paso 51) de un run de entrenamiento; puede presentar rendimiento no consolidado comparado con el modelo base o con el estado final del run.
- Riesgo de alucinacion clinica: el modelo hereda el sesgo de modelos instruct pequenos y el ajuste en dominio medico no elimina la posibilidad de inventar dosis, contraindicaciones o referencias.
- Sin documentacion sobre sesgos, cobertura idiomatica ni limite de contexto; no se recomienda asumir una ventana de contexto superior a la del modelo base.
- No se ha publicado informacion sobre la calidad ni la composicion del corpus de entrenamiento en medicina, lo que impide evaluar sesgos por subespecialidad.
- No existe documentacion de seguridad clinica, validacion con expertos ni puntuaciones en evaluaciones medicas publicas.
- El directorio `original_checkpoint/` contiene pesos veRL diferentes del modelo de inferencia en BF16; deben tratarse como formatos distintos.
- Repositorio con 0 descargas y 0 me gusta en el momento de la ficha: la falta de adopcion publica limita la validacion por terceros.

## Enlaces
- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-051
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio veRL (framework de entrenamiento citado en el nombre): no disponible como enlace en la informacion proporcionada.
