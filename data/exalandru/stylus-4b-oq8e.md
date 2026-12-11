# exalandru/Stylus-4B-oQ8e

## Resumen

Stylus 4B oQ8e es una cuantización de 8 bits del modelo Stylus 4B, un reescritor de prompts especializado desarrollado por exalandru. Su función es transformar una idea escrita en lenguaje natural, en cualquier idioma, en el prompt exacto que espera un modelo generativo de destino (imagen, vídeo, audio, música o canción), respetando el formato particular de cada uno de los 34 objetivos soportados. El modelo no conversa ni explica: devuelve únicamente el prompt final, listo para pegar en el modelo de generación.

La relevancia de este modelo radica en su especialización y su tamaño reducido. Con 4B parámetros (7.463.013.418 parámetros reales en los pesos safetensors), está diseñado para ejecutarse localmente en un portátil con Apple Silicon mediante MLX, lo que lo convierte en una pieza práctica para flujos de trabajo de generación por IA sin depender de servicios en la nube. Está integrado en las aplicaciones Quantum Image Studio y Quantum Music Composer como reescritor de prompts.

Esta variante concreta, oQ8e, emplea cuantización de 8 bits con el esquema oQ (optimized quantization) del autor, con un peso de 8.0 GB en el repositorio. La arquitectura subyacente se etiqueta como "gemma4" en los tags del modelo, aunque no se detalla en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetada como "gemma4" en los tags; detalles no disponibles) |
| Parametros totales | 7.463.013.418 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ8e (8 bits); la familia incluye oQ3.5e, oQ4e, oQ5e, oQ6e y oQ8e |
| Idiomas soportados | Cualquier idioma de entrada (según la model card); lista oficial no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta "gemma4" y la indicación de que se trata de un modelo de generación de texto conversacional. El modelo base es exalandru/Stylus-4B, del que esta variante es una cuantización de 8 bits realizada con el esquema oQ del autor, orientada a Apple Silicon y a la librería MLX.

No se han publicado en la información proporcionada datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card sí especifica el comportamiento esperado en inferencia: un system prompt fijo, desactivación del modo de razonamiento (etiquetas think) y parámetros de muestreo recomendados (temperatura 0.2, top_p 0.95, top_k 64). Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Reescritura de prompts para 34 modelos de destino distintos, repartidos entre generación de imagen, vídeo, canción y música, cada uno con sus propias reglas de formato.
- Salida en múltiples formatos según el destino: párrafo descriptivo, lista de etiquetas, caption estructurado o JSON.
- Comprensión de la idea de entrada en cualquier idioma, con salida en el formato que espera el modelo objetivo.
- Salida estrictamente del prompt, sin preámbulo, explicación ni advertencias.
- Conversación sobre sí mismo y sobre la Quantum Suite cuando la petición no incluye una línea `Target:`.
- Ejecución local en portátil gracias a su tamaño de 4B parámetros.
- Integración con servidores compatibles con la API de OpenAI (por ejemplo, oMLX) y con mlx-lm directamente en Python.

## Casos de uso

- Generación de imágenes con modelos de difusión: el usuario escribe una idea breve en su idioma y Stylus la convierte en el párrafo descriptivo o la lista de etiquetas que espera el modelo de imagen de destino, con la composición, iluminación y paleta adecuadas al formato.
- Generación de vídeo: para destinos como ltx con duración de 5 segundos, Stylus produce el prompt descriptivo con el presupuesto de tokens recomendado (1.100), listo para pegar en el modelo de vídeo.
- Producción musical y de canciones: con destinos de música y canción, genera prompts en el formato esperado con un presupuesto de hasta 1.400 tokens.
- Integración en aplicaciones de escritorio: Quantum Image Studio y Quantum Music Composer lo usan como reescritor de prompts integrado, descargándolo desde la hoja de modelos de la app sin configuración adicional.
- Flujos de trabajo locales sin conexión: al ejecutarse con MLX en Apple Silicon, permite reescribir prompts en un portátil sin enviar las ideas del usuario a servicios externos.
- Automatización de pipelines de generación: mediante un servidor compatible con la API de OpenAI, se puede encadenar la reescritura de prompts con la llamada al modelo generativo en un script o servicio.
- Prototipado de interfaces de generación: desarrolladores que construyen herramientas de creación por IA pueden delegar en Stylus la traducción de la intención del usuario al formato de cada modelo de destino, evitando implementar reglas por modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 8.0 GB; en Apple Silicon con memoria unificada se recomienda disponer de al menos 8-10 GB libres para cargar el modelo y el contexto.
- GPU recomendadas: el modelo está empaquetado para MLX y Apple Silicon; no se documentan requisitos para GPU NVIDIA en la información disponible.
- ¿Cabe en GPU de consumo? Está pensado para ejecutarse en un portátil con Apple Silicon; no se especifican modelos concretos de GPU de consumo compatibles.
- Opciones de despliegue: MLX (mlx-lm), oMLX u otro servidor con API compatible con OpenAI.
- Latencia y throughput: no disponibles.
- Presupuesto de tokens recomendado por tipo de destino: 700 para prosa de imagen y etiquetas, 1.800 para destinos JSON, 1.100 para vídeo y 1.400 para música y canciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stylus 4B oQ8e (este) | 7.463.013.418 (4B nominales) | No disponible | Reescritor de prompts para 34 destinos | Apache 2.0 | Hugging Face, MLX |
| Stylus 4B oQ6e | No disponible | No disponible | Misma función, cuantización de 6 bits (6.25 GB) | Apache 2.0 | Hugging Face |
| Stylus 4B oQ4e | No disponible | No disponible | Misma función, cuantización de 4 bits (4.48 GB) | Apache 2.0 | Hugging Face |
| Stylus 4B oQ3.5e | No disponible | No disponible | Misma función, cuantización de 4.001 bits/peso (3.73 GB) | Apache 2.0 | Hugging Face |

No se dispone de información sobre modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en reescritura de prompts; fuera de ese uso solo responde preguntas sobre sí mismo y la Quantum Suite, no es un asistente general.
- Con temperatura alta (el valor por defecto de chat, 1) empieza a inventar detalles; se recomienda 0.2 o 0 para resultados deterministas.
- No escribe parámetros de generación como relación de aspecto, duración o semilla en el prompt: deben pasarse al modelo de destino por separado.
- El modo de razonamiento (etiquetas think) debe desactivarse en la plantilla de chat.
- Para el destino `anima` se requiere una penalización de repetición de 1.1 sobre los últimos 64 tokens.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de contexto o idioma más allá de las indicadas.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/Stylus-4B-oQ8e
- Modelo base: https://huggingface.co/exalandru/Stylus-4B
- Cuantización oQ3.5e: https://huggingface.co/exalandru/Stylus-4B-oQ3.5e
- Cuantización oQ4e: https://huggingface.co/exalandru/Stylus-4B-oQ4e
- Cuantización oQ5e: https://huggingface.co/exalandru/Stylus-4B-oQ5e
- Cuantización oQ6e: https://huggingface.co/exalandru/Stylus-4B-oQ6e
