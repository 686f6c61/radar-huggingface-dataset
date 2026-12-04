# KUN4A/Qwen3.5-9B

## Resumen

KUN4A/Qwen3.5-9B es una redistribución del modelo abliterado Huihui-Qwen3.5-9B-abliterated, a su vez derivado del modelo base Qwen/Qwen3.5-9B desarrollado por el equipo Qwen de Alibaba. Se trata de un modelo multimodal de tipo image-text-to-text (acepta imagen y texto como entrada y genera texto) al que se le ha aplicado la técnica de abliteration, un procedimiento que elimina las direcciones de activación asociadas al rechazo de peticiones, con el objetivo de reducir los filtros de seguridad y las negativas del modelo original.

El modelo cuenta con 9.653.104.368 parámetros totales según los pesos en safetensors, lo que lo sitúa en la franja de los 9B, y se distribuye bajo licencia Apache 2.0. La arquitectura declarada es qwen3_5, propia de la familia Qwen 3.5, e incluye capacidades de procesamiento de imagen junto con texto. El repositorio ocupa 19,3 GB y se distribuye en formato safetensors para la librería transformers.

Su relevancia es doble: por un lado, ofrece una variante multimodal de tamano medio con licencia permisiva; por otro, su naturaleza abliterated lo convierte en una herramienta de investigación sobre alineamiento y seguridad de modelos, si bien con las advertencias de uso que el propio autor original senala. El número de descargas (23) y de likes (0) indica que es una publicación reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal, image-text-to-text) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (existe una version GGUF para Ollama del modelo original abliterado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es qwen3_5, correspondiente a la familia Qwen 3.5 de Alibaba, con pipeline image-text-to-text, lo que implica un codificador visual acoplado a un modelo de lenguaje para tareas multimodales. No se dispone en la informacion proporcionada de detalles sobre el número de capas, dimensión oculta, mecanismo de atención ni configuración del encoder de visión.

El modelo deriva del Qwen3.5-9B original mediante abliteration, una técnica que identifica y elimina las direcciones de activación responsables de las respuestas de rechazo, sin reentrenamiento supervisado ni RLHF adicional. El autor original describe la implementación como una prueba de concepto "cruda" basada en remove-refusals-with-transformers, sin usar TransformerLens. No se dispone de datos sobre el corpus de entrenamiento del modelo base, número de tokens, composición del dataset ni proceso de alineamiento (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline declarado image-text-to-text.
- Procesamiento de imágenes como entrada junto con texto (visión multimodal).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.5-9B.
- Generación de código y tareas de matemáticas (capacidad esperable del modelo base, no verificada en la informacion disponible).
- Reducción de rechazos y filtros de seguridad mediante abliteration, lo que permite respuestas ante peticiones que el modelo original rechazaría.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo sirve para estudiar cómo la abliteration afecta a la distribución de respuestas y a las tasas de rechazo, comparando su comportamiento con el Qwen3.5-9B original en entornos controlados.
- Análisis de robustez de filtros: permite evaluar hasta qué punto las salvaguardas de un modelo multimodal pueden eliminarse mediante intervenciones en el espacio de activaciones, útil para equipos de red teaming.
- Pruebas de concepto multimodales: con entrada de imagen y texto, puede emplearse en prototipos de descripción de imágenes, extracción de información de documentos escaneados o respuesta a preguntas sobre capturas, siempre en entornos de laboratorio.
- Generación de contenido creativo sin restricciones: para experimentación con escritura narrativa o guiones donde se desea evitar negativas del modelo, con revisión humana obligatoria.
- Evaluación comparativa de variantes: como referencia en estudios que miden el impacto de la abliteration sobre calidad, coherencia y sesgos frente al modelo base.
- Despliegue local con Ollama: el modelo original abliterado dispone de una versión GGUF publicada como huihui_ai/qwen3.5-abliterated:9b, lo que facilita pruebas en hardware de consumo mediante el comando indicado por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 19-20 GB solo para los pesos (9,65 mil millones de parámetros), más overhead de activaciones y del codificador visual.
- VRAM estimada en cuantización de 8 bits: en torno a 10-11 GB; en 4 bits, en torno a 6-7 GB (estimaciones por tamano, no confirmadas para este modelo).
- GPU recomendadas para precisión completa: A100 40/80 GB, H100, L40S o RTX 6000 Ada.
- GPU de consumo: una RTX 4090 (24 GB) podría alojar los pesos en bf16 con margen limitado; en cuantización 4-8 bits cabría en RTX 3090, RTX 4080 o RTX 4070 Ti, aunque el codificador visual anade consumo.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servidores; llama.cpp/Ollama mediante la versión GGUF del modelo original abliterado (ollama v0.17.7 o superior según el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| KUN4A/Qwen3.5-9B | 9,65B | no disponible | imagen-texto | Apache 2.0 | Variante abliterated redistribuida |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated | no disponible | no disponible | imagen-texto | Apache 2.0 | Modelo original abliterado del que deriva; con versión Ollama |
| Qwen/Qwen3.5-9B | no disponible | no disponible | imagen-texto | Apache 2.0 | Modelo base oficial, con filtros de seguridad intactos |
| Qwen3-8B (generación anterior) | 8B | no disponible | texto | Apache 2.0 | Alternativa de tamano similar de la familia Qwen, solo texto |

## Limitaciones y advertencias

- La abliteration reduce los filtros de seguridad: el modelo puede generar contenido sensible, controvertido o inapropiado, según advierte el autor original.
- No es adecuado para audiencias generales, menores ni aplicaciones que requieran alta seguridad.
- Riesgo elevado de alucinación y de respuestas no verificadas, agravado por la ausencia de benchmarks publicados.
- El autor original recomienda uso exclusivamente en investigación, pruebas o entornos controlados, evitando producción o aplicaciones comerciales de cara al público.
- No hay garantías de seguridad por defecto ni responsabilidad del autor por las consecuencias de uso.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede conllevar riesgos legales o éticos que recaen sobre el usuario.
- Idiomas soportados y longitud de contexto no documentados, lo que limita la planificación de despliegues multilingües o de contexto largo.
- La model card del repositorio KUN4A parece heredada de la publicación de huihui-ai, por lo que parte de la documentación puede no reflejar exactamente esta redistribución.
- No se documentan procesos de tool calling ni de agente, por lo que no deben asumirse en integraciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KUN4A/Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Modelo abliterado original: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Repositorio remove-refusals-with-transformers: https://github.com/Sumandora/remove-refusals-with-transformers
- Versión Ollama: https://ollama.com/huihui_ai/qwen3.5-abliterated:9b
- Release de Ollama v0.17.7: https://github.com/ollama/ollama/releases/tag/v0.17.7
