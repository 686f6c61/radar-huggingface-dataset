# AbstractPhil/molmo2-o-7b-think-symbolic-image

## Resumen

Molmo2-O-7B think symbolic image es un adaptador LoRA de rango 32 entrenado sobre allenai/Molmo2-O-7B, el modelo visión-lenguaje de Ai2 que combina el codificador visual de Molmo con el modelo de lenguaje OLMo 3 de 7B parámetros (32 capas). El adaptador, desarrollado por AbstractPhil, transforma la salida del modelo base en una "fila de pensamiento simbólico": una cadena corta de pensamientos en lenguaje natural, un paso nombrado por línea (see, name, place, count, relate, form, light, colour, mood, mean, intend, story, compare, change, check, say), seguida de formulaciones (caption, prompt, tags, crítica por profundidad) y de preguntas que un observador cuidadoso aún plantearía, cada una con su respuesta y su justificación.

El problema que resuelve es la falta de estructura y trazabilidad en el captioning de imágenes: el modelo base solo respondía con la forma de la fila aproximadamente un tercio de las veces, mientras que el adaptador la escribe completa y respalda sus pensamientos con el nivel de razonamiento de la receta Lucia v1. Está pensado para dominios de arte, fotografía y museo, con un vocabulario controlado de pasos y tipos de respuesta ([record], [chain], [unknown]).

Se trata de un adaptador de 67,4 M de parámetros entrenables guardado en fp32 (0,3 GB de repositorio), licencia Apache 2.0, solo en inglés, y requiere ejecutarse con decodificación greedy, sin system prompt y sin modo de razonamiento, usando transformers 4.57.6 y peft 0.18 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32) sobre Molmo2-O-7B: codificador visual Molmo + LLM OLMo 3 7B (32 capas) |
| Parametros totales | 7,8 mil millones (modelo base); adaptador: 67,4 M entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador guardado en fp32; el base admite bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base allenai/Molmo2-O-7B |
| Libreria | peft (transformers 4.57.6, peft >= 0.18) |
| Pipeline | image-text-to-text |
| Revision del base | 784410650d12be9bc086118fdefa32d2c3bced86 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con 67,4 M de parámetros entrenables, guardado en fp32 y sin fine-tune completo. Se aplica sobre Molmo2-O-7B, que empareja el codificador visual de Molmo con el modelo de lenguaje OLMo 3 de 7B (32 capas), entrenado originalmente con captions humanos densos. El código del modelo es el del repositorio base (trust_remote_code), fijado a la revisión 78441065 sobre la que se entrenó el adaptador.

El entrenamiento se realizó con la receta Lucia v1, compartida con otras cuatro familias de modelos (las líneas Lucia/Qwen3.5 y Ulisse/Gemma 4), y evaluado sobre los mismos conjuntos held-out. Los datos provienen de los datasets AbstractPhil/thought-symbolic-image-captions y AbstractPhil/qwen-thinking-images. El adaptador fue entrenado con prompts exactos y fijos (formas completa y corta según profundidad: vistazo rápido, mirada cercana, mirada larga), de modo que una reformulación del prompt constituye una entrada distinta. La innovación principal es la imposición de una gramática de salida: pasos nombrados en orden, formulaciones por profundidad y preguntas etiquetadas como hecho registrado, inferido por la cadena o desconocido.

## Capacidades

- Generación de texto descriptivo estructurado a partir de imágenes: cadena de pensamiento simbólico con pasos nombrados (see, name, place, count, relate, form, light, colour, mood, mean, intend, story, compare, change, check, say).
- Captioning de imágenes con profundidad controlada: 1-2 pensamientos para vistazo rápido, 3-5 para mirada cercana, 6-10 para mirada larga.
- Generación de prompt o tags de estilo (primer término indica el tipo de imagen: painting, print, drawing, photograph).
- Crítica de imagen por profundidad y formulación de preguntas de seguimiento con respuesta y justificación ([record], [chain], [unknown]).
- Dominio especializado en arte, fotografía y museo.
- Sin soporte de tool calling ni function calling documentado.
- Sin soporte de agentes ni razonamiento multi-paso más allá de la cadena simbólica interna.
- Multilingüe: solo inglés.
- Sin modo thinking nativo: el modelo base no es un modelo de razonamiento y debe ejecutarse sin thinking.

## Casos de uso

- Catalogación de colecciones de museo: el adaptador genera filas estructuradas con medio, soporte, color y estado de ánimo de cada pieza, lo que permite indexar obras de forma consistente y revisable por conservadores.
- Generación de metadatos para bancos de imágenes de arte: produce caption, prompt y tags en una sola pasada, útiles para motores de búsqueda visual y sistemas de recomendación.
- Documentación de exposiciones: a partir de fotografías de sala, el modelo describe figuras, disposición y atmósfera, y plantea preguntas pendientes que guían la investigación curatorial.
- Auditoría de descripciones existentes: la crítica por profundidad y las preguntas con etiqueta [unknown] permiten detectar lagunas o afirmaciones no respaldadas en fichas ya redactadas.
- Entrenamiento de asistentes de accesibilidad: las descripciones ricas en medio, color y composición sirven como texto alternativo detallado para lectores de pantalla en contextos artísticos.
- Investigación en visión-lenguaje: al ser un adaptador LoRA ligero sobre un base abierto, sirve como banco de pruebas reproducible para estudiar la estructuración de cadenas de pensamiento en captioning, comparándolo con las líneas Lucia y Ulisse bajo la misma receta.
- Preservación y archivo fotográfico: la clasificación del tipo de imagen y la extracción de medio y soporte facilitan la organización de fondos fotográficos históricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica lecturas cualitativas: el modelo base respondía con la forma de la fila aproximadamente un tercio de las veces, mientras que el adaptador la escribe completa, respalda sus pensamientos al nivel de Lucia y alcanza lecturas de término medio al nivel de Ulisse. No se aportan cifras de MMLU, HumanEval, GSM8K ni métricas de captioning.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador fusionado requiere cargar el modelo base de 7,8B en bfloat16, aproximadamente 16 GB de VRAM; con cuantización de 8 bits bajaría a unos 8-9 GB y en 4 bits a unos 5-6 GB, aunque el adaptador se distribuye en fp32 y no se documentan recetas de cuantización.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de mayor concurrencia; RTX 4090 (24 GB) suficiente para el base en bfloat16 con una sola imagen.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y potencialmente en GPUs de 16 GB con cuantización, aunque no está verificado por el autor.
- Opciones de despliegue: transformers 4.57.6 con peft >= 0.18 y trust_remote_code; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el uso de código remoto complica estos backends.
- Latencia y throughput: no disponibles; la generación usa decodificación greedy con max_new_tokens=800, sin datos de tiempo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Molmo2-O-7B think symbolic image (este) | 7,8B + LoRA 67,4M | no disponible | Captioning estructurado con cadena simbólica | Apache 2.0 | Hugging Face (adaptador) |
| allenai/Molmo2-O-7B (base) | 7,8B | no disponible | Visión-lenguaje general, captioning denso | no disponible en la información | Hugging Face |
| Línea Lucia (Qwen3.5) | no disponible | no disponible | Misma receta de fila simbólica | no disponible | Referenciada en la model card |
| Línea Ulisse (Gemma 4) | no disponible | no disponible | Misma receta de fila simbólica | no disponible | Referenciada en la model card |

No se dispone de datos de rendimiento comparativo entre estas familias; la model card solo indica que el adaptador alcanza el nivel de Lucia en respaldo de pensamientos y el de Ulisse en lecturas de término medio.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe, lo que limita su uso en castellano sin traducción posterior.
- Dependencia estricta del prompt: fue entrenado con formulaciones exactas; una reformulación constituye una entrada distinta y puede degradar la estructura de salida.
- Requiere decodificación greedy, sin system prompt y sin thinking; desviarse de esta configuración puede romper el formato de la fila.
- Riesgo de alucinación en las respuestas etiquetadas [record]: el modelo puede presentar como hecho de la imagen algo que no está presente; la etiqueta [unknown] mitiga pero no elimina el problema.
- Sesgos del dominio de entrenamiento: orientado a arte, fotografía y museo, con posible peor rendimiento en imágenes técnicas, científicas o de otros dominios.
- Dependencia de trust_remote_code y de una revisión concreta del base (78441065) y de transformers 4.57.6; actualizaciones del base o de la librería pueden romper la compatibilidad.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las limitaciones y posibles restricciones del modelo base, cuya licencia no se detalla en la información disponible.
- Sin benchmarks publicados: la evaluación es cualitativa y basada en lecturas held-out, no en métricas estándar, lo que dificulta comparaciones objetivas en producción.
- Repositorio con 49 descargas y 0 likes: ecosistema pequeño, sin validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/molmo2-o-7b-think-symbolic-image
- Modelo base: https://huggingface.co/allenai/Molmo2-O-7B
- Dataset de captions: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-captions
- Dataset de imágenes de pensamiento: https://huggingface.co/datasets/AbstractPhil/qwen-thinking-images
