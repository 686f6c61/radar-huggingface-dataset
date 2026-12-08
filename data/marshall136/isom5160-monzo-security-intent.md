# Marshall136/ISOM5160-Monzo-Security-Intent

## Resumen

ISOM5160-Monzo-Security-Intent es un clasificador de texto en ingles de ocho clases construido sobre sentence-transformers/paraphrase-MiniLM-L3-v2 y afinado sobre un subconjunto del dataset BANKING77. Lo publica el usuario Marshall136 como componente de clasificacion de un caso de estudio academico independiente sobre un servicio de atencion al cliente de banca (Monzo), y no tiene vinculacion con la entidad financiera. El modelo resuelve la tarea concreta de asignar un mensaje de soporte bancario a una de ocho intenciones predefinidas, con el mapeo de etiquetas documentado en el fichero config.json del repositorio.

Arquitectonicamente es un transformer BERT de tipo MiniLM con 17.392.904 parametros totales, derivado de un clasificador previo de tres colas que a su vez partia del modelo de embeddings paraphrase-MiniLM-L3-v2. La particion de entrenamiento contiene 909 mensajes en ingles de BANKING77 correspondientes a ocho intenciones, y se retuvo la epoca 4 de 5 segun la particion de validacion de 201 filas. El repositorio ocupa aproximadamente 0,1 GB y los pesos se distribuyen en formato safetensors.

Su relevancia es limitada y de ambito docente: se trata de un artefacto de aula para mensajes en ingles dentro del dominio bancario, con metricas declaradas por el autor (93,4% de acierto de intencion en 320 casos reservados para el clasificador aislado, y 95,0% de coincidencia exacta de cola y guia para la aplicacion completa, que incluye un recuperador y logica de decision adicionales). No es un modelo de proposito general ni un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT tipo MiniLM (base: sentence-transformers/paraphrase-MiniLM-L3-v2) |
| Parametros totales | 17.392.904 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en un encoder transformer MiniLM de tres capas (paraphrase-MiniLM-L3-v2) al que se anade una cabeza de clasificacion de ocho clases. El entrenamiento parte de un clasificador intermedio de tres colas adaptado del mismo modelo base, y se afina sobre 909 mensajes en ingles de BANKING77 pertenecientes a ocho intenciones. Se selecciono la epoca 4 de un total de 5, evaluando sobre una particion de validacion de 201 filas. El mapeo entre indices de salida y etiquetas de intencion esta en config.json.

No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset mas alla de BANKING77, ni si se aplicaron tecnicas de RLHF, DPO u otras optimizaciones posteriores. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal; se trata de un fine-tuning supervisado convencional de un encoder pequeno para clasificacion.

## Capacidades

- Clasificacion de texto multietiqueta en ocho intenciones de soporte bancario, devolviendo ocho puntuaciones de intencion.
- Procesamiento de mensajes cortos en ingles dentro del dominio de banca y atencion al cliente.
- Integracion como componente de una aplicacion mayor que combina puntuaciones del clasificador y de un modelo de soporte con pesos iguales, mas un mecanismo de fallback por descripcion.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues: solo ingles.
- No incluye modo de razonamiento (thinking), vision ni audio.
- No es un modelo generativo: no produce texto libre, solo etiquetas y puntuaciones.

## Casos de uso

- Enrutado de tickets de soporte bancario: el clasificador asigna cada mensaje entrante en ingles a una de las ocho colas de intencion, lo que permite dirigirlo al equipo adecuado sin intervencion manual. Es adecuado por su tamano reducido y su entrenamiento especifico en BANKING77.
- Etiquetado previo en pipelines de datos: se puede usar para preanotar mensajes de atencion al cliente y reducir el esfuerzo de anotacion humana en la construccion de datasets propios del dominio bancario.
- Filtrado y triaje en mesas de ayuda: combinado con la logica de fallback descrita por el autor, sirve para separar mensajes dentro de alcance de los que requieren revision humana o derivacion a otro canal.
- Prototipado academico y docencia: el modelo esta pensado como ayuda a la decision de aula, de modo que resulta util para demostrar el ciclo completo de fine-tuning de un encoder pequeno sobre un dataset publico de intenciones.
- Clasificacion de bajo coste en entornos con recursos limitados: con 17,4 millones de parametros y un repositorio de 0,1 GB, puede ejecutarse en CPU o en GPUs de gama baja para tareas de inferencia por lotes.
- Componente de un sistema de soporte con recuperacion: al integrarse en la aplicacion descrita, aporta la senal de intencion que se combina con un recuperador de guias y una logica de decision para producir respuestas guiadas.
- Evaluacion comparativa de clasificadores de intencion: sirve como linea base para medir mejoras frente a otros encoders sobre particiones reservadas de BANKING77.

## Benchmarks y rendimiento

Los unicos datos disponibles son las metricas declaradas por el autor en la model card, referidas a particiones reservadas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica | Resultado | Ambito |
|---|---|---|
| Acierto de intencion del clasificador aislado | 299/320 (93,4%) | Particion reservada de 320 casos |
| Coincidencia exacta de cola y guia (aplicacion completa) | 304/320 (95,0%) | Incluye recuperador y logica de decision |
| Cola correcta (aplicacion completa) | 310/320 | Incluye recuperador y logica de decision |
| Particion de entrenamiento | 909 mensajes, 8 intenciones | BANKING77 |
| Particion de validacion | 201 filas | BANKING77 |
| Epoca retenida | 4 de 5 | Seleccion por validacion |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (17,4 millones de parametros); en la practica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad. Cualquier GPU con al menos 1-2 GB de memoria es suficiente.
- Cabe en GPU consumer: si, en practicamente todas las tarjetas actuales, e incluso en entornos sin GPU.
- Opciones de despliegue: transformers con PyTorch, pipeline de text-classification de Hugging Face, ONNX Runtime, o servidores de inferencia como TGI y vLLM (aunque para este tamano suele bastar un servicio ligero en CPU).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por muestra en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables publicados para este modelo frente a alternativas, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ISOM5160-Monzo-Security-Intent | 17,4 M | no disponible | Clasificacion de 8 intenciones bancarias (en) | apache-2.0 | Hugging Face |
| sentence-transformers/paraphrase-MiniLM-L3-v2 (modelo base) | ~17 M | no disponible | Embeddings de frases | apache-2.0 | Hugging Face |
| Clasificadores BERT-base afinados en BANKING77 | ~110 M | 512 tokens (tipico en BERT-base) | Clasificacion de intenciones | variable segun autor | Hugging Face |

No se conocen en la informacion disponible otros modelos directamente comparables en tamano y tarea con metricas publicadas que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Dominio y alcance muy restringidos: solo ocho intenciones de banca y solo mensajes en ingles; fuera de ese ambito la fiabilidad no esta garantizada.
- Modelo de aula: el propio autor lo describe como ayuda a la decision para mensajes en ingles dentro de alcance, no como componente de produccion.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea: el 6,6% de errores de intencion en la particion reservada implica asignaciones incorrectas de cola.
- Las metricas de la aplicacion completa (95,0%) incluyen un recuperador y logica de decision ajenos al clasificador, por lo que no deben atribuirse al modelo aislado.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenar sobre BANKING77, hereda los sesgos de dominio y de composicion de ese dataset.
- Restricciones de licencia: los pesos son apache-2.0, pero las utterances de origen de BANKING77 estan bajo CC BY 4.0, lo que exige atribucion en usos derivados de los datos.
- El modelo es independiente de Monzo; el nombre puede inducir a confundirlo con un componente oficial de la entidad.
- Sin descargas ni likes en el momento de la consulta, lo que limita la validacion externa de su comportamiento.
- No se documentan la longitud de contexto soportada ni los tipos de cuantizacion, lo que dificulta planificar despliegues con requisitos especificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Marshall136/ISOM5160-Monzo-Security-Intent
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-MiniLM-L3-v2
- Dataset BANKING77: https://huggingface.co/datasets/PolyAI/banking77
