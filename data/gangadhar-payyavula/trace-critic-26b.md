# gangadhar-payyavula/trace-critic-26b

## Resumen

Trace Critic 26B es un adaptador LoRA de tipo PEFT (284 MB en BF16, r=64, alpha=128) construido sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer MoE con 26.000 millones de parametros totales y 4.000 millones activos. Lo desarrolla el equipo liderado por `gangadhar-payyavula` para la competicion White Circle Halo (pista `ft-gemma`) y lo entrena con el framework Halo v1.3.0. Su proposito no es generar texto libre, sino actuar como critico de trayectorias de agentes: lee una traza de agente y responde hasta 20 preguntas independientes de un solo token (Si/No o A..P) en una unica pasada forward.

El modelo resuelve un problema concreto de los pipelines de agentes: evaluar automaticamente si una trayectoria ha alcanzado su objetivo, si ha usado bien las herramientas o si ha cometido errores, sin necesidad de un LLM generativo lento y caro. Para ello emplea un prefijo de evidencia de 6.144 tokens dentro de un presupuesto de 8.192, colocando las salidas de verificacion en los ultimos 1.024 tokens para que las capas de atencion local con ventana deslizante las atiendan directamente. Se sirve en vLLM 0.32.0 sin capas de inferencia personalizadas.

Es relevante ahora porque demuestra que un adaptador pequeno sobre un MoE grande puede superar ampliamente al modelo base en una tarea de decision estructurada: mejora el AUROC de resultado entre 14 y 18 puntos porcentuales en conjuntos held-out, con latencias y throughput compatibles con produccion (35.300 tok/s en vLLM estandar). La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Gemma 4; 25 capas locales con sliding window W=1024 y 5 capas globales de atencion completa |
| Parametros totales | 26.000 millones (modelo base); adaptador LoRA de 284 MB en BF16 |
| Parametros activos | 4.000 millones (MoE del modelo base) |
| Longitud de contexto | 8.192 tokens (6.144 de prefijo de evidencia + 1.024 finales de verificacion + margen) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en BF16; el modelo base admite las cuantizaciones habituales de Gemma 4, no detalladas en la informacion) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA, `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un transformer con mezcla de expertos de 26.000 millones de parametros totales y 4.000 millones activos. La arquitectura del base combina 25 capas con atencion local de ventana deslizante (W=1024) y 5 capas globales de atencion completa. El diseno del adaptador explota esta estructura mediante un prefijo de evidencia de 6.144 tokens y la colocacion de las salidas de verificacion en los ultimos 1.024 tokens, de modo que las capas locales atienden directamente a la evidencia final. El adaptador tiene rango 64 y alpha 128, y se sirve en vLLM 0.32.0 sin capas personalizadas.

El entrenamiento se realizo con el framework Halo v1.3.0 sobre el dataset `trace-critic-data` (410.931 filas, 12 splits, 8,47 GiB, 24 fuentes publicas) y trazas de agente redactadas (12.628 turnos). Se aplicaron varias innovaciones tecnicas: FlexAttention compilado de 2 intervalos, matmul global recortado, empaquetado multi-traza (`pack_max_tokens=16384`) y `lm_head` fp32 de copia cero, alcanzando 16.400-17.000 tok/s de entrenamiento en una B200. Para corregir la deriva de logits en vLLM (que colapsaba los margenes en 21 bins por el softcap `30·tanh(x/30)` y el redondeo bf16) se anadieron `option_z_loss_weight=0.0008-0.001`, una perdida de ranking por pares y perdida de Brier, pasando de 21 a 446 margenes unicos. La etapa final consistio en una continuacion con `ref_kl=0.05`, lr 8e-6, decaimiento WSD y semilla 3107 sobre 32.000 filas balanceadas, seguida de una fusion QR-SVD r=64 de los pasos 300/400/500 con pesos 0,25/0,35/0,40.

## Capacidades

- Evaluacion de trayectorias de agentes: puntua hasta 20 preguntas independientes de un solo token por pasada forward.
- Clasificacion estructurada: respuestas Si/No o seleccion multiple A..P sobre una taxonomia congelada de 249 tareas (1 de resultado, 9 cabezas hook principales, 32 grupos padre, 32 cabezas de eleccion, 175 hojas).
- Verificacion de resultado: determina si una traza ha alcanzado el objetivo (AUROC de resultado).
- Deteccion de errores y senales de parada en trayectorias (evaluado en `test_stop1024`).
- Evaluacion en dominios SWE (ingenieria de software) tanto en trazas estaticas como en vivo.
- Inferencia eficiente en una sola pasada con multiples preguntas, sin generacion autoregresiva.
- No soporta tool calling ni function calling como modelo de agente; su rol es el de critico, no el de ejecutor.
- Capacidades multilingues: no disponibles en la informacion.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Evaluacion automatica de agentes en produccion: el modelo actua como juez de trayectorias, puntuando en una sola pasada si el agente alcanzo su objetivo y si uso correctamente las herramientas, lo que permite filtrar respuestas antes de mostrarlas al usuario.
- Monitorizacion de pipelines de agentes SWE: integrado en el ciclo de vida de un agente de codigo, evalua trazas estaticas y en vivo (`fresh.py`, `fresh_s3`) para detectar trayectorias fallidas con AUROC cercano a 0,70-0,77 frente al 0,52-0,60 del modelo base.
- Deteccion temprana de parada: con la cabeza de parada (`test_stop1024`) el modelo decide si el agente debe detenerse, evitando bucles innecesarios y ahorrando coste de inferencia.
- Generacion de datos de preferencia y RLHF: las puntuaciones por pregunta de la taxonomia de 249 tareas sirven como recompensa densa para entrenar o afinar agentes.
- Control de calidad en pipelines de CI/CD de agentes: al ser un adaptador ligero servible en vLLM estandar, puede desplegarse como paso de validacion que bloquea trayectorias con baja puntuacion antes de fusionar cambios.
- Investigacion en evaluacion de agentes: la taxonomia congelada y el dataset publico de 410.931 filas permiten reproducir y comparar metodos de critica de trayectorias.
- Enrutamiento y seleccion de respuestas: dado que responde hasta 20 preguntas binarias o de eleccion en un forward, puede clasificar multiples dimensiones de calidad de una traza simultaneamente y alimentar un sistema de ranking.

## Benchmarks y rendimiento

Resultados de AUROC de resultado en conjuntos held-out (el modelo base es `google/gemma-4-26B-A4B-it`):

| Split | Runner | n | Base 26B | Stage-1 | Trace Critic 26B | vs base |
|---|---|---:|---:|---:|---:|---:|
| `test512_v3` | `eval.sh` (RTX 6000 PRO, 3 reps) | 512 | 0,6953 ± 0,0164 | 0,8619 | 0,8617 ± 0,0061 | +16,64 pp |
| `test512_v3` | vLLM 0.32.0 estandar | 512 | 0,7130 | 0,8618 | 0,8610 | +14,80 pp |
| `test512_v6` | HF pareado (A100) | 512 | 0,6975 | 0,8587 | 0,8688 | +17,13 pp |
| `test_stop1024` | HF pareado (A100) | 1.024 | 0,6963 | 0,8365 | 0,8389 | +14,26 pp |
| `fresh.py` (SWE en vivo) | `eval.sh` (RTX 6000 PRO, 3 reps) | 256 | 0,5154 | 0,6857 | 0,6978 ± 0,0003 | +18,25 pp |
| `fresh_s3` (SWE estatico) | vLLM 0.32.0 estandar | 157 | 0,5956 | 0,7724 | 0,7720 | +17,64 pp |
| `general_check.py` | RTX 6000 PRO (44,4 s) | 60 | 57/60 (95,0 %) | 54/60 (90,0 %) | 54/60 (90,0 %) | -3/60 |

En validacion `val_union1269` la fusion final paso de 0,8124 a 0,8311 (+1,87 pp, P=100 %, macro de 7 dominios 0,8021). La paridad entre HF y vLLM estandar es de 0,8598 frente a 0,8610 (0 imputados), y la verificacion clean-room `hf://` completo en 820 s con `max_rel_err=2,5e-6`.

## Requisitos de hardware

- El adaptador LoRA ocupa 284 MB en BF16, pero requiere cargar el modelo base Gemma 4 26B-A4B (26.000 millones de parametros totales, 4.000 millones activos).
- VRAM estimada: no disponible de forma explicita; con 4.000 millones de parametros activos y cuantizacion es viable en GPUs de 24-48 GB, aunque la informacion no detalla cifras por cuantizacion.
- GPU utilizadas en la evaluacion: 1x B200 (entrenamiento), 1x A100 (evaluacion HF pareada), 1x RTX 6000 PRO (evaluacion `eval.sh`).
- Despliegue: vLLM 0.32.0 estandar sin capas personalizadas; tambien compatible con Hugging Face Transformers (`hf://`) para verificacion.
- Throughput: 35.300 tok/s en servicio con vLLM estandar; 16.400-17.000 tok/s en entrenamiento con 1x B200.
- Latencia: la evaluacion de `general_check.py` sobre 60 casos tarda 44,4 s en una RTX 6000 PRO; `test512_v3` con 3 repeticiones tarda 12,8 min.
- Cabe en GPU consumer: no confirmado en la informacion; el modelo base de 26B totales probablemente requiere cuantizacion para GPUs de 24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUROC resultado (`test512_v3`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trace Critic 26B | 26B totales / 4B activos (LoRA) | 8.192 | 0,8617 | Apache 2.0 | Hugging Face |
| Gemma 4 26B-A4B-it (base) | 26B totales / 4B activos | No disponible | 0,6953 | No disponible | Hugging Face |
| Stage-1 `w2a_svd_679` (mismo equipo) | 26B totales / 4B activos (LoRA) | 8.192 | 0,8619 | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos criticos de trayectorias comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo es un critico de trayectorias, no un generador de texto libre ni un agente: no soporta tool calling ni ejecucion de acciones.
- Solo responde preguntas de un token (Si/No o A..P) sobre una taxonomia congelada de 249 tareas; no admite preguntas abiertas.
- El contexto maximo es de 8.192 tokens, con 6.144 reservados al prefijo de evidencia; trazas mas largas deben truncarse o resumirse.
- En `general_check.py` rinde peor que el modelo base (54/60 frente a 57/60), lo que sugiere degradacion en tareas generales fuera de su dominio de especializacion.
- Riesgo de alucinacion: no evaluado en la informacion; al ser un clasificador de un token, el riesgo se limita a clasificaciones erroneas mas que a texto inventado.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; el entrenamiento se realizo sobre un dataset concreto sin detallar composicion linguistica.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener sus propias restricciones que deben verificarse por separado.
- El adaptador depende de una revision concreta del modelo base y de vLLM 0.32.0; cambios de version pueden afectar la paridad de logits.
- El checkpoint se selecciono sobre `val_union1269` antes de los tests held-out, lo que introduce un riesgo moderado de sobreajuste a la validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gangadhar-payyavula/trace-critic-26b
- Dataset de entrenamiento: https://huggingface.co/datasets/gangadhar-payyavula/trace-critic-data
- Trazas de agente redactadas: https://huggingface.co/datasets/gangadhar-payyavula/trace-critic-trajectories
- Informe interactivo: https://decision-critic.lovable.app
- Framework Halo: https://github.com/whitecircle/halo
- Fork del codigo: https://github.com/gangadhar-p/halo
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
