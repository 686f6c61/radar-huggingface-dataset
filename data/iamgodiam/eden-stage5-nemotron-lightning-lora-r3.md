# IAmGodIAm/eden-stage5-nemotron-lightning-lora-r3

## Resumen

EDEN Stage 5 round 3 es un adaptador LoRA de post-entrenamiento sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, desarrollado por el usuario IAmGodIAm en el marco de la White Circle Halo Competition, pista `ft-nemotron`. El objetivo concreto es ensenar una habilidad de ensenanza multi-turno (multi-turn teaching skill) de forma mas temprana y fiable que el modelo base, mediante un proceso de GRPO offline (DAPO) sobre 1.680 grupos de preferencia.

El adaptador no es un modelo completo: es un conjunto de 116 pares LoRA (232 tensores) que debe fusionarse con el modelo base para su uso. El modelo base es un MoE de 30B parametros totales con 3B activos (segun la nomenclatura A3B), en BF16, y el adaptador anade 1,8 GB de pesos. La relevancia actual radica en el resultado reportado: un delta pareado medio de +0,7833 en una evaluacion de ensenanza congelada, frente a un umbral de ronda 2 de +0,1542, lo que supone multiplicar por 5,1 el liston previo.

La licencia es OpenMDW-1.1, heredada del modelo base, sin restricciones de uso comercial ni de redistribucion. El adaptador esta pensado para entornos de investigacion y evaluacion, no para despliegue directo con herramientas estandar, ya que ni vLLM 0.32.0 ni PEFT 0.22.0 estandar pueden cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base Nemotron 3.5 Lightning, 30B-A3B) |
| Parametros totales | 30B en el modelo base; adaptador de 1,8 GB (1.748.937.984 B) |
| Parametros activos | 3B (modelo base, nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el base en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | OpenMDW-1.1 (openmdw.ai/license/1-1/) |
| Formato de pesos | safetensors (adapter_model.safetensors, 232 tensores / 116 pares LoRA) |
| Tipo PEFT | LORA_WITH_EXPERT_LORA (Halo native grouped LoRA) |
| Rango / alpha LoRA | r32 / alpha64 |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (revision a9904d24bcc1d289a1950fa9d2b978c47cf903b9) |
| Pasos de entrenamiento | 180 pasos, DAPO, GA 8, lr 5e-06 |
| Dataset de preferencias | 1.680 grupos (IAmGodIAm/eden-stage5-teaching-sft-r3) |
| Hardware de entrenamiento | 1x B200, 637,4 s |

## Arquitectura y entrenamiento

El adaptador se construye sobre un transformer con mezcla de expertos (MoE) de 30B parametros totales y 3B activos. El entrenamiento es un LoRA fresco partiendo del modelo base, con rango 32 y alpha 64, aplicado mediante un esquema de LoRA agrupado por expertos nativo de Halo (`LORA_WITH_EXPERT_LORA`), que genera 116 pares LoRA distribuidos entre las capas del modelo. No se trata de un fine-tuning completo, sino de un post-entrenamiento ligero que preserva los pesos del base.

El proceso de optimizacion es GRPO offline con variante DAPO, sobre 1.680 grupos de preferencia construidos especificamente para la habilidad de ensenanza multi-turno. Se ejecutaron 180 pasos con learning rate 5e-06 y acumulacion de gradiente 8, completando el entrenamiento en 637,4 segundos sobre una unica GPU B200. La innovacion destacable no esta en la arquitectura del adaptador sino en el esquema de evaluacion: una eval de ensenanza congelada con semillas 617/618/619 y flag `--determinism`, que produce resultados reproducibles (120/120 identicos, 0 discrepancias). El autor reporta honestamente una limitacion: la brecha en el tick 1 no se cierra, ya que ningun episodio de evaluacion ensena en t1 o t2; el primer tick de ensenanza es t3.

## Capacidades

- Ensenanza multi-turno: el adaptador ensena una habilidad de ensenanza conversacional a lo largo de varios turnos, con un primer tick de ensenanza en t3-t4 en 49 de 60 casos.
- Razonamiento multi-paso: heredado del modelo base MoE, orientado a tareas de resolucion secuencial.
- Generacion de texto: capacidad base del modelo Nemotron subyacente.
- Tool calling / function calling: no disponible en la informacion proporcionada para el adaptador; depende del modelo base.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada; la model card no menciona etiquetas think.
- Habilidad especifica entrenada: mejora medible en la metrica de ensenanza congelada (delta medio +0,7833).

## Casos de uso

- Evaluacion de tecnicas de post-entrenamiento: el adaptador sirve como caso de referencia reproducible para comparar GRPO offline con DAPO frente a otros esquemas, gracias a su eval congelada con semillas fijas y determinismo verificado.
- Investigacion en ensenanza conversacional: util para estudiar como un modelo aprende a ensenar conceptos a lo largo de turnos, midiendo el tick en que aparece la primera ensenanza (t3-t4 en 49/60 casos).
- Reproduccion de experimentos de competicion: el repositorio incluye el script de merge y el harness de evaluacion (`run_eval.sh`), lo que permite reproducir el pipeline completo base + adaptador + eval.
- Desarrollo de adaptadores LoRA para MoE: el esquema `LORA_WITH_EXPERT_LORA` con 116 pares sirve como ejemplo tecnico de como aplicar LoRA agrupado por expertos en un MoE de 30B.
- Benchmarking de determinismo en RL: el resultado de 120/120 ejecuciones identicas con `--determinism` es util como referencia para validar la reproducibilidad de pipelines de GRPO.
- Base para fine-tuning posterior: al ser un adaptador ligero sobre un base abierto, puede servir como punto de partida para experimentos adicionales de post-entrenamiento en la misma pista.

## Benchmarks y rendimiento

Evaluacion de ensenanza congelada (held-out), semillas 617/618/619, con `--determinism`:

| Semilla | Base (media) | Tuned (media) | Delta |
|---|---|---|---|
| 617 | 0,0 | 0,775 | +0,7750 |
| 618 | 0,0 | 0,8125 | +0,8125 |
| 619 | 0,0 | 0,7625 | +0,7625 |
| Media pareada | — | — | +0,7833 |

Datos adicionales reportados por el autor:

| Metrica | Valor |
|---|---|
| Delta medio pareado | +0,7833 |
| Umbral ronda 2 | +0,1542 (superado 5,1x) |
| Victorias | 3/3 |
| Determinismo | 120/120 identicas, 0 discrepancias |
| Completions por semilla | 17 / 18 / 17 (ronda 2: 2/2/2) |
| First-teach t3-t4 | 49/60 |
| Never (nunca ensena) | 2/60 (ronda 2: 45/60) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 30B parametros en BF16, lo que requiere aproximadamente 60 GB solo para pesos; el adaptador anade 1,8 GB que deben fusionarse. La VRAM total estimada para inferencia en BF16 ronda los 60-65 GB, sin contar cache KV.
- GPU recomendadas: B200 (usada para entrenamiento), A100 80 GB, H100 80 GB. El modelo base en BF16 no cabe en GPUs consumer de 24 GB sin cuantizacion.
- GPU consumer: no disponible de forma directa; requeriria cuantizacion del modelo base fusionado, no documentada en la informacion proporcionada.
- Opciones de despliegue: vLLM 0.32.0 no puede cargar el adaptador; PEFT 0.22.0 estandar tampoco. El autor indica servir como modelo completo fusionado con `projects/eden-stage5/merge_manual_r3.py` (aplicando los 116 deltas LoRA) o usar `bash projects/eden-stage5/run_eval.sh`, que descarga base + adaptador, fusiona, sirve ambos y ejecuta la eval congelada.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo tardo 637,4 s en 1x B200 para 180 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| EDEN Stage 5 round 3 (este) | 30B totales / 3B activos (base) + LoRA 1,8 GB | no disponible | OpenMDW-1.1 | Hugging Face, requiere merge manual | Adaptador de ensenanza multi-turno, delta +0,7833 en eval congelada |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | no disponible | Hugging Face | Modelo base sin post-entrenamiento de ensenanza; base media 0,0 en la eval |
| Ronda 2 del mismo proyecto | no disponible | no disponible | no disponible | no disponible | Umbral +0,1542; first-teach never 45/60 |

No se dispone de datos de benchmarks estandar para comparar con alternativas de la misma categoria fuera del ecosistema del proyecto.

## Limitaciones y advertencias

- El adaptador no es cargable por vLLM 0.32.0 ni por PEFT 0.22.0 estandar; requiere fusion manual con el script proporcionado o el harness `run_eval.sh`. Esto limita su uso en produccion directa.
- La brecha en el tick 1 no se cierra: ningun episodio de evaluacion ensena en t1 o t2; el primer tick de ensenanza es t3. El autor lo declara como limite honesto.
- El `adapter_config.json` registra una ruta local (`/home/ubuntu/stage5-weights/nemotron-3.5-lightning`) en `base_model_name_or_path`, no el ID de Hugging Face; hay que corregirla manualmente al cargar.
- Los shards del modelo fusionado (59 GB) no estan publicados; solo se distribuye el adaptador.
- No hay datos publicados de sesgos, alucinacion, rendimiento multilingue ni benchmarks estandar en la informacion disponible.
- La licencia OpenMDW-1.1 no impone restricciones de uso comercial ni de redistribucion segun el texto citado, pero conviene verificar el texto completo en el repositorio antes de un despliegue comercial.
- El modelo esta entrenado para una habilidad muy especifica (ensenanza multi-turno) y su evaluacion se limita a esa metrica; no hay evidencia de mejora en otras tareas.
- Solo 30 descargas y 0 likes en el momento de la consulta; es un artefacto de competicion, no un modelo con validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/IAmGodIAm/eden-stage5-nemotron-lightning-lora-r3
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de preferencias: https://huggingface.co/IAmGodIAm/eden-stage5-teaching-sft-r3
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Repositorio del proyecto (fork publico, rama `ft-nemotron`, carpeta `projects/eden-stage5/`): no disponible como URL directa en la informacion proporcionada
- Script de merge: `projects/eden-stage5/merge_manual_r3.py` (referenciado en la model card)
- Harness de evaluacion: `projects/eden-stage5/run_eval.sh` (referenciado en la model card)
- Receta de entrenamiento: `projects/eden-stage5/full-offline-grpo-lightning-ep1-lora-round3.yaml` (referenciada en la model card)
