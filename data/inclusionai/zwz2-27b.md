# inclusionAI/ZwZ2-27B

## Resumen

ZwZ2-27B es un modelo vision-language desarrollado por inclusionAI, construido mediante fine-tuning del modelo base Qwen3.6-27B. Forma parte de la familia Zooming-without-Zooming-v2 (ZwZ2), cuyo objetivo es que el modelo aprenda a conectar evidencia visual entre distintas regiones de una imagen mediante comparacion, agregacion, emparejamiento y razonamiento en multiples pasos, sin necesidad de usar herramientas de zoom en tiempo de inferencia. El entrenamiento se realiza con imagenes completas, de modo que en produccion no se requieren pipelines externos de recorte o ampliacion.

El modelo resuelve el problema del razonamiento visual de grano fino y multi-region: en lugar de depender de herramientas de zoom iterativas, aprende a integrar evidencia distribuida espacialmente en una sola pasada. Segun la model card, mejora a su modelo base en los 25 benchmarks evaluados en seis dominios, elevando la precision global de 55,52 a 60,51 (+4,99 puntos). Es relevante porque demuestra que el razonamiento visual multi-region puede internalizarse mediante RL (GRPO) sin una etapa adicional de supervised fine-tuning.

El modelo tiene 27.356.728.560 parametros (aproximadamente 27,4 mil millones), se distribuye en formato safetensors con un repositorio de 54,7 GB y se usa a traves de la clase `Qwen3_5ForConditionalGeneration` de transformers. La familia ZwZ2 incluye tambien variantes de 4B y 9B sobre Qwen3.5-4B y Qwen3.5-9B respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (clase `Qwen3_5ForConditionalGeneration`), basado en Qwen3.6-27B |
| Parametros totales | 27.356.728.560 (~27,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el resto no se especifica) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible (la model card remite a la licencia de los pesos y a la del backbone) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 54,7 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers (requiere transformers==5.13.1) |
| Modelo base | Qwen/Qwen3.6-27B |
| Dataset de entrenamiento | inclusionAI/ZwZ2-RL-VQA |
| Descargas / likes | 1539 / 16 |

## Arquitectura y entrenamiento

ZwZ2-27B es un transformer multimodal que procesa pares imagen-texto y genera texto, usando la implementacion `Qwen3_5ForConditionalGeneration` con `AutoProcessor`. El modelo base es Qwen3.6-27B, sobre el que se aplica un fine-tuning de razonamiento visual. La innovacion central es el metodo EvidenceConnect: se construyen preguntas verificadas multi-region a partir de imagenes SA-1B agrupando entre 3 y 7 regiones relacionadas y generando preguntas con vistas ampliadas privilegiadas (privileged zoomed views). Las respuestas se validan mediante acuerdo entre modelos (cross-model agreement) y pruebas de eliminacion de region (drop-one region tests), y luego se convierten en tareas de cuatro opciones.

El entrenamiento se realiza con GRPO (Group Relative Policy Optimization), sin una etapa adicional de supervised fine-tuning. Los tres tamanos de la familia usan aproximadamente 20K ejemplos de entrenamiento. La politica ve imagenes completas con contornos de region coloreados, mientras que los recortes privilegiados se emplean solo para construir los datos. En inferencia no se requiere ninguna herramienta de zoom: el modelo integra la evidencia multi-region directamente sobre la imagen completa.

## Capacidades

- Razonamiento visual multi-paso: comparacion, agregacion, emparejamiento y conexion de evidencia entre regiones de una imagen.
- Percepcion visual de grano fino (fine-grained perception).
- Razonamiento espacial sobre relaciones entre objetos y regiones.
- Comprension de contexto largo multimodal (evaluado en MMLongBench con tareas V-RAG, Image MM-NIAH y VH-Multi).
- Capacidades de agente multimodal (multimodal agents), segun los dominios evaluados.
- Razonamiento visual general (general visual reasoning).
- Modo thinking y non-thinking: la plantilla de chat permite `enable_thinking`; el ejemplo de la model card usa modo non-thinking.
- Generacion de texto descriptivo de imagenes (image captioning / descripcion).
- Formato de respuesta estructurado: la plantilla solicita la respuesta final dentro de etiquetas answer.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.

## Casos de uso

- Analisis de imagenes medicas o tecnicas con multiples regiones de interes: el modelo puede relacionar hallazgos distribuidos en distintas zonas de una radiografia o una captura de pantalla compleja, comparando y agregando evidencia entre regiones sin necesidad de recortes manuales.
- Inspeccion visual de calidad en manufactura: a partir de una imagen completa de una pieza, el modelo localiza y relaciona defectos en varias regiones (por ejemplo, comparar el estado de varios componentes) y emite una evaluacion agregada.
- Razonamiento espacial en robotica o navegacion asistida: interpretacion de escenas con relaciones espaciales entre objetos para responder preguntas del tipo "que hay a la izquierda de X respecto a Y", apoyandose en su entrenamiento en razonamiento espacial.
- Document understanding y VQA sobre documentos largos: uso en tareas de V-RAG e Image MM-NIAH, respondiendo preguntas que requieren localizar informacion visual en documentos extensos con contexto largo.
- Agentes multimodales: integracion como modulo de percepcion en pipelines de agentes que necesitan razonar sobre capturas de pantalla o imagenes de entorno y producir respuestas justificadas en formato estructurado (etiquetas answer).
- Descripcion y analisis de imagenes en ingles para catalogacion o accesibilidad: generacion de descripciones detalladas que conectan elementos de la imagen, util para etiquetado automatico o alt-text en entornos angloparlantes.
- Evaluacion comparativa de modelos visuales en investigacion: uso como referencia open source de 27B con resultados publicados en 25 benchmarks para experimentos de razonamiento visual.

## Benchmarks y rendimiento

Segun la model card, el modelo mejora a su base en los 25 benchmarks evaluados en seis dominios, con una precision global que pasa de 55,52 a 60,51 (+4,99 puntos). Los resultados detallados se presentan en figuras (`assets/zwz2_27b_results.png`) y en la Tabla 1 del paper (arXiv:2610.37037); no se incluyen cifras numericas por benchmark en el texto disponible.

| Metrica | Base (Qwen3.6-27B) | ZwZ2-27B | Delta |
|---|---|---|---|
| Precision global (25 benchmarks, 6 dominios) | 55,52 | 60,51 | +4,99 |

Notas: MMLongBench* usa el nucleo visual (V-RAG, Image MM-NIAH y VH-Multi), compuesto por 25 tareas no-Counting. Las puntuaciones son exactitud (%). Las referencias a GPT, GLM y DeepSeek en el paper corresponden a GPT-5.6-Luna, GLM-5.3-Flash y DeepSeek-V4.1-Flash respectivamente. No se dispone de cifras desglosadas por benchmark en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 27,4B parametros, en bfloat16 los pesos ocupan aproximadamente 54,7 GB, por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) o varias GPUs con `device_map="auto"`.
- Cuantizacion: la model card no publica versiones cuantizadas; no se confirma soporte GGUF/AWQ/GPTQ en la informacion disponible.
- GPU recomendadas: A100 80GB o H100 80GB para bfloat16 con una sola GPU; configuraciones multi-GPU para menor VRAM por dispositivo.
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) en bfloat16 sin cuantizacion, y no se documenta una ruta de cuantizacion oficial.
- Opciones de despliegue: transformers (version 5.13.1) con `accelerate` y `device_map="auto"`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZwZ2-27B | ~27,4B | no disponible | 60,51 de precision global en 25 benchmarks | no disponible | Hugging Face (inclusionAI) |
| ZwZ2-9B | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face (inclusionAI) |
| ZwZ2-4B | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face (inclusionAI) |
| Qwen3.6-27B (base) | ~27,4B (base) | no disponible | 55,52 de precision global en 25 benchmarks | no disponible | Hugging Face (Qwen) |

La model card indica que el modelo supera a su base en todos los benchmarks evaluados. No se dispone de comparaciones numericas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion de detalles visuales: el modelo puede inventar elementos no presentes en la imagen.
- Errores de lectura de texto (OCR) y de conteo.
- Errores espaciales en la interpretacion de relaciones entre objetos.
- El rendimiento depende de la resolucion de imagen, la longitud de contexto y el formato del prompt.
- Idioma: solo se declara soporte de ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia: no disponible de forma explicita; la model card remite a la licencia de los pesos y a la del backbone, por lo que debe verificarse antes de uso comercial.
- Requiere transformers 5.13.1 y una plantilla de chat especifica (`chat_template.jinja`) que impone el formato de respuesta con etiquetas answer; un mensaje de sistema personalizado sustituye la instruccion por defecto.
- No se documentan versiones cuantizadas oficiales ni soporte de tool calling.
- El metodo de entrenamiento usa vistas privilegiadas solo para construir datos; en inferencia el modelo ve imagenes completas con contornos de region, lo que puede introducir dependencia del formato de anotacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/ZwZ2-27B
- Paper (ZwZ2): https://arxiv.org/pdf/2610.37037
- Version HTML del paper: https://arxiv.org/html/2610.37037v1
- Proyecto en GitHub: https://github.com/inclusionAI/Zooming-without-Zooming-v2
- Coleccion en Hugging Face: https://huggingface.co/collections/inclusionAI/zooming-without-zooming-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/inclusionAI/ZwZ2-RL-VQA
- ZwZ2-4B: https://huggingface.co/inclusionAI/ZwZ2-4B
- ZwZ2-9B: https://huggingface.co/inclusionAI/ZwZ2-9B
- Paper primera generacion ZwZ: https://huggingface.co/papers/2602.11858
- Coleccion primera generacion: https://huggingface.co/collections/inclusionAI/zooming-without-zooming
- Codigo primera generacion: https://github.com/inclusionAI/Zooming-without-Zooming
