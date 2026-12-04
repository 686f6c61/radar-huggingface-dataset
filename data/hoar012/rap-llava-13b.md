# Hoar012/RAP-LLaVA-13b

## Resumen

RAP-LLaVA-13b es un modelo multimodal (visión-lenguaje) desarrollado por Hoar012 como parte del trabajo de investigación "RAP: Retrieval-Augmented Personalization for Multimodal Large Language Models" (arXiv:2410.13360). Se construye sobre la arquitectura LLaVA (llava_llama) con un backbone de 13.350.839.296 parámetros, y su innovación principal es la incorporación de un mecanismo de personalización mediante recuperación aumentada (retrieval-augmented): el modelo detecta conceptos en la imagen de entrada, recupera imágenes de referencia de una base de datos personal y las inyecta como contexto visual adicional para condicionar la respuesta.

El modelo resuelve el problema de la personalización en asistentes multimodales: en lugar de depender únicamente del conocimiento paramétrico, RAP-LLaVA permite reconocer objetos, personas o conceptos específicos del usuario a partir de un banco de imágenes propio. Esto es relevante para aplicaciones donde el modelo debe identificar entidades particulares (mascotas, productos, rostros de un entorno doméstico) que no aparecen en los datos de entrenamiento genéricos.

La ficha técnica disponible es limitada: la model card es escasa y no documenta explícitamente la longitud de contexto, la composición del dataset de entrenamiento ni resultados de benchmarks. El repositorio ocupa 26,7 GB y los pesos están en formato safetensors bajo licencia Apache 2.0, con soporte declarado únicamente para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LLaVA (llava_llama), transformer multimodal visión-lenguaje |
| Parámetros totales | 13.350.839.296 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el código de inferencia referencia carga en 8-bit y 4-bit vía `load_8bit`/`load_4bit`) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

RAP-LLaVA-13b sigue la arquitectura LLaVA estándar: un codificador visual (image encoder) conectado mediante un proyector a un modelo de lenguaje LLaMA de 13B parámetros. Sobre esta base, el trabajo RAP añade un pipeline de personalización en inferencia compuesto por un detector de objetos (clase `Detector`, con capacidad de fijar clases mediante `set_classes`) y un recuperador basado en CLIP (`ClipRetriever`) que indexa una base de datos de imágenes personales y recupera las más relevantes para la consulta del usuario. Las imágenes recuperadas se concatenan como tokens visuales adicionales junto con metadatos textuales inyectados en el prompt.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El artículo asociado (arXiv:2410.13360) es la fuente primaria para esos detalles, pero no se incluye información extractada del mismo en los datos disponibles. La innovación técnica destacable es, por tanto, el mecanismo de retrieval-augmented personalization en tiempo de inferencia, no cambios arquitectónicos en el transformer subyacente.

## Capacidades

- Generación de texto condicionada por imagen (visual question answering, descripción de imágenes, diálogo multimodal multi-turno).
- Personalización mediante recuperación: reconocimiento de conceptos, objetos o entidades específicas a partir de una base de datos de imágenes del usuario.
- Detección de objetos y recorte automático de regiones de interés para alimentar el recuperador.
- Recuperación semántica de imágenes de referencia mediante embeddings CLIP.
- Razonamiento multimodal de un solo turno y conversación multi-turno (el código de ejemplo mantiene historial de conversación).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales: modo de personalización con inyección de contexto recuperado; no se documenta thinking mode, visión de vídeo, audio ni otras modalidades.

## Casos de uso

- Asistente doméstico personalizado: el modelo puede identificar mascotas, familiares u objetos del hogar a partir de una base de imágenes propia, usando el detector para localizar el objeto en la foto y el retriever para traer referencias visuales que condicionen la respuesta.
- Catalogación y búsqueda de productos: en un comercio con un catálogo de imágenes propio, el modelo puede responder preguntas sobre un producto concreto de la foto ("¿este modelo está en stock?") recuperando las fichas visuales correspondientes del catálogo.
- Accesibilidad visual personalizada: descripción de escenas para usuarios con discapacidad visual que necesitan reconocer entidades concretas de su entorno (su coche, su perro, su oficina) en lugar de descripciones genéricas.
- Asistencia en inventario o mantenimiento industrial: identificación de componentes específicos de una planta a partir de un banco de imágenes de referencia, con el detector localizando la pieza y el retriever aportando ejemplos visuales de la misma.
- Moderación y verificación de identidad visual en entornos controlados: comparación de una imagen de entrada contra un conjunto de referencias autorizadas, usando la recuperación para fundamentar la decisión con ejemplos visuales.
- Investigación en personalización multimodal: base para experimentos académicos sobre retrieval-augmented generation aplicado a visión, al permitir sustituir la base de datos de imágenes sin reentrenar el modelo.
- Prototipado de asistentes conversacionales con contexto visual: el código de ejemplo permite mantener diálogo multi-turno con una imagen inicial y preguntas de seguimiento, útil para demos y validación de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 26-27 GB (coherente con los 13,35B parámetros y el tamaño del repo de 26,7 GB), por lo que no cabe en GPUs de consumo de 24 GB en precisión completa.
- Cuantización 8-bit: en torno a 14-15 GB de VRAM, viable en una RTX 4090 (24 GB) o A6000.
- Cuantización 4-bit: en torno a 8-9 GB de VRAM, viable en RTX 3090/4090 e incluso en GPUs de 12 GB con margen ajustado.
- GPUs recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar; RTX 4090 o A6000 para 8-bit; RTX 3090/4080 para 4-bit.
- Opciones de despliegue: el código oficial usa la librería `llava` con `load_pretrained_model` y soporta `load_8bit`/`load_4bit`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible; al ser un modelo LLaVA con pesos safetensors, la integración con vLLM requeriría verificación adicional.
- Latencia y throughput: no disponibles.
- Requisito adicional: el pipeline de personalización necesita ejecutar simultáneamente un detector de objetos y un índice CLIP, lo que añade consumo de VRAM y latencia no cuantificados en la documentación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Personalización por retrieval |
|---|---|---|---|---|---|
| RAP-LLaVA-13b | 13,35B | no disponible | visión + texto | Apache 2.0 | Sí (detector + CLIP retriever) |
| LLaVA-1.5-13b | 13B | 4K tokens (referencia de la familia LLaVA-1.5) | visión + texto | LLaMA 2 (uso comercial con restricciones) | No |
| LLaVA-NeXT-13b | 13B | mayor que LLaVA-1.5 (no confirmado en esta ficha) | visión + texto | LLaMA 2 | No |
| Qwen2-VL-7B | 7B | 32K tokens (referencia pública de Qwen2-VL) | visión + texto | Apache 2.0 | No |

Nota: los datos de los modelos comparativos provienen de conocimiento general de la familia y no de la información proporcionada en esta búsqueda; verificar en sus respectivas model cards antes de usarlos en producción. La principal ventaja diferencial de RAP-LLaVA-13b es el pipeline de personalización, no un rendimiento superior en benchmarks genéricos, que no se han publicado aquí.

## Limitaciones y advertencias

- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado ni evaluado.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar despliegues con conversaciones o imágenes múltiples largas.
- Benchmarks: ausencia total de resultados publicados en la información disponible, lo que dificulta comparar su calidad frente a alternativas.
- Dependencia del pipeline externo: la personalización requiere detector, índice CLIP y base de datos de imágenes; un fallo en el detector o un índice mal construido degrada directamente las respuestas.
- Alucinación: como todo modelo de lenguaje multimodal, puede generar descripciones plausibles pero incorrectas, especialmente si el retriever devuelve imágenes poco relevantes.
- Sesgos: no documentados; al heredar el backbone LLaMA y los datos de LLaVA, es probable que arrastre sesgos de esos corpus, pero no hay análisis publicado en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias del backbone LLaMA subyacente y de las dependencias (detector, CLIP) antes de desplegar en producción.
- Madurez: 16 descargas y 1 like en Hugging Face; proyecto de investigación sin señales de mantenimiento activo ni comunidad consolidada.
- Fecha de actualización del repositorio (2026-12-04) posterior a la creación (2024-11-24): revisar posibles cambios en pesos o código antes de confiar en una versión concreta.

## Enlaces

- Hugging Face: https://huggingface.co/Hoar012/RAP-LLaVA-13b
- Paper (arXiv): https://arxiv.org/abs/2410.13360
- Repositorio GitHub: https://github.com/Hoar012/RAP-MLLM
