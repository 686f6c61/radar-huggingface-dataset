# mradermacher/Persistent-Exploration-Gemma4-E4B-GGUF

## Resumen

Persistent-Exploration-Gemma4-E4B es un modelo multimodal de razonamiento visual desarrollado por gsarch, afinado mediante aprendizaje por refuerzo (RL) sobre una base Gemma 4 de tipo MoE con 8.189 millones de parametros totales (aproximadamente 8,19 mil millones). El modelo esta especializado en busqueda visual persistente y razonamiento visual multi-paso con uso de herramientas, es decir, la capacidad de explorar iterativamente una imagen o entorno visual hasta resolver una tarea, en lugar de dar una respuesta unica en un solo paso.

El repositorio aqui documentado, publicado por mradermacher, contiene unicamente cuantizaciones estaticas en formato GGUF del modelo original, lo que permite ejecutarlo en hardware de consumo mediante llama.cpp y derivados. Las cuantizaciones van desde Q2_K (3,3 GB) hasta f16 (16,5 GB), pasando por Q4_K_M (5,1 GB) o Q8_0 (8,8 GB).

La relevancia de este modelo radica en su enfoque en RL aplicado a exploracion visual persistente con tool use, una linea de investigacion activa para agentes multimodales. No obstante, la informacion publica disponible es escasa: no se detallan licencia, idiomas, contexto ni resultados de benchmarks en la model card del repositorio de cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma 4, variante E4B; detalles no disponibles) |
| Parametros totales | 8.189.157.930 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | en (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se construye sobre una base Gemma 4 E4B, presumiblemente una variante de mezcla de expertos (MoE) por la nomenclatura "E4B", aunque la model card no detalla la configuracion exacta de expertos ni el numero de parametros activos. El modelo es multimodal, con capacidades de vision integradas para tareas de busqueda y razonamiento visual.

El entrenamiento se realizo mediante aprendizaje por refuerzo sobre el dataset gsarch/Persistent-Exploration-RL-Data, orientado a la exploracion persistente en tareas visuales y al uso de herramientas. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas adicionales como DPO o RLHF. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. La informacion sobre el proceso de entrenamiento es, por tanto, muy limitada.

## Capacidades

- Razonamiento visual multi-paso: el modelo esta disenado para tareas de exploracion visual persistente, donde necesita iterar sobre la informacion de una imagen hasta alcanzar una conclusion.
- Busqueda visual (visual search): localizacion y seguimiento de elementos dentro de imagenes o entornos visuales.
- Uso de herramientas (tool use): integrado en el flujo de razonamiento para consultar herramientas externas durante la resolucion de tareas.
- Aprendizaje por refuerzo aplicado: el afinado con RL sugiere capacidades de razonamiento orientado a objetivos y toma de decisiones secuencial.
- Multimodalidad: procesa entradas de imagen y texto de forma conjunta.
- Idiomas: unicamente ingles segun la model card.
- No se documentan capacidades de generacion de codigo, matematicas avanzadas, audio ni modo de pensamiento explicito.

## Casos de uso

- Analisis de imagenes medicas o tecnicas con exploracion iterativa: el modelo puede examinar distintas regiones de una imagen de forma secuencial para localizar anomalias, aprovechando su entrenamiento en busqueda visual persistente.
- Inspeccion visual industrial: revision automatizada de imagenes de productos o componentes, donde el modelo explora zonas concretas para detectar defectos antes de emitir un veredicto.
- Agentes visuales con tool use: integracion en pipelines donde el modelo consulta herramientas externas (por ejemplo, APIs de vision o bases de datos) durante el razonamiento visual, gracias a su entrenamiento especifico en tool use.
- Automatizacion de tareas de UI testing: analisis de capturas de pantalla para localizar elementos de interfaz y verificar su estado mediante exploracion visual iterativa.
- Asistentes de accesibilidad: descripcion detallada y exploracion guiada de imagenes para usuarios con discapacidad visual, con capacidad de responder preguntas de seguimiento sobre regiones concretas.
- Investigacion en RL multimodal: uso como base para experimentos de aprendizaje por refuerzo en entornos visuales, dado que se publica el dataset de RL asociado.
- Despliegue en local con cuantizacion: gracias a las versiones GGUF (desde 3,3 GB en Q2_K), puede ejecutarse en equipos de consumo para prototipos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion GGUF): Q2_K ~3,3 GB; Q3_K_S ~3,9 GB; Q4_K_M ~5,1 GB; Q5_K_M ~5,9 GB; Q6_K ~6,9 GB; Q8_0 ~8,8 GB; f16 ~16,5 GB. A estas cifras hay que sumar el overhead del contexto y del proyector multimodal.
- GPU recomendadas: para cuantizaciones bajas (Q4_K_M o inferiores) es viable en GPUs de consumo con 8-12 GB de VRAM (RTX 3060, RTX 4060, RTX 4070). Para Q8_0 se recomienda 12-16 GB (RTX 4080, RTX 4090). Para f16 se necesita una GPU de 24 GB o superior (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones (Q4_K_M en adelante en GPUs de 8 GB o mas).
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base soporta transformers. No se documenta soporte explicito para vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (razonamiento visual con RL) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo base (gsarch/Persistent-Exploration-Gemma4-E4B) antes de cualquier despliegue en produccion.
- Idiomas: unicamente ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Contexto: no se especifica la longitud de contexto, lo que impide planificar casos de uso con documentos o imagenes de gran tamano.
- Riesgo de alucinacion: como todo modelo generativo, puede producir descripciones visuales incorrectas, especialmente en cuantizaciones agresivas (Q2_K, Q3_K_S).
- Cuantizaciones de baja calidad: las versiones Q2_K y Q3_K_M estan marcadas como de menor calidad por el propio autor; para produccion se recomienda Q4_K_M o superior.
- Especializacion estrecha: el modelo esta afinado para exploracion visual y tool use; su rendimiento en tareas generales de texto puede ser inferior al de modelos no especializados del mismo tamano.
- Falta de benchmarks: no hay datos publicados que permitan validar su rendimiento frente a alternativas.
- Fecha de creacion futura (2026-11-26): conviene verificar la vigencia y el soporte del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Persistent-Exploration-Gemma4-E4B-GGUF
- Modelo base: https://huggingface.co/gsarch/Persistent-Exploration-Gemma4-E4B
- Dataset de RL: https://huggingface.co/datasets/gsarch/Persistent-Exploration-RL-Data
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Persistent-Exploration-Gemma4-E4B-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Persistent-Exploration-Gemma4-E4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
