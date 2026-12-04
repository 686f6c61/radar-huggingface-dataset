# leepanic/groot_n17_libero_sigmmd8_sendlam_s43

## Resumen

GR00T N1.7 sobre LIBERO sigmmd8 (método B "sender lambda", semilla 43) es un conjunto de checkpoints agregados de un entrenamiento federado del modelo robótico NVIDIA GR00T-N1.7-3B, publicado por el usuario leepanic. El modelo base es un modelo fundacional de visión-lenguaje-acción (VLA) de 3.000 millones de parámetros desarrollado por NVIDIA, y este repositorio contiene únicamente los tensores entrenados de la cabeza de acción, no el modelo completo. El problema que aborda es el aprendizaje federado de políticas robóticas: ocho clientes entrenan de forma descentralizada sobre tareas del benchmark LIBERO y el servidor agrega los pesos ronda a ronda.

La relevancia de esta publicación es metodológica: implementa una variante ("sender lambda") de un esquema de cotrain con banco de gradientes, donde el coeficiente de la pérdida del banco de cada fragmento liberado equivale al lambda del cliente que lo liberó. Se trata de un artefacto de investigación reproducible (semilla 43, 100 rondas), no de un modelo listo para producción. El repositorio pesa 64,8 GB y acumula 16 descargas.

La información disponible es limitada: la model card no documenta idiomas, datos de entrenamiento detallados ni resultados de benchmarks más allá de la estructura de evaluación prevista. Todo lo que sigue se ciñe a lo que declara el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo fundacional VLA (visión-lenguaje-acción) sobre NVIDIA GR00T-N1.7-3B; se entrena solo la cabeza de acción con backbone congelado |
| Parámetros totales | 3B (modelo base GR00T-N1.7-3B); parámetros entrenados no disponibles |
| Parámetros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los checkpoints se distribuyen en `.pt`; la evaluación usa bf16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoints de PyTorch, `server_round_NNNN.pt`); requiere `decent-vla` sobre `nvidia/GR00T-N1.7-3B` |

## Arquitectura y entrenamiento

El modelo base es GR00T-N1.7-3B de NVIDIA, un VLA que combina percepción visual, instrucciones en lenguaje natural y generación de acciones motoras. En este experimento el backbone permanece congelado y solo se entrena la cabeza de acción, lo que reduce el coste computacional del entrenamiento federado. La revisión exacta del modelo base es `2fc962b973bccdd5d8ce4f67cc63b264d6886495`.

El entrenamiento federado consta de 8 clientes, 100 rondas de 250 pasos cada una, batch de 16 ventanas propias más 8 ventanas del banco, y gradiente del banco aplicado únicamente sobre la ruta de acción. La configuración usa `fl.accord.cotrain.weight: 1.0` más `sender_weights` con media 0,691. El servidor guarda un checkpoint agregado cada 5 rondas y el repositorio incluye los de las rondas 10 a 100 (10 archivos). Los archivos `accord_cotrain_c*.jsonl` contienen estadísticas por cliente y ronda del banco, y `eval_r50/` y `eval_r100/` (cuando están presentes) recogen la evaluación de las 8 tareas de LIBERO con 50 episodios, semilla 42, replan 16 y bf16. No se documentan número de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Control robótico de manipulación: genera acciones motoras a partir de observaciones visuales e instrucciones, evaluado sobre las 8 tareas del benchmark LIBERO.
- Aprendizaje federado: los checkpoints agregados permiten reproducir y analizar la dinámica de agregación entre 8 clientes.
- Cotrain con banco de gradientes: implementa la variante "sender lambda", donde el peso de la pérdida del banco depende del cliente emisor.
- Evaluación estandarizada: incluye estadísticas por ronda y resultados de evaluación con protocolo fijo (semilla 42, replan 16, bf16).
- No se declaran capacidades de tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Reproducción de investigación en aprendizaje federado: cargar los checkpoints con `decent-vla` y la revisión indicada de GR00T-N1.7-3B para replicar la curva de agregación de las rondas 10 a 100 y contrastarla con el brazo "Ours" del artículo.
- Estudio de esquemas de ponderación por emisor: comparar la variante "sender lambda" (media 0,691) frente al cotrain estándar usando los archivos `accord_cotrain_c*.jsonl` como traza de las estadísticas del banco por cliente y ronda.
- Análisis de convergencia en entrenamiento descentralizado: los checkpoints cada 10 rondas permiten medir la evolución del rendimiento en LIBERO a lo largo de 100 rondas con un protocolo de evaluación fijo.
- Evaluación comparativa de políticas VLA: usar `eval_r50/` y `eval_r100/` para contrastar las 8 tareas de LIBERO con 50 episodios por tarea, semilla 42 y replan 16, en bf16.
- Docencia y divulgación sobre federated learning aplicado a robótica: el repositorio separa claramente pesos agregados, configuración y estadísticas, lo que facilita explicar el pipeline completo.
- Punto de partida para fine-tuning posterior: al ser un checkpoint de cabeza de acción sobre un backbone congelado, puede servir como inicialización en experimentos que reutilicen la misma configuración de `decent-vla`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe la estructura de evaluación (`eval_r50/`, `eval_r100/`: 8 tareas de LIBERO, 50 episodios, semilla 42, replan 16, bf16) pero no incluye cifras de éxito ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base es de 3B parámetros y la evaluación se realiza en bf16, lo que orientativamente sitúa la inferencia en el rango de 6-8 GB solo para pesos, sin contar el codificador visual ni los buffers de acción.
- GPU recomendadas: no disponibles; por tamaño del modelo base, cabría esperar GPUs de 16 GB o más, pero el autor no lo especifica.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de 3B en bf16 podría caber en GPUs de 12-16 GB, pero no hay validación publicada en este repositorio.
- Opciones de despliegue: `decent-vla` (rama `feat/sender-lambda-4cell`, directorio `examples/sender_lambda/`) sobre `nvidia/GR00T-N1.7-3B`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de acciones robóticas.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 64,8 GB, por lo que conviene prever espacio en disco además de la VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este repositorio (GR00T N1.7 LIBERO sigmmd8, sender lambda, s43) | 3B (base) | no disponible | MIT | Hugging Face, 16 descargas | Checkpoints agregados de un run federado concreto |
| `nvidia/GR00T-N1.7-3B` | 3B | no disponible | no disponible en esta información | Hugging Face (modelo base) | Modelo completo; este repositorio solo aporta la cabeza de acción entrenada |
| Brazo "Ours" del artículo (`groot_n17_libero_sigmmd8_accord_cotrain_expert_u6adt`) | 3B (base) | no disponible | no disponible en esta información | Referenciado en la model card | Gemelo metodológico sin la ponderación "sender lambda" |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargarse sobre `nvidia/GR00T-N1.7-3B` en la revisión exacta indicada y con la configuración del run; sin ese contexto los checkpoints no son utilizables.
- Solo contiene la cabeza de acción entrenada; el backbone está congelado y no se ha ajustado.
- El alcance se limita a las 8 tareas de LIBERO; no hay evidencia de generalización a otros entornos o robots.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de distribución; en robótica, los fallos de política pueden tener consecuencias físicas.
- No se declaran idiomas soportados ni capacidades multilingües.
- La licencia es MIT, lo que permite uso comercial, pero el modelo base GR00T-N1.7-3B puede tener sus propias condiciones que deben verificarse por separado.
- Artefacto de investigación con 16 descargas y 0 likes: no hay validación comunitaria ni mantenimiento garantizado.
- El repositorio de 64,8 GB incluye checkpoints intermedios que pueden no ser necesarios para todos los usos.
- No se publican cifras de benchmarks, por lo que no es posible evaluar su rendimiento relativo sin ejecutar la evaluación uno mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leepanic/groot_n17_libero_sigmmd8_sendlam_s43
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Código (rama `feat/sender-lambda-4cell`, directorio `examples/sender_lambda/`): https://github.com/kevinDuan1/decent-vla
