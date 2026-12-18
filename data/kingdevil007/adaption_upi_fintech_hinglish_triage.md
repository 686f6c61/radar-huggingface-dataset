# Kingdevil007/adaption_upi_fintech_hinglish_triage

## Resumen

`Kingdevil007/adaption_upi_fintech_hinglish_triage` es un adaptador LoRA para el modelo base `google/gemma-3-4b-pt`, publicado por el usuario Kingdevil007 y entrenado con la plataforma AutoScientist de Adaption Labs mediante ajuste supervisado (SFT) sobre un dataset de instrucciones denominado `upi_fintech_hinglish_triage`. No se trata de un modelo completo, sino de pesos incrementales (0,3 GB en el repositorio) que deben cargarse sobre el modelo base Gemma 3 de 4.000 millones de parametros.

El adaptador esta orientado a tareas de triaje en el dominio fintech y pagos UPI, con datos que, segun el nombre del dataset, combinan ingles e hindi (hinglish). El entrenamiento se realizo en precision mixta BF16 con pesos maestros FP32, y el adaptador se guarda en FP32 sin cuantizar, con rango LoRA 32 y alpha 64 aplicado a los modulos de atencion y MLP de la arquitectura Gemma 3.

Su relevancia es limitada: el repositorio registra 0 descargas y 0 likes, la model card solo reporta una tasa de victoria agregada del 66 % frente al modelo base en un conjunto de evaluacion general, y la licencia figura como "other" heredada del modelo base, por lo que cualquier uso comercial requiere revisar los terminos de Gemma 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer denso (Gemma 3, `gemma3_text`) |
| Parametros totales | 4B en el modelo base; numero de parametros entrenables del adaptador no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | El adaptador se guarda en FP32 sin cuantizar; el modelo base admite las cuantizaciones habituales de Gemma 3 (no detalladas en la model card) |
| Idiomas soportados | `en` declarado en la model card; el nombre del dataset sugiere datos en hinglish (ingles-hindi), no confirmado como idioma oficial |
| Licencia | `other` (heredada de `google/gemma-3-4b-pt`) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-pt`, un transformer denso de 4.000 millones de parametros de la familia Gemma 3 de Google. El ajuste se realizo con SFT en formato de instrucciones (`instruction`), con rango LoRA `r=32`, `alpha=64`, dropout 0,05 y modulos entrenables `k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj`. Los hiperparametros incluyen 3 epocas, tasa de aprendizaje 5e-5, scheduler coseno con 0,5 ciclos, warmup del 10 %, `weight_decay=0`, `max_grad_norm=1` y `train_on_inputs=false`.

El entrenamiento se ejecuto con AutoScientist de Adaption Labs en BF16 mixto, manteniendo los pesos LoRA como maestros FP32 y exportandolos en FP32 sin cuantizacion. El dataset consta de 19.599 filas con la siguiente distribucion por dominio: personal-finance (40 %), corporate-business (13 %), technology (12 %), writing-editing-communication (10 %), legal (5 %), how-to (5 %), math (5 %), science (4 %), language (3 %), product-advice (2 %), academic-education (1 %), culture (1 %) e history (1 %). No se mencionan tecnicas de RLHF, DPO ni innovaciones de decodificacion.

## Capacidades

- Generacion de texto condicionada a instrucciones en el formato `### Instruction: ... ### Response:` (el modelo base no dispone de plantilla de chat).
- Especializacion declarada en triaje fintech y pagos UPI, segun el nombre del adaptador y el dataset de entrenamiento.
- Ajuste fino sobre dominios de finanzas personales, negocio corporativo, tecnologia, legal, matematicas y ciencia, segun la distribucion del dataset.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo `en` declarado; el hinglish aparece unicamente en el nombre del dataset.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Triaje de tickets de soporte fintech: el adaptador puede clasificar y enrutar consultas de usuarios sobre pagos UPI, aprovechando el ajuste sobre el 40 % de datos de finanzas personales del dataset.
- Clasificacion de incidencias en ingles e hinglish: adecuado para equipos de atencion al cliente en India que reciben mensajes mezclando ingles e hindi, siempre que se valide el rendimiento real en ese idioma, ya que la model card solo declara `en`.
- Asistencia en back office de pagos: generacion de respuestas estandarizadas para consultas sobre transferencias, reembolsos o disputas, con el modelo base congelado y el adaptador fusionado para reducir latencia.
- Prototipado rapido de asistentes financieros: al ser un adaptador de 0,3 GB, permite experimentar con especializacion de dominio sin reentrenar el modelo base de 4B.
- Evaluacion de pipelines de SFT: util como referencia para comparar el efecto de un ajuste LoRA r=32 sobre Gemma 3 4B en tareas de instrucciones.
- Investigacion academica sobre adaptadores de bajo rango: el repositorio documenta hiperparametros completos de AutoScientist, lo que facilita reproducir el experimento.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 66 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la tasa de victoria agregada del 66 % frente al modelo base en un conjunto de evaluacion general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Gemma 3 4B en BF16 requiere aproximadamente 8-9 GB de VRAM, y en cuantizacion de 4 bits alrededor de 3-4 GB (estimacion basada en el tamano del modelo base, no en datos de la model card).
- GPU recomendadas: no especificadas en la informacion proporcionada; por tamano del modelo base, cabria en GPUs consumer como RTX 4090 o RTX 3090 en BF16, y en GPUs de menor VRAM con cuantizacion.
- Cabe en GPU consumer: si, segun el tamano del modelo base (4B), aunque no hay datos de despliegue publicados para este adaptador.
- Opciones de despliegue: la model card muestra inferencia con `transformers` + `peft` (fusionando el adaptador con `merge_and_unload()`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_upi_fintech_hinglish_triage (este adaptador) | 4B (base) + LoRA r=32 | No disponible | 66 % win rate vs. base (general) | other | Hugging Face, 0 descargas |
| google/gemma-3-4b-pt (modelo base) | 4B | No disponible en esta ficha | Referencia base | Gemma Terms of Use | Hugging Face, ampliamente disponible |
| Adaptadores LoRA comparables de la misma plataforma | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con modelos de la misma categoria; las alternativas mas directas serian otros adaptadores LoRA sobre Gemma 3 4B, pero no se han identificado en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio sin traccion: 0 descargas y 0 likes; no hay evidencia de uso en produccion ni validacion independiente.
- La model card solo declara el idioma `en`, pese a que el nombre del dataset sugiere hinglish; el rendimiento en hinglish no esta verificado.
- El modelo base `google/gemma-3-4b-pt` no tiene plantilla de chat, por lo que el adaptador espera el formato literal `### Instruction: ... ### Response:`; un formato incorrecto degrada las respuestas.
- Licencia `other` heredada de Gemma 3: es obligatorio revisar los terminos de uso de Gemma antes de cualquier despliegue comercial.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de seguridad; el ajuste SFT sobre un dataset de 19.599 filas no garantiza robustez fuera de distribucion.
- La unica metrica reportada (66 % de win rate en dominio general) procede del propio autor y no incluye intervalos de confianza ni detalles del conjunto de evaluacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El adaptador se guarda en FP32, lo que aumenta ligeramente el espacio en disco respecto a una exportacion en BF16, aunque el impacto es minimo (0,3 GB).

## Enlaces

- Hugging Face: https://huggingface.co/Kingdevil007/adaption_upi_fintech_hinglish_triage
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Plataforma de entrenamiento (Adaption): https://adaptionlabs.ai
