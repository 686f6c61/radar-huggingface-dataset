# fugal-ai/qwen3-0.6b-routing-v1

## Resumen

qwen3-0.6b-routing-v1 es un modelo derivado de Qwen/Qwen3-0.6B, publicado por el usuario fugal-ai, especializado en enrutamiento de consultas (LLM routing). No es un modelo generativo de proposito general: se ha ajustado mediante LoRA fusionado (r=8, alpha=16, aplicado sobre las 8 capas de atencion superiores) para producir representaciones de embedding a partir del estado oculto de Qwen3-0.6B, concretamente un vector de 1024 dimensiones obtenido por mean-pooling y normalizado L2.

El modelo esta disenado para el ecosistema Fugal SN70 v5.5 y RouterArena, dos entornos de evaluacion y competicion de enrutadores de LLM. Su funcion es servir como backbone para decidir a que modelo (o ruta) derivar una consulta dada, en lugar de generar respuestas. El autor declara que el entrenamiento se realizo estrictamente sobre benchmarks publicos limpios.

Con 751.632.384 parametros y un repositorio de 3,0 GB, hereda la arquitectura transformer densa de Qwen3-0.6B, pero su uso previsto es el de extractor de caracteristicas para clasificacion o scoring de rutas. La licencia es Apache-2.0 y el formato de pesos es safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (identica a Qwen/Qwen3-0.6B) con LoRA fusionado en 8 capas de atencion |
| Parametros totales | 751.632.384 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Dimension del embedding de salida | 1024 (mean-pooled, L2-normalizado) |
| Precision declarada | float32 |
| LoRA | r=8, alpha=16, top 8 capas de atencion |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros. Sobre esa base se aplico un ajuste LoRA con rango 8 y alpha 16, limitado a las 8 capas de atencion superiores, y posteriormente se fusionaron los pesos adaptadores en el modelo base. La salida utilizada para el enrutamiento no es la distribucion de tokens, sino el estado oculto agregado mediante mean-pooling y normalizado en norma L2, lo que produce un vector de 1024 dimensiones apto para comparacion por similitud coseno o para alimentar una cabeza de clasificacion.

La model card indica que el entrenamiento se realizo "estrictamente sobre benchmarks publicos limpios" para Fugal SN70 v5.5 y RouterArena. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla la funcion de perdida ni el procedimiento de seleccion de rutas. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Extraccion de representaciones: genera un embedding de 1024 dimensiones por consulta, normalizado L2, pensado para tareas de similitud y clasificacion.
- Enrutamiento de LLM: seleccion o scoring de rutas/modelos destino dentro de los entornos Fugal SN70 v5.5 y RouterArena.
- Clasificacion de consultas: al ser un backbone ajustado, puede emplearse para categorizar peticiones por dominio o dificultad.
- No se documenta capacidad de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documenta modo thinking ni ninguna capacidad especial adicional.

## Casos de uso

- Enrutamiento de consultas en produccion: el modelo recibe el texto de la peticion, produce el embedding de 1024 dimensiones y un clasificador aguas abajo decide si derivar la consulta a un modelo pequeno, mediano o grande, reduciendo coste por token.
- Participacion en RouterArena: uso directo como backbone de un enrutador que compite en el benchmark, aprovechando que fue entrenado sobre ese entorno.
- Evaluacion en Fugal SN70 v5.5: integracion como componente de routing dentro de la competicion, donde el objetivo es maximizar la calidad de la ruta elegida.
- Filtrado y priorizacion de peticiones: clasificar consultas entrantes por dificultad estimada antes de asignar recursos de inferencia, evitando enviar consultas triviales a modelos grandes.
- Deduplicacion semantica de peticiones: usar la similitud coseno entre embeddings para detectar consultas repetidas o casi identicas en una cola de atencion.
- Cache semantico: indexar respuestas previas por embedding y reutilizarlas cuando una nueva consulta supera un umbral de similitud, con el consiguiente ahorro de computo.
- Clasificacion de intencion en pipelines de atencion al cliente: mapear la consulta a una categoria o a un agente especializado usando el vector de 1024 dimensiones como entrada a un modelo ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 3,0 GB solo para pesos, mas memoria para activaciones y contexto; en la practica, entre 4 y 6 GB.
- VRAM estimada en float16: alrededor de 1,5 GB para pesos; cuantizaciones de 8 y 4 bits reducirian aun mas el requisito, aunque no se documentan formatos de cuantizacion.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier modelo con 6 GB o mas.
- Opciones de despliegue: transformers con PyTorch para extraccion de embeddings; llama.cpp u Ollama solo si se convierte a GGUF, lo cual no se documenta; vLLM y TGI no estan orientados a este caso de uso de embedding.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fugal-ai/qwen3-0.6b-routing-v1 | 751,6 M | no disponible | Enrutamiento / embeddings | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0,6 B | no disponible | Generacion de texto | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-Embedding-0.6B | 0,6 B | no disponible | Embeddings de proposito general | Apache-2.0 | Hugging Face |
| Modelos de routing especializados | no disponible | no disponible | Enrutamiento | variable | variable |

La comparacion con Qwen3-Embedding-0.6B es la mas directa por tamano y funcion de embedding, pero no se dispone de datos de rendimiento de este modelo para establecer una comparacion cuantitativa. El modelo base Qwen3-0.6B comparte arquitectura, pero su proposito es generativo, no de enrutamiento.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado para enrutamiento en Fugal SN70 v5.5 y RouterArena; su comportamiento fuera de esos entornos no esta validado.
- Sin datos de benchmarks: no hay evidencia publicada de su calidad frente a alternativas, lo que dificulta justificar su adopcion en produccion.
- Sesgos: no documentados, pero hereda los del corpus de entrenamiento de Qwen3-0.6B y los de los benchmarks publicos utilizados.
- Riesgo de alucinacion: no aplica directamente a la generacion, pero un enrutamiento erroneo puede degradar la calidad percibida del sistema completo.
- Idiomas: no se especifican; se desconoce el rendimiento en castellano y en otros idiomas distintos del ingles.
- Contexto: la longitud de contexto no se confirma en la model card; debe verificarse contra la del modelo base antes de usarlo con entradas largas.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los benchmarks publicos empleados en el entrenamiento.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; el modelo no tiene validacion comunitaria.
- Formato: solo safetensors; no hay versiones GGUF ni cuantizadas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/fugal-ai/qwen3-0.6b-routing-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
