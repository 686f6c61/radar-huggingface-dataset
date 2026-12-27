# JunjieMeng/MoE-MOPD-GLM-4.7-Flash

## Resumen

MoE-MOPD-GLM-4.7-Flash es un repositorio publicado por JunjieMeng que contiene 20 checkpoints especialistas de un solo dominio derivados del modelo troncal zai-org/GLM-4.7-Flash. No se trata de un modelo unico, sino de un portafolio de adaptaciones obtenidas mediante RLVR (reinforcement learning with verifiable rewards) con el algoritmo GSPO, orientadas a cuatro dominios: seguimiento de instrucciones, matematicas, codigo y busqueda.

El modelo base es un transformer disperso de arquitectura glm4_moe_lite con 47 capas: una capa densa y 46 capas MoE, atencion latente multi-cabeza (MLA) y enrutamiento sigmoide con correccion FP32 que selecciona cuatro de 64 expertos enrutados mas un experto compartido por capa. El repositorio ocupa 1197,8 GB e incluye 20 exportaciones independientes en formato Transformers, cada una con 9445 tensores BF16 y 46 buffers de correccion FP32, sin capa MTP.

Su relevancia actual es metodologica: documenta de forma auditable un pipeline de RL de multiples fases con verificacion de hashes por tensor, manifiesto de checkpoints y cero solapamiento de muestras entre fases, lo que permite reproducir y comparar especializaciones por dominio sobre una misma base MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`glm4_moe_lite`), MLA, 47 capas (1 densa + 46 MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (4 de 64 expertos enrutados + 1 experto compartido por capa MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportaciones en BF16; buffers de correccion del router en FP32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (exportaciones Transformers, repartidas en shards de ~5 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer disperso de tipo MoE con atencion latente multi-cabeza (MLA). El troncal tiene 47 capas: una capa densa y 46 capas MoE. Cada capa MoE emplea enrutamiento sigmoide con un `e_score_correction_bias` fijo en FP32 y selecciona cuatro de 64 expertos enrutados junto a un experto compartido. Cada exportacion conserva 9445 tensores BF16 y 46 buffers FP32 de correccion del router, sin capa MTP; el reempaquetado agrupa unos 5 GB de datos de tensores por shard.

El entrenamiento parte de GLM-4.7-Flash y aplica RLVR con GSPO por dominio. Los pasos 50, 100 y 150 provienen de una ejecucion continua de 150 pasos por dominio con tamano de lote 64, ocho muestras por prompt, tasa de aprendizaje constante de 3e-6 y token IcePop `0.5_5.0`. Los pasos 200 y 250 corresponden a los pasos locales 50 y 100 de una continuacion de 100 pasos iniciada desde la exportacion BF16 del paso 150; la reconstruccion del orden de muestras a partir de `global_step_150/data.pt` dio solapamiento nulo con la primera fase. En esa continuacion se uso AdamW con cinco pasos de calentamiento y tasa constante de 3e-6. Todos los tensores se verifican frente a su origen por clave, dtype, forma, longitud y SHA-256, y las comprobaciones de publicacion se repiten de forma anonima con metadatos LFS SHA-256 del Hub.

## Capacidades

- Generacion de texto especializada por dominio: seguimiento de instrucciones (`if`), matematicas, codigo y busqueda.
- Razonamiento con recompensas verificables: los checkpoints se obtuvieron con RLVR, por lo que estan optimizados para tareas con respuesta comprobable.
- Especializacion seleccionable por checkpoint: el portafolio Phase 2B elige `if` en el paso 100, matematicas en el 150, codigo en el 100 y busqueda en el 100; el portafolio de horizonte largo usa el paso 250 en los cuatro dominios.
- Capacidades heredadas del troncal GLM-4.7-Flash: no disponibles en la documentacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades multimodales o de audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion comparativa de especializacion por dominio: cargar `experts/math/checkpoint-150` frente a `experts/if/checkpoint-100` y medir la degradacion o mejora cruzada en un conjunto de validacion comun, aprovechando que todos los checkpoints parten del mismo troncal.
- Investigacion en RLVR y GSPO: reproducir la curva de aprendizaje en pasos 50, 100, 150, 200 y 250 con los hiperparametros publicados (lote 64, 8 muestras por prompt, tasa 3e-6) y comparar el efecto de la continuacion con solapamiento nulo de muestras.
- Auditoria de artefactos de modelo: usar `manifest.json` y las comprobaciones SHA-256 por tensor para validar integridad de descargas en entornos de investigacion con requisitos de procedencia.
- Punto de partida para RL posterior: emplear la exportacion BF16 del paso 150 como inicializacion de una segunda fase en otro dominio, tal como se hizo en el propio pipeline.
- Experimentos de enrutamiento MoE: analizar el comportamiento de los 46 buffers FP32 `e_score_correction_bias` con 4 de 64 expertos activos por capa para estudiar especializacion de expertos.
- Referencia para comparativas de receta: contrastar esta receta GLM-4.7-Flash con la version Qwen3-30B-A3B del mismo autor publicada en paralelo.
- Despliegue en produccion de texto general: no recomendable de forma directa con la informacion disponible, dado que no se documentan contexto, idiomas, cuantizaciones ni evaluaciones de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible. El repositorio completo ocupa 1197,8 GB y cada checkpoint es una exportacion completa en BF16 sin capa MTP; no se publica el numero de parametros del troncal, por lo que no puede estimarse con rigor la VRAM.
- GPU recomendadas: no disponible. Con un checkpoint en BF16 de este tipo, el despliegue realista exigiria GPUs de centro de datos (A100/H100 o superiores) o cuantizacion previa a 8/4 bits, pero el autor no documenta requisitos.
- Ajuste en GPU de consumo: no disponible; no se documenta viabilidad en RTX 4090 ni en tarjetas de menor memoria.
- Opciones de despliegue: el repositorio usa la libreria `transformers` y se marca como `endpoints_compatible`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ni existen pesos GGUF publicados.
- Latencia y throughput: no disponibles.
- Nota de carga: cada carpeta es una exportacion Transformers independiente y debe seleccionarse una subcarpeta, por ejemplo `experts/if/checkpoint-100`, al cargar el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoE-MOPD-GLM-4.7-Flash (este) | no disponible | no disponible | sin benchmarks publicados | MIT | Hugging Face, 20 checkpoints en subcarpetas |
| zai-org/GLM-4.7-Flash (base) | no disponible | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| MoE-MOPD-Qwen3-30B-A3B (mismo autor) | no disponible | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: no cuantificado. Los checkpoints estan optimizados con recompensas verificables en dominios concretos, lo que no garantiza fiabilidad fuera de esos dominios.
- Idiomas: no se declara lista de idiomas soportados, por lo que no puede asumirse cobertura multilingue.
- Longitud de contexto: no documentada; no debe asumirse una ventana concreta sin consultar el modelo base.
- Licencia: MIT, permisiva para uso comercial, pero el repositorio hereda el troncal GLM-4.7-Flash y no se detallan en esta informacion las condiciones del modelo base.
- Tamano: 1197,8 GB de repositorio y checkpoints BF16 completos; la descarga y el almacenamiento son un cuello de botella practico.
- Ausencia de evaluaciones: no hay benchmarks ni comparativas de calidad publicadas, ni documentacion de tool calling, agentes o cuantizaciones.
- Fase de publicacion muy reciente (creado el 2026-12-24, 0 descargas y 0 likes): no existe validacion independiente de la comunidad.
- Repositorio de investigacion: se presenta como portafolio de experimentos RL, no como modelo listo para produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JunjieMeng/MoE-MOPD-GLM-4.7-Flash
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Version Qwen3-30B-A3B del mismo autor: https://huggingface.co/JunjieMeng/MoE-MOPD-Qwen3-30B-A3B
- Codigo de entrenamiento: https://github.com/junjie-meng/MoE-MOPD
- Manifiesto de checkpoints: manifest.json (en el repositorio de Hugging Face)
- Licencia MIT: LICENSE (en el repositorio de Hugging Face)
