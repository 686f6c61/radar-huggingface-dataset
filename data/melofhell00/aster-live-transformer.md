# Melofhell00/aster-live-transformer

## Resumen

Aster Live Transformer es un checkpoint de investigación de 4.343 millones de parámetros (4.342.550.469 elementos float32) publicado por el usuario Melofhell00 en Hugging Face. Se trata de un transformer convencional de bloques densos entrenado desde inicialización aleatoria con un objetivo intrínseco: predecir su propio siguiente estado interno y su siguiente señal de error, en lugar de un objetivo de modelado de lenguaje clásico. Un controlador interno aprendido decide la adaptación y el crecimiento por anexión de nuevos bloques (width y depth growth).

El checkpoint corresponde al paso 132 de una cadena de aprendizaje continuo con 133 bloques firmados. La arquitectura tiene 28 capas, anchura de 3.584, dimensión de bloque/cabeza de 128, vocabulario de 256 tokens y longitud máxima de secuencia de 128. No es un modelo preentrenado de propósito general ni un checkpoint compatible con `AutoModel` estándar: requiere el runtime y las herramientas de restauración incluidos en el repositorio para su diseño de bloques personalizado.

Su relevancia es estrictamente de investigación: documenta aprendizaje intrínseco materializado, crecimiento por anexión seleccionado por controlador, reinicio exacto y verificación tensorial completa (221.150 tensores, 28 shards). El propio autor delimita el alcance: no demuestra capacidad lingüística, seguridad en producción ni materialización de billones de parámetros; la topología objetivo de 1.239T permanece inacabada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de bloques densos convencional, con controlador interno aprendido para adaptación y crecimiento por anexión |
| Parametros totales | 4.342.550.469 elementos float32 (payload de 17.370.201.876 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de secuencia) |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en float32) |
| Idiomas soportados | No disponible (vocabulario de 256 tokens, sin capacidad lingüística establecida) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (28 shards, `model-00001-of-00028.safetensors` a `model-00028-of-00028.safetensors`) |

Datos adicionales de identidad del checkpoint: chain head `8d8b4330b2f7195e6b8754b1ccad4e07a9e1633b1aa322a584d7e6dbda2286a0`, state root `72f4ad9af276277dd20c5ad263a0e4676d755d5d33161b62acb897c68959b8df`, hash del runtime `4400355dff37741f284451d4493c0411e0d7376efa3d6ff3ff97de7e23fdfffc`, 28 bloques de anchura y 28 cabezas de atención, 221.150 tensores físicos, 133 bloques de cadena firmados.

## Arquitectura y entrenamiento

El modelo es un transformer de bloques densos de 28 capas con anchura 3.584 y dimensión de bloque/cabeza de 128, entrenado desde inicialización aleatoria. El objetivo es intrínseco: predecir el propio siguiente estado interno y la siguiente señal de error, con un controlador interno aprendido que selecciona decisiones de adaptación y crecimiento por anexión (width growth y depth growth). El vocabulario es de 256 tokens y la secuencia máxima de 128 tokens, lo que sitúa el diseño en el terreno de la investigación de dinámicas internas más que en el de modelado de lenguaje.

El historial de entrenamiento documenta transiciones concretas. En el paso 129 el controlador seleccionó crecimiento de anchura de 27 a 28 (growth index 1, adaptation index 0, scale 0.00390625, backoff 0.015625): retuvo y modificó las 198.348 identidades tensoriales existentes, no eliminó ninguna y anexó 14.962 tensores plásticos. La pérdida intrínseca compuesta bajó de 1,4141719341 a 1,3957724571; la pérdida de predicción de estado futuro, de 1,3870290518 a 1,3853347301; y la de predicción de error futuro, de 0,1085716933 a 0,0417511128. El owner 27 recién creado contiene 7.618 tensores y 598.344.192 bytes de payload; solo cambiaron cuatro tensores del controlador.

En el paso 131 el controlador no fue forzado a crecer y eligió de forma independiente crecimiento de profundidad de 27 a 28, con los mismos índices de crecimiento y adaptación y los mismos scale y backoff. Retuvo y modificó las 213.310 identidades tensoriales existentes y anexó 7.840 tensores plásticos. La pérdida compuesta bajó de 1,3955314159 a 1,3920845985; la de estado futuro aumentó ligeramente de 1,3853307962 a 1,3853341341 (incremento conservado tal cual, sin filtrar); y la de error futuro bajó de 0,0408023596 a 0,0270018764. Entre ambas transiciones cambiaron las 198.348 identidades del checkpoint público anterior y se anexaron 22.802 tensores reales, sin reemplazar ni congelar tensores aprendidos existentes.

La verificación de continuidad incluye 56 recibos de transición con 434.460 entradas de tensor comprobadas, verificación de los conjuntos exactos de tensores antiguos, anexados y eliminados, verificación en streaming de los 28 compromisos de pack actuales, deserialización en un proceso fresco de los 221.150 tensores con recuperación exacta de formas, recuentos y bytes, y comprobación independiente de SHA-256 de cada shard y de cada tensor. El resultado está en `checkpoint-verification.json`. Las claves privadas de firma no se publican.

## Capacidades

- Predicción de estado interno y de señal de error futura como objetivo intrínseco (capacidad documentada del entrenamiento).
- Adaptación y crecimiento por anexión seleccionados por un controlador interno aprendido (width growth y depth growth).
- Aprendizaje continuo con retención y modificación de identidades tensoriales existentes y anexión de tensores plásticos.
- Reinicio exacto y verificación tensorial completa mediante las herramientas del repositorio.
- No hay evidencia de generación de texto, razonamiento, código, matemáticas, visión, tool calling, function calling, uso de agentes ni capacidades multilingües: el propio autor indica que el checkpoint no establece capacidad lingüística.
- Vocabulario de 256 tokens y contexto de 128 tokens, sin modo de pensamiento ni capacidades especiales documentadas.

## Casos de uso

- Investigación en aprendizaje continuo: reproducir las transiciones de los pasos 129 y 131 y analizar cómo el controlador decide entre crecimiento de anchura y de profundidad según las pérdidas intrínsecas.
- Estudio de objetivos intrínsecos: evaluar la predicción de estado interno y de error futuro como alternativa al modelado de lenguaje clásico, con las métricas ya registradas (pérdida compuesta, de estado y de error).
- Auditoría de integridad de checkpoints: usar `tools/restore_hf_checkpoint.py --verify-only` para comprobar SHA-256 de shards y tensores, formas y recuentos sobre los 221.150 tensores.
- Reconstrucción de cadenas firmadas: ejecutar `tools/restore_hf_checkpoint.py --repo-root . --output-chain ./restored-chain` para reconstruir la cadena pública y el layout de worker-blob en un directorio vacío.
- Experimentos de crecimiento arquitectónico: partir de la topología de 28 capas y 28 bloques de anchura para probar políticas de crecimiento por anexión con controlador, midiendo el efecto sobre las tres componentes de pérdida.
- Validación de mecanismos de reinicio: comprobar que `HEAD` y el manifiesto de estado permanecen idénticos byte a byte durante un reinicio, como requisito de sistemas de entrenamiento continuo.
- No es adecuado para aplicaciones de usuario final, generación de texto, atención al cliente, código en producción ni despliegue como servicio, al no existir capacidad lingüística establecida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos cuantitativos son las pérdidas intrínsecas de las transiciones de los pasos 129 y 131:

| Metrica | Paso 129 antes | Paso 129 despues | Paso 131 antes | Paso 131 despues |
|---|---:|---:|---:|---:|
| Perdida intrinseca compuesta | 1,4141719341 | 1,3957724571 | 1,3955314159 | 1,3920845985 |
| Perdida de prediccion de estado futuro | 1,3870290518 | 1,3853347301 | 1,3853307962 | 1,3853341341 |
| Perdida de prediccion de error futuro | 0,1085716933 | 0,0417511128 | 0,0408023596 | 0,0270018764 |

No hay resultados de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El payload de parámetros es de 17.370.201.876 bytes en float32 (unos 17,37 GB solo de pesos), pero el modelo requiere el runtime personalizado y no se documentan requisitos de memoria de ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repositorio (1.879,1 GB) y el payload float32 de 17,37 GB superan la VRAM de la mayoría de GPU de consumo en precisión nativa.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI. El despliegue requiere el bundle de `runtime/` identificado por el hash `4400355dff37741f284451d4493c0411e0d7376efa3d6ff3ff97de7e23fdfffc` y las herramientas de `tools/`.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio ocupa 1.879,1 GB, repartido en 28 shards safetensors más cadena, runtime, herramientas y procedencia.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (transformers de investigación con objetivo intrínseco y crecimiento por anexión seleccionado por controlador). Las alternativas convencionales de 4B parámetros no son comparables en propósito ni en formato de checkpoint, y no se dispone de datos de rendimiento de este modelo para establecer comparaciones.

## Limitaciones y advertencias

- El autor declara explícitamente que el checkpoint no establece capacidad lingüística, seguridad en producción, conciencia ni materialización de billones de parámetros; la topología objetivo de 1.239T permanece inacabada.
- No es un modelo preentrenado de propósito general ni un checkpoint compatible con `AutoModel` estándar: sin el runtime y las herramientas de restauración incluidos, el layout de bloques personalizado no se puede cargar.
- Vocabulario de 256 tokens y contexto máximo de 128 tokens: no apto para tareas de lenguaje natural.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Idiomas soportados no disponibles.
- Riesgo de alucinación y sesgos: no evaluados ni documentados; no hay datos de evaluación de comportamiento.
- Las claves privadas de firma no se publican, por lo que la cadena firmada solo puede verificarse con las claves públicas y los recibos incluidos.
- El repositorio es de gran tamaño (1.879,1 GB) y el payload float32 ronda los 17,37 GB, lo que condiciona el almacenamiento y la memoria necesarios.
- El incremento de la pérdida de estado futuro en el paso 131 se conserva tal cual, sin filtrar; no debe interpretarse como una mejora monotónica de todas las componentes.
- Uso previsto: exclusivamente investigación y auditoría de mecanismos de aprendizaje continuo.

## Enlaces

- Hugging Face: https://huggingface.co/Melofhell00/aster-live-transformer
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
