# adubrou/bird-35b-v3-full

## Resumen

bird-35b-v3-full es un modelo multimodal de tipo image-text-to-text publicado por el usuario adubrou en Hugging Face bajo licencia Apache 2.0. A pesar del sufijo "35b" en su identificador, los pesos en formato safetensors declaran 56.823.261.843 parametros totales (aproximadamente 56,8 mil millones), lo que sugiere una arquitectura de mezcla de expertos (MoE) en la que solo una fraccion de los parametros se activa por token. La etiqueta de arquitectura es `qwen4_moe`, lo que lo vincula a la familia Qwen y a un diseno de enrutamiento por expertos.

El modelo esta disenado para tareas que combinan imagen y texto, es decir, comprension de imagenes junto con generacion de lenguaje natural. Soporta los idiomas frances e ingles, y lleva la etiqueta "conçu-en-france" (disenado en Francia), aunque no se especifica la organizacion responsable mas alla del alias adubrou. El repositorio ocupa 113,7 GB, coherente con un modelo de casi 57 mil millones de parametros en precision alta (posiblemente bf16 o fp16).

La relevancia de este modelo radica en su caracter abierto (Apache 2.0) y su enfoque multimodal con arquitectura MoE, que podria ofrecer un equilibrio entre capacidad y coste computacional. Sin embargo, la ausencia de documentacion tecnica detallada, benchmarks publicados y la restriccion de acceso (gated) limitan su evaluacion inmediata. El modelo fue creado el 10 de diciembre de 2026, lo que lo situa como una publicacion muy reciente y sin traccion comunitaria (0 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (~56,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La etiqueta de arquitectura `qwen4_moe` indica que el modelo sigue el paradigma de mezcla de expertos (MoE) introducido en la familia Qwen, con un transformer de decodificacion en el que capas de feed-forward se sustituyen por multiples expertos y un mecanismo de enrutamiento que activa un subconjunto por token. El pipeline `image-text-to-text` confirma la presencia de un codificador visual o de un proyector multimodal que permite procesar imagenes junto con instrucciones textuales. El numero total de parametros (56,8 B) es sustancialmente mayor que el sugerido por el nombre "35b", lo que es consistente con un MoE donde el total incluye expertos inactivos y el sufijo hace referencia a los parametros activos o a una convencion de nombrado no documentada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO, ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card no esta disponible en la informacion proporcionada, y el repositorio esta restringido (gated), por lo que no se puede acceder a la configuracion completa ni a los detalles de entrenamiento sin aceptar las condiciones en Hugging Face.

## Capacidades

- Generacion de texto y comprension de imagenes (image-text-to-text): el modelo puede recibir una imagen y una instruccion textual y generar una respuesta descriptiva o analitica.
- Razonamiento multimodal: al combinar vision y lenguaje, puede abordar tareas como descripcion de escenas, respuesta a preguntas sobre imagenes y extraccion de informacion visual.
- Soporte multilingue limitado a frances e ingles, segun los metadatos del repositorio.
- Posible soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Posible soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades especiales como modo thinking, vision o audio: solo vision confirmada por el pipeline; el resto no disponible.

## Casos de uso

- Descripcion automatica de imagenes para accesibilidad: el modelo puede generar texto alternativo en frances o ingles a partir de imagenes, adecuado por su naturaleza image-text-to-text y su soporte bilingue.
- Analisis de documentos escaneados: extraccion de informacion de facturas, formularios o capturas, combinando OCR implicito con generacion de resumenes, gracias a la comprension visual y textual.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes subidas por usuarios en plataformas, usando el modelo para detectar contenido inapropiado y generar informes en frances o ingles.
- Asistencia en comercio electronico: generacion de descripciones de producto a partir de fotografias, con capacidad de adaptar el tono y el idioma, apropiado para catalogos bilingues.
- Educacion y tutoria visual: respuesta a preguntas de estudiantes sobre diagramas, graficos o ilustraciones, aprovechando la combinacion de vision y lenguaje.
- Investigacion en vision-lenguaje: uso como modelo base para experimentos academicos en tareas de grounding o captioning, dado que la licencia Apache 2.0 permite uso comercial y modificacion.
- Automatizacion de soporte tecnico con capturas de pantalla: el modelo puede interpretar capturas de errores y sugerir soluciones en frances o ingles, aunque la falta de datos sobre tool calling limita la integracion directa en pipelines de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56,8 B parametros en bf16/fp16, se requieren aproximadamente 113,7 GB de VRAM solo para los pesos, mas overhead de activaciones y cache KV. En cuantizacion de 8 bits, alrededor de 57 GB; en 4 bits, alrededor de 28-30 GB.
- GPU recomendadas: para precision completa, multiples A100 80GB o H100 80GB (al menos 2 GPUs). Para cuantizacion 4 bits, una unica A100 40GB o RTX 6000 Ada 48GB podria ser suficiente.
- Cabe en consumer GPU: en cuantizacion 4 bits, podria caber en una RTX 4090 24GB solo si se reduce el contexto o se usa offloading, dado que los pesos en 4 bits rondan los 28 GB. No cabe en GPUs de 16GB o menos sin offloading agresivo a CPU.
- Opciones de despliegue: transformers (soporte nativo por la libreria), vLLM si se anade soporte para la arquitectura `qwen4_moe`, llama.cpp/Ollama si se generan GGUF (no disponible en el repo), TGI si se configura. La etiqueta `endpoints_compatible` sugiere compatibilidad con inference endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| bird-35b-v3-full | 56,8 B | no disponible | Apache 2.0 | Si (image-text-to-text) | Gated en HF |
| Qwen2.5-VL-72B | 72 B | 128k (tipico) | Apache 2.0 (variantes) | Si | Publico en HF |
| LLaVA-OneVision-72B | 72 B | 32k (tipico) | Apache 2.0 | Si | Publico en HF |
| InternVL2.5-78B | 78 B | 32k-128k | MIT/Apache | Si | Publico en HF |

La comparativa se basa en modelos de la misma categoria (vision-lenguaje de gran escala) y licencia abierta. No se dispone de datos de rendimiento de bird-35b-v3-full para comparar benchmarks, por lo que la comparacion se limita a parametros, contexto y disponibilidad. Los datos de contexto de los modelos alternativos son orientativos y pueden variar segun la version.

## Limitaciones y advertencias

- Ausencia de model card detallada: no se documentan sesgos conocidos, composicion del dataset ni procesos de alineacion, lo que dificulta evaluar riesgos de sesgo.
- Riesgo de alucinacion: como todo modelo generativo, puede producir descripciones inexactas de imagenes o inventar detalles no presentes, especialmente en escenarios con imagenes ambiguas.
- Limitacion de idiomas: solo frances e ingles declarados; el rendimiento en otros idiomas no esta garantizado.
- Restriccion de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio es gated, lo que requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Falta de benchmarks: no hay evidencia publica de rendimiento en tareas estandar (MMLU, HumanEval, GSM8K, benchmarks multimodales), lo que impide validar su calidad frente a alternativas.
- Arquitectura no estandar: la etiqueta `qwen4_moe` puede requerir versiones especificas de transformers o parches para cargar el modelo correctamente.
- Tamano elevado: 113,7 GB de pesos dificultan el despliegue en infraestructura modesta y aumentan los costes de inferencia.
- Fecha de creacion futura (2026-12-10): la marca temporal es posterior a la fecha actual, lo que podria indicar un error en los metadatos o una publicacion programada; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/adubrou/bird-35b-v3-full
- No se han encontrado otros enlaces relevantes (papers, blogs, repos, demos) en la informacion disponible.
