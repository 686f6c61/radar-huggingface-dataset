# gatheluck/vjepa21-vitg-action40-probes

## Resumen

V-JEPA 2.1 ViT-g/16 probes para Stanford 40 Actions es un artefacto de evaluación publicado por el equipo Vision Model Baselines (cuenta `gatheluck` en Hugging Face). No es un modelo generativo ni un encoder completo, sino un par de cabezas de clasificación (probes) entrenadas sobre el encoder congelado V-JEPA 2.1 ViT-g/16 de Meta. Su propósito es servir como referencia reproducible para la Figura 5 del artículo *Revisiting Vision Model Baselines in the Deep Learning Era*, comparando dos estrategias de adaptación: una sonda lineal (LP) y una sonda atencional (AP) con un lector aprendido de 32 queries y anchura 512.

El resultado principal es una diferencia muy marcada entre ambas estrategias sobre el mismo encoder congelado: la sonda lineal alcanza un 69,97 % de Top-1 y la sonda atencional un 90,53 % de Top-1 en el conjunto de test de Stanford 40 Actions. Esto convierte al repositorio en un recurso útil para investigadores que quieran reproducir la línea base o reutilizar las cabezas exactas sin reentrenar, siempre obteniendo por separado el encoder original de Meta.

El repositorio es extremadamente ligero (0,0 GB según Hugging Face), no incluye pesos del encoder, predictores, código de entrenamiento, estados de optimizador ni imágenes o etiquetas. La licencia MIT se aplica únicamente a los parámetros de las sondas entrenadas de forma independiente, no al modelo base ni al dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas de clasificación sobre encoder ViT-g/16 congelado (V-JEPA 2.1); LP lineal y AP atencional con lector de 32 queries y anchura 512 |
| Parametros totales | No disponible (solo se publican los tensores de las cabezas; el encoder se obtiene aparte) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de visión; no se especifica resolución ni número de frames) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de reconocimiento de acciones, sin procesamiento de lenguaje) |
| Licencia | MIT, aplicable solo a los parámetros de las sondas; el encoder base y el dataset tienen sus propios términos |
| Formato de pesos | safetensors (`weights/lp-seed-0.safetensors`, `weights/ap-seed-0.safetensors`) |

## Arquitectura y entrenamiento

El artefacto contiene dos cabezas de clasificación entrenadas sobre un encoder V-JEPA 2.1 ViT-g/16 congelado. La sonda LP es un clasificador lineal estándar sobre las representaciones del encoder. La sonda AP es una sonda atencional que incorpora un lector aprendido con 32 queries y anchura 512, lo que permite agregar la información de los tokens del encoder de forma adaptativa antes de la clasificación. Ambas se entrenaron con semilla 0 durante 100 épocas, según la model card.

No se proporcionan detalles sobre el volumen de datos de entrenamiento, la composición del dataset más allá del propio Stanford 40 Actions, ni sobre el uso de RLHF/DPO (no aplicable en una tarea de clasificación supervisada). Las puntuaciones reportadas (69,97 % para LP y 90,53 % para AP) provienen de los ensayos adoptados en las Tablas Suplementarias 27 y 28 del artículo citado. El autor indica que cada sonda exportada se verificó contra las salidas del modelo original en tres imágenes de evaluación reales, pero que esta comprobación no recalculó las puntuaciones completas. El repositorio incluye un `task_config.json` con el identificador del modelo congelado, nombres de parámetros, formas, tipos de datos y sumas de verificación SHA-256.

## Capacidades

- Clasificación de acciones humanas en imágenes estáticas del dataset Stanford 40 Actions (40 clases).
- Extracción de representaciones visuales mediante el encoder V-JEPA 2.1 ViT-g/16 congelado, que debe obtenerse por separado.
- Dos modos de adaptación evaluables de forma independiente: sonda lineal (LP) y sonda atencional (AP) con lector de 32 queries.
- Reproducibilidad verificable mediante `task_config.json` con checksums SHA-256 y correspondencia exacta de nombres de parámetros.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión generativa, audio ni modo thinking.
- No tiene capacidades multilingües: la tarea es puramente visual y de clasificación.

## Casos de uso

- Reproducción de la línea base de la Figura 5: cargar el encoder V-JEPA 2.1 ViT-g/16 congelado y las sondas publicadas para replicar las cifras de 69,97 % (LP) y 90,53 % (AP) sin reentrenar las cabezas.
- Comparación de estrategias de adaptación: usar LP y AP sobre el mismo encoder para cuantificar la ganancia de una sonda atencional frente a una lineal en tareas de reconocimiento de acciones.
- Evaluación de encoders de vídeo/imagen congelados: emplear estas sondas como referencia para medir si un nuevo encoder mejora o no sobre V-JEPA 2.1 ViT-g/16 en Stanford 40 Actions.
- Auditoría de artefactos publicados: verificar la integridad de los pesos mediante los checksums SHA-256 de `task_config.json` y la coincidencia de nombres de parámetros antes de integrarlos en un pipeline.
- Docencia e investigación en adaptación paramétricamente eficiente: ilustrar con un caso real y reproducible la diferencia entre probing lineal y probing atencional con un lector aprendido.
- Punto de partida para fine-tuning supervisado: reutilizar la arquitectura de la sonda AP (32 queries, anchura 512) como inicialización en otros datasets de acciones, respetando los términos del encoder base.

## Benchmarks y rendimiento

| Sonda | Top-1 accuracy (%) en Stanford 40 Actions |
|---|---:|
| LP (linear probe) | 69,97 |
| AP (attentive probe) | 90,53 |

Datos tomados de los ensayos adoptados en las Tablas Suplementarias 27 y 28 del artículo *Revisiting Vision Model Baselines in the Deep Learning Era*. No se han publicado en la información disponible resultados adicionales (MMLU, HumanEval, GSM8K u otros) por no ser aplicables a este artefacto, ni comparaciones numéricas con otros encoders en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende enteramente del encoder V-JEPA 2.1 ViT-g/16 que se descargue por separado y del tamaño de lote.
- GPU recomendadas: no disponible; al tratarse de un ViT-g (variante grande), se requiere una GPU con memoria suficiente para el encoder congelado, pero no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No disponible; no se indica el número de parámetros del encoder ni la resolución de entrada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador visual). El uso previsto es cargar los tensores con el framework de Vision Model Baselines y el encoder de Meta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Top-1 Stanford 40 Actions | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| V-JEPA 2.1 ViT-g/16 + AP (este artefacto) | Sonda atencional sobre encoder congelado | No disponible | No disponible | 90,53 % | MIT (solo sondas) | Hugging Face |
| V-JEPA 2.1 ViT-g/16 + LP (este artefacto) | Sonda lineal sobre encoder congelado | No disponible | No disponible | 69,97 % | MIT (solo sondas) | Hugging Face |
| Otras líneas base de Vision Model Baselines | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de resultados numéricos de modelos alternativos sobre Stanford 40 Actions para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el encoder V-JEPA 2.1 ViT-g/16 de Meta, los pesos publicados no son utilizables.
- La licencia MIT cubre únicamente los parámetros de las sondas; el encoder base y el dataset Stanford 40 Actions tienen términos propios que deben respetarse por separado.
- No se incluyen imágenes, etiquetas, splits, código de entrenamiento, estado del optimizador ni predictores; la reproducibilidad completa depende de obtener esos recursos externamente.
- La verificación de exportación se limitó a tres imágenes de evaluación; no se recalculó la puntuación completa, por lo que pequeñas discrepancias numéricas son posibles.
- Los términos de adquisición adicionales de los datos de entrenamiento originales no fueron verificados de forma independiente, según advierte el autor.
- Riesgo de sesgo: el dataset Stanford 40 Actions tiene una distribución concreta de personas, acciones y contextos; las sondas heredan esos sesgos y no deben generalizarse a otros dominios sin reevaluación.
- No apto para producción en tareas distintas a la clasificación de las 40 acciones: no genera texto, no razona, no soporta agentes ni tool calling.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB; conviene verificar la integridad de los ficheros antes de usarlo en pipelines automatizados.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-action40-probes
- Pesos LP: https://huggingface.co/gatheluck/vjepa21-vitg-action40-probes/blob/main/weights/lp-seed-0.safetensors
- Pesos AP: https://huggingface.co/gatheluck/vjepa21-vitg-action40-probes/blob/main/weights/ap-seed-0.safetensors
- Configuración de tarea: https://huggingface.co/gatheluck/vjepa21-vitg-action40-probes/blob/main/task_config.json
- Licencia: https://huggingface.co/gatheluck/vjepa21-vitg-action40-probes/blob/main/LICENSE
- Artículo *Revisiting Vision Model Baselines in the Deep Learning Era* (Figura 5): https://gatheluck.github.io/VisionModelBaselines/#figure-five
- Repositorio Vision Model Baselines: https://github.com/gatheluck/VisionModelBaselines
- Checkpoints V-JEPA 2.1 de Meta: https://github.com/facebookresearch/vjepa2#v-jepa-21-pretrained-checkpoints
- Paper V-JEPA 2.1: https://arxiv.org/abs/2603.14482
- Dataset Stanford 40 Actions: https://vision.stanford.edu/Datasets/40actions.html
