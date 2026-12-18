# 0xSero/Inkling-2-Mini-Omarchy

## Resumen
Inkling-2-Mini-Omarchy (`v14-hard-s18`) es un checkpoint experimental de post-entrenamiento del modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario 0xSero. Se trata de un transformer MoE con bucle (Looped-MoE) en formato NVFP4, afinado mediante RLVR on-policy (DAPO con Selective R3 Routing Replay) para tareas de administracion de estaciones de trabajo Linux en Omarchy 4.6, usando un unico tool `bash` dentro de sandboxes Docker offline.

El modelo resuelve el problema de ejecutar tareas de sistema verificables (edicion multi-fichero, plugins, seguridad de marketplace, gestion de paquetes) con recompensas binarias de estado del sistema. Su relevancia radica en que, partiendo del modelo base sin SFT off-policy, mejora de 40,0% (12/30) a 60,0% (18/30) en el benchmark held-out `omarchy-bench v2-hard`, con pesos de aproximadamente 19 GB ejecutables en una sola GPU.

Es un checkpoint de investigacion, no un release endurecido para produccion. El repo ocupa 20,2 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped-MoE transformer (24 capas, nucleo en bucle 6..17 con 3 pasadas, 48 visitas de capa) en NVFP4 |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (top-8 expertos enrutados por visita de capa) |
| Longitud de contexto | 8.704 tokens en entrenamiento (max action 5.632); inferencia evaluada con harness de 128K |
| Tipos de cuantizacion | NVFP4 para expertos MoE; atencion en BF16; tag 8-bit / modelopt |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); incluye `mtp.safetensors` |

## Arquitectura y entrenamiento
Arquitectura Looped-MoE: 24 capas totales con un nucleo en bucle (capas 6..17) repetido 3 veces, lo que da 48 visitas de capa por token. El enrutamiento top-8 usa `Inkling2LoopTopKRouter` con `sigmoid(logits)`, renormalizacion y `routed_scaling_factor`. Los expertos MoE se almacenan en NVFP4 empaquetado y las proyecciones de atencion en BF16.

El entrenamiento consistio en 47 pasos acumulados de RLVR on-policy con DAPO (clipping asimetrico `[0.20, 0.28]`, ventajas centradas Dr.GRPO, penalizacion KL contra referencia de bloque, `truncation_reward_zero=True`) repartidos en tres bloques secuenciales: Block 1 (18 pasos, 8 familias, Tier 1-2, LR 2.5e-4), Block 2a (11 pasos, 17 familias duras, Tier 2-3, LR 1.5e-4) y Block 2b (18 pasos, 13 familias Tier 2-4, LR 2.0e-4). Se aplico Selective R3 Routing Replay: SGLang captura los IDs exactos de expertos top-8 en las 48 visitas y el learner PyTorch los reproduce, manteniendo paridad train/serve con `MeanLogR` 0.0266-0.0339 y `MaskIS` 0.10-0.25%. El LoRA (rank 8, alpha 32, scale 4.0) se aplico a 8 proyecciones de atencion finales (capas 20..23, `wq_du`/`wv_dv`) y se fusiono en BF16 tras cada bloque. Se descarto un SFT off-policy previo porque degradaba 5 de 6 metricas del modelo base. Los datos provienen de generadores Docker procedurales de `0xSero/omarchy-rl`, con firewall de contaminacion verificado contra `omarchy-bench` (0 solapamientos exactos, max 8-gram Jaccard 0.050).

## Capacidades
- Generacion de texto y razonamiento multi-paso orientado a tareas de sistema.
- Tool calling con un unico tool `bash` en entornos aislados.
- Comportamiento de agente: ejecucion iterativa de comandos con recompensa verificable de estado del sistema.
- Administracion de Linux/Omarchy: gestion de ficheros, plugins, paquetes, configuracion de escritorio.
- Capacidad image-text-to-text declarada en el pipeline (heredada del modelo base).
- Capacidad multilingue limitada al ingles (`en`).
- Etiquetas think del modelo base (segun arquitectura heredada).

## Casos de uso
- Automatizacion de tareas de sysadmin: el modelo ejecuta comandos `bash` en sandbox para tareas verificables como instalar plugins, ajustar configuraciones o gestionar paquetes; adecuado por su entrenamiento especifico en Omarchy 4.6.
- Evaluacion de agentes de sistema: usar el checkpoint como baseline en pipelines de evaluacion Harbor/omarchy-bench para medir mejoras de RLVR.
- Investigacion en RLVR: reproducir el pipeline DAPO + R3 Routing Replay sobre un MoE en bucle con paridad train/serve documentada.
- Generacion de scripts de administracion: redactar y ejecutar scripts multi-fichero con validacion de estado posterior.
- Prototipado de asistentes de escritorio Linux: integrar el modelo en un harness tipo `pi` para tareas de configuracion de workstation.
- Estudio de tecnicas de routing replay: analizar el impacto del replay exacto de expertos en la estabilidad de RL sobre MoE.
- Pruebas de seguridad de marketplace/plugins: tareas adversariales de verificacion de permisos y aislamiento.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| omarchy-bench v2-hard (30 tareas) | 60,0% (18/30) | Mejora desde 40,0% (12/30) del base; +20,0 pp |
| Comparativa GPT-6 Luna (Codex CLI) | 53,3% | Superado por el checkpoint |
| Dev gate 50 familias (400 episodios, base) | pass@1 10,50% | Referencia del modelo base; SFT off-policy bajaba a 8,50% |

El harness de evaluacion fue SGLang con contexto 128K y `pi`, en el mismo dia y emparejado. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 19 GB de pesos en NVFP4; margen adicional para KV cache y activaciones segun contexto.
- GPU recomendadas: una sola GPU de datacenter o workstation con al menos 24 GB (A100 40/80 GB, H100, RTX 4090 24 GB en el limite).
- Cabe en consumer GPU de 24 GB (RTX 4090) con contexto reducido; no en GPUs de 16 GB sin cuantizacion adicional.
- Despliegue: SGLang (usado en evaluacion), transformers; llama.cpp/Ollama no confirmados para NVFP4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento omarchy-bench v2-hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Omarchy | no disponible (~19 GB NVFP4) | 8.704 entrenamiento / 128K eval | 60,0% | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | 40,0% | Apache 2.0 | Hugging Face |
| GPT-6 Luna | no disponible | no disponible | 53,3% (Codex CLI) | propietaria | API |

## Limitaciones y advertencias
- Checkpoint experimental: no es un release endurecido para produccion.
- Entrenado exclusivamente en ingles y en el dominio Omarchy 4.6; generalizacion fuera de ese dominio no verificada.
- Riesgo de alucinacion en comandos o rutas no vistas durante RL; requiere sandbox para ejecucion.
- Riesgo de olvido catastrofico mitigado solo con `anchor_token_share = 0.005`; capacidades generales del base pueden degradarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte explicitamente contra uso en produccion.
- Requiere tool `bash` y entorno aislado; comportamiento fuera de ese harness no garantizado.
- Contexto de entrenamiento limitado a 8.704 tokens; el harness de 128K en evaluacion puede no reflejar capacidad real.
- Recuento de parametros no verificado; no inferir tamano ni VRAM a partir de el.

## Enlaces
- Hugging Face: https://huggingface.co/0xSero/Inkling-2-Mini-Omarchy
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Entorno RL: https://github.com/0xSero/omarchy-rl
- Benchmark: https://github.com/0xSero/omarchy-bench
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
