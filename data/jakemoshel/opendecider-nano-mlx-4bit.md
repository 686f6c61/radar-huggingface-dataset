# jakemoshel/opendecider-nano-mlx-4bit

## Resumen

OpenDecider Nano MLX 4-bit es una conversión cuantizada del modelo OpenDecider Nano de Manjunath Janardhan, publicada por el usuario jakemoshel para su ejecución en Apple Silicon mediante la librería MLX. Se trata de un modelo de clasificación zero-shot basado en la arquitectura ModernBERT, con 105.251.840 parámetros, que puntúa opciones o elecciones proporcionadas por el llamante en lugar de generar texto libre. Su función concreta es actuar como un "System One" de decisión: recibe un conjunto de alternativas y devuelve una puntuación o abstención, sin elaborar planes, sin generar lenguaje natural y sin procesar capturas de pantalla.

La relevancia de esta versión radica en su empaquetado: aplica cuantización afín de 4 bits con grupos de 64 sobre 112 matrices lineales del encoder, manteniendo en precisión original los embeddings, las capas de normalización, el tokenizador y la cabeza de decisión. El resultado es un archivo de encoder de 296 MB (repositorio de 0,3 GB) que puede servirse con la misma API System One del modelo original a través del runtime OpenSkyDiver. No se realizó reentrenamiento alguno.

El modelo está pensado para despliegues locales en hardware Apple, con una latencia medida de 36,5 ms de mediana y 38,2 ms de percentil 95 en una prueba de selección de objetivos, ligeramente inferior a los 39,4 ms y 42,0 ms del checkpoint original en float32 sobre MPS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 105.251.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín con grupos de 64 (MLX 0.33.0), solo pesos en 112 matrices lineales del encoder |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); runtime OpenSkyDiver bajo MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo deriva de OpenDecider Nano, un encoder ModernBERT de 105 millones de parámetros especializado en clasificación zero-shot y en la tarea de puntuar decisiones ("system-one"). La versión publicada en este repositorio no introduce cambios arquitectónicos ni reentrenamiento: aplica cuantización weight-only de 4 bits con MLX 0.33.0 sobre 112 matrices lineales del encoder, con grupos de 64, mientras que los embeddings, los pesos de normalización, el tokenizador y la cabeza de decisión conservan la precisión del modelo upstream.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base. La única innovación técnica documentada en esta derivada es el esquema de cuantización selectiva, que preserva las capas sensibles a la precisión (embeddings, normalización y cabeza de clasificación) para minimizar la degradación en la tarea de decisión.

## Capacidades

- Clasificación zero-shot: puntúa un conjunto de opciones o elecciones proporcionadas por el llamante y devuelve una puntuación o una abstención.
- Selección de objetivos en interfaces de accesibilidad: el smoke test documentado evalúa la elección de objetivos mediante el código de Accessibility target-selection de OpenSkyDiver.
- Abstención explícita: el modelo puede rechazar una decisión cuando ninguna opción es adecuada (por ejemplo, ante la instrucción "stop without saving" con "Discard changes" entre las opciones).
- Servicio mediante API System One: expone el endpoint `/v1/systemone` en localhost a través del runtime incluido.
- No genera texto libre, no elabora planes de tareas y no acepta capturas de pantalla.
- Soporte de tool calling, agentes multi-paso, visión, audio y modo de razonamiento: no disponible (fuera del alcance declarado del modelo).

## Casos de uso

- Selección de objetivos en automatización de interfaz: el modelo puntúa los elementos candidatos de una pantalla de accesibilidad y elige el más probable para una acción dada, integrándose en el runtime OpenSkyDiver con una latencia de 36,5 ms de mediana.
- Enrutado de decisiones en pipelines locales: dado un conjunto cerrado de alternativas (por ejemplo, qué herramienta invocar o qué rama seguir), el modelo asigna puntuaciones sin necesidad de generar texto, lo que reduce el coste computacional frente a un LLM generativo.
- Confirmación o descarte de acciones destructivas: el modelo puede abstenerse cuando la opción solicitada no está entre las alternativas disponibles, un comportamiento verificado en el smoke test con "stop without saving" y "Discard changes".
- Clasificación zero-shot de textos cortos en local: al ser un encoder ModernBERT cuantizado a 4 bits, es adecuado para etiquetar entradas contra un conjunto de etiquetas definido en tiempo de inferencia en equipos Apple Silicon.
- Asistente de accesibilidad para usuarios con movilidad reducida: la selección automática de objetivos permite reducir la interacción manual en interfaces, ejecutándose íntegramente en el dispositivo sin conexión a red.
- Filtrado previo en sistemas de agentes: como "System One" rápido, puede descartar o priorizar opciones antes de que un modelo mayor (System Two) elabore un plan, aprovechando su baja latencia y su tamaño reducido (296 MB de encoder).
- Despliegue embebido en aplicaciones de escritorio macOS: el formato MLX y el servidor local en `127.0.0.1:8000` facilitan la integración en aplicaciones nativas sin dependencias de nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento documentados son de una prueba de humo local con 16 casos sintéticos:

| Metrica | Float32 en MPS | 4-bit en MLX |
|---|---|---|
| Casos acertados (de 16) | 15 | 15 |
| Acuerdo entre versiones (3 pasadas, 48 salidas) | 48/48 | 48/48 |
| Latencia mediana | 39,4 ms | 36,5 ms |
| Latencia p95 | 42,0 ms | 38,2 ms |

El autor advierte explícitamente que esta prueba no establece la calibración de las puntuaciones de seguridad ni la precisión en producción.

## Requisitos de hardware

- VRAM estimada: el encoder cuantizado ocupa 296 MB en disco; el repositorio completo mide 0,3 GB. La memoria en ejecución será del orden de unos cientos de MB, aunque no se proporciona una cifra exacta de VRAM.
- GPU recomendadas: hardware Apple Silicon con soporte MLX (series M1, M2, M3, M4). No se documenta compatibilidad con GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en cualquier equipo Apple Silicon, dado el tamaño reducido del modelo.
- Opciones de despliegue: MLX 0.33.0 con el loader incluido (`nano_mlx.py`) y el runtime OpenSkyDiver, sirviendo en `http://127.0.0.1:8000/v1/systemone`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 36,5 ms de mediana y 38,2 ms de p95 para la solicitud local más el procesamiento del cliente en la prueba de selección de objetivos; no se documenta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenDecider Nano MLX 4-bit (este) | 105.251.840 | no disponible | Clasificación zero-shot / decisión | Apache 2.0 | Hugging Face, MLX |
| OpenDecider Nano (upstream, float32) | 105.251.840 | no disponible | Clasificación zero-shot / decisión | Apache 2.0 | Hugging Face |
| Otros encoders ModernBERT de ~100M | no disponible | no disponible | Clasificación / embeddings | variable | Hugging Face |

La comparación directa más relevante es con el checkpoint upstream en float32: misma arquitectura y mismos parámetros, pero el 4-bit ocupa 296 MB frente a un tamaño mayor sin cuantizar, con latencias ligeramente inferiores (36,5 ms frente a 39,4 ms de mediana) y el mismo resultado en la prueba de humo (15/16 casos, 48/48 salidas coincidentes). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto, no planifica tareas y no procesa imágenes; usarlo fuera de la tarea de puntuación de opciones no es válido.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí existe riesgo de puntuaciones mal calibradas: el autor indica que la prueba de humo no valida la calibración de las puntuaciones de seguridad.
- La cuantización a 4 bits puede degradar la precisión en casos límite; solo se ha verificado con 16 casos sintéticos.
- No se documentan idiomas soportados; no se puede asumir cobertura multilingüe.
- La longitud de contexto no está especificada, lo que limita el diseño de entradas largas.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero el runtime OpenSkyDiver tiene licencia MIT independiente; deben respetarse ambas.
- El despliegue está restringido a Apple Silicon con MLX; no hay soporte documentado para CUDA ni para otros backends.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del empaquetado.
- El autor advierte que la prueba de humo no establece precisión en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakemoshel/opendecider-nano-mlx-4bit
- Modelo base: https://huggingface.co/manjunathshiva/opendecider-nano/tree/1e1f0a7322e446c5ae9bbe840df11680f18a752a
- Repositorio del modelo base (raíz): https://huggingface.co/manjunathshiva/opendecider-nano
- Librería MLX: https://github.com/ml-explore/mlx
- Paquete opendecider (referenciado en la model card): `opendecider[serve]==0.9.0`
