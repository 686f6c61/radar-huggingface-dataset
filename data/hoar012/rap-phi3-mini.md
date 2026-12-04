# Hoar012/RAP-Phi3-mini

## Resumen

RAP-Phi3-mini es un modelo multimodal (visión-lenguaje) desarrollado por Hoar012 como parte del trabajo de investigación "RAP: Retrieval-Augmented Personalization for Multimodal Large Language Models" (arXiv:2410.13360). El modelo parte de la arquitectura LLaVA-Phi3, que combina un codificador visual con el modelo de lenguaje Phi-3-mini de Microsoft, y añade un mecanismo de personalización basada en recuperación (retrieval-augmented personalization) que permite al modelo reconocer y razonar sobre conceptos específicos del usuario (objetos, personas, mascotas) a partir de una base de datos personal.

El problema que resuelve es la personalización de asistentes multimodales: los modelos genéricos no reconocen entidades privadas del usuario. RAP introduce un detector de objetos y un retriever basado en CLIP que recuperan imágenes de referencia de una base de datos personal y las inyectan como contexto visual adicional en el prompt, permitiendo al modelo responder preguntas sobre conceptos que nunca vio durante el entrenamiento.

El modelo tiene 4.137.016.320 parámetros (aproximadamente 4,1 mil millones), se distribuye en formato safetensors con un tamaño de repositorio de 8,3 GB, y está publicado bajo licencia Apache 2.0. Su relevancia actual radica en ser una implementación práctica de personalización retrieval-augmented sobre un VLM compacto, aunque su adopción es muy limitada (10 descargas, 2 likes) y la documentación disponible es escasa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA-Phi3 (VLM: codificador visual + Phi-3-mini como LLM) con personalización retrieval-augmented |
| Parametros totales | 4.137.016.320 (~4,1 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el código de inferencia menciona flags `load_8bit` y `load_4bit` de LLaVA) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LLaVA adaptada a Phi-3-mini como backbone lingüístico. Un codificador visual (no especificado en la información disponible, presumiblemente CLIP ViT, como es habitual en LLaVA) proyecta las características de imagen al espacio del LLM mediante un proyector. El modelo base es Phi-3-mini, de aproximadamente 3,8 B de parámetros, lo que explica el total de ~4,1 B al añadir el codificador visual y el proyector.

La innovación principal de RAP no está en la arquitectura del modelo en sí, sino en el pipeline de inferencia: un `Detector` (detector de objetos con capacidad de definir clases personalizadas vía `set_classes`) localiza conceptos de interés en la imagen de consulta y genera recortes (crops); un `ClipRetriever` busca en una base de datos personal (`database.json` con un `concept_dict`) las imágenes de referencia más similares; y estas imágenes recuperadas, junto con información textual extraída de la base de datos (`extra_info`), se inyectan en el prompt multimodal antes de la pregunta del usuario. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal: responde preguntas sobre imágenes combinando información visual y textual.
- Reconocimiento personalizado de conceptos: identifica entidades específicas del usuario (objetos, personas, mascotas) mediante recuperación desde una base de datos personal.
- Detección de objetos guiada por categorías definidas por el usuario (`set_classes` sobre el detector).
- Recuperación visual con CLIP para seleccionar imágenes de referencia relevantes (`topK` configurable).
- Conversación multi-turno con contexto visual persistente (el código mantiene historial de mensajes y tamaños de imagen).
- Soporte de cuantización 8-bit y 4-bit en la carga del modelo (flags de LLaVA).
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Asistente personal de reconocimiento de objetos: el usuario registra fotos de sus pertenencias en la base de datos y el modelo responde preguntas como "¿dónde está mi mochila?" identificando el objeto concreto entre varios similares.
- Identificación de mascotas o personas conocidas: con imágenes de referencia en la base de datos, el modelo distingue individuos específicos en lugar de categorías genéricas, útil en aplicaciones de domótica o álbumes familiares.
- Accesibilidad visual personalizada: ayudar a personas con discapacidad visual a localizar objetos personales concretos en su entorno doméstico, aprovechando el detector y el retriever sobre un catálogo doméstico.
- Gestión de inventario doméstico o de colecciones: registrar productos, libros o herramientas y consultar su presencia o ubicación mediante preguntas en lenguaje natural sobre imágenes del entorno.
- Investigación en personalización de VLMs: servir como baseline reproducible para experimentos de retrieval-augmented personalization, comparando estrategias de recuperación (topK, índice CLIP) y detección.
- Prototipos de asistente de compras o moda: registrar prendas del armario del usuario y consultar combinaciones o localización de artículos concretos en imágenes.
- Demostraciones educativas de pipelines multimodales: el código de inferencia autocontenido permite ilustrar cómo se combinan detección, recuperación y generación multimodal en un solo flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, los ~4,1 B parámetros ocupan aproximadamente 8,3 GB solo en pesos, por lo que se necesitan al menos 10-12 GB de VRAM considerando activaciones y contexto visual. Con cuantización 8-bit, en torno a 6-8 GB; con 4-bit, en torno a 4-6 GB (estimaciones a partir del tamaño de parámetros, no confirmadas en la model card).
- GPU recomendadas: A100 o H100 para despliegue en producción con FP16 y batches; RTX 4090 (24 GB) para FP16 sin problemas; RTX 3090 (24 GB) igualmente viable.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en FP16; en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) sería necesario cuantizar a 8-bit o 4-bit.
- Opciones de despliegue: el código oficial usa el stack de LLaVA (`llava.model.builder.load_pretrained_model`) con PyTorch y `transformers`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Personalizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAP-Phi3-mini | ~4,1 B | no disponible | Sí (retrieval-augmented) | Apache 2.0 | Hugging Face (10 descargas) |
| LLaVA-Phi3 (base) | ~4,1 B | no disponible | No | Apache 2.0 (según variante) | Hugging Face |
| Phi-3-vision | ~4,2 B | 128K (según documentación de Microsoft) | No | MIT (según Microsoft) | Hugging Face / Azure |
| LLaVA-1.5-7B | ~7 B | 4K | No | Apache 2.0 (según variante) | Hugging Face |

La comparativa se basa en características generales de los modelos citados; no se dispone de datos de benchmarks del modelo RAP para comparar rendimiento numérico.

## Limitaciones y advertencias

- Idiomas: solo inglés según la model card; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Dependencia del pipeline: la personalización requiere ejecutar el detector y el retriever CLIP además del modelo, lo que añade latencia y complejidad de despliegue; sin ellos, el modelo se comporta como un LLaVA-Phi3 genérico.
- Calidad de la base de datos: el rendimiento en personalización depende críticamente de la calidad y cobertura de `database.json` y de las imágenes de referencia; conceptos ausentes no serán reconocidos.
- Riesgo de alucinación: como todo VLM, puede describir objetos o atributos inexistentes, especialmente cuando la recuperación devuelve imágenes poco relevantes.
- Sesgos: no se documentan análisis de sesgos; al heredar el backbone Phi-3-mini y el codificador visual, es probable que arrastre sesgos de esos modelos.
- Madurez: muy pocas descargas (10) y likes (2), sin pipeline definido en Hugging Face ni benchmarks publicados; no recomendable para producción sin evaluación propia.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias del backbone Phi-3-mini y del codificador visual, que pueden imponer condiciones adicionales.
- Contexto: no se especifica la longitud de contexto soportada, lo que dificulta planificar conversaciones largas o prompts con muchas imágenes recuperadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hoar012/RAP-Phi3-mini
- Paper (arXiv:2410.13360): https://arxiv.org/abs/2410.13360
- Repositorio GitHub del proyecto: https://github.com/Hoar012/RAP-MLLM
