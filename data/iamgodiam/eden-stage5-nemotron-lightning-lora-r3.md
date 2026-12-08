# IAmGodIAm/eden-stage5-nemotron-lightning-lora-r3

## Resumen

EDEN Stage 5 round 3 es un adaptador LoRA entrenado sobre el modelo base `nvidia/Nemotron-3.5-Lightning-30B-A3B-BF16` (revision `a9904d24bcc1d289a1950fa9d2b978c47cf903b9`). Lo desarrolla el usuario IAmGodIAm en el marco de la White Circle Halo Competition, pista `ft-nemotron`, y su objetivo concreto es ensenar al modelo una habilidad de ensenanza multi-turno de forma mas temprana y fiable que el modelo base. No es un modelo completo, sino un conjunto de pesos delta (232 tensores, 116 pares LoRA) que deben fusionarse con el modelo base para su uso.

El modelo base es un MoE de 30B parametros totales con aproximadamente 3B activos (sufijo A3B) en precision BF16. El adaptador se entrena con GRPO offline sobre 1.680 grupos de preferencia y emplea un tipo de LoRA no estandar (`LORA_WITH_EXP_EXPERT_LORA`, LoRA agrupado nativo de Halo) que no cargan ni vLLM 0.32.0 ni PEFT 0.22.0 de serie; es necesario fusionarlo manualmente.

La relevancia es acotada: se trata de un checkpoint de competicion con evaluacion muy especifica (eval de ensenanza congelada, semillas 617/618/619), no de un modelo de proposito general. Su interes tecnico esta en la receta (GRPO offline con DAPO, LoRA de rango 32 sobre un MoE) y en la mejora medida, no en un uso productivo amplio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base Nemotron 3.5 Lightning) |
| Parametros totales | modelo base 30B; adaptador 1.748.937.984 B en disco (232 tensores / 116 pares LoRA) |
| Parametros activos | ~3B en el modelo base (sufijo A3B); no disponible para el adaptador |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el base en BF16) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (heredada del modelo base) |
| Formato de pesos | safetensors (`adapter_model.safetensors`) + `adapter_config.json` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64, entrenado desde cero (fresh LoRA) sobre el modelo base, no sobre un adaptador previo. El `peft_type` declarado es `LORA_WITH_EXP_EXPERT_LORA`, una variante de LoRA agrupado nativa de Halo que aplica deltas por experto en el MoE. El entrenamiento usa GRPO offline con DAPO, learning rate 5e-06, 180 pasos, acumulacion de gradiente 8, sobre 1.680 grupos de preferencia del dataset `IAmGodIAm/eden-stage5-teaching-sft-r3`. El coste declarado es de 637,4 s en una unica B200.

La innovacion destacable no esta en la arquitectura sino en el procedimiento: GRPO offline sobre grupos de preferencia para una habilidad concreta (ensenanza multi-turno), con evaluacion congelada y control de determinismo (120/120 identicos, 0 discrepancias). El autor reconoce explicitamente un limite: la brecha en el tick 1 no se cierra, ningun episodio de evaluacion ensena en t1 o t2, y el primer momento de ensenanza es t3.

## Capacidades

- Generacion de texto y razonamiento multi-turno heredados del modelo base Nemotron 3.5 Lightning.
- Habilidad especifica de ensenanza multi-turno: el adaptador adelanta y estabiliza el momento en que el modelo empieza a ensenar (first-teach t3-t4 en 49/60 casos, nunca en 2/60).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado para el adaptador.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Evaluacion de investigacion en post-entrenamiento: el adaptador sirve como referencia reproducible de una receta GRPO offline sobre un MoE, con eval congelada y semillas fijas, para comparar tecnicas de RLHF/GRPO.
- Tutoria conversacional multi-turno: el modelo puede sostener dialogos de ensenanza donde la explicacion se introduce de forma temprana, adecuado para prototipos de asistentes educativos que requieran ese patron.
- Reproduccion de experimentos de competicion: util para replicar el pipeline de la White Circle Halo Competition (pista ft-nemotron) y validar el harness de evaluacion.
- Estudio de LoRA agrupado por experto: permite analizar el comportamiento de `LORA_WITH_EXP_EXPERT_LORA` en un MoE de 30B frente a LoRA estandar.
- Generacion de datos sinteticos de ensenanza: el modelo afinado puede producir trayectorias de ensenanza multi-turno para alimentar otros entrenamientos.
- Base para fine-tuning posterior: al ser un adaptador pequeno (1,8 GB), se puede fusionar y reutilizar como punto de partida en experimentos de dominio especifico.

## Benchmarks y rendimiento

Evaluacion de ensenanza congelada, semillas 617/618/619, con `--determinism`:

| Semilla | Base (media) | Afinado (media) | Delta |
|---|---|---|---|
| 617 | 0,0 | 0,775 | +0,7750 |
| 618 | 0,0 | 0,8125 | +0,8125 |
| 619 | 0,0 | 0,7625 | +0,7625 |

Media del delta pareado: +0,7833 (referencia ronda 2: +0,1542, superada 5,1x). Gana 3/3 semillas. Determinismo 120/120 identicos, 0 discrepancias. Completions por semilla: 17/18/17 (ronda 2: 2/2/2). First-teach t3-t4: 49/60; nunca: 2/60 (ronda 2: nunca 45/60). Limite declarado: la brecha en tick 1 no se cierra.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base en BF16 requiere aproximadamente 60 GB (shards fusionados de 59 GB).
- GPU recomendadas: B200 para entrenamiento (637,4 s declarados); para inferencia del modelo fusionado se necesita una GPU con al menos 60-80 GB (A100 80GB, H100, B200).
- Cabe en GPU consumer: no, el modelo base fusionado en BF16 no cabe en GPUs de 24 GB; no se documentan cuantizaciones del adaptador.
- Opciones de despliegue: vLLM 0.32.0 no puede cargar el adaptador; PEFT 0.22.0 tampoco. Es necesario fusionar manualmente con `projects/eden-stage5/merge_manual_r3.py` (116 deltas LoRA) y servir el modelo completo, o usar `bash projects/eden-stage5/run_eval.sh`, que descarga base + adaptador, fusiona, sirve ambos y ejecuta la eval congelada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EDEN Stage 5 r3 (este) | 30B MoE (~3B activos) + LoRA | no disponible | delta +0,7833 en eval de ensenanza | OpenMDW-1.1 | adaptador en HF |
| Nemotron 3.5 Lightning (base) | 30B MoE (~3B activos) | no disponible | 0,0 en eval de ensenanza | OpenMDW-1.1 | HF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador no es cargable por vLLM 0.32.0 ni PEFT 0.22.0; requiere fusion manual con el script del autor.
- `adapter_config.json` registra una ruta local (`/home/ubuntu/stage5-weights/nemotron-3.5-lightning`) en `base_model_name_or_path`; hay que apuntar manualmente al modelo base y revision correctos.
- Limite reconocido por el autor: la brecha en tick 1 no se cierra; ningun episodio evaluado ensena en t1 o t2.
- Evaluacion muy especifica (ensenanza multi-turno, 3 semillas); no hay benchmarks generales que permitan extrapolar rendimiento.
- Sesgos conocidos: no disponibles; hereda los del modelo base, no documentados aqui.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Contexto e idiomas: no disponibles.
- Licencia OpenMDW-1.1: sin restriccion de uso comercial, redistribucion ni sobre los outputs, segun el texto citado.
- Los shards fusionados (59 GB) no estan publicados; solo se distribuye el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/IAmGodIAm/eden-stage5-nemotron-lightning-lora-r3
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/IAmGodIAm/eden-stage5-teaching-sft-r3
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Repositorio del proyecto (fork publico, rama `ft-nemotron`, ruta `projects/eden-stage5/`): no disponible como URL directa en la informacion proporcionada.
