# Dhanushree0705/adaption_train_fraud_subset_csv

## Resumen

`adaption_train_fraud_subset_csv` es un adaptador LoRA (Low-Rank Adaptation) publicado en Hugging Face por el usuario Dhanushree0705, entrenado sobre el modelo base `mistralai/Mixtral-8x7B-Instruct-v0.1`, un transformer Mixture-of-Experts de 46.700 millones de parametros totales y 12.900 millones activos por token. El adaptador se ha generado mediante SFT (supervised fine-tuning) con la plataforma AutoScientist de Adaption Labs, usando el dataset `train_fraud_subset.csv`.

El adaptador modifica unicamente las proyecciones de atencion (`k_proj`, `o_proj`, `q_proj`, `v_proj`) del modelo base con un rango LoRA de 16 y alpha de 32. El repositorio ocupa aproximadamente 0,1 GB, lo que confirma que se trata exclusivamente de los pesos del adaptador y no del modelo completo.

La relevancia de esta ficha es limitada: el adaptador esta entrenado sobre solo 1.622 filas con dominios declarados de recursos humanos (56%) y carrera-entorno laboral (44%), y el unico resultado de evaluacion reportado es un win rate del 46% frente al modelo base en el dominio `hr`, es decir, ligeramente por debajo del empate. No hay pipeline declarado, no hay descargas y no se documenta el contenido real del dataset de fraude que da nombre al adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Mixture-of-Experts (Mistral/Mixtral) |
| Parametros totales | 46.700 millones (modelo base Mixtral-8x7B-Instruct-v0.1); adaptador LoRA de rango 16 |
| Parametros activos | 12.900 millones por token (modelo base MoE 8x7B, top-2 routing) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mixtral soporta 32.768 tokens, pero el adaptador no lo declara) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mixtral-8x7B-Instruct-v0.1, un transformer decoder-only con arquitectura Mixture-of-Experts de 8 expertos y routing top-2 por token, 46.700 millones de parametros totales y 12.900 millones activos. El entrenamiento del adaptador es SFT con LoRA: rango 16, alpha 32, dropout 0,1, modulos entrenables limitados a `k_proj`, `o_proj`, `q_proj` y `v_proj`, learning rate 3e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,07, weight decay 0,01 y 2 epocas con batch size maximo. El formato de datos es `chat` y `train_on_inputs` esta desactivado, por lo que solo se calcula la perdida sobre las respuestas.

El dataset de entrenamiento consta de 1.622 filas con distribucion declarada de dominios `hr` (56%) y `career-workplace` (44%). No se documenta el numero de tokens, la composicion real del corpus `train_fraud_subset.csv`, ni si hubo etapas de RLHF o DPO adicionales. La unica innovacion tecnica reseñable es el uso de AutoScientist de Adaption Labs para la orquestacion automatica del entrenamiento; no se describen tecnicas de decodificacion especulativa, atencion lineal ni otras optimizaciones propias.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Mixtral-8x7B-Instruct-v0.1.
- Razonamiento y respuesta a instrucciones heredados del modelo base.
- Generacion de codigo y matematicas heredadas del modelo base (no evaluadas en el adaptador).
- Soporte de tool calling y function calling heredado del modelo base Instruct.
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base.
- Capacidades multilingues limitadas al ingles segun la model card (`language: en`).
- Especializacion declarada en dominios de recursos humanos y entorno laboral, aunque el nombre del adaptador hace referencia a un subconjunto de fraude no documentado.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Prototipado de asistentes de RR. HH.: el adaptador puede generar respuestas sobre politicas internas, procesos de seleccion y comunicacion con empleados, aprovechando las 1.622 filas de dominio `hr` y `career-workplace` del entrenamiento.
- Clasificacion y redaccion de textos laborales: generacion de descripciones de puesto, resumenes de candidatos y respuestas a preguntas frecuentes de empleados en ingles.
- Experimentacion academica con LoRA y PEFT: el adaptador sirve como ejemplo reproducible de fine-tuning SFT sobre Mixtral con hiperparametros documentados (r=16, alpha=32, 2 epocas).
- Evaluacion de pipelines de Adaption Labs: util para comparar el flujo AutoScientist frente a entrenamientos manuales con PEFT.
- Base para fine-tuning adicional: al ser un adaptador ligero de 0,1 GB, puede combinarse con otros adaptadores o continuar el entrenamiento sobre datos propios.
- Investigacion sobre deteccion de fraude (con cautela): el nombre del dataset sugiere un uso en deteccion de fraude, pero la model card no documenta el contenido ni las metricas de ese dominio, por lo que no es adecuado para produccion sin validacion previa.
- Demostraciones de inferencia con `merge_and_unload()`: el codigo de la model card permite fusionar el adaptador con el modelo base para reducir latencia en despliegues de prueba.

## Benchmarks y rendimiento

| Dominio | Win rate frente al modelo base |
|---|---|
| hr | 46% |

El unico dato de evaluacion publicado es un win rate del 46% en el dominio `hr` sobre un conjunto de test held-out in-distribution. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible. El win rate inferior al 50% indica que el adaptador no supera al modelo base en ese dominio segun la propia evaluacion del autor.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base: aproximadamente 90-95 GB en fp16/bf16 (46.700 millones de parametros), 45-50 GB en int8 y 25-30 GB en int4.
- El adaptador LoRA en si ocupa unos 0,1 GB y puede fusionarse con el modelo base para no añadir overhead en inferencia.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o configuraciones multi-GPU (2x A100 40 GB con tensor parallelism). En consumer GPU, Mixtral 8x7B en cuantizacion 4-bit puede caber en una RTX 4090 (24 GB) o RTX 3090, con margen ajustado.
- Opciones de despliegue: transformers + PEFT (segun la model card), vLLM, TGI, llama.cpp y Ollama para versiones cuantizadas del modelo base con el adaptador fusionado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adaption_train_fraud_subset_csv (este adaptador) | 46,7B totales / 12,9B activos (base) | no disponible | other | Hugging Face |
| mistralai/Mixtral-8x7B-Instruct-v0.1 | 46,7B totales / 12,9B activos | 32.768 tokens | Apache 2.0 | Hugging Face |
| Adaptadores LoRA genericos sobre Mixtral (comunidad) | 46,7B totales / 12,9B activos (base) | 32.768 tokens | variable | Hugging Face |

La comparativa se limita al modelo base y a adaptadores LoRA de la comunidad, ya que no se dispone de datos de rendimiento del adaptador frente a alternativas especializadas en RR. HH. o deteccion de fraude. El adaptador no supera al modelo base en el unico benchmark reportado (46% de win rate), por lo que su valor frente a Mixtral-8x7B-Instruct-v0.1 sin adaptar es cuestionable.

## Limitaciones y advertencias

- El unico win rate reportado (46% en `hr`) es inferior al 50%, lo que sugiere que el adaptador no mejora al modelo base en ese dominio.
- El dataset de entrenamiento es muy pequeño (1.622 filas), lo que limita la generalizacion y aumenta el riesgo de sobreajuste.
- Existe una incoherencia entre el nombre del adaptador (`train_fraud_subset_csv`, orientado a fraude) y la distribucion de dominios declarada (`hr` y `career-workplace`); no se documenta el contenido real del dataset.
- Idioma limitado al ingles segun la model card; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Licencia `other`: no se especifican los terminos exactos, por lo que el uso comercial requiere revision legal previa.
- Riesgo de alucinacion inherente al modelo base Mixtral-8x7B-Instruct-v0.1, no mitigado por el adaptador.
- No hay pipeline declarado, cero descargas y cero likes, lo que indica ausencia de validacion por parte de la comunidad.
- El repositorio solo contiene los pesos del adaptador (0,1 GB); es necesario descargar el modelo base completo (unos 90 GB en fp16) para su uso.
- No se documentan sesgos especificos, pero el modelo base puede heredar sesgos de su corpus de entrenamiento original.
- No apto para produccion sin una evaluacion independiente sobre datos propios del dominio objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dhanushree0705/adaption_train_fraud_subset_csv
- Modelo base: https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1
- Adaption Labs (plataforma AutoScientist): https://adaptionlabs.ai
