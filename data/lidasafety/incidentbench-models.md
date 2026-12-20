# LidaSafety/incidentbench-models

## Resumen

`LidaSafety/incidentbench-models` es un repositorio de artefactos de investigación publicado por LidaSafety que agrupa los pesos ajustados del proyecto IncidentBench. No es un modelo único, sino una colección de adaptadores LoRA (formato PEFT) y clasificadores encoder entrenados para pronosticar incidentes relacionados con IA, sus causas, consecuencias y respuestas de política. El repositorio ocupa 10,0 GB e incluye únicamente checkpoints finales o seleccionados, sin estados intermedios de época ni estados del optimizador.

Los adaptadores se construyen sobre modelos base de la familia Qwen (Qwen2.5-0.5B/1.5B/7B-Instruct, Qwen3-4B, Qwen3-8B y Qwen3.5-9B) y sobre RoBERTa-base, de modo que la licencia de cada modelo base se aplica al adaptador correspondiente. La estructura de carpetas replica el layout de salida del proyecto: una carpeta por experimento, con `adapter_model.safetensors`, `adapter_config.json` (que identifica el modelo base) y ficheros del tokenizador; los clasificadores encoder incluyen `model.safetensors` y `config.json`, y algunas cabezas son simples state dicts de PyTorch (`.pt`).

Su relevancia es acotada pero específica: ofrece pesos reutilizables para tareas de evaluación y previsión de riesgos de IA dentro de un marco de seguridad, aunque el propio autor advierte de que son artefactos de investigación, muchos entrenados con etiquetas plateadas generadas por modelos y no validados para previsión operativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformers decoder-only de la familia Qwen y clasificadores encoder basados en RoBERTa-base |
| Parametros totales | No disponible (depende del modelo base y del rango LoRA de cada experimento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible |
| Licencia | other (se aplica la licencia del modelo base de cada adaptador) |
| Formato de pesos | safetensors (adaptadores LoRA y clasificadores encoder) y state dicts `.pt` para algunas cabezas |

## Arquitectura y entrenamiento

El repositorio contiene dos familias de artefactos. Por un lado, adaptadores LoRA en formato PEFT que modifican modelos base decoder-only de Qwen (Qwen2.5-0.5B/1.5B/7B-Instruct, Qwen3-4B, Qwen3-8B y Qwen3.5-9B), lo que permite ajustar modelos de entre 0,5 y 9 mil millones de parámetros con un coste de almacenamiento reducido. Por otro, clasificadores encoder basados en RoBERTa-base, orientados a tareas de clasificación, más algunas cabezas implementadas como state dicts de PyTorch.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El autor indica explícitamente que muchos de los modelos se entrenaron con etiquetas plateadas (generadas por modelos) y que varios no fueron promovidos tras la evaluación, lo que implica que el proceso de selección de checkpoints forma parte del pipeline del proyecto IncidentBench. No se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Pronóstico de incidentes relacionados con IA: los adaptadores están orientados a predecir incidentes, sus causas, consecuencias y respuestas de política.
- Clasificación de texto mediante los clasificadores encoder basados en RoBERTa-base.
- Ajuste eficiente mediante LoRA/PEFT sobre modelos base Qwen de distintos tamaños (0,5B a 9B), lo que permite reutilizar los adaptadores con el modelo base indicado en `adapter_config.json`.
- Capacidades heredadas del modelo base (generación de texto, razonamiento, código) en la medida en que el adaptador no las degrade; no se documenta su preservación.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de riesgos de IA en investigación: usar los adaptadores para reproducir los experimentos de IncidentBench y comparar el comportamiento de distintos modelos base (Qwen2.5-0.5B frente a Qwen3-8B, por ejemplo) en la tarea de pronóstico de incidentes.
- Análisis de causas y consecuencias: aplicar los clasificadores RoBERTa-base para etiquetar informes o descripciones de incidentes y extraer categorías de causa y consecuencia en un corpus propio.
- Estudio de respuestas de política: emplear los adaptadores entrenados para generar o clasificar respuestas de política ante incidentes y analizar su coherencia con marcos regulatorios.
- Investigación sobre etiquetas plateadas: comparar el rendimiento de adaptadores entrenados con etiquetas generadas por modelos frente a etiquetas humanas, para medir el sesgo introducido por el etiquetado automático.
- Prototipado de pipelines de seguridad: integrar los adaptadores en un entorno de evaluación interno (por ejemplo, con la librería PEFT y Transformers) para explorar flujos de detección temprana de incidentes antes de invertir en un modelo propio.
- Benchmarking de modelos base en tareas de seguridad: usar el conjunto de adaptadores como referencia para medir cómo distintos tamaños de Qwen (0,5B, 1,5B, 4B, 7B, 8B, 9B) se comportan en la misma tarea de previsión, informando decisiones de selección de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a los resultados de cada experimento dentro del proyecto IncidentBench, que no se incluyen en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma agregada; depende del modelo base de cada adaptador. Como referencia orientativa, un adaptador LoRA sobre Qwen2.5-0.5B puede ejecutarse en GPU consumer de 8 GB, mientras que los adaptadores sobre Qwen3-8B o Qwen3.5-9B requieren del orden de 16-20 GB en fp16 o menos con cuantizacion del modelo base.
- GPU recomendadas: no especificadas por el autor. Para los modelos base grandes (7B-9B) son razonables A100, H100 o RTX 4090; para los pequeños (0,5B-1,5B), cualquier GPU consumer moderna.
- Cabe en GPU consumer: sí para los adaptadores sobre modelos base de hasta ~4B en cuantizacion; los de 7B-9B requieren cuantizacion o GPUs de gama alta.
- Opciones de despliegue: la librería indicada es PEFT, por lo que el flujo natural es Transformers + PEFT cargando el modelo base y el adaptador. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no documenta modelos comparables de la misma categoría (pronóstico de incidentes de IA), y no se dispone de datos de rendimiento que permitan una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- Artefactos de investigación: el autor advierte explícitamente de que no están validados para previsión operativa.
- Etiquetas plateadas: muchos modelos se entrenaron con etiquetas generadas por modelos, lo que introduce sesgo y ruido en las predicciones.
- Checkpoints no promovidos: varios adaptadores no superaron la evaluación del proyecto; es necesario consultar los resultados de cada experimento antes de reutilizarlos.
- Licencia: la licencia es "other" y se hereda del modelo base de cada adaptador (Qwen o RoBERTa); es imprescindible revisar la licencia del modelo base antes de cualquier uso comercial.
- Idiomas y contexto: no documentados, por lo que no se garantiza cobertura multilingüe ni una ventana de contexto concreta.
- Riesgo de alucinación: no evaluado en la información disponible; al tratarse de modelos generativos ajustados con LoRA, el riesgo persiste y debe medirse en el caso de uso concreto.
- Sesgos conocidos: no documentados.
- Tamaño del repositorio: 10,0 GB, lo que exige planificar el almacenamiento y la descarga selectiva por carpeta de experimento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LidaSafety/incidentbench-models
- Proyecto IncidentBench (referenciado en la model card, sin URL directa en la información disponible): no disponible
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
