# laolida-w/GAR-Lite-2B

## Resumen

GAR-Lite-2B es un modelo multimodal de tipo image-text-to-text especializado en comprensión de regiones ("grasp any region"), desarrollado por el autor laolida-w en el marco del trabajo *Grasp Any Region v2: Generalist Multimodal Region Experts at Scale*, con página de proyecto alojada en msalab-pku.github.io. Se trata de un destilado del modelo mayor GAR-v2 mediante destilación on-policy de dos etapas con doble profesor (dual-teacher OPD), lo que permite trasladar capacidades de razonamiento regional a un modelo compacto.

Arquitectura y tamano: el checkpoint es un Qwen3.5-2B nativo sin modificar (`Qwen3_5ForConditionalGeneration`), con 2.721.801.024 parámetros totales según los pesos en safetensors y un repositorio de 5,5 GB. Al mantener la arquitectura original de Qwen3.5, el modelo se carga con Transformers estándar sin código personalizado y es compatible con vLLM sin plugins adicionales.

Su relevancia actual radica en que ofrece comprensión de regiones (VQA regional, captioning regional, detección de cambios y evaluación de alucinaciones localizadas) en un tamano de 2B, con licencia Apache 2.0, lo que facilita su despliegue en entornos con recursos limitados frente a alternativas de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal nativo Qwen3.5-2B (`Qwen3_5ForConditionalGeneration`), destilado de GAR-v2 |
| Parametros totales | 2.721.801.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo oficial usa bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura nativa Qwen3.5-2B sin modificaciones, es decir, un transformer multimodal con torre visual y modelo de lenguaje integrados bajo la clase `Qwen3_5ForConditionalGeneration`. Sobre esta base, el entrenamiento consiste en una destilacion on-policy de dos etapas con dos profesores (dual-teacher OPD) a partir del modelo GAR-v2, cuyo objetivo es transferir las capacidades de comprension regional del profesor a un alumno compacto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La innovacion tecnica destacable es el esquema de destilacion on-policy con doble profesor aplicado a tareas de region understanding, que permite que un modelo de 2B conserve gran parte del rendimiento del profesor en benchmarks regionales, con una perdida limitada en capacidades generales (segun la model card, -1,7 puntos en el promedio de 11 benchmarks generales).

## Capacidades

- Generacion de texto e image-text-to-text conversacional.
- Comprension de regiones a partir de coordenadas de bounding box: VQA regional (GAR-VQA) y captioning regional detallado (GAR-Cap).
- Deteccion de cambios localizados (DLC-Bench) y evaluacion de alucinaciones localizadas (ParaDLC).
- Razonamiento regional en tareas tipo Ferret-Bench y MDVP.
- Soporte de modo thinking desactivable (`enable_thinking=False`), compatible con vLLM nativo.
- Integracion con Transformers estandar y con la CLI de inferencia incluida (`inference/lite_inference.py`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Anotacion asistida de datasets visuales: dado un bounding box, el modelo genera descripciones detalladas de la region (modo `detailed_caption`), lo que permite preetiquetar imagenes para entrenamiento de detectores y modelos de vision.
- Auditoria de accesibilidad en interfaces: analizar regiones concretas de capturas de pantalla (botones, etiquetas, iconos) y responder preguntas sobre su contenido para validar el cumplimiento de guias de accesibilidad.
- Control de calidad en documentos escaneados: consultar regiones especificas (sellos, firmas, tablas) y verificar su contenido sin procesar la imagen completa, reduciendo el coste computacional.
- Monitorizacion de cambios en imagenes satelitales o industriales: usar DLC-Bench como referencia para detectar cambios localizados entre dos capturas de la misma region.
- Deteccion de alucinaciones en pipelines multimodales: emplear las capacidades evaluadas en ParaDLC para comprobar si las afirmaciones del modelo sobre una region concreta estan respaldadas por la imagen.
- Asistencia en inspeccion visual de producto: preguntas regionales sobre defectos o etiquetas en fotografias de fabricacion, con despliegue en vLLM para atender peticiones concurrentes.
- Prototipado rapido en entornos con GPU de consumo: al ser un modelo de 2B en bfloat16, cabe en GPUs de gama alta de consumo y permite iterar sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Benchmark | GAR-Lite-2B |
|---|---|
| GAR-VQA | 67,7 |
| GAR-Cap | 70,6 |
| DLC-Bench | 61,7 |
| ParaDLC | 58,5 |
| Ferret-Bench | 42,5 |
| MDVP Macro | 110,1 |
| 11-General Avg. (Δ Base) | 73,0 (−1,7) |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 5,5 GB solo para pesos, mas memoria para activaciones y cache KV; en la practica se recomienda reservar entre 8 y 12 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues concurrentes; RTX 4090 y RTX 3090 para inferencia individual en bfloat16.
- GPU de consumo: cabe en GPUs con 12 GB o mas de VRAM en bfloat16; en cuantizaciones de 8 o 4 bits (no documentadas oficialmente) cabria en GPUs de 8 GB.
- Opciones de despliegue: Transformers estandar (`AutoModelForImageTextToText`), vLLM nativo sin plugin (`enable_thinking=False`) y la CLI incluida `inference/lite_inference.py`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo comparte arquitectura con Qwen3.5-2B, del que es un destilado especializado; la model card no incluye comparaciones con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GAR-Lite-2B | 2.721.801.024 | no disponible | Region understanding multimodal | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | no disponible | no disponible | Multimodal generalista | no disponible | no disponible |
| GAR-v2 (profesor) | no disponible | no disponible | Region understanding multimodal | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es un destilado de 2B: la model card reporta una perdida de 1,7 puntos en el promedio de 11 benchmarks generales respecto a la base, por lo que las capacidades generales pueden degradarse ligeramente.
- Riesgo de alucinacion en descripciones regionales: el propio benchmark ParaDLC evalua este fenomeno, lo que indica que el modelo puede generar afirmaciones no respaldadas por la imagen.
- No se documentan sesgos conocidos, cobertura idiomatica ni longitud de contexto; conviene validar el comportamiento en el dominio de produccion antes de desplegarlo.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento ni sobre el modelo profesor.
- No se documentan cuantizaciones oficiales; el uso de GGUF o formatos de 4 bits requeriria conversion y validacion propias.
- La fecha de creacion del repositorio (2026) y el identificador arXiv deben verificarse en la fuente original antes de citarlos en publicaciones.

## Enlaces

- Hugging Face: https://huggingface.co/laolida-w/GAR-Lite-2B
- Pagina del proyecto: https://msalab-pku.github.io/projects/Grasp-Any-Region-v2/
- Paper: https://arxiv.org/abs/2612.03255
- Coleccion: https://huggingface.co/collections/laolida-w/grasp-any-region-v2-6b002a71be1352a0fb2ccbd4
