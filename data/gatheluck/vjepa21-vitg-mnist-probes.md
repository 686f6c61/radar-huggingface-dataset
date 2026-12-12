# gatheluck/vjepa21-vitg-mnist-probes

## Resumen

V-JEPA 2.1 task readouts for MNIST handwritten digits es un conjunto de cabezas de clasificacion (readouts) entrenadas por el equipo Vision Model Baselines sobre el codificador congelado V-JEPA 2.1 ViT-g/16 (1B) de Meta, a resolucion de 384 px. No se trata de un modelo generativo completo, sino de dos parametrizaciones de tarea (una sonda lineal, LP, y una sonda atencional, AP) que se acoplan al encoder congelado para resolver clasificacion de digitos manuscritos del dataset MNIST.

El artefacto se publica como material de reproducibilidad para la Figura 5 del trabajo *Revisiting Vision Model Baselines in the Deep Learning Era*, con los pesos de la semilla 0 y las puntuaciones de los ensayos completados en las tablas suplementarias 27 y 28. La sonda lineal alcanza un 88,27 % de top-1 y la sonda atencional un 98,94 %, ambas tras 100 epocas de entrenamiento.

Su relevancia es metodologica: permite auditar como se comportan los readouts de V-JEPA 2.1 en una tarea de vision de baja resolucion y bajo numero de clases, y verificar la interfaz de caracteristicas del encoder congelado. El repositorio no incluye el encoder, el predictor, los readouts preentrenados de Meta, el codigo fuente ni ejemplos del dataset; solo los parametros de tarea entrenados de forma independiente por el equipo y su documentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas (lineal y atencional) sobre encoder congelado V-JEPA 2.1 ViT-g/16 (1B) a 384 px |
| Parametros totales | No disponible (solo se publican los parametros de tarea; el encoder se obtiene por separado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagenes a 384 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de vision, sin procesamiento de lenguaje) |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | safetensors (lp-seed-0.safetensors, ap-seed-0.safetensors) |

## Arquitectura y entrenamiento

El componente publicado son dos cabezas de clasificacion independientes sobre las caracteristicas de un encoder V-JEPA 2.1 ViT-g/16 con 1B parametros, evaluado a 384 px y mantenido congelado. La sonda lineal (LP) proyecta las caracteristicas del encoder a las clases de MNIST mediante una capa lineal; la sonda atencional (AP) aplica un mecanismo de atencion sobre los tokens de caracteristicas antes de la clasificacion. Ambas se entrenaron durante 100 epocas con la semilla 0.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset mas alla de MNIST, ni si hubo etapas de RLHF o DPO (no aplicables a una tarea de clasificacion supervisada). La model card indica que el fichero `task_config.json` documenta la interfaz de caracteristicas, los nombres y formas de los parametros de tarea, el dtype y los checksums SHA-256, y que tres ejemplos reales de evaluacion por cabeza produjeron salidas identicas byte a byte a las del modelo de origen. Las puntuaciones de dataset completo proceden del ensayo adoptado.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos (10 clases, MNIST) a partir de caracteristicas de V-JEPA 2.1.
- Dos variantes de readout: sonda lineal (LP) y sonda atencional (AP).
- Verificacion de la interfaz de caracteristicas del encoder congelado mediante `task_config.json` (nombres, formas, dtype y SHA-256).
- Reproducibilidad de resultados: pesos de semilla 0 y correspondencia con las tablas suplementarias 27 y 28.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No incluye vision generativa ni modos de pensamiento; es exclusivamente un artefacto de evaluacion de baselines.

## Casos de uso

- Reproduccion de baselines: cargar los tensores en los parametros con el mismo nombre del readout extendido y comparar las salidas con las del modelo de origen para validar una replicacion.
- Auditoria de la Figura 5: contrastar las puntuaciones de las tablas suplementarias 27 y 28 con los pesos publicados de la semilla 0.
- Evaluacion de la calidad de representaciones de V-JEPA 2.1: comparar LP (88,27 %) y AP (98,94 %) para medir cuanto aporta la atencion sobre las caracteristicas congeladas en una tarea de baja complejidad.
- Pruebas de interfaz de caracteristicas: usar `task_config.json` para verificar formas, dtype y checksums antes de integrar el encoder en un pipeline propio.
- Docencia y experimentacion: servir como ejemplo minimo de sonda lineal y atencional sobre un encoder de video/imagen de 1B parametros.
- Verificacion de integridad en CI: comprobar los SHA-256 declarados y la coincidencia byte a byte de las salidas como test de regresion del pipeline de evaluacion.

## Benchmarks y rendimiento

| Readout | Top-1 accuracy (%) | Epocas |
|---|---:|---:|
| LP (sonda lineal) | 88,27 | 100 |
| AP (sonda atencional) | 98,94 | 100 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni metricas adicionales (por ejemplo, top-5, F1 o latencia).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del encoder V-JEPA 2.1 ViT-g/16 (1B) que se obtiene por separado.
- GPU recomendadas: no disponible; el encoder de 1B parametros a 384 px requiere tipicamente GPU de datacenter (A100, H100) para lotes grandes, aunque no se confirma en la documentacion.
- Cabe en GPU de consumo: no confirmado; un encoder de 1B parametros en precision reducida podria caber en GPUs de 24 GB, pero no hay dato publicado.
- Opciones de despliegue: no se documentan (ni vLLM, ni llama.cpp, ni Ollama, ni TGI); el flujo descrito es cargar tensores safetensors en un readout construido por el usuario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otras sondas o baselines, ni con modelos de clasificacion de MNIST alternativos.

## Limitaciones y advertencias

- El repositorio no incluye el encoder, el predictor, los readouts preentrenados de Meta, el codigo fuente, el estado del optimizador, los registros de anotacion ni ejemplos del dataset; hay que obtener el encoder por separado desde el repositorio de facebookresearch/vjepa2.
- Solo se publican los parametros de tarea entrenados de forma independiente por el equipo; no es un modelo autonomo.
- Tarea muy acotada: clasificacion de 10 clases sobre MNIST; no generaliza a otras tareas sin reentrenar el readout.
- Riesgo de alucinacion no aplicable (no es un modelo generativo), pero si de sobreajuste al protocolo de evaluacion concreto.
- Licencia CC BY-SA 3.0: impone atribucion y compartir igual; conviene revisar los terminos del readout y el fichero NOTICE antes de uso comercial.
- Posible ambiguedad de licencia en el dataset MNIST: la model card cita CC BY-SA 3.0 segun TensorFlow/Keras y MIT segun la distribucion de ylecun en Hugging Face.
- El identificador arXiv 2603.14482 y las fechas de creacion (2026) deben verificarse en la fuente original antes de citarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-mnist-probes
- Paper citado: https://arxiv.org/abs/2603.14482
- Figuras del trabajo: https://gatheluck.github.io/VisionModelBaselines/#figure-five
- Checkpoints de V-JEPA 2.1: https://github.com/facebookresearch/vjepa2#v-jepa-21-pretrained-checkpoints
- Terminos del readout: LICENSE (en el repositorio)
- Atribucion y fuentes de datos: NOTICE (en el repositorio)
- Configuracion de tarea: task_config.json (en el repositorio)
- MNIST (NIST): https://tsapps.nist.gov/BDbC/Search/Details/387
- MNIST (espejo CVDF): https://github.com/cvdfoundation/mnist
- MNIST (Keras): https://keras.io/api/datasets/mnist/
- MNIST (Hugging Face): https://huggingface.co/datasets/ylecun/mnist
