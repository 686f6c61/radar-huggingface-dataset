# MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b

## Resumen

KVDeck Glue-Calibration No-MoE DPO Adapters es un conjunto de adaptadores LoRA experimentales publicados por MATLOWAI sobre el modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo completo, sino de un adaptador PEFT de 19,34 millones de parametros (36,91 MiB) que se acopla exclusivamente al lado query/decode del modelo base para reducir la longitud de las trazas de razonamiento en tareas de composicion multi-archivo, sin invalidar los bloques KV cacheados del repositorio. El proyecto se publico originalmente como KVLink y se renombro a KVDeck para evitar colision con el trabajo de Yang et al. (NeurIPS 2025, arXiv:2502.16002).

El adaptador se entrena con DPO puro regularizado por KL (sin componente SFT, beta = 0,35, longitud maxima de secuencia de 16.384 tokens) sobre conjuntos de preferencias muy pequenos (51 pares en la version v3, 75 pares en v4). La afirmacion central del autor no es una mejora de precision, sino una reduccion estadisticamente significativa del coste de generacion: en una evaluacion pareada pre-registrada sobre 28 tareas no vistas de SWE-bench Verified en Python, se observa una reduccion del 21,3 % en tokens generados de media y del 37,6 % en la mediana, con paridad exacta de precision (13/28 frente a 13/28, McNemar p = 1,00; Wilcoxon p = 0,0235).

Es relevante ahora porque propone un patron de "plumbing invariance": los bloques KV del repositorio se compilan siempre sobre los pesos base sin modificar, y el adaptador solo actua sobre el lector de query, lo que permite verificado Base-KV KL = 0,000000 en 18/18, 12/12 y 12/12 pruebas de las etapas 25B, 26 y 28B. El autor lo declara explicitamente como prototipo de investigacion temprano, no listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer con atencion dispersa y Gated DeltaNet (modelo base Qwen4-35B-A3B) |
| Parametros totales | 19.337.728 (adaptador); modelo base 35B-A3B |
| Parametros activos | no disponible (el modelo base es MoE, pero el adaptador se entrena con include_moe = false) |
| Longitud de contexto | 16.384 tokens (MAX_SEQ_LEN de entrenamiento); contexto nativo del base segun fuente externa: 1 millon |
| Tipos de cuantizacion | GGUF (artefactos kvlink_glue_dpo_*.gguf); cuantizaciones especificas no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo con 212 objetivos de atencion y Gated DeltaNet, 19,34 millones de parametros y 36,91 MiB de peso, entrenado con include_moe = false (no toca las capas MoE del base). Se aplica estrictamente sobre el lado query/decode, de modo que los bloques KV del repositorio (.kvb, KVB2-FP8, slots L1 Resident) se compilan siempre con los pesos base intactos. Esta separacion es la que garantiza el invariante de plumbing: el adaptador no puede invalidar la cache por construccion.

El entrenamiento usa DPO puro regularizado por KL con sft_weight = 0,0 y beta = 0,35. La version v3 emplea 51 pares de preferencia y 26 pasos de optimizador; la v4 emplea 75 pares y 38 pasos (1,46 veces mas fuerte), con 0 % de solapamiento entre eval12 y ood28. La escala de adaptador dpo_scale se selecciono en eval12 (0,35 para L1 Resident y 0,22 para Tier-2 Modular .kvb) y despues se pre-registro y bloqueo sin ajuste adicional para la evaluacion ood28 de 28 tareas. No se documentan innovaciones como decodificacion especulativa ni atencion lineal propia; la innovacion es el esquema de calibracion dual-context sobre cache KV.

## Capacidades

- Reduccion de trazas de razonamiento (etiquetas think) en tareas de composicion multi-archivo, manteniendo precision exacta en la evaluacion pareada.
- Compatibilidad con cache KV de repositorio en dos escalas: L1 Resident y Tier-2 Modular .kvb.
- Conservacion de la cache base sin recompilacion (Base-KV KL = 0,000000 verificado en las etapas 25B, 26 y 28B).
- Soporte de edicion multi-archivo sobre repositorios grandes (demo de 12 archivos y 317k tokens con reduccion de recomputo de flota de 26,0 veces).
- Intercambio de codebase en mitad de bus (mid-bus swap) con desplazamiento RoPE de +64 tokens en 1,55 ms (demo Mini-Tetris / Mini-Snake).
- Integracion con un detector complementario de sobre-razonamiento de 5,25 KiB (kvlink-think-loop-detector-v1).
- Capacidades del modelo base (generacion de texto, codigo, tool calling, agentes) no estan documentadas en la informacion disponible para este adaptador.

## Casos de uso

- Optimizacion de pipelines de agentes de codigo sobre repositorios grandes: el adaptador reduce tokens generados en las trazas de razonamiento (21,3 % de media, 37,6 % de mediana en ood28) sin degradar la precision de parcheo, lo que abarata cada iteracion de un agente SWE.
- Reutilizacion de cache KV entre ejecuciones: al no invalidar los bloques .kvb ni los slots L1 Resident, permite recompilar una sola vez el repositorio y aplicar el adaptador en cada consulta posterior, util en entornos con flotas de agentes que comparten contexto.
- Edicion multi-archivo en monorepos: la demo de 12 archivos y 317k tokens con reduccion de recomputo de 26,0 veces es aplicable a tareas de refactorizacion o correccion de bugs que tocan varios ficheros.
- Investigacion en tecnicas de calibracion DPO sobre cache: los receipts por tarea (stage25a a stage29) permiten reproducir y auditar cada ejecucion, util para grupos que estudian DPO con conjuntos de preferencia pequenos.
- Evaluacion de detectores de sobre-razonamiento: combinado con el sensor de 5,25 KiB, sirve para experimentar con politicas de corte de trazas think en produccion.
- Prototipado de despliegues con GGUF: los artefactos GGUF permiten probar el adaptador en stacks de inferencia locales antes de comprometerse con una integracion PEFT.
- Benchmarking interno de coste por tarea: el esquema de evaluacion pareada con un solo seed y temperatura 1,0 es replicable para medir ahorro de tokens en dominios propios (JavaScript, Rust) con el pack de deteccion de 5,25 KiB.

## Benchmarks y rendimiento

| Evaluacion | Metrica | Resultado |
|---|---|---|
| ood28 (28 tareas SWE-bench Verified, Python, pareado A/B) | Precision exacta | 13/28 frente a 13/28 (McNemar p = 1,00) |
| ood28 | Reduccion de tokens generados (media) | -21,3 % (Wilcoxon p = 0,0235) |
| ood28 | Reduccion de tokens generados (mediana) | -37,6 % |
| ood28 | Invariante Gate-1 | 28/28 bit-exact |
| Stage 25B | Base-KV KL | 0,000000 (18/18) |
| Stage 26 | Base-KV KL | 0,000000 (12/12) |
| Stage 28B | Base-KV KL | 0,000000 (12/12) |
| v3 en eval12 (L1 Resident) | T1 estricto | 9/12 |
| v3 en eval12 (Tier-2 Modular .kvb) | T1 estricto / cortes | 9/12 / 0/12 |
| v4 en eval12 (L1 Resident, dpo_scale 0,35) | T1 estricto / MeanGen | 9/12 / 11.408 |
| v4 en eval12 (Tier-2 Modular, dpo_scale 0,22) | T1 estricto con reintento de edicion / cortes | 9/12 / 0/12 |
| Demo de flota (12 archivos, 317k tokens) | Reduccion de recomputo | 26,0x (16.432 frente a 426.529 tokens) |
| Demo Qwen2.5-14B frente a CacheBlend/EPIC | Pooled | 69/72, 48 ms a 30k |
| Carga en frio KVB3 en SSD Gen5 | Latencia | 0,25 s (1x) / 0,14 s (2x) |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 36,91 MiB, pero requiere cargar el modelo base Qwen4-35B-A3B (35B totales, A3B activos) para funcionar; la VRAM depende de la cuantizacion del base, no disponible en la informacion proporcionada.
- GPU recomendadas: las demos del autor se ejecutan en Blackwell (referencia "Helios FP8"); no se especifican modelos concretos de GPU en la informacion disponible.
- No se confirma que quepa en GPU de consumo; el modelo base de 35B con 3B activos es candidato a cuantizaciones GGUF en GPUs de 24 GB, pero no hay dato verificado para este adaptador.
- Opciones de despliegue: PEFT sobre el base, GGUF mediante stacks compatibles (llama.cpp, Ollama u otros no especificados); vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: solo se documentan latencias de carga en frio de KVB3 (0,25 s y 0,14 s) y el intercambio mid-bus (1,55 ms de desplazamiento RoPE); no hay cifras de throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KVDeck Glue DPO (este) | 19,34M de adaptador sobre 35B-A3B | 16.384 en entrenamiento | LoRA DPO para reducir trazas think sin invalidar KV | Apache 2.0 | Hugging Face, 182 descargas |
| KVLink (Yang et al., NeurIPS 2025, arXiv:2502.16002) | no disponible | no disponible | Referencia academica de KV linking | no disponible | Paper |
| CacheBlend / EPIC | no disponible | no disponible | Reutilizacion de KV en sistemas RAG/agentes | no disponible | Referencia en la model card |
| kvlink-think-loop-detector-v1 (MATLOWAI) | 5,25 KiB | no disponible | Detector de bucles de sobre-razonamiento | no disponible | Hugging Face |

La comparacion con alternativas de la misma categoria (adaptadores DPO para eficiencia de razonamiento) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Prototipo de investigacion temprano y explicitamente no listo para produccion segun el autor.
- Entrenado sobre conjuntos de preferencia muy pequenos (51 y 75 pares) y evaluado con un solo seed por brazo a temperatura 1,0; la replicacion multi-seed esta en curso.
- Los resultados se limitan a Qwen4-35B-A3B y a Python (SWE-bench Verified); la validacion en Qwen3.8-27B-Q8_0 y en JavaScript/Rust esta pendiente.
- La afirmacion principal es de ahorro de tokens, no de mejora de precision; no debe interpretarse como ganancia de exactitud.
- Riesgo de sobre-compresion: en la etapa 28C, dpo_scale = 0,35 comprimia en exceso la variante Tier-2 Modular, lo que obligo a usar 0,22.
- El adaptador no toca las capas MoE (include_moe = false); su comportamiento sobre rutas MoE no esta documentado.
- Idiomas soportados no disponibles; sesgos conocidos no documentados.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de validacion multi-seed desaconsejan su uso en produccion sin auditoria propia.
- Nombres de repositorio, artefactos y paquetes internos conservan el identificador "kvlink" por compatibilidad, lo que puede generar confusion con el trabajo de Yang et al.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b
- Repositorio GitHub: https://github.com/matlowai/KVDeck
- Informe tecnico: https://matlowai.github.io/KVDeck/
- Colab interactivo: https://colab.research.google.com/github/matlowai/KVDeck/blob/main/examples/kvlink_midbus_yoink_playground.ipynb
- Detector complementario: https://huggingface.co/MATLOWAI/kvlink-think-loop-detector-v1
- Paper de referencia (Yang et al., NeurIPS 2025): arXiv:2502.16002
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Discusion en r/LocalLLaMA: http://go/v1/AV1xj7HJRVy3ax4mUAFiABxDWazTCyR7jZjx1--8gwXA2PwknqdsPz2nXejGeCPakAtl_zCZInZMZKum6Po5pgHAQAX2ikGHuDT6OOcssDhvBPTi6LJsF2r_xGiZJmit1dOjIZnNZceZxgapTopp6lE33od8Dx2CtF2F-0qgCtydoPgjxEMrgO9KL7qTR9GNeVgo38TxKHCYPgmywdrAr3Yij6bOYaPzDK1Yv5NG0izbSFob2k6Avw-8O_9WGhLqERa8fe1c7DEokuvAUK_2Hc298Qg
- Assets de demo: https://huggingface.co/MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b/resolve/main/assets/kvlink_archmage_launch_1080p.mp4
- Assets de demo (mid-bus swap): https://huggingface.co/MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b/resolve/main/assets/kvlink_tetris_snake_swap_1080p.mp4
