# BlairQ/qwen4-35b-a3b-idiotsavant_sm_86

## Resumen

qwen4-35b-a3b-idiotsavant_sm_86 es una edición cuantizada y optimizada del modelo Qwen4-35B-A3B, desarrollada por BlairQ. Parte de la variante sin censura yanauto/Qwen4-35B-A3B-Heretic (derivada a su vez de Qwen/Qwen4-35B-A3B) y le fusiona el adaptador LoRA rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora, un ajuste de RL agéntico, con peso 1.0 en las capas de atención y atención lineal. El resultado es un checkpoint MoE de 35B de parámetros totales con 3B activos por token, comprimido a pesos int4 (W4A8) con rotación de Hadamard en la entrada de cada capa lineal cuantizada.

El modelo está diseñado específicamente para inferencia en 2× RTX 3090 (sm_86, Ampere) con un fork propio de vLLM llamado vllm-idiotsavant, que implementa los kernels enteros, la rotación, la tabla de embeddings int4 y la decodificación especulativa DFlash2. No es un checkpoint int4 convencional: requiere ese fork para funcionar, ya que sin la rotación de Hadamard los pesos producen salidas corruptas. Su relevancia actual radica en que demuestra que un MoE de 35B con contexto de 450.000 tokens puede servirse a velocidades de 277-497 tok/s en hardware consumer de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal y hyper-connections (base Qwen4-35B-A3B) |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | 450.000 tokens por petición; caché KV de 1.388.513 tokens en int8 en 2× RTX 3090 |
| Tipos de cuantizacion | W4A8 (pesos int4, activaciones int8 por token), caché KV int8, cabeza de salida int8, hyper-connections int8, tabla de embeddings por capa int4 (formato custom `ple_int4g32m.json`) |
| Idiomas soportados | en, es, zh (según metadatos y model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, GPTQ, QuaRot con rotación de Hadamard) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 35B de parámetros totales con 3B activos por token, atención lineal y hyper-connections. Sobre esa base se aplicó la edición abliterated y sin censura de yanauto (Qwen4-35B-A3B-Heretic), y posteriormente se fusionó el LoRA rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora (ajuste de RL agéntico de rdsm) con peso 1.0 en las capas de atención y atención lineal.

La cuantización es el elemento técnico más distintivo: pesos int4 con rotación de Hadamard en la entrada de cada capa lineal cuantizada (parámetros `residual_rotation` en `config.json`, con tamaño de bloque y signos por familia), activaciones int8 por token, caché KV int8 y una tabla de embeddings por capa en formato int4 personalizado almacenada en RAM del host. El stack de servicio es vllm-idiotsavant, un fork de vLLM con kernels CUDA 13.5 optimizados para sm_86 (`sk46_sig`, `sk58_sig`, `sk100_copia_cuenta`, `sk105_dflash_conv`, `sk106_arbol_aceptar`), argmax local greedy (128 B frente a 4 MB por PCIe), 22 lineales W8A16 para el drafter, caché de `.cubin` en disco (340× más rápido en ensamblado PTX) y `malloc_trim` (9,05 GiB de RAM del host, −55%). Incluye un drafter DFlash2 entrenado contra este mismo checkpoint.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think) y `reasoning_effort` configurable (`xhigh` en los benchmarks).
- Generación de código y razonamiento agéntico de programación (tag `agentic-coding`), con soporte para tareas de varios pasos.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`).
- Soporte multilingüe en inglés, español y chino.
- Decodificación especulativa con drafter DFlash2 propio (4,43 tokens por paso en peticiones agénticas de código con muestreo opencode).
- Integración con agentes: probado con opencode (10/10 sesiones anti-bucle sin bucles ni llamadas rotas) y una tarea de RPG de consola verificada con 17 tests unitarios.
- Modelo sin censura (abliterated), orientado a usos donde las restricciones de contenido estándar son un obstáculo.
- Compatible con endpoints (tag `endpoints_compatible`), pero solo bajo el fork vllm-idiotsavant.

## Casos de uso

- Programación agéntica en producción: el modelo está ajustado con RL agéntico y soporta tool calling en bucles multi-paso; su drafter DFlash2 alcanza 4,43 tokens por paso en peticiones de código con opencode, lo que reduce la latencia en pipelines de CI/CD y asistentes de código integrados.
- Asistentes de código de contexto largo: con 450.000 tokens de contexto y una caché KV de 1,39M tokens en int8, puede mantener repositorios completos o historiales extensos de conversación sin truncar, algo crítico en tareas de refactorización o análisis de código heredado.
- Investigación en seguridad y alineamiento: al ser una variante abliterated y sin censura, sirve para estudiar comportamientos de modelos sin restricciones, evaluar riesgos y comparar contra la versión oficial BF16.
- Despliegue en hardware consumer de gama alta: optimizado para 2× RTX 3090 (sm_86), permite servir un MoE de 35B en estaciones de trabajo con 48 GB de VRAM total, con 277,9 tok/s en prosa y 482,9-497,8 tok/s en código puro.
- Atención al cliente o agentes conversacionales multi-turno: el contexto de 450k tokens y la caché KV int8 permiten sesiones muy largas con 6 peticiones concurrentes, manteniendo el historial completo sin recortes.
- Procesamiento multimodal de imagen y texto: el pipeline `image-text-to-text` habilita tareas de descripción de imágenes, extracción de información de documentos y razonamiento visual en inglés, español y chino.
- Evaluación comparativa de cuantización: como caso de estudio de W4A8 con rotación de Hadamard y decodificación especulativa, permite medir el impacto de la cuantización int4 en calidad (IFBench 45,0, GPQA Diamond 89,4, LiveCodeBench v6 63,4) frente al BF16 oficial (GPQA 86,9).

## Benchmarks y rendimiento

Resultados publicados en la model card, ejecutados contra el modelo tal como se sirve (W4A8, KV int8, DFlash2, 2× RTX 3090, contexto de 450.000 tokens, 6 peticiones concurrentes, `reasoning_effort` `xhigh`, modo thinking, una ejecución por benchmark):

| Benchmark | n | Este modelo | Checkpoint anterior | Qwen4-35B-A3B BF16 (card) | Qwen3.8-27B idiotSavant | Cap (este / anterior) | Cut (este / anterior) |
|---|---|---|---|---|---|---|---|
| IFBench | 300 | 45.0 | 46.3 | no publicado | 83.0 | 200.000 / 430.000 | 0 / 2 |
| GPQA Diamond | 198 | 89.4 | 88.9 | 86.9 | 91.9 | 430.000 / 430.000 | 0 / 2 |
| LiveCodeBench v6 (2025-02-01..2025-05-01) | 131 | 63.4 | 63.4 | no publicado | 90.8 | 430.000 / 430.000 | 2 / 4 |
| LiveCodeBench v6, easy (31) / medium (39) / hard (61) | | 90.3 / 76.9 / 41.0 | 87.1 / 74.4 / 44.3 | | | | |

Rendimiento de inferencia (2× RTX 3090, TP=2, CUDA 13.5, `spec=7`, `vivo=1`):

| Métrica | Valor |
|---|---|
| Generación en prosa (2k) | 277,9 tok/s |
| Generación en código con thinking (2k) | 300,1 tok/s |
| Generación en código puro (1 petición) | 482,9-497,8 tok/s |
| Throughput total con 6 peticiones | 651 tok/s |
| Prefill en frío a 11k / 22k / 57k | 8.756 / 8.742 / 7.781 tok/s |
| Tiempo de verificación por paso | 9,39 ms/step |
| RAM del host total (4 procesos) | 9,05 GiB |
| Tokens por paso del drafter DFlash2 | 4,43 (peticiones agénticas de código, muestreo opencode, 5 tokens de borrador) |

## Requisitos de hardware

- VRAM estimada: el modelo ocupa 32,6 GB en pesos int4; con la caché KV int8 de 1.388.513 tokens se reparten 8,0 GiB por tarjeta en 2× RTX 3090 (48 GB totales de VRAM), lo que permite 3,09 peticiones completas de 450k tokens simultáneas.
- GPU recomendadas: 2× RTX 3090 (sm_86, Ampere) es la configuración de referencia y la única medida en la model card; no se han publicado medidas en A100, H100 ni otras GPU.
- Cabe en consumer GPU: sí, en 2× RTX 3090 con 24 GB cada una; no se indica compatibilidad con una sola tarjeta.
- Opciones de despliegue: exclusivamente el fork vllm-idiotsavant (imagen Docker pública `ghcr.io/blairq/vllm-idiotsavant` y compose `docker/idiotsavant/docker-compose.qwen4-35b-sm86.yml`). Stock vLLM y transformers no ejecutan este checkpoint correctamente.
- Latencia y throughput: 9,39 ms/step de verificación; 277,9 tok/s en prosa, 300,1 tok/s en código con thinking, 482,9-497,8 tok/s en código puro, 651 tok/s con 6 peticiones concurrentes; prefill en frío de 8.756 tok/s a 11k y 7.781 tok/s a 57k.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-idiotsavant_sm_86 (este) | 35B totales / 3B activos (MoE) | 450.000 tokens | GPQA Diamond 89,4; IFBench 45,0; LiveCodeBench v6 63,4 | apache-2.0 | Hugging Face, requiere fork vllm-idiotsavant |
| Qwen4-35B-A3B BF16 (oficial) | 35B totales / 3B activos (MoE) | no disponible | GPQA Diamond 86,9 | no disponible | Hugging Face (Qwen/Qwen4-35B-A3B) |
| yanauto/Qwen4-35B-A3B-Heretic | 35B totales / 3B activos (MoE) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3.8-27B idiotSavant (hermano) | 27B (según nombre) | no disponible | IFBench 83,0; GPQA Diamond 91,9; LiveCodeBench v6 90,8 | no disponible | Hugging Face (BlairQ/qwen3.8_27b_idiotSavant_sm_86) |

## Limitaciones y advertencias

- No es un checkpoint int4 de uso directo: cada capa lineal cuantizada espera su entrada multiplicada por la rotación de Hadamard indicada en `config.json` → `residual_rotation`, y la tabla de embeddings por capa usa un formato int4 personalizado (`ple_int4g32m.json`). Sin el fork vllm-idiotsavant el modelo produce salidas corruptas.
- vLLM estándar y transformers no son compatibles con este checkpoint; el despliegue depende de un fork mantenido por el autor.
- Es una variante abliterated y sin censura: puede generar contenido que los modelos alineados rechazan, con los riesgos legales y reputacionales que ello implica en producción.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks publicados son de una sola ejecución por prueba, sin intervalos de confianza.
- IFBench baja ligeramente respecto al checkpoint anterior (45,0 frente a 46,3) y LiveCodeBench v6 en dificultad hard también (41,0 frente a 44,3), aunque con menos tokens de pensamiento.
- Los resultados de LiveCodeBench v6 muestran 2 respuestas cortadas por límite de tokens en este modelo (4 en el anterior).
- El rendimiento solo está medido en 2× RTX 3090 con CUDA 13.5; no hay datos en otras GPU ni en configuraciones de una sola tarjeta.
- El contexto de 450.000 tokens por petición solo cabe completo para 3,09 peticiones simultáneas en la configuración de referencia; con 6 peticiones concurrentes el contexto efectivo por petición se reduce.
- La licencia apache-2.0 aplica al checkpoint, pero el modelo base y la edición Heretic pueden tener condiciones adicionales no detalladas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BlairQ/qwen4-35b-a3b-idiotsavant_sm_86
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición sin censura: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- LoRA agéntico: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora
- Fork de vLLM: https://github.com/blairq/vllm-idiotsavant
- Compose de referencia: https://github.com/blairq/vllm-idiotsavant/blob/main/docker/idiotsavant/docker-compose.qwen4-35b-sm86.yml
- Modelo hermano: https://huggingface.co/BlairQ/qwen3.8_27b_idiotSavant_sm_86
- Papers referenciados en tags: arxiv:2404.00456, arxiv:2405.16406, arxiv:2501.13484
