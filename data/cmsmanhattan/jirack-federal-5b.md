# CMSManhattan/JiRack-Federal-5B

## Resumen

JiRack-Federal-5B es un modelo multimodal de tipo image-text-to-text publicado por CMSManhattan bajo la arquitectura Gemma 4, orientado a robótica y con soporte declarado de tool calling. El repositorio se presenta en formato transformers con pesos en safetensors y GGUF, y su pipeline en Hugging Face está etiquetado como "robotics", lo que sugiere un uso previsto en tareas de percepción visual combinada con generación de texto y llamadas a herramientas.

El modelo se distribuye en acceso restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo. No se especifica licencia, y el único idioma declarado es el inglés. El tamaño del repositorio es de 20,3 GB, y el recuento de parámetros aparece como no verificado, por lo que no debe inferirse el número real de parámetros ni los requisitos de VRAM a partir del nombre "5B".

Su relevancia actual es limitada pero identificable: combina etiquetas de robótica, visión-lenguaje y tool calling sobre una base Gemma 4, lo que encaja con el interés creciente en modelos pequeños capaces de actuar como planificadores o controladores de agentes robóticos con llamadas a funciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer multimodal, image-text-to-text) |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y GGUF) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se basa en la familia Gemma 4 y adopta un pipeline multimodal de imagen y texto a texto. Los tags incluyen "transformers", "safetensors", "gguf", "gemma4", "image-text-to-text", "robotics" y "tool-calling", lo que confirma la naturaleza vision-lenguaje del modelo y su orientación a robótica y uso de herramientas.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF, DPO o instrucción supervisada. Tampoco hay detalles sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, mezcla de expertos, etc.).

## Capacidades

- Generación de texto multimodal a partir de imágenes y texto (pipeline image-text-to-text).
- Soporte declarado de tool calling o function calling, según los tags del repositorio.
- Orientación a robótica, según el pipeline declarado en Hugging Face.
- Conversación multi-turno, según el tag "conversational".
- Compatibilidad con endpoints, según el tag "endpoints_compatible".
- Capacidades multilingües: limitadas al inglés según el campo de idiomas.
- No se declaran capacidades de audio, vídeo, visión 3D ni modo de razonamiento explícito.

## Casos de uso

- Planificación de tareas robóticas con visión: el modelo recibe una imagen del entorno y genera instrucciones o secuencias de acciones, aprovechando su naturaleza image-text-to-text y su etiqueta de robótica.
- Agente con tool calling en entornos industriales: puede invocar funciones externas (controladores, APIs de estado, servicios de telemetría) gracias al soporte declarado de tool calling.
- Asistente conversacional con contexto visual: útil en interfaces donde el usuario adjunta una imagen y espera una respuesta textual en inglés, con soporte multi-turno.
- Integración en pipelines de automatización con endpoints compatibles: el tag "endpoints_compatible" permite desplegarlo detrás de una API compatible con el ecosistema de Hugging Face.
- Prototipado de sistemas de inspección visual asistida: combinando la entrada de imagen con la generación de texto para describir anomalías o estados, siempre que se valide su fiabilidad.
- Evaluación de modelos Gemma 4 multimodales en robótica: útil como referencia para investigadores que quieran comparar variantes ajustadas sobre la misma base.
- Despliegue en local con GGUF: la disponibilidad de pesos GGUF permite probar el modelo en entornos con recursos limitados mediante llama.cpp u Ollama, aunque sin datos de cuantización específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parámetros no está verificado y no debe inferirse del nombre "5B".
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; la disponibilidad de GGUF sugiere que podría ejecutarse en hardware de consumo con cuantización, pero no hay datos que lo confirmen.
- Opciones de despliegue: transformers (librería declarada), GGUF (compatible con llama.cpp, Ollama y similares), y endpoints compatibles con el ecosistema de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni especificaciones verificadas que permitan comparar este modelo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse el uso comercial ni las restricciones de redistribución.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- Recuento de parámetros sin verificar: no debe asumirse que el modelo tenga 5B de parámetros ni estimar VRAM a partir del nombre.
- Idioma limitado al inglés: no hay soporte declarado de castellano ni de otros idiomas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas de robótica, visión o tool calling.
- Riesgo de alucinación: no evaluado; en tareas robóticas y de tool calling, las salidas erróneas pueden tener consecuencias físicas o de seguridad.
- Modelo con muy poca tracción (3 descargas, 0 likes): no hay evidencia de uso en producción ni de validación por la comunidad.
- Sin información sobre sesgos, datos de entrenamiento ni procesos de alineación.

## Enlaces

- Hugging Face: https://huggingface.co/CMSManhattan/JiRack-Federal-5B
