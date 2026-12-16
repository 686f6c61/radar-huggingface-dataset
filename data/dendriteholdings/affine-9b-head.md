# dendriteholdings/Affine-9B-head

## Resumen

Affine-9B-head es un espejo de pesos publicado por dendriteholdings que replica, byte a byte, los checkpoints ("heads") del modelo Affine, operado por Affine en la subred 120 de Bittensor. El repositorio actúa como fuente de verdad para la subred 97 (Ingot), que cuantiza estos pesos y puntúa a sus mineros contra ellos; el fichero `schedule.json` enumera los commits y el momento en que cada uno pasa a ser el modelo de referencia.

El modelo tiene 9.409.813.744 parámetros según los metadatos del Hub y está etiquetado con la arquitectura `qwen3_5`, lo que sugiere una base de la familia Qwen 3.5 de aproximadamente 9B. El repositorio ocupa 37,7 GB y se distribuye en formato safetensors. No se publican en la información disponible ni la licencia, ni los idiomas soportados, ni la longitud de contexto, ni detalles del pipeline.

Su relevancia es fundamentalmente infraestructural: no es un modelo pensado para uso general por desarrolladores, sino un artefacto de coordinación entre dos subredes de Bittensor (publicación de pesos y cuantización/evaluación). Para cualquiera que quiera evaluar el modelo subyacente, este repo ofrece los pesos exactos que Ingot toma como referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5 (etiqueta del Hub); detalles internos no disponibles |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo contiene pesos safetensors; Ingot los cuantiza fuera de este repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 37,7 GB |
| Descargas / likes | 105 / 0 |
| Creado / actualizado | 2026-12-14 / 2026-12-16 |

## Arquitectura y entrenamiento

La única información arquitectónica disponible es la etiqueta `qwen3_5` en los metadatos del Hub, compatible con una arquitectura transformer de la familia Qwen 3.5. Con 9.409.813.744 parámetros totales, el tamaño encaja con un modelo denso de ~9B, aunque no se confirma si emplea mezcla de expertos ni, en su caso, cuántos parámetros activos tendría.

No se dispone de datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset, ni sobre si hubo ajuste supervisado, RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, modos de razonamiento, etc.). El propósito declarado del repositorio es exclusivamente la réplica fiel de los pesos publicados por Affine para su uso por la subred Ingot, con un `schedule.json` que controla qué commit está activo en cada momento.

## Capacidades

- Generación de texto: capacidad esperable por la arquitectura y el tamaño, pero no documentada en la información disponible.
- Razonamiento, código y matemáticas: no documentado.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (idiomas no disponibles).
- Capacidades especiales (modo think, visión, audio): no documentadas.
- Función específica confirmada: servir como checkpoint de referencia byte a byte para la evaluación de mineros de la subred Ingot (Bittensor subnet 97) frente a los pesos de Affine (subnet 120).

## Casos de uso

- Evaluación de mineros en Bittensor subnet 97: el repositorio proporciona los pesos exactos contra los que Ingot puntúa a sus mineros; `schedule.json` indica qué commit está activo en cada ventana temporal, lo que permite reproducir la evaluación de forma determinista.
- Auditoría de la réplica de pesos: al ser una copia byte a byte de los pesos de Affine, permite verificar hashes y comparar checkpoints entre subredes sin depender de la disponibilidad del repo original.
- Reproducción de experimentos de cuantización: investigadores que estudien el impacto de distintas cuantizaciones sobre un modelo de ~9B pueden usar estos safetensors como referencia sin cuantizar.
- Integración en pipelines de inferencia propios: los pesos safetensors pueden cargarse en frameworks estándar (transformers, vLLM) si la arquitectura `qwen3_5` está soportada por la versión del framework, para pruebas locales de generación de texto.
- Benchmarking comparativo de modelos de ~9B: como checkpoint concreto de la familia Qwen 3.5, sirve para medir rendimiento en tareas estándar frente a otros modelos del mismo rango de parámetros.
- Archivado y trazabilidad de versiones: el historial de commits del repo (cada commit es un head publicado por Affine) permite reconstruir la evolución temporal de los pesos de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 18,8 GB solo para pesos (9,41B × 2 bytes), más overhead de activaciones y KV cache; en la práctica, 24 GB o más.
- VRAM estimada en cuantización de 8 bits: ~9,4 GB de pesos; en 4 bits: ~4,7 GB de pesos. Estas cifras son estimaciones por tamaño, no datos publicados.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; GPUs consumer de 8-12 GB solo con cuantización agresiva.
- Cabe en GPU consumer: sí, en RTX 4090 en BF16 con margen ajustado; en GPUs de 8-12 GB únicamente cuantizado.
- Opciones de despliegue: vLLM, TGI o transformers si la arquitectura `qwen3_5` está soportada; llama.cpp/Ollama requerirían conversión a GGUF, no incluida en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Affine-9B-head (este repo) | 9,41B | no disponible | no disponible | safetensors en HF, 105 descargas |
| Qwen 3.5 ~9B (base presumible) | ~9B | no disponible en esta ficha | no disponible en esta ficha | no verificado en esta búsqueda |
| Otros modelos densos de ~9B | ~9B | variable | variable | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la única comparación documentada es con el propio modelo Affine original, del que este repo es una réplica byte a byte.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial permitido; debe consultarse con el autor o con Affine antes de cualquier despliegue productivo.
- Idiomas y contexto no documentados: no es posible planificar aplicaciones multilingües ni de contexto largo sin verificar la configuración del modelo base.
- Sin model card técnica: el README solo describe el mecanismo de espejo y el `schedule.json`; no hay información sobre entrenamiento, sesgos, seguridad ni evaluación.
- Riesgo de alucinación: no evaluado en la información disponible.
- Naturaleza del repositorio: es un artefacto de coordinación entre subredes de Bittensor, no un modelo con soporte ni mantenimiento orientado a desarrolladores externos; los commits pueden cambiar los pesos de referencia con el tiempo.
- Tamaño del repo (37,7 GB) superior al de un único checkpoint en BF16 (~18,8 GB), lo que indica que contiene varios heads o ficheros adicionales; debe revisarse la estructura antes de descargar.
- La etiqueta `qwen3_5` no garantiza compatibilidad con versiones concretas de transformers, vLLM o llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Affine-9B-head
- Affine: https://affine.io
