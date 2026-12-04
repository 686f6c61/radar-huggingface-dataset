# mevlanayalcin/qwen2.5-coder-7b-pbench-openenv-rl

## Resumen

El modelo `mevlanayalcin/qwen2.5-coder-7b-pbench-openenv-rl` es un conjunto de adaptadores LoRA (PEFT) entrenados sobre el modelo base `Qwen/Qwen2.5-Coder-7B-Instruct`. Lo desarrolla el usuario mevlanayalcin en el contexto del hackathon de reproducibilidad NeurIPS 2026, como parte del trabajo descrito en el paper *Fisher-R1: Training LLM Agents for Reliable Hypothesis Testing* (arXiv:2608.07437). No es un modelo completo, sino pesos de adaptador que modifican el comportamiento del modelo base para tareas de contraste de hipotesis estadistico mediante agentes que ejecutan codigo R en un entorno OpenEnv con servidor HTTP de reinforcement learning.

El objetivo del entrenamiento es mejorar la fiabilidad de un agente LLM al realizar pruebas de hipotesis estadisticas en R, reduciendo fallos de formato y aumentando la tasa de exito estricta en el benchmark P-Bench. El repositorio contiene dos adaptadores: uno en la raiz (SFT por RL con 22 familias de tests, r=32) y otro en el subdirectorio `rpo_v6_kl_anchored/` (DPO-Positive anclado a referencia con KL, r=16). El modelo base Qwen2.5-Coder-7B-Instruct aporta la arquitectura transformer de 7 mil millones de parametros y la ventana de contexto de 32 768 tokens.

La relevancia actual reside en que documenta un pipeline completo de RL para agentes con evaluacion reproducible (7 checkpoints, 2 975 filas de evaluacion, verificacion SHA-256 de pesos) y en que muestra mejoras medibles sobre el modelo base en un benchmark especifico de razonamiento estadistico con ejecucion de codigo. Es un artefacto de investigacion, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) + adaptadores LoRA PEFT |
| Parametros totales | 7 mil millones (modelo base); adaptadores LoRA: r=32/alpha=64 (raiz), r=16/alpha=32 (rpo_v6_kl_anchored) sobre las 7 proyecciones de atencion y MLP |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (heredada del modelo base Qwen2.5-Coder-7B-Instruct); entrenamiento con max_seq_len=3072 |
| Tipos de cuantizacion | no disponible (el repositorio solo publica adaptadores en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (el modelo base soporta multiples idiomas, pero la model card no lo declara) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores PEFT LoRA; requiere el modelo base Qwen2.5-Coder-7B-Instruct) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 7 mil millones de parametros con atencion causal estandar, sobre el que se aplican adaptadores LoRA de bajo rango en las proyecciones de atencion y MLP (7 modulos). El entrenamiento se realizo en dos variantes. La primera (raiz del repositorio, `v3_r32`) es un ajuste supervisado por reinforcement learning sobre 519 trayectorias ganadoras verificadas de 22 familias de tests estadisticos, con 3 epocas, 195 pasos y learning rate 1e-4. La segunda (`rpo_v6_kl_anchored/`) es un DPO-Positive anclado a referencia con KL, usando 132 pares exactos de la misma tarea mas 311 anclas limpias, con beta=2.0 y alpha_nll=0.5, sobre adaptadores r=16/alpha=32.

El pipeline de RL se ejecuto sobre un servidor HTTP OpenEnv (endpoints `/reset` y `/step`) con una libreria R de solo lectura e inmutable (`R_libs`), registrando 8 930 episodios en vivo sin errores HTTP 500. Los datos de entrenamiento son sinteticos y estrictamente disjuntos del benchmark de evaluacion `May2222/P-Bench` (0 solapamiento de tareas o ficheros). La innovacion principal es el anclaje KL a una referencia congelada mediante `model.disable_adapter()`, que reduce el bucle de "nudges" de formato (correcciones forzadas del entorno) en un 62,6 % y los fallos por terminar en nudge en un 56,7 %.

## Capacidades

- Generacion de codigo en R para tests de hipotesis estadisticos (22 familias de tests cubiertas en el entrenamiento).
- Razonamiento multi-turno con ejecucion de codigo en un entorno controlado (servidor OpenEnv con `/reset` y `/step`).
- Reduccion de fallos de formato en la salida del agente (menos nudges y menos terminaciones invalidas).
- Capacidad de agente con pasos multiples: el modelo decide acciones, ejecuta codigo y observa resultados en bucle.
- Soporte de tool calling implicito a traves del protocolo OpenEnv (no se documenta un esquema de function calling generico).
- Capacidades multilingues: no documentadas en la model card; hereda las del modelo base, pero el entrenamiento se centra en R y en el benchmark en ingles.
- Modo de razonamiento: no se documenta un modo "thinking" explicito ni etiquetas think en la model card.

## Casos de uso

- Agente de contraste de hipotesis en R: el modelo recibe un enunciado estadistico, escribe codigo R, lo ejecuta en un entorno aislado y devuelve la conclusion; es adecuado porque fue entrenado especificamente sobre 22 familias de tests con ejecucion real.
- Evaluacion de pipelines de RL para agentes: sirve como checkpoint de referencia para reproducir el paper Fisher-R1 y comparar recetas de SFT, DPO y DPO-Positive con anclaje KL.
- Investigacion en reduccion de fallos de formato en agentes: el adaptador `rpo_v6_kl_anchored` reduce nudges un 62,6 %, util para estudiar como el anclaje KL corrige derivas de formato en modelos pequenos.
- Automatizacion de analisis estadistico en notebooks: el modelo puede generar y ejecutar tests sobre datos tabulares en R, con la ventaja de que el adaptador esta afinado para no salirse del formato esperado.
- Benchmarking de agentes code-execution: util como baseline afinado frente al modelo base y frente a `May2222/Fisher-R1-7B` en tareas P-Bench.
- Docencia e investigacion en metodos estadisticos: permite construir un asistente que propone el test adecuado y lo ejecuta, con trazas verificables de cada paso.
- Reproducibilidad de experimentos NeurIPS: los pesos estan verificados por SHA-256 y acompanados de 2 975 filas de evaluacion, lo que facilita replicar resultados en entornos SLURM.

## Benchmarks y rendimiento

Resultados sobre el conjunto de evaluacion P-Bench (`N = 425`, servidor OpenEnv en vivo). Strict = exito estricto; Raw = puntuacion bruta; Survival-55 = porcentaje de tareas que sobreviven 55 turnos.

| Checkpoint | Easy Strict | Hard Strict | All Strict | All Raw | Mean Reward | Turnos | Survival-55 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base (Qwen2.5-Coder-7B-Instruct) | 52,71 % | 28,83 % | 40,24 % | 54,12 % | 0,4825 | 7,17 | 65,45 % |
| v3 Champion (raiz, r=32) | 54,68 % | 33,33 % | 43,53 % | 59,53 % | 0,5243 | 6,33 | 61,82 % |
| v4_iter1 | 52,71 % | 25,68 % | 38,59 % | 53,65 % | 0,4776 | 8,07 | 52,73 % |
| v4_iter2 | 40,89 % | 22,07 % | 31,06 % | 46,59 % | 0,4019 | 9,38 | 45,45 % |
| v5_clean | 45,81 % | 29,73 % | 37,41 % | 50,59 % | 0,4509 | 7,86 | 43,64 % |
| v6_rpo (rpo_v6_kl_anchored, r=16) | 55,17 % | 28,83 % | 41,41 % | 56,94 % | 0,5027 | 6,47 | 67,27 % |
| v7_sft_rpo | 56,65 % | 29,28 % | 42,35 % | 58,82 % | 0,5207 | 6,23 | 56,36 % |

Notas: el peso subido en la raiz del repositorio corresponde a `v3_r32` y obtuvo 42,35 % Strict en la evaluacion exacta de 425/425 tareas (+2,12 pp sobre el base, superando el 41,65 % de `May2222/Fisher-R1-7B` stateless). El adaptador `rpo_v6_kl_anchored` obtuvo 41,41 % Strict y 67,27 % Survival-55, con reduccion de nudges de 580 a 217 (McNemar p = 5,85e-5 frente a v3).

## Requisitos de hardware

- VRAM estimada: el modelo base de 7B en bfloat16 requiere aproximadamente 14-16 GB; con cuantizacion de 8 bits, unos 8-10 GB; en 4 bits, unos 5-6 GB. Los adaptadores LoRA anaden una cantidad marginal (repo de 0,7 GB).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para entrenamiento e inferencia en bfloat16; RTX 4090 (24 GB) suficiente para inferencia en bfloat16 o cuantizada.
- GPU de consumo: si, cabe en RTX 4090, RTX 3090 (24 GB) y, con cuantizacion 4 bits, en GPUs de 8 GB como RTX 3070.
- Despliegue: compatible con `transformers` + `peft` (carga del adaptador sobre el base), vLLM (soporte de adaptadores LoRA), TGI y llama.cpp/Ollama mediante conversion del modelo base fusionado a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento uso max_seq_len=3072 y 6,23-7,17 turnos medios por tarea en evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | P-Bench Strict | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este modelo (v3_r32, raiz) | 7B + LoRA | 32 768 | 42,35 % | MIT | Hugging Face |
| Este modelo (rpo_v6_kl_anchored) | 7B + LoRA | 32 768 | 41,41 % | MIT | Hugging Face |
| May2222/Fisher-R1-7B (stateless OpenEnv) | 7B | no disponible | 41,65 % | no disponible | Hugging Face |
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 7B | 32 768 | 40,24 % | Apache 2.0 (modelo base) | Hugging Face |

La comparativa se limita al benchmark P-Bench porque es el unico con resultados publicados en la informacion disponible. No se dispone de datos de MMLU, HumanEval ni GSM8K para estos checkpoints.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar `Qwen/Qwen2.5-Coder-7B-Instruct` para funcionar.
- El entrenamiento se limita a 22 familias de tests estadisticos en R y a datos sinteticos; el rendimiento fuera de ese dominio no esta evaluado.
- Riesgo de alucinacion en la seleccion del test o en la interpretacion del p-valor: el modelo puede producir codigo R sintacticamente valido pero estadisticamente incorrecto.
- Sesgos conocidos: no documentados en la model card; hereda los del modelo base Qwen2.5-Coder.
- Restricciones de licencia: el adaptador es MIT, pero el uso comercial del modelo base esta sujeto a la licencia Apache 2.0 de Qwen; verificar terminos del modelo base.
- El benchmark P-Bench es de evaluacion y esta estrictamente disjunto del entrenamiento, pero el autor es un participante unico del hackathon; la replicacion independiente no esta documentada.
- El adaptador `v3_r32` de la raiz obtuvo 43,53 % Strict en su evaluacion original (SLURM 52327201) pero 42,35 % en la evaluacion exacta del peso subido; pequenas diferencias de reproducibilidad entre ejecuciones.
- No se documentan capacidades multilingues ni modos de razonamiento extendido; el uso en produccion fuera del dominio estadistico no esta validado.
- El entorno OpenEnv requiere un servidor HTTP con `/reset` y `/step` y una libreria R de solo lectura; no es un despliegue de chat convencional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mevlanayalcin/qwen2.5-coder-7b-pbench-openenv-rl
- Paper Fisher-R1: https://arxiv.org/abs/2608.07437
- Space interactivo Harbor/OpenEnv: https://huggingface.co/spaces/mevlanayalcin/pbench-2608-07437-harbor-rl
- Dataset de benchmark y RL (2 975 filas): https://huggingface.co/datasets/mevlanayalcin/pbench-2608-07437-harbor-rl
- Trazas del agente: https://huggingface.co/datasets/mevlanayalcin/neurips2026-repro-agent-traces
- Dataset P-Bench original: https://huggingface.co/datasets/May2222/P-Bench
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Coleccion del portfolio NeurIPS 2026: https://huggingface.co/collections/mevlanayalcin/neurips-2026-ml-intern-repro-portfolio-5-papers-6b0db8ef7e67dc1cfd086f09
