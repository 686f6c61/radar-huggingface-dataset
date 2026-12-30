# mseo4/wfr-klear8b-v12s40-tq38-27b-pstep-step30

## Resumen
`wfr-klear8b-v12s40-tq38-27b-pstep-step30` es un checkpoint intermedio, el paso 30 de un plan de entrenamiento con RL por profesor («teacher-RL») ejecutado sobre un modelo base de 8.190.735.360 parámetros de tipo qwen3. Lo publica el usuario `mseo4` el 29 de diciembre de 2026 y corresponde al directorio de entrenamiento `wfr_klear8b_v12s40_tq38_27b_pstep` (centralia, 12-20/12-21). No es un modelo final: es un archivado de estado de entrenamiento que no existía en ningún otro sitio.

La model card indica que los pesos se guardaron en fp32 tal y como los escribió el entrenador (399 tensores en 7 shards), con verificación de identidad contra los shards FSDP de verl de rango 0 y 1 (world size 2), y que el checkpoint no tiene estado de optimizador. Se conservan también los ficheros pequeños del entrenador (`data.pt`, `extra_state_world_size_2_rank_*.pt`, `fsdp_config.json`) por trazabilidad. El repositorio ocupa 32,8 GB, coherente con 8,19 mil millones de parámetros en fp32 (unos 32,7 GB en crudo), lo que confirma que no hay cuantización ni reducción de peso aplicada.

Su relevancia es documental, no de producto: sirve como evidencia reproducible de un punto intermedio de un plan de RL y puede utilizarse para continuar el entrenamiento, auditar la trayectoria de pesos o analizar el comportamiento del modelo antes de terminar el plan. No hay información sobre la tarea concreta, el conjunto de datos ni los hiperparámetros del plan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (los tags del Hub indican `qwen3`; la model card no describe capas, dimensiones ni si es dense o MoE) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos subidos están en fp32 sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (fp32, 399 tensores, 7 shards, 32,8 GB en el repo); también se guardan ficheros de estado del entrenador: `data.pt`, `extra_state_world_size_2_rank_*.pt`, `fsdp_config.json` |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna. Los metadatos del Hub etiquetan el modelo como `qwen3`, por lo que se trata de un modelo de la familia Qwen 3 de 8B, pero la model card no describe número de capas, cabezas de atención, mecanismo de atención, tamaño de vocabulario ni ventana de contexto. Tampoco consta si es un transformer denso o una variante con mezcla de expertos: no se indican parámetros activos.

En cuanto al entrenamiento, la model card identifica el run como `wfr_klear8b_v12s40_tq38_27b_pstep` y este checkpoint como el paso 30 de una tanda de RL orientada a formato de plan («plan-format run») con un modelo profesor (`teacher-RL`). Se ejecutó en una máquina denominada «centralia» entre el 12 y el 21 de diciembre. Los pesos se generaron con un entrenador basado en FSDP con world size 2 (dos shards `model_world_size_2_rank_{0,1}.pt`, eliminados tras verificar que los 399 tensores eran idénticos) y con el framework `verl`. No se conserva estado de optimizador. No hay información sobre número de tokens, composición del dataset, algoritmo concreto de RL (PPO, GRPO, DPO u otro), recompensas ni hiperparámetros.

## Capacidades
No se ha documentado ninguna capacidad específica en la información disponible. La model card solo declara el origen del checkpoint y su formato. De forma inferida por la familia base (`qwen3`) cabría esperar generación de texto y código, pero no hay evidencia publicada en este repositorio que lo confirme, ni sobre tool calling, agentes, razonamiento multi-paso, habilidades multilingües o modo de pensamiento. Tampoco se indican etiquetas think en la documentación.

## Casos de uso
- Archivado y trazabilidad de experimentos de RL: conservar el paso 30 de un run concreto permite reproducir la curva de entrenamiento y auditar qué cambió respecto a pasos posteriores; el repositorio incluye los ficheros de estado del entrenador (`fsdp_config.json`, `data.pt`) precisamente con ese fin.
- Reanudación de entrenamiento: al estar en fp32 y con 399 tensores verificados frente a los shards FSDP originales, el checkpoint puede cargarse en un entrenador compatible para continuar desde el paso 30 sin pérdida de precisión.
- Análisis de formatos de plan: el nombre del run indica el foco en formato de plan; el checkpoint puede usarse para inspeccionar cómo evoluciona la adherencia a un formato estructurado en un paso temprano del entrenamiento.
- Investigación de degradación intermedia: permite comparar el modelo base Qwen 3 de 8B con su versión tras 30 pasos de RL y medir efectos de sobreajuste, colapso de formato o cambios de distribución de log-verbs.
- Conversión y cuantización experimental: al estar en fp32, es una fuente limpia para generar versiones GGUF o AWQ y evaluar la pérdida de calidad de cuantización frente al original.
- Reproducción externa de pipelines: los dos shards FSDP eliminados se describen en la model card, lo que permite reconstruir el entorno de entrenamiento (world size 2, verl + FSDP) para validar replicabilidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM para inferencia en fp32: aproximadamente 32,8 GB solo de pesos, más overhead de activaciones y caché KV; se requiere al menos una GPU de 48 GB (A6000, L40S, A40) o múltiples GPUs de 24 GB con tensor parallelism.
- VRAM para fp16/bf16 (si se convierte): unos 16,4 GB de pesos; encaja en una RTX 4090 (24 GB) o una L4 (24 GB) con contexto moderado.
- VRAM para cuantización de 8 bits: unos 8,2 GB de pesos; viable en RTX 4070 Ti, RTX 3090 o GPUs de 12 GB.
- VRAM para cuantización de 4 bits: unos 4,1 GB de pesos; viable en GPUs consumer de 8 GB o superiores (RTX 3060 Ti, RTX 3070).
- GPU recomendadas para entrenamiento o ajuste: A100 80 GB o H100 desde el world size 2 original; el checkpoint procede de FSDP con 2 rangos, lo que sugiere dos GPUs de alta memoria.
- Opciones de despliegue: al estar en safetensors fp32 y con la arquitectura sin documentar, no se confirma compatibilidad con vLLM, TGI, llama.cpp u Ollama; requeriría convertir a bf16 y, en su caso, a GGUF previamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| wfr-klear8b-v12s40-tq38-27b-pstep-step30 | 8,19B (total) | No disponible | Apache 2.0 | Checkpoint intermedio de RL, fp32 |
| Qwen3-8B (modelo base de la misma familia) | ~8,2B | No disponible | Apache 2.0 | Modelo final publicado por el proveedor |
| Alternativas de 7-9B (por ejemplo, Llama 3.1 8B, Gemma 2 9B, Mistral 7B) | 7-9B | Variable; no disponible en la información proporcionada | Llama Community / Gemma / Apache 2.0 según el caso | No verificadas en esta ficha |

La comparación cuantitativa de rendimiento no está disponible porque este checkpoint no publica benchmarks.

## Limitaciones y advertencias
- Es un checkpoint intermedio del paso 30, no un modelo final: no hay garantía de que la RL haya convergido ni de que la calidad del formato de plan sea estable.
- Los pesos están en fp32 (32,8 GB): no son directamente utilizables en entornos de producción sin cuantización o casting a bf16.
- No hay estado de optimizador, lo que impide reanudar el entrenamiento con la trayectoria de Adam u otro optimizador.
- No hay especificaciones de contexto, idiomas ni arquitectura, por lo que cualquier uso en producción requeriría validación empírica previa.
- No se han publicado benchmarks, evaluaciones de sesgos ni estudios de alucinación.
- La licencia Apache 2.0 permite uso comercial y modificación, pero el modelo deriva de una familia base cuyas posibles obligaciones adicionales no se detallan en este repositorio.
- El repositorio lleva asociado `data.pt` y otros ficheros de entrenador; conviene revisar si contienen datos sensibles o de entrenamiento antes de una redistribución pública.
- La model card no documenta el algoritmo de RL ni las recompensas, lo que limita la interpretación del comportamiento del modelo en tareas fuera del formato de plan.

## Enlaces
- Hugging Face: https://huggingface.co/mseo4/wfr-klear8b-v12s40-tq38-27b-pstep-step30
- No se han encontrado enlaces adicionales (papers, blogs, repositorios o demos) en la información proporcionada.
