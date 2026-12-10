# farc077/Sabrina_Carpenter_KREA2

## Resumen

Sabrina_Carpenter_KREA2 es un adaptador LoRA de texto a imagen publicado por el usuario farc077 en Hugging Face. Se trata de un LoRA de identidad ("oneshot LoRA") entrenado para reproducir el rostro y la apariencia de la cantante y actriz Sabrina Carpenter sobre el modelo base krea/Krea-2-Raw. El repositorio ocupa 0,2 GB, lo que es coherente con un adaptador de bajo rango y no con un modelo completo.

El modelo resuelve un problema muy concreto: la generación consistente de un personaje concreto (una celebridad) en escenarios arbitrarios descritos por prompt. Para ello emplea una palabra de activación específica, S4BR1N4C, que debe incluirse en el prompt para que el adaptador aplique la identidad aprendida. La model card incluye ejemplos de uso con descripciones de vestuario y entorno, lo que indica que el entrenamiento se orientó a la variación de ropa, pose y localización manteniendo el parecido facial.

La relevancia de esta ficha es limitada en términos de investigación: se trata de un artefacto de personalización de un modelo de difusión, sin datos públicos de entrenamiento, sin benchmarks y con licencia "other" sin texto disponible. Resulta útil, eso sí, como ejemplo del ecosistema de LoRAs de celebridades generados con herramientas automáticas como oneshotlora.com, y como caso de estudio de las implicaciones legales y éticas de este tipo de adaptadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto a imagen; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (repo de 0,2 GB, compatible con un adaptador LoRA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto a imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | other (sin texto de licencia publicado en la informacion disponible) |
| Formato de pesos | no disponible (repo de 0,2 GB; presumiblemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base krea/Krea-2-Raw para modificar su comportamiento sin reentrenar los pesos originales. La model card no detalla en qué módulos se aplica el adaptador, qué rango se utilizó ni qué hiperparámetros de entrenamiento se emplearon. Tampoco se indica el número de pasos, el tamaño del dataset de imágenes de la celebridad ni si hubo regularización o captioning asistido.

El único dato técnico relevante sobre el proceso es que se generó con la herramienta oneshotlora.com, un servicio que automatiza la creación de LoRAs de identidad a partir de un conjunto reducido de imágenes. La palabra de activación es S4BR1N4C, una variante ofuscada del nombre para evitar colisiones con el token del nombre real en el vocabulario del codificador de texto. No se dispone de información sobre el dataset, el número de tokens de texto vistos, ni sobre técnicas de refuerzo o ajuste fino adicionales.

## Capacidades

- Generación de imágenes fotorrealistas de una persona concreta (Sabrina Carpenter) a partir de descripciones textuales en inglés.
- Control de vestuario: los ejemplos de la model card muestran cambios de ropa (camisa formal, vestido de tirantes rosa pastel, camiseta blanca).
- Control de entorno y localización: oficina corporativa, campo de hierba alta, exterior con pared lisa.
- Control de pose y encuadre: de pie, sentada, mirando a cámara.
- Personalización sobre el modelo base Krea-2-Raw, por lo que hereda las capacidades de generación de ese modelo (calidad fotorrealista, iluminación, composición), aunque no se documentan en la información disponible.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada distintas del texto.

## Casos de uso

- Pruebas de concepto de personalización de personajes: un estudio puede usar el LoRA para generar variaciones de un personaje ficticio o real en distintos vestuarios y escenarios, evaluando la estabilidad de la identidad antes de invertir en un entrenamiento propio.
- Creación de storyboards y previsualización de vestuario: directores de arte pueden generar rápidamente imágenes de referencia con una estética concreta (por ejemplo, "camisa blanca formal con blazer negro en oficina") para discutir opciones antes de un rodaje.
- Ilustración editorial y de moda: generación de figuras con looks variados para maquetas de revistas o catálogos, usando el LoRA como base y el modelo Krea-2-Raw para el acabado.
- Investigación sobre sesgos y representación: el adaptador permite estudiar cómo un modelo de difusión reproduce rasgos faciales y corporales de una persona concreta bajo distintos prompts, útil en trabajos de auditoría de sesgos.
- Docencia en generación de imágenes: ejemplo práctico de cómo funciona un LoRA de identidad, con palabra de activación y ejemplos de prompts, para talleres sobre difusión y personalización.
- Prototipado de contenido para redes sociales: generación de imágenes de estilo "celebrity" para pruebas de concepto de campañas, siempre que se cuente con los derechos de imagen correspondientes.
- Evaluación de herramientas automáticas de entrenamiento: comparar la calidad de un LoRA generado con oneshotlora.com frente a un entrenamiento manual con el mismo número de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (FID, CLIP score, similitud facial, etc.) ni comparaciones con otros LoRAs de identidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador en sí; depende enteramente del modelo base krea/Krea-2-Raw, cuyos requisitos no se detallan en la información proporcionada.
- GPU recomendadas: no disponible. Al tratarse de un LoRA de 0,2 GB, el adaptador se carga en memoria junto con el modelo base, por lo que el factor limitante es la VRAM del modelo base, no el adaptador.
- Cabe en GPU de consumo: no confirmado; depende del modelo base y de la cuantización aplicada a este.
- Opciones de despliegue: no disponible en la información proporcionada; los ejemplos de la model card muestran imágenes generadas con ComfyUI (nombres de archivo "ComfyUI_temp_..."), lo que sugiere compatibilidad con ese entorno.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sabrina_Carpenter_KREA2 (farc077) | LoRA de identidad sobre Krea-2-Raw | no disponible (repo 0,2 GB) | no aplica | other | Hugging Face, 0 descargas, 0 likes |
| LoRAs de celebridades en Civitai | LoRA de identidad sobre SDXL, Flux, etc. | variable | no aplica | variable, a menudo restrictiva | Civitai y otros repositorios |
| krea/Krea-2-Raw (modelo base) | Modelo de difusion texto a imagen completo | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada. La comparativa se limita a aspectos de disponibilidad y licencia.

## Limitaciones y advertencias

- La licencia es "other" y no se publica el texto de la licencia en la información disponible; no se puede confirmar si se permite uso comercial.
- El modelo reproduce la imagen de una persona real (Sabrina Carpenter). Su uso puede vulnerar derechos de imagen, derechos de publicidad y normativa de protección de datos en distintas jurisdicciones; el autor declara que el usuario es el único responsable del cumplimiento legal.
- Riesgo elevado de uso para suplantación, deepfakes o contenido difamatorio; no se documenta ningún mecanismo de filtrado o salvaguarda.
- El LoRA puede sobreajustar a las poses y encuadres del dataset de entrenamiento, limitando la variedad de composiciones.
- La palabra de activación S4BR1N4C es obligatoria; sin ella el adaptador no aplica la identidad y el resultado se aproxima al modelo base.
- No hay información sobre sesgos de género, etnia o edad en el dataset de entrenamiento.
- El modelo no tiene descargas ni likes en el momento de la consulta, por lo que no hay evidencia de comunidad ni de validación externa.
- Los prompts de ejemplo están en inglés; el comportamiento con prompts en castellano no está documentado.
- El repositorio es muy reciente (creado y actualizado el mismo día) y no hay historial de versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farc077/Sabrina_Carpenter_KREA2
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Herramienta de entrenamiento citada: https://oneshotlora.com
