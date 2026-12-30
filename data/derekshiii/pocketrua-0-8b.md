# Derekshiii/PocketRUA-0.8B

## Resumen

PocketRUA-0.8B es un checkpoint de un agente robotico (Robot-Use Agent, RUA) de 0,8B parametros, afinado a partir de Qwen/Qwen3.5-0.8B por el autor Derekshiii. Resuelve el problema de traducir observaciones visuales y consignas en lenguaje natural a acciones ejecutables de robot mediante un marco de "codigo como accion" (code-as-action) denominado `rua_harness`, derivado de Fast-RUA.

El modelo se distribuye como VLM image-text-to-text con licencia Apache-2.0 y pesos en safetensors (852.985.920 parametros, 1,9 GB de repositorio). Su relevancia practica es que demuestra que un agente de manipulacion puede entrenarse en hardware de consumo (2 x RTX 4090, 48 GiB) y evaluarse de forma reproducible sobre los benchmarks LIBERO y LIBERO-PRO, con trazas completas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (VLM transformer; encoder de vision congelado durante SFT) |
| Parametros totales | 852.985.920 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (precisión bf16; se aporta SHA256SUMS) |

## Arquitectura y entrenamiento

PocketRUA-0.8B parte de `Qwen/Qwen3.5-0.8B` en formato bf16 y se entrena en dos etapas mediante el pipeline PocketRUA. La etapa 1 es SFT de razonamiento-accion sobre el dataset `Fast-RUA-SFT-Action-Reasoning`, 2 epocas, con el encoder de vision congelado, `enable_thinking=False` y loss CE solo sobre tokens del assistant. La etapa 2 es RL con GRPO ("Grounding-Invariance Suite-Balanced Clean-RL"): 50 actualizaciones usando los estados `trial_id 0-39`, `shuffle_candidates=true`, `context_mode=fold_receipt` con `visual_limit=14` y `visual_keep=12`, `suite_min_share=0.15`, `low_var_kl` con beta=0.001, LR coseno de 2.5e-6 a 5e-7, `ppo_max_token_len_per_gpu=65536` y `ppo_micro_batch_size_per_gpu=2`.

La inferencia se apoya en el marco `rua_harness` (percepcion 3D + code-as-action) y en SAM3, con un bucle unificado de tool-call nativo sin modo thinking (`enable_thinking=false`, contexto `append_only`, `shuffle_candidates=false`). El entrenamiento completo se realizo en 2 x RTX 4090 (48 GiB).

## Capacidades

- Generacion de texto y razonamiento orientado a la accion robotica en un bucle multi-turno de agente.
- Vision-lenguaje: procesamiento image-text-to-text para interpretar observaciones visuales del entorno.
- Tool calling nativo para invocar acciones y utilidades del entorno (`rua_harness`).
- Agente de uso de robot (code-as-action) con percepcion 3D, grounding de objetos y manipulacion.
- Razonamiento multi-paso mediante bucle de tool-call (media de 13,09 turnos por episodio en LIBERO-PRO).
- Capacidades multilingues: no disponible.
- Modo thinking: desactivado por configuracion (`enable_thinking=false`); no se documenta soporte de audio.

## Casos de uso

- Manipulacion robotica en simulacion LIBERO/LIBERO-PRO: el modelo ejecuta tareas de los conjuntos Spatial, Object, Goal y Long mediante el marco `rua_harness`, con un rendimiento medio del 72,9 % en 2.000 episodios.
- Evaluacion reproducible de agentes en investigacion: las trazas, imagenes y estados MuJoCo publicados permiten reproducir y auditar los 2.000 episodios, con `check.py` del leaderboard (`READY to upload`) y auditoria CPU MuJoCo.
- Investigacion en grounding de objetos: el entrenamiento en suite equilibrada (`suite_min_share=0.15`) y la suite "Grounding-Invariance" evitan el colapso a suites faciles, util para estudiar robustez de grounding (68,21 % en Object de LIBERO-PRO).
- Bucle de agente con tool-call en entornos controlados: integracion en pipelines que llamen a herramientas del entorno con contexto `append_only` y `enable_thinking=false`, con una media de 1.358,59 tokens generados por episodio y 0 fallos de parseo.
- Investigacion en RL/GRPO aplicado a robotica: el modelo y los configs de entrenamiento (SFT y RL) sirven de receta reproducible para experimentos con 2 x RTX 4090.
- Evaluacion zero-leakage en tareas nuevas: los `trial_id 45-49` (780 episodios validos, estrictamente disjuntos de los estados de entrenamiento) sirven como protocolo de generalization para nuevos entornos.
- Prototipado de agentes de robot de bajo presupuesto: al ser un checkpoint de 0,8B en bf16 (1,9 GB), puede usarse en entornos de desarrollo con un solo GPU de consumo para pruebas de bucle de agente.

## Benchmarks y rendimiento

LIBERO (leaderboard RUA, 2.000 episodios; `trial_id 40-49` son 400 episodios estrictamente held-out):

| Split | Average | Spatial | Object | Goal | Long |
|---|---:|---:|---:|---:|---:|
| Full 2.000 (`trials 0-49`) | 72,9 % (1458/2000) | 86,6 % (433/500) | 86,6 % (433/500) | 73,4 % (367/500) | 45,0 % (225/500) |
| Held-out 400 (`trials 40-49`) | 73,75 % (295/400) | 86,0 % (86/100) | 87,0 % (87/100) | 72,0 % (72/100) | 50,0 % (50/100) |

LIBERO-PRO 16 suites (780 episodios, `trial_id 45-49`, zero-leakage, tool-call nativo sin thinking):

| Overall (780) | Swap (200) | Object (195) | Lan (200) | Task (185) | Mean Gen Tok/ep | Mean Turns/ep | Parse Fail |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 65,77 % (513/780) | 60,50 % (121/200) | 68,21 % (133/195) | 73,50 % (147/200) | 60,54 % (112/185) | 1.358,59 | 13,09 | 0 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos en bf16 ocupan 1,9 GB de repositorio (852.985.920 parametros), mas el estado del marco `rua_harness` y SAM3.
- GPU recomendadas: el entrenamiento se documento en 2 x RTX 4090 (48 GiB); para inferencia y evaluacion puede usarse una unica GPU de consumo, aunque el autor no publica requisitos de VRAM de inferencia.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 0,8B (segun el tamano de pesos), aunque se recomienda verificar la memoria adicional del harness y de SAM3.
- Opciones de despliegue: el autor documenta el script `rl/scripts/eval_2b_recipeb_rl.sh` y el repositorio `REPRODUCE.md`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma directa; el benchmark reporta 1.358,59 tokens generados y 13,09 turnos por episodio en LIBERO-PRO, pero sin tiempos de reloj.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PocketRUA-0.8B | 852.985.920 | no disponible | LIBERO 72,9 %; LIBERO-PRO 65,77 % | Apache-2.0 | HF, ModelScope |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | no disponible | no disponible | HF |
| Fast-RUA (referencia) | no disponible | no disponible | no disponible | no disponible | GitHub/arXiv |

No se dispone de benchmarks comparables de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en la generacion de codigo/acciones: el modelo es un agente code-as-action; en LIBERO-PRO no se reportan fallos de parseo (0), pero no se miden errores semanticos.
- Rendimiento dependiente del harness: los resultados solo son validos con el marco `rua_harness` y SAM3; no se reportan metricas como VLM generico.
- Tareas de horizonte largo: el rendimiento cae a 45,0 % en Long (LIBERO) y a 60,54 % en Task (LIBERO-PRO), inferior a las suites cortas (86,6 % en Spatial/Object).
- Idiomas y contexto: no disponibles; no se debe asumir cobertura multilingue.
- Uso comercial: permitido bajo Apache-2.0, pero verificar la licencia de los componentes de terceros (Fast-RUA, SAM3) y del modelo base.
- Reproducibilidad: se recomienda validar la integridad de los pesos con `sha256sum -c SHA256SUMS` y replicar la evaluacion exacta (`enable_thinking=false`, `append_only`, `shuffle_candidates=false`); variaciones pueden alterar los resultados.
- Sesgos: no se documentan sesgos; en simulacion robotica pueden aparecer sesgos de tarea o de entorno no medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Derekshiii/PocketRUA-0.8B
- Espejo en ModelScope: https://www.modelscope.cn/models/derekShi/PocketRUA-0.8B
- Repositorio de codigo: https://github.com/derekshiii/PocketRUA
- Dataset de evaluacion LIBERO: https://huggingface.co/datasets/Derekshiii/pocketrua-0-8b-libero-eval-results
- Paper Fast-RUA: https://arxiv.org/abs/2612.06021
- Repositorio Fast-RUA: https://github.com/roboterax/Fast-RUA
- Evaluador del leaderboard: Littleor/RUA-Leaderboards
