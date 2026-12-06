# leoftm/shimabara_yuuhi_neo_ranga_anima-base-v1_lora_20261116_ep-000020

## Resumen

Shimabara Yuuhi Neo Ranga Anima-base-v1 es un LoRA (Low-Rank Adaptation) de texto a imagen desarrollado por el usuario leoftm, diseñado para funcionar sobre el modelo base circlestone-labs/Anima v1.0. Su propósito es incorporar al generador los personajes del anime *Neo Ranga* (1998), con Shimabara Yuuhi como figura principal, y permitir la generación coherente de escenas de grupo con hasta cinco personajes simultáneos: Ushio, Minami, Yuuhi, Joel y Laburey, además de Chikamatsu Tomoko como personaje secundario.

El adaptador se entrenó sobre 986 imágenes y emplea la librería diffusers con el formato de plantilla diffusion-lora. Una de las innovaciones declaradas por el autor es la revisión de las leyendas de entrenamiento para que los tonos de piel de Laburey y Joel se aprendan como atributos intrínsecos de cada personaje, en lugar de quedar ligados a la etiqueta genérica "dark skin", lo que reduce la contaminación cruzada entre personajes y mejora la fidelidad en escenas multitudinarias.

El modelo es relevante para quienes trabajan con generación de imágenes de personajes de anime y necesitan consistencia de identidad en composiciones complejas. Su licencia es CreativeML OpenRAIL-M, lo que impone restricciones de uso y obliga a revisar los términos antes de cualquier despliegue comercial. El repositorio ocupa 0,2 GB y, en el momento de la consulta, acumula 76 descargas y ningún "me gusta".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion (base circlestone-labs/Anima v1.0) |
| Parametros totales | no disponible (adaptador de bajo rango; el repositorio pesa 0,2 GB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las leyendas de entrenamiento estan en ingles) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (formato diffusers para LoRA) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA aplicado sobre un modelo de difusión de texto a imagen, en concreto la versión oficial v1.0 de circlestone-labs/Anima. El LoRA introduce matrices de bajo rango en las capas del modelo base para especializarlo en un conjunto reducido de conceptos, en este caso los personajes de *Neo Ranga*. El entrenamiento se realizó sobre 986 imágenes con leyendas descriptivas en inglés que combinan etiquetas de calidad ("masterpiece, best quality, highres, absurdres, newest, score_7"), etiquetas de personaje y descripciones detalladas de composición, vestuario, iluminación y disposición espacial de los personajes.

La innovación técnica destacada por el autor es la reescritura de las leyendas para que los tonos de piel de Laburey y Joel se asocien directamente a cada personaje en lugar de depender de la etiqueta genérica "dark skin". Esta decisión busca evitar que el modelo mezcle atributos entre personajes cuando se generan escenas con varios de ellos. El adaptador está pensado para combinarse con otros LoRA, como se observa en los ejemplos de la model card, donde se usa junto a anima-turbo-lora-v0.2 con un peso de 0,7 y el propio LoRA con peso 1. No se dispone de información sobre el número de pasos de entrenamiento, la tasa de aprendizaje ni la composición exacta del dataset más allá del recuento de imágenes.

## Capacidades

- Generación de texto a imagen de personajes del anime *Neo Ranga*: Shimabara Yuuhi (principal), Shimabara Ushio, Shimabara Minami, Joel, Laburey y Chikamatsu Tomoko.
- Composición de escenas de grupo con hasta cinco personajes simultáneos, con control de posiciones relativas, alturas y contacto físico entre ellos.
- Control de atributos por personaje: color y longitud del pelo, color de ojos, tono de piel, vestuario y accesorios.
- Descripción detallada de encuadre, iluminación y fondo (parque, playa, interiores) mediante leyendas textuales.
- Compatibilidad con LoRA adicionales para estilización o aceleración (por ejemplo, anima-turbo-lora-v0.2).
- Soporte de etiquetas de calidad y de prompt negativo implícito en el ecosistema diffusers.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso: es un modelo puramente generativo de imagen.

## Casos de uso

- Ilustración de fan art de *Neo Ranga*: el LoRA permite generar escenas con los cinco personajes manteniendo sus identidades y proporciones relativas, algo difícil de conseguir con el modelo base sin adaptador.
- Creación de portadas y material promocional para proyectos de anime o retro: se pueden componer escenas de grupo con encuadres y fondos controlados mediante leyendas descriptivas.
- Diseño de personajes consistentes para cómics o webcómics: al fijar los atributos de cada personaje en el LoRA, las viñetas sucesivas mantienen la coherencia visual sin necesidad de repetir todas las etiquetas.
- Prototipado rápido de escenas para guiones gráficos: la posibilidad de describir posiciones, alturas y contacto físico permite iterar sobre composiciones antes de pasar a un ilustrador.
- Generación de variaciones de vestuario y entorno: los ejemplos de la model card muestran el mismo grupo en un parque y en una playa con vestimenta ritual, lo que demuestra flexibilidad de contexto.
- Experimentación con combinaciones de LoRA: el adaptador se puede apilar con LoRA de estilo o turbo para acelerar la inferencia y ajustar la estética final.
- Docencia y demostración de técnicas de entrenamiento de LoRA: el caso ilustra cómo reescribir leyendas para evitar contaminación de atributos entre personajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un LoRA sobre un modelo de difusión, los requisitos vienen determinados por el modelo base Anima v1.0, no por el adaptador (0,2 GB).
- GPU recomendadas: no disponible en la informacion proporcionada; los ejemplos de la model card mencionan imágenes generadas con una RTX 3090 ("3090fn" en los nombres de archivo), lo que sugiere que el autor trabajó con 24 GB de VRAM.
- Cabe en GPU de consumo: probablemente sí en tarjetas con suficiente VRAM para el modelo base, pero no se especifica el mínimo.
- Opciones de despliegue: diffusers (librería declarada), con posibilidad de usar ComfyUI o Automatic1111 si el formato del LoRA es compatible; no confirmado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Personajes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shimabara_yuuhi_neo_ranga_anima-base-v1 (este) | LoRA de difusion | circlestone-labs/Anima v1.0 | 5 principales + 1 secundario | creativeml-openrail-m | Hugging Face, 76 descargas |
| anima-turbo-lora-v0.2 | LoRA de aceleracion | Anima | no aplica | no disponible | mencionado en la model card, sin enlace |
| Modelos base de difusion para anime (por ejemplo, variantes de Stable Diffusion) | Modelo completo | no aplica | no aplica | variable | ampliamente disponibles |

No se dispone de información suficiente para comparar parámetros, contexto ni rendimiento con alternativas concretas de la misma categoría. La comparativa se limita a la naturaleza del adaptador y su licencia.

## Limitaciones y advertencias

- Es un LoRA, no un modelo autónomo: requiere el modelo base circlestone-labs/Anima v1.0 para funcionar.
- El entrenamiento se realizó con solo 986 imágenes, lo que puede limitar la variedad de poses y expresiones fuera de las vistas en el dataset.
- Riesgo de sobreajuste a las composiciones de las leyendas de entrenamiento, especialmente en escenas de grupo con posiciones muy específicas.
- Posible contaminación de atributos entre personajes si se usan etiquetas genéricas en lugar de los nombres de personaje; el autor corrigió parcialmente este problema para los tonos de piel, pero no hay garantía para otros atributos.
- Las leyendas están en inglés; el rendimiento con prompts en castellano no está documentado.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso: prohíbe usos dañinos, requiere atribución y puede limitar el uso comercial; es imprescindible revisar los términos completos antes de desplegar.
- El contenido de los personajes pertenece a *Neo Ranga*; los derechos de la franquicia no se ceden con la licencia del LoRA.
- No hay información sobre sesgos demográficos más allá de la corrección de tonos de piel.
- Riesgo de alucinación visual: el modelo puede generar detalles anatómicos o de vestuario inconsistentes en escenas con muchos personajes.
- El repositorio tiene 0 "me gusta" y 76 descargas, lo que indica poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/leoftm/shimabara_yuuhi_neo_ranga_anima-base-v1_lora_20261116_ep-000020
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- LoRA de aceleración mencionado: anima-turbo-lora-v0.2 (sin enlace directo en la información disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
