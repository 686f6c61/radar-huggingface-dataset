# gangadhar-payyavula/halo-gemma4-26b-decision-critic

## Resumen

Trace Critic 26B (`v3-soup345`) es un adaptador PEFT LoRA de 284 MiB (297,4 MB) en BF16, con rango r=64 y alpha=128, entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`. Lo desarrolla el usuario `gangadhar-payyavula` (equipo liderado por `@gangadhar-p`) en el marco de la White Circle Halo Competition, pista `ft-gemma`, y ha sido post-entrenado con la herramienta Halo v1.3.0. Su proposito no es la generacion de texto abierta, sino la evaluacion de trazas de agentes: lee una traza de agente y puntua hasta 20 preguntas de un solo token en un unico forward pass.

El modelo resuelve un problema concreto de los sistemas agenticos: verificar y criticar decisiones intermedias de una trayectoria (outcome, hooks, choices y hojas de una taxonomia congelada de 249 tareas) de forma eficiente y sin capas de inferencia personalizadas, ejecutandose en vLLM 0.32.0 sin modificaciones. Es relevante porque demuestra que un adaptador pequeno sobre un MoE de 26B con 4B de parametros activos puede alcanzar AUROC de ~0,83 en evaluacion de resultados de trayectorias, con un coste de entrenamiento e inferencia muy contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE `google/gemma-4-26B-A4B-it` |
| Parametros totales | 26B en el modelo base; adaptador LoRA de 284 MiB (BF16), r=64, alpha=128 |
| Parametros activos | 4B (MoE del modelo base) |
| Longitud de contexto | 8.192 tokens de presupuesto; prefijo de evidencia de 6.144 tokens; ventana deslizante local W=1024 en 25 capas y 5 capas de atencion global completa |
| Tipos de cuantizacion | No disponible (adaptador en BF16; el base soporta las cuantizaciones habituales de Gemma 4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA, `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 4 26B-A4B, un modelo MoE con 26B de parametros totales y 4B activos, compuesto por 25 capas locales de atencion con ventana deslizante de 1024 posiciones y 5 capas globales de atencion completa. El diseno de "evidence-last prefix" coloca la evidencia en un prefijo de 6.144 tokens dentro de un presupuesto de 8.192; las capas de ventana deslizante atienden a las 1.024 posiciones logicas finales (incluidas las preguntas), mientras que las capas globales conservan acceso a todo el prefijo. Sobre ese prefijo se anaden hasta M<=20 preguntas independientes de un token (`Yes`/`No` o `A..P`) sobre una taxonomia congelada v1.4.3 de 249 tareas (1 outcome, 9 core hook heads, 32 parent groups, 32 choice heads, 175 leaves).

El entrenamiento paso por tres etapas con merges QR-SVD de rango 64. La etapa 1 parte de un merge QR-SVD `r=64` (checkpoints 600/750/900); la etapa 2 usa merges de 2 y 3 semillas (14k); la etapa 3 continua desde `u14k-2092-s300400` sobre 32.000 filas balanceadas con `ref_kl=0.05`, `lr=8e-6`, decaimiento WSD y `seed=3107`, y fusiona los pasos 300/400/500 con pesos 0,25/0,35/0,40. Se introdujeron mejoras tecnicas relevantes: FlexAttention de dos intervalos compilado, matmul global recortado, empaquetado multi-traza (`pack_max_tokens=16384`) y `lm_head` en fp32 sin copia. Ademas, se corrigio una deriva de logits en vLLM stock (hacia ~+28, donde el softcap `30·tanh(x/30)` de Gemma 4 y el redondeo bf16 colapsaban los margenes en 21 bins) mediante una penalizacion de centrado de logits de opcion (`option_z_loss_weight=0.0008–0.001`), una perdida de ranking por pares y una perdida de Brier, lo que llevo de 21 a 446 margenes unicos (0,06% de empates). El dataset de entrenamiento es `trace-critic-data` (472.404 filas, 13 splits, 9,86 GiB, 25 fuentes publicas) y las trazas de agente redactadas suman 12.628 turnos.

## Capacidades

- Evaluacion de trazas de agentes: lee una traza y puntua hasta 20 preguntas de un solo token en un forward pass.
- Critica de decisiones y clasificacion multi-cabeza sobre una taxonomia congelada de 249 tareas (outcome, hooks, choices, leaves).
- Puntuacion de opciones con margenes calibrados (446 margenes unicos, 0,06% de empates) y perdida de Brier para calibracion.
- Ejecucion sin capas de inferencia personalizadas en vLLM 0.32.0 stock.
- Capacidad de entrenamiento y servicio con prefijo compartido y empaquetado multi-traza.
- Generacion de texto y conversacion heredadas del modelo base Gemma 4 26B-A4B-it (pipeline `text-generation`, `conversational`).
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso propias del adaptador; no disponibles.

## Casos de uso

- Evaluacion automatica de trayectorias de agentes: dado un trace de un agente, el modelo puntua en una sola pasada las preguntas de outcome y de hooks para decidir si la trayectoria es correcta, gracias al prefijo de evidencia de 6.144 tokens y a las 20 preguntas simultaneas.
- Control de calidad en pipelines de agentes en produccion: integrado en vLLM stock, actua como critico que filtra trayectorias antes de que se registren o se reutilicen en entrenamiento, con un coste de 6.426 tok/s en 2x A6000.
- Generacion de datos de preferencia y filtrado de RL: el modelo clasifica decisiones intermedias (choice heads) para construir conjuntos de datos curados, apoyandose en la taxonomia de 249 tareas.
- Investigacion en interpretabilidad de agentes: las 9 core hook heads y los 32 parent groups permiten analizar donde falla un agente (planificacion, uso de herramientas, parada) de forma estructurada.
- Benchmarking de modelos criticos: el adaptador sirve como referencia reproducible (commits y SHA-256 fijados) para comparar criticos de trayectorias frente a baselines zero-shot de APIs frontier.
- Despliegue en infraestructura modesta: al ser un adaptador LoRA de 284 MiB sobre un MoE de 4B activos, se puede servir en 2x A6000 o en GPUs consumer con cuantizacion del base, sin reentrenar el modelo completo.
- Clasificacion de parada y deteccion de bucles: la cabeza `test_stop1024` evalua cuando un agente debe detenerse, util para limitar costes en bucles de razonamiento.

## Benchmarks y rendimiento

Resultados de AUROC de outcome en splits held-out (seleccion en validacion `val_union1269` antes de reportar):

| Split | Runner | n | Base 26B | Stage-1 `w2a_svd_679` | Trace Critic 26B | vs Stage-1 |
|---|---|---:|---:|---:|---:|---|
| `test512_v3` | `eval.sh` (1x RTX 6000 PRO, 3 reps, 12,8 min) | 512 | 0,6953 ± 0,0164 | no disponible en el extracto | no disponible en el extracto | empatado estadisticamente |

Otros datos reportados en la model card: en validacion `val_union1269` el merge de etapa 3 subio de 0,8124 a 0,8311 (+1,87 pp, bootstrap pareado al 100%, macro de 7 dominios 0,8021); el candidato `v3bal_cont_s300` alcanzo 0,8317 de AUROC union y Brier 0,1568 frente a 0,1593; `v3-soup345` quedo estadisticamente empatado con Stage-1 en `test512_v3` y `fresh_s3`, por delante en `test512_v6` (+1,01 pp), `fresh.py` (+1,21 pp) y `test_stop1024` (+0,24 pp), y -3/60 frente al base en `general_check.py`. La paridad HF/vLLM es 0,8598 frente a 0,8610 (0 imputados). Rendimiento de entrenamiento: 11,0k a 16,3–17,0k tok/s en 1x B200; Stage-1 a 35,3k tok/s en B200; servicio en 2x A6000 a 6.426 tok/s. La verificacion clean-room `hf://` completo en 820 s con `max_rel_err=2,5e-6`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 284 MiB en BF16 y el base MoE de 26B con 4B activos requiere memoria proporcional a los pesos totales (se sugiere cuantizacion para GPUs de menor VRAM).
- GPU recomendadas: B200 para entrenamiento (35,3k tok/s en Stage-1); 2x A6000 para servicio stock vLLM (6.426 tok/s); 1x RTX 6000 PRO para evaluacion (12,8 min para 512 muestras, 3 repeticiones).
- Cabe en GPU consumer: no confirmado en la informacion disponible; el modelo base de 26B totales exige cuantizacion para GPUs consumer.
- Opciones de despliegue: vLLM 0.32.0 stock (sin capas personalizadas), PEFT/Hugging Face (`hf://` verificado en clean-room); llama.cpp, Ollama y TGI no documentados.
- Latencia y throughput: 6.426 tok/s en 2x A6000 con vLLM stock; 16,3–17,0k tok/s de entrenamiento en 1x B200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trace Critic 26B (`v3-soup345`) | LoRA 284 MiB sobre MoE 26B (4B activos) | 8.192 tokens | AUROC union val 0,8311; held-out en `test512_v3` no disponible en el extracto | Apache 2.0 | Hugging Face, vLLM stock |
| Stage-1 `w2a_svd_679` (mismo autor) | LoRA sobre mismo base | 8.192 tokens | AUROC union val 0,8124; empatado en `test512_v3` y `fresh_s3` | Apache 2.0 | Hugging Face |
| Base `google/gemma-4-26B-A4B-it` | MoE 26B (4B activos) | 8.192 tokens | AUROC 0,6953 ± 0,0164 en `test512_v3` | Apache 2.0 | Hugging Face |
| Baselines zero-shot APIs frontier | no disponible | no disponible | 16 JSONL raw/OOF en `trace-critic-eval-baselines` | no disponible | Dataset publico |

No se dispone de comparativas con otros criticos de trayectorias de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en evaluacion de trazas y taxonomia congelada v1.4.3; su uso fuera de ese dominio (generacion abierta, otras taxonomias) no esta validado.
- El rendimiento en `general_check.py` cae -3/60 frente al modelo base, lo que indica posible regresion en tareas generales tras el post-entrenamiento.
- La ventana de atencion local de 1.024 posiciones en 25 capas limita la evidencia disponible a las preguntas; solo las 5 capas globales ven el prefijo completo, lo que puede afectar a trazas muy largas.
- Riesgo de alucinacion no evaluado de forma especifica para el adaptador; los margenes calibrados (446 unicos) reducen pero no eliminan errores de clasificacion.
- Idiomas soportados no disponibles; la evaluacion reportada es en ingles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene sus propios terminos que deben respetarse.
- El modelo depende de vLLM 0.32.0 y de la correccion de precision documentada; versiones distintas pueden degradar los margenes.
- Los resultados held-out completos no estan disponibles en el extracto; parte de las cifras provienen de validacion y de splits parciales.
- Descargas muy bajas (177) y 0 likes en el momento de la consulta: ecosistema de uso limitado y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gangadhar-payyavula/halo-gemma4-26b-decision-critic
- Pesos `trace-critic-26b`: https://huggingface.co/gangadhar-payyavula/trace-critic-26b
- Dataset `trace-critic-data`: https://huggingface.co/datasets/gangadhar-payyavula/trace-critic-data
- Dataset `trace-critic-trajectories`: https://huggingface.co/datasets/gangadhar-payyavula/trace-critic-trajectories
- Dataset `trace-critic-eval-baselines`: https://huggingface.co/datasets/gangadhar-payyavula/trace-critic-eval-baselines
- Repositorio Halo: https://github.com/whitecircle/halo
- Fork con rama `submit`: https://github.com/gangadhar-p/halo/tree/submit
- Informe interactivo: https://agent-trace-critic.lovable.app
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
