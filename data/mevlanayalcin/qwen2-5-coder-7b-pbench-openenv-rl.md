# mevlanayalcin/qwen2.5-coder-7b-pbench-openenv-rl

## Resumen

El modelo `mevlanayalcin/qwen2.5-coder-7b-pbench-openenv-rl` es un conjunto de adaptadores LoRA de tipo PEFT publicados sobre el modelo base Qwen2.5-Coder-7B-Instruct. Lo desarrolla el usuario mevlanayalcin como participacion individual en el hackathon de reproduccion NeurIPS 2026, y su proposito es mejorar el comportamiento de un agente LLM en tareas de contraste de hipotesis estadisticas programadas en R, dentro de un entorno de refuerzo por turnos (estilo OpenEnv/Harbor). No es un modelo nuevo: es un ajuste fino del modelo de Qwen que modifica los pesos de las proyecciones de atencion y MLP mediante LoRA.

El problema que aborda es concreto: hacer que un agente de codigo mantenga conversaciones multi-turno con un servidor de entorno, ejecute pruebas estadisticas correctas en R y reduzca los bucles de formato (nudges) que degradan la resolucion de tareas. El modelo se entrena exclusivamente con rollouts sinteticos disjuntos del benchmark P-Bench, con 22 familias de tests estadisticos, y se evalua sobre el conjunto held-out de 425 tareas del P-Bench.

Es relevante ahora por dos motivos: por un lado, documenta con trazabilidad inusual (SHA-256 de pesos, IDs de trabajos SLURM, evaluacion exacta de los pesos subidos) el proceso de RL y DPO sobre un modelo de codigo de 7B; por otro, ilustra la varianza entre ejecuciones (hasta +-2,4 pp) y el riesgo de sobreajuste en pipelines de RL con datos sinteticos, algo de interes practico para quien disene agentes de codigo en produccion. La arquitectura subyacente es un transformer decoder-only de 7B parametros con contexto nativo de 32k tokens en la familia Qwen2.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptadores LoRA PEFT sobre proyecciones de atencion y MLP |
| Parametros totales | 7B (modelo base Qwen2.5-Coder-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso max_seq_len = 3072; el modelo base Qwen2.5 soporta 32k) |
| Tipos de cuantizacion | no disponible (los adaptadores se publican en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores PEFT LoRA; requiere el modelo base para inferencia) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7B parametros. Sobre el se aplican dos conjuntos de adaptadores LoRA: el del directorio raiz (`v3_r32_export`) con r=32, alpha=64, sobre las 7 proyecciones de atencion y MLP, entrenado con aprendizaje por refuerzo (RFT) sobre 519 trayectorias ganadoras de un conjunto sintetico de 22 familias de tests estadisticos, 3 epocas, 195 pasos, learning rate 1e-4 y max_seq_len 3072. El subdirectorio `rpo_v6_kl_anchored/` contiene un adaptador DPO-Positive con anclaje KL a referencia congelada (r=16, alpha=32, beta=2.0, alpha_nll=0.5), entrenado con 132 pares exactos de la misma tarea mas 311 anclas limpias.

El entrenamiento se realizo integramente en un servidor HTTP estilo OpenEnv/Harbor con endpoints `/reset`, `/step`, `/state`, `/schema`, `/health` y `/metadata`, con `R_libs` en modo solo lectura y 6.060 episodios endurecidos sin errores HTTP 500 desde la version v3. La innovacion tecnica destacable es el anclaje KL a referencia congelada mediante `model.disable_adapter()` para reducir los bucles de formato: el adaptador `v6_rpo` reduce los nudges totales un 59,7 % frente al base (539 a 217) y los episodios con nudge final un 45,8 % (48 a 26, McNemar p=0,0071). Los datos de entrenamiento son estrictamente disjuntos del benchmark P-Bench (0 solapamiento de tareas o ficheros con `May2222/P-Bench`).

## Capacidades

- Generacion de texto y codigo en el dominio de R y estadistica inferencial (tests de hipotesis, familias de pruebas estadisticas).
- Razonamiento multi-turno dentro de un entorno de refuerzo con protocolo HTTP (reset/step/state/schema/health/metadata).
- Ejecucion de codigo R en sandbox de solo lectura (`R_libs`), con interpretacion de resultados y continuacion de la conversacion.
- Reduccion de errores de formato y de bucles de nudge gracias al adaptador DPO-Positive anclado.
- Capacidades heredadas del modelo base Qwen2.5-Coder-7B-Instruct: generacion de codigo general, tool calling y function calling (no verificadas especificamente en este ajuste).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Agente de contraste de hipotesis estadisticas en R: el adaptador se usa dentro de un bucle OpenEnv donde el modelo recibe el estado del entorno, propone un test estadistico, ejecuta codigo R en el sandbox y evalua el resultado; es adecuado porque fue entrenado exactamente con ese protocolo y reduce los errores de formato que rompen el bucle.
- Evaluacion automatizada de pipelines de RL para agentes de codigo: sirve como checkpoint de referencia para comparar recetas (RFT, DPO, SFT filtrado) sobre el mismo benchmark P-Bench con 425 tareas held-out y métricas de strict/raw/reward.
- Reproduccion de experimentos de investigacion: util para replicar el paper Fisher-R1 (arXiv:2608.07437) y verificar la varianza entre ejecuciones (+-2,4 pp) con los pesos SHA-verificados publicados.
- Generacion asistida de scripts de analisis estadistico en R: el modelo puede producir codigo para tests de hipotesis dentro de las 22 familias vistas en entrenamiento, con menor tasa de errores de sintaxis o de formato.
- Formacion y evaluacion de agentes multi-turno: el adaptador `v6_rpo` es util como ejemplo de tecnica de anclaje KL para reducir bucles de formato en produccion, aplicable a otros dominios de agentes.
- Investigacion sobre sobreajuste en RL con datos sinteticos: los checkpoints `v4_iter1` y `v4_iter2` muestran degradacion clara (38,59 % y 31,06 % strict frente a 40,24 % del base), lo que permite estudiar regimenes de colapso.
- Integracion en pipelines de CI para validacion de codigo R estadistico: el modelo puede revisar y corregir scripts de tests de hipotesis antes de su ejecucion en produccion.

## Benchmarks y rendimiento

Evaluacion held-out sobre P-Bench (N=425), temperatura 0,3, top_p 0,9, max_turns 14, max_tokens 2048, 16 workers, servidor OpenEnv endurecido:

| Checkpoint | Receta | Easy strict | Hard strict | All strict | All raw | Mean reward | Turnos | Nudges (final) | Survival-55 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base | Qwen2.5-Coder-7B-Instruct sin entrenar | 52,71 % | 28,83 % | 40,24 % | 54,12 % | 0,4825 | 7,17 | 539 (48) | 65,45 % |
| v3_rft (merged-only) | RFT 22 familias, 519 ganadores, 3 ep, r=32, lr=1e-4 | 54,68 % | 33,33 % | 43,53 % | 59,53 % | 0,5243 | 6,33 | 580 (60) | 61,82 % |
| v3_r32_export (raiz) | Retrain misma receta, r=32 | 55,67 % | 30,18 % | 42,35 % | 58,12 % | 0,5124 | 6,76 | 704 (71) | 61,82 % |
| v4_iter1 | 1.000 ganadores sin filtrar, 3 ep, r=32, lr=1,2e-4 cos | 52,71 % | 25,68 % | 38,59 % | 53,65 % | 0,4776 | 8,07 | 956 (85) | 52,73 % |
| v4_iter2 | 1.849 ganadores sin filtrar, 3 ep, r=32, lr=1,2e-4 cos | 40,89 % | 22,07 % | 31,06 % | 46,59 % | 0,4019 | 9,38 | 1.402 (127) | 45,45 % |
| v5_clean | SFT filtrado, 1.247 ganadores, r=16, lr=5e-5 | 45,81 % | 29,73 % | 37,41 % | 50,59 % | 0,4509 | 7,86 | 957 (90) | 43,64 % |
| v6_rpo (rpo_v6_kl_anchored/) | DPO-Positive anclado KL, 132 pares + 311 anclas, r=16 | 55,17 % | 28,83 % | 41,41 % | 56,94 % | 0,5027 | 6,47 | 217 (26) | 67,27 % |

Significancia reportada por el autor: el checkpoint de la raiz obtiene +2,12 pp strict frente al base con McNemar p=0,42 (no significativo) y +4,00 pp raw con p=0,162; el `v6_rpo` reduce los nudges finales con McNemar p=0,0071 frente al base y p=5,85e-5 frente a v3. La ejecucion original `v3` (SLURM 52327201) alcanzo 43,53 % strict y 59,53 % raw con p=0,0487, pero no se conservo como adaptador PEFT independiente.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en precision completa (fp16): aproximadamente 14-16 GB solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits, en torno a 7-8 GB; en 4 bits, alrededor de 4-5 GB.
- Los adaptadores LoRA son ligeros (repo de 0,7 GB) y se aplican sobre el modelo base; no anaden requisitos significativos de memoria.
- GPU recomendadas: A100 40 GB u 80 GB, H100 80 GB para evaluacion a gran escala con 16 workers; RTX 4090 24 GB suficiente para inferencia en fp16 con contexto moderado; RTX 3090 24 GB y RTX 4080 16 GB viables en 8 bits.
- Cabe en GPU consumer: si, en RTX 4090, 3090 y 4080 con cuantizacion; en GPUs de 8 GB solo con cuantizacion de 4 bits y contexto reducido.
- Opciones de despliegue: vLLM con soporte de adaptadores LoRA, TGI, llama.cpp u Ollama tras fusionar los adaptadores en el modelo base (los adaptadores PEFT no se cargan directamente en llama.cpp sin conversion). El servidor OpenEnv/Harbor del autor se ejecuta como servicio HTTP aparte.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento uso max_seq_len 3072 y max_tokens 2048 por turno, con hasta 14 turnos por episodio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento P-Bench (strict) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| qwen2.5-coder-7b-pbench-openenv-rl (raiz) | 7B (LoRA r=32) | no disponible (base 32k) | 42,35 % | MIT | Hugging Face |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | 32k | 40,24 % | Apache 2.0 (Qwen) | Hugging Face |
| qwen2.5-coder-7b-pbench-openenv-rl (v6_rpo) | 7B (LoRA r=16) | no disponible (base 32k) | 41,41 % | MIT | Hugging Face |
| DeepSeek-Coder-7B-Instruct | 7B | 16k | no disponible | DeepSeek License | Hugging Face |

La comparativa con alternativas de la misma categoria (modelos de codigo de 7B) solo es posible en parametros y contexto; no se dispone de resultados de P-Bench para DeepSeek-Coder-7B-Instruct ni para otros modelos en la informacion proporcionada. Las diferencias de rendimiento dentro de la propia familia de checkpoints (40,24 % a 43,53 % strict) son del mismo orden que la varianza entre ejecuciones reportada (+-2,4 pp), por lo que la mejora frente al base no es concluyente.

## Limitaciones y advertencias

- Las mejoras en strict frente al modelo base no son estadisticamente significativas (McNemar p=0,42 en el checkpoint de la raiz); el autor reconoce varianza entre ejecuciones de hasta +-2,4 pp.
- Riesgo de sobreajuste al dominio: el entrenamiento se limita a 22 familias de tests estadisticos en R y a un protocolo HTTP concreto (OpenEnv/Harbor); el rendimiento fuera de ese entorno no esta documentado.
- El checkpoint `v4_iter2` muestra degradacion severa (31,06 % strict, 9,38 turnos, 1.402 nudges), lo que evidencia sensibilidad a la composicion y filtrado de los datos de RL.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base Qwen2.5 puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; en tareas estadisticas, la generacion de codigo R incorrecto pero sintacticamente valido es un riesgo real.
- Limitaciones de contexto e idioma: no se documentan idiomas soportados; el entrenamiento uso max_seq_len 3072, inferior al contexto nativo del base (32k), lo que puede limitar el rendimiento en conversaciones muy largas.
- Restricciones de licencia: los adaptadores se publican bajo MIT, pero el uso comercial esta sujeto tambien a la licencia del modelo base Qwen2.5-Coder-7B-Instruct (Apache 2.0), que debe verificarse por separado.
- Los adaptadores PEFT requieren cargar el modelo base Qwen2.5-Coder-7B-Instruct; no son autonomos y no se pueden usar con llama.cpp u Ollama sin fusion previa.
- El checkpoint original `v3` con mejor significancia estadistica (p=0,0487) no se conservo como adaptador PEFT, solo fusionado; el peso publicado en la raiz es un reentrenamiento con la misma receta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mevlanayalcin/qwen2.5-coder-7b-pbench-openenv-rl
- Paper Fisher-R1: https://arxiv.org/abs/2608.07437
- Space interactivo Harbor/OpenEnv: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/pbench-2608-07437-harbor-rl
- Dataset de benchmark y checkpoints RL: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/pbench-2608-07437-harbor-rl
- Trazas de agente y auditoria: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/neurips2026-repro-agent-traces
- Coleccion del portfolio: https://huggingface.co/collections/mevlanayalcin/neurips-2026-ml-intern-repro-portfolio-6-papers-6b0db8ef7e67dc1cfd086f09
- Dataset P-Bench original: https://huggingface.co/datasets/May2222/P-Bench
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
