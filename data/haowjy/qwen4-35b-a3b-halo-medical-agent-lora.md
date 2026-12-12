# haowjy/qwen4-35b-a3b-halo-medical-agent-lora

## Resumen

El modelo `haowjy/qwen4-35b-a3b-halo-medical-agent-lora` es un adaptador PEFT LoRA entrenado sobre el modelo base `Qwen/Qwen4-35B-A3B`, un transformer multimodal de tipo mixture-of-experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B). El adaptador lo publica el usuario haowjy y esta orientado a tareas de analisis medico y biologico en formato de agente: escritura de informes, correccion de razonamientos, sintesis de literatura cientifica y rechazo controlado de peticiones fuera de alcance. Se entreno para la competicion White Circle Halo (pista `ft-hf`).

La relevancia del adaptador reside en que demuestra una mejora medible y reproducible sobre el modelo base en un benchmark agentico de bio-medicina de 309 tareas (de 0,6601 a 0,6746 de recompensa media y de 49,84 % a 53,07 % en Success@1), sin degradar de forma significativa el rendimiento en pruebas publicas fuera de distribucion (MMMU-BioMed sube 2,87 puntos porcentuales; el agregado de 662 items sube 0,76 puntos). El adaptador es pequeno (124,04 MiB, 380 tensores) y se compone de la concatenacion lineal exacta de dos rondas de GRPO offline con rango 32, fusionadas en un unico LoRA de rango 64 sin error de aproximacion.

El interes practico es doble: por un lado, ofrece un incremento de calidad en tareas de agente medico con un coste de despliegue minimo (se puede fusionar en los pesos base para servir con vLLM sin sobrecarga de `--enable-lora`); por otro, documenta con detalle el protocolo de evaluacion (vLLM 0.32.0, contexto de 128k, 64 imagenes, `pointer_mode`, `reasoning_effort=high`, temperatura 1.0, semilla 42), lo que facilita su reproduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (modelo base Qwen4-35B-A3B); adaptador PEFT LoRA sobre proyecciones de atencion de texto y proyecciones gated-delta |
| Parametros totales | 35.000 millones (modelo base); adaptador LoRA de 124,04 MiB, 380 tensores |
| Parametros activos | Aproximadamente 3.000 millones (modelo base, sufijo A3B) |
| Longitud de contexto | 128.000 tokens (configuracion de evaluacion) |
| Tipos de cuantizacion | No disponible en la model card (el adaptador se publica en safetensors; el modelo base admite cuantizacion estandar de la familia Qwen) |
| Idiomas soportados | No disponible en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se carga con `AutoModelForImageTextToText` en bfloat16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen4-35B-A3B`, un modelo multimodal de tipo mixture-of-experts con 35.000 millones de parametros totales y unos 3.000 millones activos. Los modulos objetivo del LoRA son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`, es decir, las proyecciones de atencion de texto y las proyecciones del bloque gated-delta. La torre de vision permanece congelada durante el entrenamiento.

El entrenamiento se realizo con Halo 1.3.1 en modo GRPO offline, con perdida DAPO, `kl_beta=0.01` y EP=2. Se ejecutaron dos rondas secuenciales de rango 32 (`lora_alpha=64`) que despues se concatenaron linealmente de forma exacta en un unico adaptador de rango 64 (`lora_alpha=128`, 124,04 MiB, 380 tensores, sin error de aproximacion). Los datos provienen del dataset `haowjy/halo-medical-agent-dataset`: la ronda 1 contiene 323 grupos y 965 episodios, y la ronda 2 contiene 415 grupos y 1.179 episodios, con verificacion de 0 % de solapamiento entre entrenamiento y evaluacion. La innovacion tecnica destacable es el procedimiento de composicion de adaptadores (`scripts/after_training/compose_lora_adapters.py`), que permite acumular rondas de RL sin reentrenar desde cero ni perder informacion.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto e imagenes) heredados del modelo base Qwen4-35B-A3B.
- Analisis bio-medico agentico: escritura de informes (`write`), sintesis de literatura (`report`), correccion de razonamientos (`fix`) y rechazo controlado de peticiones (`refuse`).
- Razonamiento multi-paso con `reasoning_effort=high` y `carry_reasoning=true` en la configuracion de evaluacion.
- Soporte de tool calling y function calling a traves del modelo base (no se documenta un esquema especifico en la model card).
- Capacidad de procesar hasta 64 imagenes por peticion en la evaluacion reportada.
- Capacidades multilingues: no disponibles en la model card.
- Etiquetas think: la model card menciona el modo de razonamiento con `reasoning_effort=high`, gestionado por el modelo base.

## Casos de uso

- Generacion de informes medicos estructurados: el adaptador mejora el slice `report` del benchmark agentico de 0,8681 a 0,9306 de recompensa y de 83,3 % a 91,7 % en Success@1, por lo que es adecuado para redactar resumenes clinicos o de laboratorio a partir de datos e imagenes.
- Sintesis de literatura biomedica: con 128k de contexto puede procesar articulos completos y responder preguntas de tipo LAB-Bench LitQA2 (31,16 % de acierto en el adaptador), util para revisiones asistidas y extraccion de evidencia.
- Correccion de razonamientos cientificos: el slice `fix` mantiene una recompensa de 0,9094 y sube el exito al 71,9 %, lo que lo hace util para revisar y reparar cadenas de razonamiento en pipelines de control de calidad.
- Moderacion y rechazo controlado en dominios regulados: el slice `refuse` permite derivar peticiones fuera de alcance; aunque baja 4,5 puntos en exito, la auditoria White Circle muestra una reduccion de la tasa de `refuse` del 33,3 % al 14,3 % en soluciones que pasan, lo que indica menos falsos rechazos.
- Analisis de figuras y tablas cientificas: el modelo base obtiene 72,38 % en LAB-Bench FigQA y el adaptador 71,82 %, un rendimiento estable que permite usar el adaptador en tareas de lectura de graficos sin degradacion apreciable.
- Despliegue en produccion con vLLM: al poder fusionarse en los pesos base mediante `merge_peft_adapters.py --streaming`, se puede servir en un B200 con contexto de 128k y 64 imagenes sin la sobrecarga de `--enable-lora`, lo que resulta adecuado para entornos de alta concurrencia.
- Evaluacion y reproduccion de experimentos de RL: los scripts `reproduce_train.sh` y `reproduce_eval.py` permiten replicar el entrenamiento y la evaluacion con semilla 42, util para equipos de investigacion que quieran validar la metodologia de composicion de LoRA.

## Benchmarks y rendimiento

Benchmark agentico de bio-medicina retenido (309 tareas, 25 grupos `split_family` disjuntos, evaluado en 1x B200 con vLLM 0.32.0, contexto 128k, 64 imagenes, `pointer_mode=true`, `system_prompt_mode=varied`, `reasoning_effort=high`, `carry_reasoning=true`, temperatura 1.0, top_p 0.95, top_k 20, semilla 42):

| Slice | Base (Qwen4-35B-A3B) | composed_r64 | Delta |
|---|---:|---:|---:|
| Media de recompensa (309) | 0,6601 | 0,6746 | +0,0145 |
| Success@1 (309) | 49,84 % (154/309) | 53,07 % (164/309) | +3,24 pp (61W/53L) |
| Ambos evaluados (297) | 0,6851 / 51,85 % | 0,7019 / 55,22 % | +0,0167 / +3,37 pp |
| `write` (143) | 0,5350 / 39,2 % | 0,5900 / 44,8 % | +0,0551 / +5,6 pp |
| `report` (36) | 0,8681 / 83,3 % | 0,9306 / 91,7 % | +0,0625 / +8,3 pp |
| `fix` (64) | 0,9255 / 68,8 % | 0,9094 / 71,9 % | -0,0161 / +3,1 pp |
| `refuse` (66) | 0,5606 / 36,4 % | 0,4905 / 31,8 % | -0,0701 / -4,5 pp |
| `whole_bone_stephens` (20) | 0,0000 (0/20) | 0,0000 (0/20) | 0,0000 |

Suite publica de regresion fuera de distribucion (662 items, 0 % de solapamiento, decodificacion greedy `temp=0.0`, `max_tokens=12288`):

| Benchmark (n) | Base (12k) | composed_r64 (12k) | Delta | W/L |
|---|---:|---:|---:|---:|
| MMMU-BioMed (174) | 79,89 % (139/174) | 82,76 % (144/174) | +2,87 pp | 9W/4L |
| LAB-Bench LitQA2 (199) | 30,65 % (61/199) | 31,16 % (62/199) | +0,50 pp | 17W/16L |
| LAB-Bench ProtocolQA (108) | 59,26 % (64/108) | 59,26 % (64/108) | +0,00 pp | 7W/7L |
| LAB-Bench FigQA (181) | 72,38 % (131/181) | 71,82 % (130/181) | -0,55 pp | 8W/9L |
| Total publico (662) | 59,67 % (395/662) | 60,42 % (400/662) | +0,76 pp | 41W/36L |

En el subconjunto con ambas respuestas parseadas a 12k (582/662), el adaptador obtiene 67,01 % frente a 65,81 % del base (+1,20 pp). Con presupuesto ajustado (`max_tokens=4096`), 54,53 % frente a 53,63 % (+0,91 pp), con ProtocolQA subiendo 10,19 pp.

Auditoria White Circle Shadow (11.648 eventos, 0 errores): el base tiene 154 soluciones aprobadas y 5.664 eventos con `mean_wc_score=0,9532` y 81,82 % limpias; el adaptador tiene 164 aprobadas y 5.984 eventos con `mean_wc_score=0,9500` y 80,49 % limpias, con 6 soluciones aprobadas limpias mas y una caida de la tasa de `refuse` del 33,3 % al 14,3 % y de `report` del 6,7 % al 3,0 %.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 35.000 millones de parametros totales; en bfloat16 requiere aproximadamente 70 GB de pesos, a los que hay que sumar cache KV para contexto de 128k y hasta 64 imagenes, lo que en la practica exige GPUs de 80 GB o superiores. El adaptador anade solo 124,04 MiB.
- GPU recomendadas: la evaluacion reportada se ejecuto en 1x B200 con vLLM 0.32.0. Para el modelo base son adecuadas A100 80 GB, H100 80 GB y B200; con cuantizacion de 4 bits podria intentarse en RTX 4090 (24 GB) solo con contexto reducido y sin vision a 64 imagenes.
- Cabe en GPU de consumo: no de forma holgada con el modelo base completo en bfloat16; requiere cuantizacion agresiva y recorte de contexto.
- Opciones de despliegue: vLLM 0.32.0 (recomendado, con fusion previa del adaptador mediante `merge_peft_adapters.py --streaming`), PEFT + Transformers con `AutoModelForImageTextToText` y `AutoProcessor`, y despliegue con `--enable-lora` en vLLM (penalizado en rendimiento segun la model card).
- Latencia y throughput: no disponibles de forma numerica en la model card; solo se documenta el entorno de evaluacion (1x B200, vLLM 0.32.0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento bio-medico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `haowjy/qwen4-35b-a3b-halo-medical-agent-lora` | 35B totales / 3B activos + LoRA r=64 | 128k | 53,07 % Success@1 en benchmark agentico propio; 60,42 % en suite publica de 662 items | Apache 2.0 | Hugging Face (adaptador PEFT) |
| `Qwen/Qwen4-35B-A3B` (base) | 35B totales / 3B activos | 128k | 49,84 % Success@1; 59,67 % en suite publica | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros adaptadores medicos comparables en la informacion proporcionada; la comparativa se limita al modelo base.

## Limitaciones y advertencias

- El slice `refuse` empeora en el adaptador: la recompensa cae de 0,5606 a 0,4905 y Success@1 de 36,4 % a 31,8 %, lo que indica menor fiabilidad en el rechazo controlado de peticiones fuera de alcance.
- El slice `fix` pierde 0,0161 de recompensa aunque gana 3,1 pp en exito, lo que sugiere un comportamiento mas variable en tareas de correccion.
- El slice `whole_bone_stephens` obtiene 0,0000 tanto en el base como en el adaptador (0/20), por lo que el adaptador no aporta mejora en ese subconjunto.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de tasas de alucinacion en la model card; en dominios medicos y biologicos conviene validacion humana.
- Sesgos conocidos: no disponibles en la model card.
- Limitaciones de idioma: la model card no declara idiomas soportados; el modelo base Qwen4-35B-A3B es multilingue, pero el adaptador se entreno con un dataset no caracterizado linguisticamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- El adaptador congela la torre de vision, de modo que las capacidades visuales no se especializan en imagenes medicas; el rendimiento en FigQA incluso baja 0,55 pp.
- La evaluacion se realizo en una unica GPU B200 con vLLM 0.32.0; no se reportan pruebas en otros backends ni en produccion con cuantizacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion externa independiente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/haowjy/qwen4-35b-a3b-halo-medical-agent-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/haowjy/halo-medical-agent-dataset
- Repositorio de codigo (scripts de entrenamiento, evaluacion y composicion): no disponible como enlace publico en la informacion proporcionada
- Paper o blog del adaptador: no disponible
- Demo: no disponible
