# braindecode/mdjpt-replicated-faced

## Resumen

MdJPT (replicated-faced) es un checkpoint supervisado de replicación del modelo MdJPT, publicado por el usuario `braindecode` en el marco del proyecto NeuralBench. El modelo se ha entrenado con la librería BrainDecode sobre el conjunto de datos de EEG FACED (Chen2023Large), orientado a la tarea de clasificación de emociones a partir de señales electroencefalográficas.

Se trata de un modelo pequeño, con 815.177 parámetros totales, entrenado desde cero (sin pesos preentrenados cargados) sobre ventanas de 5 segundos muestreadas a 125 Hz. Pertenece al repositorio de benchmarks NeuralBench, cuyo objetivo es evaluar de forma estandarizada modelos de EEG en tareas de afecto, y su publicación sirve como referencia reproducible del protocolo más que como un modelo listo para producción.

Su relevancia es metodológica: expone que un modelo entrenado desde cero sin pesos preentrenados rinde cerca del azar en el protocolo cross-subject de NeuralBench (accuracy de test de 0,1504 en la semilla 34), lo que sirve de línea base que ilustra la dificultad de la tarea y la necesidad de preentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MdJPT (red neuronal para EEG, implementada en BrainDecode; detalles de bloques no disponibles) |
| Parametros totales | 815.177 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada por ventana de 5,0 s a 125 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico; trabaja sobre señales EEG) |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch Lightning (`best.ckpt`) y `config.yaml` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MdJPT del PR `braindecode/braindecode#2156`, orientada al procesamiento de señales EEG. La información disponible no detalla los bloques internos (atención, convolutional encoder, etc.). La entrada se procesa en ventanas de 5,0 s con frecuencia de muestreo de 125,0 Hz, y la salida es una clasificación multiclase de emociones sobre FACED.

El entrenamiento se realizó desde cero (inicialización aleatoria, sin pesos preentrenados), en un máximo de 25 épocas con parada temprana (paciencia de 10 sobre `val/bal_acc`), usando el split predefinido de entrenamiento/validación/test del estudio. Se publica la mejor de tres semillas (33, 34 y 35) dentro del directorio `wave2-oom-fix/mdjpt_faced`. No se indica la composición del dataset, el número de tokens (no aplica) ni el uso de RLHF/DPO (no aplica a este tipo de modelo). No se describen innovaciones técnicas adicionales.

## Capacidades

- Clasificación de emociones a partir de señales EEG (tarea FACED, 5 s por ventana, 125 Hz).
- Evaluación en protocolo cross-subject y de split predefinido por el estudio.
- Inferencia sobre checkpoints de PyTorch Lightning con configuración `exca` / NeuralBench.
- No soporta generación de texto, tool calling, razonamiento multi-paso, agentes, vision, audio ni capacidades multilingües.
- No dispone de modo de razonamiento extenso (thinking).

## Casos de uso

- Línea base de benchmarking en EEG: se usa para comparar el rendimiento de arquitecturas frente a un MdJPT entrenado desde cero, estableciendo que un modelo sin preentrenamiento obtiene cifras cercanas al azar en el protocolo cross-subject de NeuralBench.
- Validación de destrezas de preprocesamiento: el checkpoint permite comprobar si un pipeline de limpieza, filtrado y segmentación reproduce los resultados reportados (accuracy de test 0,1504) antes de incorporar nuevos modelos.
- Investigación en clasificación de emociones: sirve como punto de partida para experimentos de replicación sobre FACED y para comparar variantes arquitectónicas sobre el mismo split.
- Replicación de experimentos con compilaciones concretas: el repo fija los commits de `neuralbench` (`a70d83f...`) y `braindecode` (`7b062b8...`), lo que lo hace útil para auditorías de reproducibilidad.
- Estudios de estabilidad entre semillas: al publicar las métricas medias de tres semillas, el checkpoint se usa para analizar la varianza de los resultados.
- Formación y docencia sobre modelos de EEG: ejemplifica una configuración completa de NeuralBench (ventana, frecuencia, optimización) utilizable en tutoriales y prácticas.
- Detección de fallos de pipeline: sirve como modelo de referencia para validar que el loader de FACED y la métrica `bal_acc` están implementados correctamente.

## Benchmarks y rendimiento

| Metric | Uploaded Seed (34) | 3-Seed Mean ± Std |
|---|---:|---:|
| `test/acc` | 0.1504 | 0.1422 ± 0.0071 (n=3) |
| `test/bal_acc` | 0.1504 | 0.1422 ± 0.0071 (n=3) |
| `test/f1_score_macro` | 0.1495 | 0.1414 ± 0.0071 (n=3) |
| `test/f1_score_micro` | 0.1504 | 0.1422 ± 0.0071 (n=3) |
| `test/auroc` | 0.5424 | 0.5373 ± 0.0059 (n=3) |
| `test/auprc` | 0.1370 | 0.1337 ± 0.0030 (n=3) |
| `test/loss` | 2.5301 | 2.4770 ± 0.0692 (n=3) |
| `val/bal_acc` | 0.2752 | 0.2637 ± 0.0100 (n=3) |

No se han publicado resultados de benchmarks adicionales en la información disponible. La model card hace referencia a los benchmarks del paper (SEED, SEED-IV y SEED-V con MLP few-shot cross-dataset), pero las celdas correspondientes aparecen vacías en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 815.177 parámetros, el checkpoint pesa 3,27 MB y cabe en cualquier GPU consumer, consolidada o integrada.
- GPU recomendadas: cualquier GPU con al menos unos pocos MB de memoria disponible; el cuello de botella no es el modelo sino el pipeline de carga de EEG.
- Cabe en GPU consumer: sí, en todas las familias (RTX 3060, 4090, etc.) y en CPU.
- Opciones de despliegue: carga directa en PyTorch/PyTorch Lightning a través de BrainDecode; no se documentan exportaciones a GGUF, ONNX ni servidores tipo vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/ventana | Protocolo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MdJPT replicated-faced (seed 34) | 815.177 | 5,0 s a 125 Hz | NeuralBench cross-subject (FACED) | MIT | Hugging Face: braindecode/mdjpt-replicated-faced |
| MdJPT (implementación base BrainDecode) | 815.177 | 5,0 s a 125 Hz | Papers: SEED, SEED-IV, SEED-V | MIT (repo BrainDecode) | PR `braindecode/braindecode#2156` |
| Modelos preentrenados del paper MdJPT | no disponible | no disponible | Benchmarks del paper | no disponible | No se han liberado pesos según la model card |

No se dispone de cifras comparativas verificables para los modelos preentrenados del paper en el protocolo NeuralBench; los resultados de la documentación del paper se refieren a configuraciones within-subject o few-shot no directamente comparables.

## Limitaciones y advertencias

- Rendimiento cercano al azar: `test/acc` de 0,1504 indica que el modelo no generaliza en el protocolo cross-subject de NeuralBench; no es apto como solución de producción para detección de emociones.
- Entrenamiento desde cero: no se han cargado pesos preentrenados del paper, por lo que no se hereda el conocimiento del preentrenamiento multi-dataset.
- Comparaciones no directas: la model card advierte que NeuralBench usa preprocesado estandarizado y splits cross-subject o predefinidos, por lo que sus resultados no son comparables con setups within-subject o subject-dependent del paper.
- Sesgos: no disponible información sobre sesgos demográficos, de sujeto o de adquisición de EEG.
- Riesgo de alucinación: no aplica (no es un modelo generativo de lenguaje).
- Contexto/idioma: no disponible; el modelo no está orientado a texto.
- Licencia: MIT, permite uso comercial, pero el modelo en sí no alcanza prestaciones suficientes para un producto.
- Caveat de reproducibilidad: los resultados dependen de los commits exactos de `neuralbench` y `braindecode` indicados; variaciones de pipeline pueden alterar las métricas.
- Checkpoint de un solo seed (34) publicado: la varianza entre semillas es visible en la tabla (`± 0,0071` en accuracy), por lo que conviene reportar la media de tres semillas.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/mdjpt-replicated-faced
- Repositorio BrainDecode, PR de MdJPT: `braindecode/braindecode#2156`
- Paper de referencia: Multi-dataset Joint Pre-training of Emotional EEG Enables Generalizable Affective Computing (NeurIPS 2025), DOI 10.52202/085713-5515
- Dataset FACED (Chen2023Large): no disponible como URL explícita en la información proporcionada
- Commits de referencia: `neuralbench`/`neuraltrain` `a70d83f546228b706e474f8d3342e82c2894f63e`; `braindecode` `7b062b84f0b71730967f36e7dde620da3a297d75`
