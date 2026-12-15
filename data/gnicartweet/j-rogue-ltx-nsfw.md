# gnicartweet/j-rogue-ltx-nsfw

## Resumen

J-Rogue (LTX NSFW) es un LoRA de personaje desarrollado por gnicartweet (con publicación original en Civitai atribuida a SouthernBellXXX) para los modelos de generación de vídeo Krea 2 y LTX-2.3. El adaptador codifica la identidad de un personaje ficticio, J-Rogue, una bailarina de 29 años con rasgos y tatuajes fijos, y está entrenado para producir vídeo explícito desde el primer fotograma, no como un modelo SFW con un ajuste añadido.

El LoRA se aplica sobre la base LTX-2.3 (22B en variante dev o destilada para 8 pasos) o Krea 2 Turbo, y funciona tanto en text-to-video como en image-to-video. Su relevancia es acotada: es un adaptador de nicho para contenido para adultos, con un repositorio de 0,2 GB, sin descargas ni likes registrados en el momento de la consulta, y con una licencia personalizada que permite uso comercial del material generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base de difusión para vídeo (LTX-2.3 / Krea 2 Turbo) |
| Parametros totales | no disponible (adaptador de ~218 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada del autor) |
| Formato de pesos | safetensors (`jRogueLTXNSFW_v1.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA (Low-Rank Adaptation) de personaje, no de un modelo completo. El adaptador se monta sobre LTX-2.3, un modelo de generación de vídeo de 22B parámetros en su variante dev (o destilado para 8 pasos), o sobre Krea 2 Turbo. El peso del adaptador es de aproximadamente 218 MB, lo que es coherente con un LoRA de rango bajo sobre un backbone de ese tamaño.

No se dispone de información sobre el número de tokens o fotogramas de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. La model card indica que las captions de entrenamiento incluían términos anatómicos explícitos y describen planos concretos, lo que sugiere un entrenamiento supervisado sobre clips etiquetados con descripciones de plano, cámara, vestuario y paleta cromática.

## Capacidades

- Generación de vídeo text-to-video e image-to-video con identidad de personaje consistente.
- Activación mediante el token de disparo `j-rogue`, que debe ir en minúsculas, con guion y como primer token del prompt.
- Control de peso del LoRA recomendado entre 0,9 y 1,05; por encima de 1,1 los tatuajes se saturan y la anatomía se endurece.
- Generación de audio sincronizado (la model card indica "Audio: on" en los ajustes recomendados).
- Resolución de lienzo recomendada de 1376×768 (16:9) o 768×1344 (9:16).
- Muestreo con sampler euler + beta, 8 pasos y CFG 1 en la variante destilada, o 30 pasos y CFG 3,0 en la variante dev.
- Duración recomendada de 5 a 10 segundos por plano.
- Consistencia de identidad mediante referencias: tres stills con la misma iluminación (frontal, tres cuartos, cuerpo completo) o apilando un LoRA de identidad compatible.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por tratarse de un modelo generativo de vídeo.

## Casos de uso

- Producción de vídeo para adultos con personaje recurrente: el LoRA mantiene rasgos faciales, paleta (blanco, negro y dorado) y seis tatuajes fijos a lo largo de una serie de clips, siempre que se encadenen tomas cortas en lugar de una sola larga.
- Creación de contenido para plataformas de suscripción: la licencia permite vender lo generado y fusionar el LoRA con otros adaptadores, lo que encaja con flujos de publicación periódica de clips de 5 a 10 segundos.
- Animación de stills de personaje (image-to-video): partiendo de referencias frontales, a tres cuartos y de cuerpo completo, se pueden generar planos coherentes con la identidad sin reentrenar.
- Escenas de interior con iluminación controlada: la model card especifica escenarios (bares de cóctel con neón, luz de escenario, habitaciones de hotel, ropa de cama blanca) que el adaptador reproduce con fiabilidad.
- Planos de anatomía en cámara fija: para primeros planos explícitos se recomienda cámara estática y prompt explícito, ya que el movimiento rápido deforma caderas y hombros.
- Integración en pipelines de generación por lotes: al ser un LoRA de 218 MB sobre un backbone de 22B, puede cargarse y descargarse dinámicamente en un servidor de inferencia para alternar entre personajes sin recargar el modelo base.
- Prototipado de secuencias con audio: la opción de audio activada permite generar diálogo y ambiente en la misma pasada, útil para pruebas rápidas de escena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa ~218 MB en disco; el requisito real lo marca el modelo base LTX-2.3 de 22B parámetros.
- VRAM estimada para el backbone de 22B: no disponible en la información proporcionada; dependerá de la cuantización y del pipeline de difusión empleado.
- GPU recomendadas: no disponible. Para un backbone de 22B en difusión de vídeo se requiere habitualmente hardware de centro de datos (A100, H100), pero no se confirma en la documentación.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (ni vLLM, ni llama.cpp, ni Ollama, ni TGI, ni ComfyUI).
- Latencia y throughput: no disponibles. La model card solo indica 8 pasos en la variante destilada frente a 30 en la dev, lo que sugiere una inferencia aproximadamente 3,75 veces más rápida en la destilada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, un LoRA de personaje para un backbone de vídeo de 22B se sitúa en la misma categoría que otros adaptadores de identidad para LTX-2.3 o Krea 2, pero no se aportan datos de parámetros, contexto, rendimiento ni licencia de alternativas concretas.

## Limitaciones y advertencias

- Contenido para adultos: el repositorio está marcado como `not-for-all-audiences` y `nsfw: true`; no es apto para entornos de producción generalistas.
- Sesgos y contenido: el personaje está diseñado con atributos físicos fijos y un arquetipo concreto; el adaptador no está pensado para diversidad de representaciones.
- Deriva de identidad: la model card advierte de que la identidad se degrada más allá de ~10 segundos; hay que encadenar clips cortos en lugar de forzar tomas largas.
- Artefactos anatómicos: los movimientos rápidos de cámara deforman caderas y hombros; los primeros puntos de fallo bajo movimiento son articulaciones y dedos.
- Dependencia del token de disparo: sin `j-rogue` como primer token, el LoRA no aporta nada y el modelo base genera un personaje distinto.
- Sensibilidad al peso: por encima de 1,1 los tatuajes se saturan y la anatomía se endurece.
- Licencia: es una licencia personalizada ("other"). Según la publicación original, permite usar sin acreditar, compartir y vender fusiones, y vender lo generado, pero prohíbe resubir los pesos como propios. No es una licencia estándar reconocida (Apache, MIT, Llama, etc.), por lo que conviene revisar los términos completos antes de uso comercial.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin métricas de calidad ni validación comunitaria.
- Idiomas: no disponibles; no se documenta soporte multilingüe en prompts.

## Enlaces

- Hugging Face: https://huggingface.co/gnicartweet/j-rogue-ltx-nsfw
- Publicación original en Civitai: https://civitai.com/models/3082752
