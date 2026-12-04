# inclusionAI/ZwZ2-9B

## Resumen

ZwZ2-9B es un modelo de lenguaje y vision (image-text-to-text) desarrollado por inclusionAI, construido mediante ajuste fino del modelo base Qwen3.5-9B. Forma parte de la familia Zooming-without-Zooming-v2 (ZwZ2), cuyo objetivo es que el modelo aprenda a conectar evidencia visual entre distintas regiones de una imagen mediante comparacion, agregacion, emparejamiento y razonamiento en varios pasos. La innovacion clave es que el entrenamiento se realiza con imagenes completas, de modo que en inferencia no se requieren herramientas de zoom ni recortes adicionales.

El modelo cuenta con 9.409.813.744 parametros y se distribuye en formato safetensors con un repositorio de 18,8 GB. Esta disponible en tres tamanos dentro de la familia (4B, 9B y 27B) y se entrena exclusivamente con aprendizaje por refuerzo (GRPO) sobre el dataset ZwZ2-RL-VQA, sin una etapa previa de ajuste supervisado. Segun la model card, mejora a su modelo base en los 25 benchmarks evaluados, elevando la precision global del 51,63 al 56,59 (+4,96 puntos).

Su relevancia actual radica en que aborda el razonamiento visual de grano fino y la percepcion multimodal generalizable sin depender de mecanismos externos de zoom, lo que simplifica el despliegue en produccion. El modelo esta orientado principalmente al idioma ingles y su licencia no aparece especificada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration), vision-language |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ZwZ2-9B se basa en la arquitectura Qwen3.5-9B, un transformer multimodal que procesa entradas de imagen y texto y genera texto. La clase de inferencia es `Qwen3_5ForConditionalGeneration`, comun a los tres tamanos de la familia, incluido el modelo basado en Qwen3.6-27B. El modelo incorpora un procesador (`AutoProcessor`) y una plantilla de chat propia (`chat_template.jinja`) que solicita la respuesta final dentro de etiquetas answer, con soporte de modo thinking y no-thinking.

El entrenamiento se apoya en el pipeline EvidenceConnect, que construye preguntas verificadas multi-region a partir de imagenes de SA-1B. El proceso agrupa entre 3 y 7 regiones relacionadas, genera preguntas usando vistas ampliadas privilegiadas, verifica las respuestas mediante acuerdo entre modelos y pruebas de eliminacion de regiones (drop-one region), y convierte las preguntas verificadas en tareas de cuatro opciones. El ajuste se realiza con GRPO sin etapa adicional de ajuste supervisado, usando aproximadamente 20.000 ejemplos de entrenamiento por cada tamano de modelo. La politica ve imagenes completas con contornos de region coloreados; los recortes privilegiados solo se emplean para construir los datos.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes y prompts de texto.
- Razonamiento visual multi-paso: comparacion, agregacion, emparejamiento y conexion de evidencia entre regiones de una imagen.
- Percepcion de grano fino y razonamiento espacial.
- Comprension de contexto largo multimodal (evaluado en MMLongBench, incluyendo V-RAG, Image MM-NIAH y VH-Multi).
- Funcionamiento como agente multimodal en tareas de varios pasos.
- Razonamiento visual general y respuesta a preguntas visuales (VQA) en formato de opcion multiple.
- Modo thinking y modo no-thinking configurables mediante la plantilla de chat.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Analisis de documentos e imagenes tecnicas: el modelo puede comparar y relacionar regiones de un plano, diagrama o captura para responder preguntas concretas, sin necesidad de recortes ni herramientas de zoom externas.
- Inspeccion visual de calidad: en entornos industriales o de fabricacion, se puede usar para detectar discrepancias entre regiones de una imagen (por ejemplo, comparar etiquetas, componentes o patrones) aprovechando su capacidad de emparejamiento y agregacion de evidencia.
- Asistencia en diagnostico por imagen: como apoyo a la revision de imagenes medicas o tecnicas donde se requiere razonamiento espacial y comparacion entre zonas, siempre con supervision humana.
- Agentes multimodales: integrado en pipelines de agentes que necesitan interpretar imagenes y razonar en varios pasos sobre la evidencia visual antes de emitir una respuesta o accion.
- Respuesta a preguntas visuales en catalogo o inventario: identificar y comparar productos, ubicaciones o elementos dentro de una imagen completa, adecuado por su entrenamiento en tareas de opcion multiple sobre regiones.
- Analisis de imagenes de satelite o aereas: el modelo se entreno con imagenes de SA-1B, por lo que es adecuado para tareas de percepcion sobre escenas complejas con multiples regiones de interes.
- Evaluacion de contenido visual en moderacion o verificacion: comparar regiones de una imagen para detectar incoherencias o elementos fuera de lugar, apoyandose en el razonamiento multi-region.

## Benchmarks y rendimiento

Segun la model card, el modelo se evaluo en 25 benchmarks distribuidos en seis dominios, mejorando en todos ellos respecto a su modelo base. La precision global paso de 51,63 a 56,59 (+4,96 puntos). Los resultados completos se presentan en las figuras del repositorio (`assets/zwz2_9b_results.png`) y en la Tabla 1 del paper. En la informacion proporcionada no se incluyen los valores numericos desglosados por benchmark, por lo que no se reproducen cifras concretas por prueba.

| Metrica | Base (Qwen3.5-9B) | ZwZ2-9B | Diferencia |
|---|---|---|---|
| Precision global (25 benchmarks, 6 dominios) | 51,63 | 56,59 | +4,96 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 19 GB solo para los pesos (9,41 mil millones de parametros), mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para comodidad.
- GPU recomendadas: A100 (40/80 GB), H100, o GPUs consumer de gama alta con 24 GB o mas (por ejemplo, RTX 4090) para bfloat16.
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas en bfloat16; con cuantizacion de 8 o 4 bits cabria en GPUs de 12-16 GB, aunque los tipos de cuantizacion no estan documentados en la informacion disponible.
- Opciones de despliegue: transformers 5.13.1 con accelerate y device_map="auto"; no se confirman integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZwZ2-9B | 9,41 B | no disponible | Vision-language con razonamiento multi-region (GRPO) | no disponible | Hugging Face (inclusionAI) |
| ZwZ2-4B | no disponible | no disponible | Misma familia, base Qwen3.5-4B | no disponible | Hugging Face (inclusionAI) |
| ZwZ2-27B | no disponible | no disponible | Misma familia, base Qwen3.6-27B | no disponible | Hugging Face (inclusionAI) |
| Qwen3.5-9B (base) | 9 B (aprox.) | no disponible | Vision-language general | no disponible | Hugging Face (Qwen) |

La comparativa con modelos de otros desarrolladores de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puede alucinar detalles visuales y generar descripciones o respuestas no sustentadas en la imagen.
- Puede leer mal texto presente en las imagenes (OCR imperfecto).
- Comete errores de conteo y de razonamiento espacial.
- El rendimiento depende de la resolucion de la imagen, la longitud del contexto y el formato del prompt.
- El soporte de idiomas se limita al ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- La licencia no esta especificada en la informacion disponible; es necesario consultar la licencia de los pesos liberados y la licencia del modelo base (Qwen3.5-9B) antes de un uso comercial.
- Requiere transformers 5.13.1 y el uso de la plantilla de chat publicada; un mensaje de sistema personalizado sustituye la instruccion por defecto de responder dentro de etiquetas answer.
- No se documentan tipos de cuantizacion ni soporte en motores de inferencia de alto rendimiento, lo que puede limitar el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/ZwZ2-9B
- Paper (ZwZ2): https://arxiv.org/pdf/2610.37037
- Version HTML del paper: https://arxiv.org/html/2610.37037v1
- Repositorio del proyecto: https://github.com/inclusionAI/Zooming-without-Zooming-v2
- Coleccion en Hugging Face: https://huggingface.co/collections/inclusionAI/zooming-without-zooming-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/inclusionAI/ZwZ2-RL-VQA
- Modelo ZwZ2-4B: https://huggingface.co/inclusionAI/ZwZ2-4B
- Modelo ZwZ2-27B: https://huggingface.co/inclusionAI/ZwZ2-27B
- Paper de primera generacion (ZwZ): https://huggingface.co/papers/2602.11858
- Coleccion de primera generacion: https://huggingface.co/collections/inclusionAI/zooming-without-zooming
- Codigo de primera generacion: https://github.com/inclusionAI/Zooming-without-Zooming
