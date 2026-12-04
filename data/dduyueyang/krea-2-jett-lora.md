# dduyueyang/Krea-2-Jett-LoRA

## Resumen

Krea 2 - Jett es un LoRA de personaje para el modelo de generación de imágenes Krea 2 Raw, desarrollado por el usuario dduyueyang. Concretamente, adapta el modelo base para reproducir de forma consistente a Jett, el personaje del videojuego VALORANT, en cualquier prompt de texto a imagen. El adaptador se entrenó con ai-toolkit sobre Krea 2 Raw en precisión bf16 y con rango 16 y alpha 16 (r16/a16), y se distribuye como un único archivo safetensors de step 1000, con una alternativa de step 800.

El repositorio tiene un tamaño de 0,2 GB, lo que corresponde al peso del adaptador y no al del modelo base, que debe descargarse por separado. Es un artefacto de la comunidad, no afiliado ni respaldado por Krea, y su relevancia es acotada: sirve para quien quiera generar ilustraciones del personaje con el modelo Krea 2 sin tener que describirlo en cada prompt. No aporta capacidades nuevas de razonamiento ni de lenguaje; es puramente un ajuste de estilo y subject.

La ficha se basa únicamente en la información publicada en Hugging Face. No hay datos de benchmarks, de composición del dataset de entrenamiento ni de rendimiento medido, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Krea 2 Raw, de tipo text-to-image |
| Parametros totales | no disponible (el repo ocupa 0,2 GB; el adaptador es r16/a16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se entrenó en bf16; el modelo base admite las cuantizaciones de Krea 2 Raw) |
| Idiomas soportados | no disponible |
| Licencia | Krea 2 Community License Agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El artefacto es un LoRA de personaje, no un modelo completo. Se entrenó sobre krea/Krea-2-Raw con ai-toolkit, en bf16, con rango 16 y alpha 16. El repositorio incluye dos checkpoints: krea2_jett.safetensors (step 1000, recomendado) y krea2_jett_000000800.safetensors (step 800, alternativa). No se publican detalles sobre el número de imágenes de entrenamiento, la composición del dataset, el número de pasos totales, la resolución de entrenamiento ni si hubo regularización o captions estructurados más allá del trigger.

El trigger es la cadena "Jett from VALORANT". Según la model card, el adaptador se ha probado tanto sobre Krea 2 Raw como sobre el fine-tune krea2_anime_uwu_v2, lo que sugiere que el estilo del LoRA es compatible con variantes anime del modelo base. No se documenta ninguna innovación técnica adicional (decodificación especulativa, attention linear u otras); el interés está en el ajuste de identidad del personaje.

## Capacidades

- Generación de imágenes de Jett (VALORANT) a partir de prompts de texto, con identidad consistente entre generaciones.
- Control de atuendo, pose, expresión e iluminación mediante prompt, colocando el trigger al principio.
- Compatibilidad con el modelo base Krea 2 Raw y con fine-tunes anime del mismo, como krea2_anime_uwu_v2.
- Integración en flujos de ComfyUI, según las etiquetas del repositorio.
- Ajuste de intensidad del efecto mediante el peso del LoRA, recomendado entre 0,8 y 1,0 (empezar en 0,9 o 1,0).
- Convivencia con otros LoRA de estilo, que deben mantenerse en valores bajos (0,2 o menos) si la cara del personaje se degrada.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vídeo; es exclusivamente text-to-image.

## Casos de uso

- Ilustración de fan art de VALORANT: generar escenas de Jett con el trigger "Jett from VALORANT" y describir después el entorno, la pose y la iluminación. Adecuado porque el LoRA fija la identidad del personaje y evita repetir su descripción en cada prompt.
- Creación de assets para contenido de comunidad: portadas, banners o thumbnails para vídeos y streams, generando variantes de Jett con distintas poses y encuadres.
- Prototipado de conceptos para mods o proyectos derivados: explorar diseños de atuendo alternativos manteniendo el rostro reconocible del personaje.
- Series coherentes de imágenes: producir un conjunto de ilustraciones del mismo personaje con estilo consistente para un artículo, una galería o una campaña.
- Pruebas de pipelines de generación en ComfyUI: validar flujos con LoRA de personaje, pesos y combinación con LoRA de estilo, usando este adaptador como caso de prueba.
- Integración en fine-tunes anime: usar el LoRA sobre krea2_anime_uwu_v2 para obtener un acabado anime manteniendo la identidad de Jett, algo que la model card indica como probado.
- Generación de referencias para artistas: obtener composiciones base sobre las que trabajar después manualmente, ajustando el peso entre 0,8 y 1,0 según el grado de fidelidad deseado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (FID, CLIP score, similitud de identidad ni comparaciones con otros LoRA de personaje).

## Requisitos de hardware

- El adaptador en sí ocupa 0,2 GB, por lo que el requisito real lo marca el modelo base Krea 2 Raw, no el LoRA.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la cuantización y del backend usados con Krea 2 Raw.
- GPU recomendadas: no disponibles; se desconoce el consumo del modelo base en la información publicada.
- Compatibilidad con GPU de consumo: no confirmada; depende de si Krea 2 Raw cabe en tarjetas como la RTX 4090 con las cuantizaciones disponibles.
- Opciones de despliegue: ComfyUI es el flujo indicado por las etiquetas del repositorio; otros backends (diffusers, vLLM, llama.cpp, Ollama, TGI) no se mencionan y no aplican de forma directa a un LoRA de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros LoRA de personaje comparables ni datos de rendimiento que permitan una comparación rigurosa. Como referencia estructural, el propio autor mantiene una colección de LoRA de personaje para Krea 2 (dduyueyang/Krea-2-Character-LoRAs), pero no se aportan métricas comparativas entre ellos.

## Limitaciones y advertencias

- Es un LoRA de personaje, no un modelo autónomo: requiere descargar y ejecutar Krea 2 Raw o un fine-tune compatible.
- La licencia es la Krea 2 Community License Agreement, no una licencia open source estándar; hay que revisar sus términos antes de cualquier uso comercial. El modelo no está afiliado ni respaldado por Krea.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación de la comunidad ni evidencia de robustez más allá de las muestras de la model card.
- No se documentan sesgos, pero al tratarse de un personaje de videojuego y de un dataset de entrenamiento no publicado, pueden aparecer sesgos de estilo y de representación propios del material usado.
- Riesgo de deriva de identidad si se combina con LoRA de estilo con peso alto; el autor recomienda mantenerlos en 0,2 o menos.
- El peso óptimo depende del prompt y del modelo base: la horquilla 0,8-1,0 es una recomendación, no un valor garantizado.
- No hay información sobre idiomas de los prompts ni sobre el comportamiento con prompts en castellano.
- No se publican detalles del dataset de entrenamiento, lo que impide evaluar posibles problemas de derechos sobre imágenes de origen.
- Fecha de creación del repositorio: 30 de noviembre de 2026, según los metadatos de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dduyueyang/Krea-2-Jett-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Colección de LoRA de personaje del autor: https://huggingface.co/dduyueyang/Krea-2-Character-LoRAs
- Licencia Krea 2: https://krea.ai/krea-2-licensing
- ai-toolkit (herramienta de entrenamiento citada): no se proporciona enlace en la información disponible.
