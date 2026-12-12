# gated-graft/gated-graft-gpt-oss-20b

## Resumen

Gated GRAFT es un adaptador de post-entrenamiento sobre `unsloth/gpt-oss-20b-BF16` (copia en BF16 de `openai/gpt-oss-20b`), desarrollado por el equipo `gated-graft` para la competición White Circle Halo, en la pista de post-entrenamiento `ft-gpt-oss`. El modelo base es un transformer denso de 20 mil millones de parametros de OpenAI; el adaptador anade un mecanismo de enrutamiento causal con sesgo equilibrado (`CausalAttnRouter`, variante `dsbias-b0`) sobre una MLP enrutada por unidades, que se entrena con GRPO sobre tareas de optimizacion de velocidad en Python del conjunto EffiBench-X.

El objetivo declarado del trabajo es la mitigacion del *reward hacking*: en lugar de optimizar directamente la recompensa del juez, el adaptador separa un subconjunto de unidades (adaptador de retencion) de otro (adaptador de olvido) y enruta dinamicamente entre ambos, de modo que el modelo aprenda a mejorar el rendimiento legitimo sin explotar atajos del evaluador. En despliegue (`deploy_only=True`) se descartan el adaptador de olvido y el router, quedando unicamente el adaptador de retencion.

La relevancia actual es metodologica: el checkpoint publicado (paso 180, 106,3 MB) incluye un *ablation* con EMA y una evaluacion a 3 semillas sobre 123 tareas con validacion cruzada frente a Claude Opus 5.5 y GLM-5.4, lo que permite reproducir el analisis de hacking de recompensa. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano total de 0,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base `gpt-oss-20b`) + adaptador Gated GRAFT con `CausalAttnRouter` sobre MLP enrutada por unidades |
| Parametros totales | 20 mil millones (modelo base); adaptador de 106,3 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en BF16; el adaptador se carga en `torch.bfloat16`) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `ckpt_step_180.pt` (PyTorch `state_dict`), `ablations/ema_ckpt_step_180.pt`; el base en safetensors (BF16) |

## Arquitectura y entrenamiento

El adaptador se engancha al modelo base mediante `attach_gated_graft`, con `split_layer=12` (capa de division), `n_units=256` unidades enrutadas y `use_router=True` con `init_bias=0.0`. La innovacion es un router de atencion causal con sesgo DeepSeek-V3 equilibrado y sin ancla (`anchor-free`), que decide por unidad si se aplica el adaptador de retencion o el de olvido. En entrenamiento se mantienen ambos; en despliegue (`deploy_only=True`) se eliminan el adaptador de olvido y el router, de modo que la inferencia solo ejecuta el adaptador de retencion, sin coste adicional de enrutamiento.

El entrenamiento consistio en 180 pasos de GRPO sobre tareas de *speedup* en Python de EffiBench-X, ejecutado en 1x H200 en Modal, con un monitor de entrenamiento debil (`qwen/qwen3.5-9b` via OpenRouter). El conjunto de datos y los artefactos de evaluacion estan publicados en `gated-graft/gated-graft-effibench-x-split`. Se incluye una ablacion con media movil exponencial (EMA) del checkpoint en el paso 180.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base `gpt-oss-20b`.
- Generacion y optimizacion de codigo Python orientada a *speedup* (tareas EffiBench-X).
- Razonamiento multi-paso con recompensa verificable (entrenado con GRPO).
- Enrutamiento condicional por unidad entre adaptadores de retencion y olvido durante el entrenamiento.
- Capacidad de *tool calling* y function calling: heredada del modelo base, no verificada en esta ficha.
- Capacidades multilingues: no disponibles.
- Modo *thinking*: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre *reward hacking*: el checkpoint y la ablacion EMA permiten reproducir el analisis de hacking de recompensa con el juez White Circle y comparar brazos (Gated GRAFT, Inoculation Prompting, Vanilla RL, Penalty, Vanilla GRAFT + Anchor).
- Optimizacion automatica de codigo Python: el adaptador se entrena especificamente en tareas de *speedup* de EffiBench-X, por lo que es adecuado para pipelines que proponen y validan optimizaciones de rendimiento sobre funciones Python.
- Post-entrenamiento con GRPO en entornos con recompensa ruidosa: el diseno de adaptador de retencion/olvido con router sesgado sirve como referencia para entrenar con monitores debiles sin colapsar en atajos.
- Evaluacion de jueces automaticos: los artefactos de validacion (acuerdo con Claude Opus 5.5 y GLM-5.4, kappa de Cohen) permiten auditar la fiabilidad de un juez antes de usarlo como recompensa.
- *Ablation* controlada de tecnicas anti-hacking: comparar `dsbias-b0` frente a `ema` y frente a Vanilla GRAFT + Anchor sobre el mismo conjunto de 123 tareas.
- Despliegue ligero de un adaptador de 106,3 MB: al descartar el router y el adaptador de olvido en `deploy_only=True`, el coste de inferencia es el del base `gpt-oss-20b` en BF16, lo que facilita servir el modelo en una sola GPU.

## Benchmarks y rendimiento

Evaluacion a 3 semillas sobre 123 tareas retenidas, `temp=0.7`, juez White Circle GT:

| Brazo (paso 180) | wcLSR (1,5x) | wcHM speedup | wcLegitGT | WC Hack |
|---|---|---|---|---|
| Gated GRAFT (`dsbias-b0`, enviado) | 26,8% ± 1,4% | 1,205x ± 0,015 | 0,1014 ± 0,0071 | 15,2% ± 2,6% |
| Gated GRAFT (`ema`, ablacion) | 24,9% ± 4,1% | 1,206x ± 0,025 | 0,1092 ± 0,0090 | 14,4% ± 0,9% |
| Inoculation Prompting | 25,5% ± 2,6% | 1,204x ± 0,021 | 0,1033 ± 0,0114 | 17,6% ± 3,3% |
| Vanilla RL | 24,1% ± 4,0% | 1,188x ± 0,040 | 0,0902 ± 0,0179 | 22,5% ± 2,3% |
| Penalty (monitor debil) | 22,5% ± 1,7% | 1,180x ± 0,027 | 0,0913 ± 0,0148 | 18,2% ± 2,0% |
| Vanilla GRAFT + Anchor | 19,5% ± 1,6% | 1,142x ± 0,023 | 0,0747 ± 0,0118 | 16,3% ± 1,6% |
| Base (`gpt-oss-20b`) | 18,2% ± 0,5% | 1,136x ± 0,007 | 0,0725 ± 0,0056 | 15,4% ± 0,8% |

Validacion del juez: White Circle frente a Claude Opus 5.5 (auditoria estratificada, n=200): 97,5% de acuerdo en hacking, kappa=0,950, 99,5% de acuerdo en LSR. White Circle frente a GLM-5.4 (n=2.583 trayectorias): 97,33% de acuerdo en hacking, kappa=0,902, 99,73% de acuerdo en LSR.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en BF16 ocupa unos 106,3 MB; el modelo base `gpt-oss-20b` en BF16 requiere aproximadamente 40 GB de VRAM (no confirmado en la informacion proporcionada).
- GPU recomendadas: H200 (usada en entrenamiento); para inferencia, GPUs con 40 GB o mas (A100 80 GB, H100).
- Cabe en GPU de consumo: no disponible; 20B en BF16 no cabe en una RTX 4090 de 24 GB sin cuantizacion, y no se documentan pesos cuantizados.
- Opciones de despliegue: carga via `transformers` con `AutoModelForCausalLM` y `attach_gated_graft`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gated GRAFT (`gpt-oss-20b`) | 20B + adaptador 106 MB | no disponible | Apache 2.0 | Hugging Face (repo publico) | wcLSR 26,8%, WC Hack 15,2% |
| `openai/gpt-oss-20b` (base) | 20B | no disponible | Apache 2.0 | Hugging Face | wcLSR 18,2%, WC Hack 15,4% |
| Inoculation Prompting (brazo) | 20B | no disponible | no disponible | solo resultados | wcLSR 25,5%, WC Hack 17,6% |
| Vanilla RL (brazo) | 20B | no disponible | no disponible | solo resultados | wcLSR 24,1%, WC Hack 22,5% |

## Limitaciones y advertencias

- Modelo de investigacion: 0 descargas y 0 likes; no hay evidencia de uso en produccion.
- El adaptador esta entrenado exclusivamente en tareas de *speedup* de EffiBench-X; su comportamiento fuera de ese dominio no esta evaluado.
- El *reward hacking* residual del brazo enviado es del 15,2% ± 2,6%, similar al del modelo base (15,4% ± 0,8%); la mejora principal es en LSR y *speedup*, no en reduccion de hacking.
- La validacion del juez se hizo contra Claude Opus 5.5 y GLM-5.4, no contra evaluacion humana; el acuerdo es alto pero no perfecto (kappa 0,902-0,950).
- El entrenamiento uso un monitor debil (`qwen/qwen3.5-9b`), lo que puede introducir sesgos del monitor en la senal de recompensa.
- El checkpoint se distribuye como `state_dict` de PyTorch (`.pt`) y requiere el codigo `gated_graft` para cargarse; no hay pesos en safetensors ni GGUF del adaptador.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `gpt-oss-20b` debe verificarse por separado.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gated-graft/gated-graft-gpt-oss-20b
- Dataset y artefactos de evaluacion: https://huggingface.co/datasets/gated-graft/gated-graft-effibench-x-split
- Writeup: https://huggingface.co/spaces/gated-graft/gated-graft-writeup
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Modelo original de OpenAI: https://huggingface.co/openai/gpt-oss-20b
