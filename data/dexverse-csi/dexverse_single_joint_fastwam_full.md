# Dexverse-CSI/DexVerse_single_Joint_fastwam_full

## Resumen

DexVerse_single_Joint_fastwam_full es un checkpoint de política robótica (policy) entrenado para manipulación diestra con una sola mano, desarrollado por Dexverse-CSI. El modelo pertenece a la línea de experimentos "Cross-Dex" y corresponde a la variante **Joint** sobre el backbone **fastwam**, entrenada con las 60 celdas single-arm del conjunto DexVerse (10 tareas x 6 manos derechas). Resuelve el problema de aprendizaje de políticas de manipulación diestra en espacio de articulaciones (joint space), generalizando entre distintas morfologías de mano sin condicionar la instrucción en el nombre de la mano.

El checkpoint se distribuye en formato LeRobot `pretrained_model` con pesos en safetensors, e incluye ficheros auxiliares de normalización (`normalization/`) y convenciones (`CONVENTION.md`, `settings.json`). El repositorio ocupa 24,1 GB y los metadatos del Hub indican 6.020.915.433 parámetros. El entrenamiento se realizó con fine-tuning completo (full fine-tuning) de Fast-WAM durante 20.000 pasos de optimizador, batch global de 128 y semilla 42.

Su relevancia radica en que reporta una tasa de éxito del 84,2% (2527/3000 episodios) en el benchmark DexVerse single de 60 celdas, lo que lo convierte en una referencia cuantitativa para políticas cross-embodiment en manipulación diestra. No obstante, la información pública disponible es muy limitada: no se especifican licencia, idiomas ni arquitectura interna detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (backbone denominado "fastwam" / Fast-WAM; política robótica LeRobot `pretrained_model`) |
| Parametros totales | 6.020.915.433 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo es una política de manipulación robótica entrenada sobre el backbone Fast-WAM, en la variante "Joint". Opera en espacio de articulaciones de la mano (hand joint actions), con una cabeza de acción básica ("basic action head") y dos cámaras de muñeca simuladas ("simulator wrist x2"). La instrucción de la tarea no incluye el nombre de la mano, lo que fuerza al modelo a generalizar entre las seis morfologías de mano derecha presentes en el conjunto de entrenamiento.

El entrenamiento consistió en fine-tuning completo de Fast-WAM sobre las 60 celdas single-arm de DexVerse (10 tareas x 6 manos derechas), durante 20.000 pasos de optimizador con batch global de 128 y semilla 42. No se detallan en la información disponible el número de tokens, la composición del dataset ni el uso de RLHF o DPO (técnicas propias de modelos de lenguaje, no aplicables directamente aquí). El repositorio incluye estadísticas de normalización de tareas, escala de muñeca y latentes del conjunto de entrenamiento.

## Capacidades

- Generación de acciones de manipulación diestra en espacio de articulaciones (joint space) para una sola mano.
- Generalización cross-embodiment entre seis morfologías de mano derecha distintas.
- Ejecución de 10 tareas de manipulación del benchmark DexVerse single.
- Condicionamiento por instrucción de tarea sin nombre de mano explícito.
- Política de control entrenada para entornos simulados con dos cámaras de muñeca.
- No se dispone de información sobre tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplicables a este tipo de modelo).

## Casos de uso

- Evaluación de políticas cross-embodiment: el checkpoint sirve como referencia para medir la transferencia entre morfologías de mano en el benchmark DexVerse single, con una tasa de éxito reportada del 84,2% sobre 3000 episodios.
- Investigación en manipulación diestra en simulación: permite reproducir el baseline "Joint" sobre Fast-WAM con semilla 42 y configuración de entrenamiento documentada (20k pasos, batch 128).
- Desarrollo de políticas en espacio de articulaciones: útil para pipelines que requieren control a nivel de joint en lugar de espacio cartesiano, con una cabeza de acción básica.
- Comparación de baselines: sirve como punto de partida para comparar variantes (por ejemplo, space de mano frente a joint space) en el conjunto Cross-Dex.
- Integración en entornos LeRobot: al distribuirse como `pretrained_model` de LeRobot, puede cargarse en ese ecosistema para inferencia y evaluación en simulación.
- Análisis de normalización y latentes: los ficheros `normalization/` permiten estudiar la distribución de tareas, escala de muñeca y estadísticas latentes del conjunto de entrenamiento.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| DexVerse single, 60 celdas (50 episodios por celda, una ronda) | 2527/3000 (84,2%) |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 6.020.915.433 parámetros, en precisión completa (fp32) los pesos ocuparían aproximadamente 24 GB, lo que coincide con el tamaño del repositorio (24,1 GB); en fp16/bf16 rondaría los 12 GB, aunque no se confirma el formato de precisión.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pesos, un checkpoint de ~6B parámetros en fp16 requeriría del orden de 12 GB solo para pesos, más memoria para latentes y cámaras.
- Cabe en consumer GPU: no confirmado; en fp16 podría caber en GPUs de 16-24 GB, pero no hay datos oficiales.
- Opciones de despliegue: LeRobot (`pretrained_model`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a políticas robóticas).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio autor referencia el benchmark Cross-Dex main table, pero no se incluyen resultados de otras variantes ni de modelos alternativos en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexVerse_single_Joint_fastwam_full | 6.020.915.433 | no disponible | 84,2% SR (DexVerse single, 60 celdas) | no disponible | Hugging Face (Dexverse-CSI) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse el uso comercial ni la redistribución.
- Modelo de robótica en simulación: los resultados (84,2% SR) corresponden a 50 episodios por celda en una sola ronda; no hay evidencia de transferencia a robots reales.
- Entrenado únicamente con manos derechas (6 morfologías) y 10 tareas; la generalización a otras manos, tareas o manos izquierdas no está documentada.
- El resultado se limita al espacio de articulaciones (joint space) con una cabeza de acción básica y dos cámaras de muñeca simuladas; no se reportan ablaciones ni intervalos de confianza.
- Sin datos de sesgos, alucinación o comportamiento fuera de distribución; al ser una política de control, el riesgo principal es el fallo de ejecución en condiciones no vistas.
- No se especifican requisitos de hardware, latencia ni opciones de cuantización, lo que dificulta la planificación de despliegue en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_Joint_fastwam_full
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
