# Irisworlds/aster-live-transformer

## Resumen

Aster Live Transformer es un checkpoint de investigación publicado por Irisworlds que materializa un estado de 4.343 millones de parámetros en precisión float32. Se trata de un transformer convencional de bloques densos entrenado desde inicialización aleatoria con un objetivo intrínseco: predecir su propio siguiente estado interno y su siguiente señal de error, en lugar de modelar texto de forma supervisada. Un controlador interno aprendido decide cuándo adaptar los pesos y cuándo crecer en anchura o profundidad mediante la anexión de nuevos tensores.

El checkpoint corresponde al paso 132 de una cadena de aprendizaje continuo con 133 bloques firmados. En los pasos 129 y 131 el controlador seleccionó de forma autónoma crecimiento en anchura (de 27 a 28 bloques) y en profundidad (de 27 a 28 capas), respectivamente, añadiendo 22.802 tensores nuevos sin eliminar ni congelar los existentes. El modelo tiene 28 capas, anchura 3.584, 28 cabezas de atención de dimensión 128, vocabulario de 256 tokens y longitud máxima de secuencia de 128.

Es relevante ahora como evidencia reproducible de un paradigma alternativo de entrenamiento (aprendizaje intrínseco continuo con crecimiento controlado), no como modelo de propósito general. El propio autor advierte explícitamente que el checkpoint no establece capacidad lingüística, seguridad para producción ni materialización a escala de billones de parámetros; la topología objetivo de 1,239 billones permanece sin completar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de bloques densos convencional, entrenado desde cero con objetivo intrínseco |
| Parametros totales | 4.342.550.469 elementos float32 (4.343B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (secuencia máxima) |
| Tipos de cuantizacion | No disponible (solo pesos float32 publicados) |
| Idiomas soportados | No disponible (vocabulario de 256 tokens, sin capacidades lingüísticas declaradas) |
| Licencia | No disponible |
| Formato de pesos | safetensors (28 shards, 221.150 tensores físicos) |

Datos adicionales del checkpoint: anchura del modelo 3.584, 28 capas, 28 cabezas de atención con dimensión de bloque/cabeza 128, payload de parámetros de 17.370.201.876 bytes, cadena firmada de 133 bloques, chain head `8d8b4330b2f7195e6b8754b1ccad4e07a9e1633b1aa322a584d7e6dbda2286a0`.

## Arquitectura y entrenamiento

La arquitectura es un transformer de bloques densos con 28 capas, anchura 3.584 y 28 cabezas de atención de dimensión 128. El entrenamiento parte de inicialización aleatoria y utiliza un objetivo intrínseco compuesto por dos componentes: predicción del siguiente estado interno (future-state prediction loss) y predicción de la siguiente señal de error (future-error prediction loss). Un controlador interno aprendido selecciona las decisiones de adaptación y de crecimiento por anexión (append growth), con índices de crecimiento, índices de adaptación, escala y backoff determinados por el propio controlador.

El proceso de crecimiento se documenta con métricas concretas. En el paso 129, el controlador eligió crecimiento en anchura de 27 a 28 (growth index 1, adaptation index 0, scale 0.00390625, backoff 0.015625), retuvo y modificó los 198.348 tensores existentes, no eliminó ninguno y anexó 14.962 tensores plásticos; la pérdida intrínseca compuesta bajó de 1,4141719341 a 1,3957724571, la de predicción de estado futuro de 1,3870290518 a 1,3853347301 y la de predicción de error futuro de 0,1085716933 a 0,0417511128. En el paso 131, sin forzar crecimiento, el controlador seleccionó crecimiento en profundidad de 27 a 28 con los mismos parámetros de escala y backoff, retuvo y modificó 213.310 tensores y anexó 7.840 tensores plásticos; la pérdida compuesta pasó de 1,3955314159 a 1,3920845985 y la de error futuro de 0,0408023596 a 0,0270018764, mientras la de estado futuro aumentó ligeramente (de 1,3853307962 a 1,3853341341), incremento que el autor conserva como medido en lugar de filtrarlo. Entre ambas transiciones, los 198.348 tensores del checkpoint público anterior cambiaron y se anexaron 22.802 tensores reales.

El autor incluye verificación de continuidad: 56 recibos de transición con 434.460 entradas de tensor verificadas, comprobación de conjuntos exactos de tensores antiguos, anexados y eliminados, verificación en streaming de los 28 compromisos de pack actuales, deserialización en un proceso fresco de los 221.150 tensores actuales con recuperación exacta de formas, recuentos y bytes, y verificación independiente de SHA-256 de cada shard y de cada tensor. Las claves privadas de firma no se publican.

## Capacidades

- Generación de texto: no disponible; el vocabulario es de 256 tokens y el autor no declara capacidad lingüística.
- Razonamiento: no disponible.
- Generación de código: no disponible.
- Matemáticas: no disponible.
- Visión: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidad especial documentada: aprendizaje intrínseco continuo con predicción del siguiente estado interno y de la siguiente señal de error, más crecimiento controlado por anexión en anchura y profundidad.
- Verificación de integridad: el repositorio incluye herramientas para restaurar y verificar tensor a tensor el checkpoint (`tools/restore_hf_checkpoint.py`).

## Casos de uso

- Investigación en aprendizaje continuo: el checkpoint sirve como evidencia reproducible de un esquema en el que un controlador interno decide cuándo adaptar pesos y cuándo crecer en anchura o profundidad. Se usaría cargando el runtime incluido y comparando las métricas de pérdida intrínseca entre pasos documentados (129 y 131).
- Estudio de crecimiento arquitectónico controlado: los recibos de transición y el manifiesto de estado permiten analizar qué tensores se anexaron, cuáles cambiaron y cuáles se conservaron en cada transición, útil para investigar políticas de expansión de redes.
- Verificación de integridad de checkpoints distribuidos: el repositorio incluye un esquema de cadena firmada de 133 bloques, compromisos de pack y verificación SHA-256 por shard y por tensor, aplicable como referencia para diseñar pipelines de auditoría de pesos.
- Reproducción de reinicios exactos: las herramientas de restauración permiten reconstruir la cadena pública y el layout de worker-blob en un directorio vacío, útil para validar que un estado materializado se recupera byte a byte tras un reinicio.
- Línea base para experimentos de objetivos intrínsecos: el objetivo de predecir el siguiente estado interno y la siguiente señal de error puede compararse frente a objetivos supervisados convencionales en entornos de investigación controlados.
- Estudio de la brecha entre topología objetivo y materialización: el autor declara una topología objetivo de 1,239 billones de parámetros sin completar, por lo que el checkpoint sirve para analizar el coste y las decisiones de crecimiento necesarias para acercarse a ese objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el checkpoint no establece capacidad lingüística ni seguridad para producción. Las únicas métricas publicadas son las pérdidas intrínsecas del entrenamiento:

| Metrica | Paso 129 antes | Paso 129 despues | Paso 131 antes | Paso 131 despues |
|---|---:|---:|---:|---:|
| Perdida intrinseca compuesta | 1,4141719341 | 1,3957724571 | 1,3955314159 | 1,3920845985 |
| Perdida de prediccion de estado futuro | 1,3870290518 | 1,3853347301 | 1,3853307962 | 1,3853341341 |
| Perdida de prediccion de error futuro | 0,1085716933 | 0,0417511128 | 0,0408023596 | 0,0270018764 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El payload de parámetros es de 17.370.201.876 bytes en float32 (aproximadamente 16,2 GiB solo de pesos), pero no se documenta el consumo de memoria del runtime ni de las estructuras auxiliares.
- GPU recomendadas: no disponible. El tamaño del repositorio (2.181,1 GB) y el payload de pesos en float32 sugieren que no cabe en GPUs de consumo de forma directa, pero no hay datos publicados de despliegue.
- Cabe en consumer GPU: no disponible; no se documenta.
- Opciones de despliegue: no es un checkpoint `AutoModel` estándar. Requiere el runtime y la herramienta de restauración incluidos en el repositorio (`runtime/` y `tools/restore_hf_checkpoint.py`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (transformers de investigación con aprendizaje intrínseco continuo y crecimiento controlado por anexión).

## Limitaciones y advertencias

- El propio autor declara que el checkpoint no establece capacidad lingüística, seguridad para producción ni materialización a escala de billones de parámetros.
- La topología objetivo de 1,239 billones de parámetros permanece sin completar; el estado materializado es de 4,343B.
- Vocabulario de 256 tokens y longitud máxima de secuencia de 128: no es apto para tareas de lenguaje natural convencionales.
- No es un checkpoint `AutoModel` estándar; requiere el runtime y las herramientas de restauración incluidos, con un layout de bloques personalizado.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Idiomas soportados no disponibles.
- El repositorio ocupa 2.181,1 GB, lo que condiciona el almacenamiento y la descarga.
- Las claves privadas de firma no se publican, por lo que la verificación de la cadena firmada depende de las claves públicas y de los recibos incluidos.
- Riesgo de alucinación y sesgos conocidos: no disponible; no se han publicado evaluaciones al respecto.
- El incremento de la pérdida de predicción de estado futuro en el paso 131 se conserva como medido, sin filtrar, lo que indica que el proceso de crecimiento no garantiza mejora monótona en todos los componentes.

## Enlaces

- Hugging Face: https://huggingface.co/Irisworlds/aster-live-transformer
