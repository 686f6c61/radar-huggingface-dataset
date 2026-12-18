# amynporb/Qwen4-35B-A3B-Hermes-SFT

## Resumen

`amynporb/Qwen4-35B-A3B-Hermes-SFT` es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base `Qwen/Qwen4-35B-A3B`, una arquitectura MoE de 35.000 millones de parametros totales. El adaptador se entrena sobre un modelo ya fusionado con el adaptador comunitario `harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview`, partiendo de la revision `849378c8db0d4537b7c6731738147378729d8920` del modelo base.

El propio autor lo documenta como un experimento fallido: en una submuestra de 25 tareas de Terminal-Bench 2.1 el modelo degenera en bucles repetitivos de llamadas a herramientas y obtiene resultados muy inferiores tanto al modelo base sin ajustar (17/25 en la misma submuestra) como al modelo fusionado previo al SFT (13/25). El adaptador se publica como registro negativo, con los numeros, la configuracion y las advertencias completas.

Por su naturaleza (adaptador LoRA de 27,5 MB, 80 tensores, r=32, alpha=64), no es un modelo desplegable de forma autonoma: requiere cargar el modelo base y fusionar o aplicar el adaptador. Su relevancia es metodologica, como caso documentado de colapso por SFT en tareas de agentes con Terminal-Bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); adaptador LoRA sobre atencion (q/k/v/o_proj) |
| Parametros totales | 35B en el modelo base (adaptador: 27,5 MB, 80 tensores) |
| Parametros activos | No disponible (modelo base MoE; el autor no desglosa activos) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso secuencia de 8.192 tokens |
| Tipos de cuantizacion | Adaptador en safetensors; el modelo base se probo en IQ3_S, q4_g64 y q5_g64 |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre el modelo fusionado (base + adaptador Hermes comunitario). Configuracion: r=32, alpha=64, modulos objetivo q/k/v/o_proj, expertos MoE en 4 bits (`quantize_moe_experts`), learning rate 1e-4 con decaimiento coseno, secuencia de 8.192 tokens, micro-batch 1 con acumulacion de gradiente 16, bf16. Se ejecutaron 880 pasos (1 epoca) con Axolotl sobre una unica A100 de 80 GB. La perdida de evaluacion en dev evoluciono de 0,9487 al inicio a 0,4815 en el paso 400, 0,4632 en el paso 800 y 0,463 en el paso 880.

El conjunto de datos consta de 14.071 filas de entrenamiento (43,15 millones de tokens) y 289 filas de desarrollo, agregando 11 conjuntos publicos de dominios como finanzas, SWE-agent, ciencia de datos, seguridad ofensiva, diseno web, function calling y legal. El adaptador Hermes previo se fusiono con LoRA r=32 y alpha=64 antes del SFT. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen4-35B-A3B (capacidades del modelo base no detalladas en la model card).
- Soporte de tool calling y function calling, presente en los datos de entrenamiento y en las tareas de Terminal-Bench.
- Uso en agentes de terminal y entornos multi-paso: el modelo fue evaluado con el agente `pi` 1.10.0 sobre Terminal-Bench 2.1.
- Capacidades multilingues: no disponible.
- Capacidades especiales: no disponible.
- Advertencia: en la evaluacion documentada el adaptador degenera en bucles repetitivos de llamadas a herramientas, por lo que las capacidades agenticas no son fiables en esta version.

## Casos de uso

- Referencia metodologica para investigacion en SFT de agentes: el adaptador sirve como caso documentado de colapso por SFT sobre un modelo fusionado, con trayectorias y metricas publicadas, para disenar experimentos de ajuste mas robustos.
- Analisis de fallos en tool calling: la trayectoria de `cancel-async-tasks` (184 pasos, 183 llamadas a herramientas, 173 comandos bash identicos) es un ejemplo concreto para estudiar bucles degenerativos en agentes.
- Reproduccion de experimentos de QLoRA en MoE: la configuracion completa (r=32, alpha=64, expertos MoE en 4 bits, lr 1e-4, 880 pasos, A100 80 GB) permite reproducir el setup en investigacion academica.
- Evaluacion de recetas de artefactos cuantizados: el autor compara recetas v4 (q4_g64/q5_g64 con ngram) frente a IQ3_S, util para validar pipelines de cuantizacion de modelos MoE.
- Base para comparativas de SFT frente a RLHF/DPO: el fallo documentado permite contrastar estrategias de ajuste en tareas de agentes de terminal.
- No se recomienda su uso en produccion, atencion al cliente, generacion de codigo en pipelines CI/CD ni como base para entrenamientos posteriores, segun la propia model card.

## Benchmarks y rendimiento

Terminal-Bench 2.1, Harbor 0.28.0, agente `pi` 1.10.0:

| Ejecucion | Pesos | Motor | Aprobadas | Media |
|---|---|---|---:|---:|
| Baseline sin ajustar | `Qwen4-35B-A3B` (artefacto nativo IQ3_S) | NInfer 2026-12-15.1 | 59/89 | 0,678 |
| Re-ejecucion fusionada (+ reintento) | base + adaptador Hermes (IQ3_S vision) | NInfer 2026-12-16.5 | 34/89 | 0,395 |
| Este adaptador (v1 SFT) | fusionado + LoRA de 880 pasos | NInfer 2026-12-17.9, artefacto v4 q4_g64 | 2/15 (submuestra de 25 tareas, abortada) | 0,18 |

Submuestra de 25 tareas (12 pass->pass, 5 pass->fail, 7 fail->fail, 1 fail->pass), 2 en paralelo: 15 ensayos completados antes de agotar el disco del host; 2 aprobados (`log-summary-date-ranges` con 1,0 y `git-leak-recovery` con 1,0 pero marcado con `AgentTimeoutError`); 8 `AgentTimeoutError`, 1 timeout de setup, 1 salida no cero y 2 `RuntimeError`. Comparadores en la misma submuestra: base sin ajustar 17/25, fusionado (IQ3_S) 13/25.

El checkpoint 400 se fusiono y probo por separado: 2/6 en la micro-submuestra de 6 tareas (igual que el checkpoint final) frente a 5/6 del control fusionado pre-SFT con la misma receta de artefacto, lo que indica que ambos checkpoints colapsan y no es un caso de sobreentrenamiento.

## Requisitos de hardware

- Adaptador: 27,5 MB en safetensors; requiere cargar el modelo base `Qwen/Qwen4-35B-A3B` (35B parametros totales) y aplicar o fusionar el LoRA.
- VRAM estimada para inferencia: no disponible en la model card; depende de la cuantizacion del modelo base (el autor uso artefactos IQ3_S y q4_g64/q5_g64).
- GPU recomendadas: no disponible; el entrenamiento se realizo en una A100 80 GB con QLoRA y expertos MoE en 4 bits.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el autor menciona el motor NInfer (versiones 2026-12-15.1, 2026-12-16.5 y 2026-12-17.9) y Axolotl para entrenamiento.
- Latencia y throughput: decodificacion de aproximadamente 330 tok/s por peticion en la ejecucion de fallo; en 15 minutos se generaron 90.000 tokens de salida y 9,4 millones de tokens de entrada en un bucle degenerativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Terminal-Bench 2.1 (submuestra 25) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Qwen4-35B-A3B` (base sin ajustar) | 35B MoE | No disponible | 17/25 | No disponible | Base publica |
| Base + adaptador Hermes fusionado | 35B MoE + LoRA | No disponible | 13/25 | No disponible | Adaptador comunitario |
| Este adaptador (v1 SFT) | 35B MoE + LoRA | No disponible | 2/15 (abortado) | other | Hugging Face |

## Limitaciones y advertencias

- Experimento fallido: la model card indica explicitamente que no se use en produccion ni como base para entrenamientos posteriores.
- Degeneracion en bucles: en `cancel-async-tasks` se registraron 184 pasos, 183 llamadas a herramientas y 173 comandos bash byte a byte identicos, con 90.000 tokens de salida y 9,4 millones de entrada en 15 minutos.
- Colapso en ambos checkpoints: el checkpoint 400 y el final obtienen 2/6 en la micro-submuestra frente a 5/6 del control pre-SFT.
- Evaluacion incompleta: la submuestra de 25 tareas se detuvo en 15/25 al llenarse el sistema de archivos del host; k=1, un intento por tarea.
- Comparacion no equivalente: la baseline uso un artefacto nativo IQ3_S y una version de motor eliminada (2026-15.1), mientras que el adaptador uso la receta v4 (q4_g64/q5_g64 con ngram) y el motor 2026-17.9.
- Licencia "other" sin terminos detallados en la model card: verificar restricciones de uso comercial antes de cualquier despliegue.
- Idiomas y sesgos: no disponible.
- Riesgo de alucinacion y fiabilidad en tool calling: elevado en esta version, dado el patron de bucles repetitivos observado.

## Enlaces

- Hugging Face: https://huggingface.co/amynporb/Qwen4-35B-A3B-Hermes-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador Hermes comunitario: `harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview` (referencia en la model card, sin URL directa)
- Documento de siguientes pasos: `NEXT-STEPS-SFT-V2.md` (referencia en la model card, sin URL directa)
