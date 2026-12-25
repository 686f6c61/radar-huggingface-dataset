# leinops/LTX-2.5-uncensored-v1.1-FP8

## Resumen

LTX-2.5-uncensored-v1.1-FP8 es una compilacion pre-fusionada del modelo de generacion de video LTX Video 2.5 de Lightricks, publicada por el usuario leinops en Hugging Face. Sobre los pesos base se han integrado cinco fine-tunes mediante LoRA: Eros10 NSFW (fuerza 0,7), DMD Distilled (1,0), LTX Video IC-LoRA (0,7), IC-LoRA Detailer (0,45) e Img2Vid LoRA (0,45), lo que da lugar a una variante orientada a generacion de video sin censura de contenido y a la reduccion del numero de pasos de muestreo.

El paquete incluye un text encoder Gemma4 12B sin censura con las proyecciones de LTX ya integradas, cuantizado en int8, y los pesos del modelo de difusion en formato FP8 escalado, con una variante GGUF adicional. Los metadatos del Hub registran 21.004.025.600 parametros en los pesos completos y un tamano de repositorio de 166,9 GB. La ficha esta etiquetada como `not-for-all-audiences` por el caracter explicito de parte de su contenido.

Su relevancia radica en que permite ejecutar un pipeline de video texto-a-video, imagen-a-video, video-a-video y audio-a-video en 4 pasos (8 para maxima calidad) sin descargar ficheros auxiliares de encoder, algo poco habitual en variantes comunitarias de modelos de video. La licencia figura como desconocida, lo que condiciona cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para video (familia LTX-2.5) con text encoder Gemma4 12B; arquitectura interna detallada no disponible |
| Parametros totales | 21.004.025.600 (pesos completos segun metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 escalado (`fp8_scaled`) y GGUF; text encoder en int8 |
| Idiomas soportados | No disponibles (los prompts de ejemplo estan en ingles) |
| Licencia | Desconocida (`license: unknown`) |
| Formato de pesos | Safetensors/FP8 y GGUF |
| Modelo base | Lightricks/LTX-2.5, TenStrip/LTX2.3-10Eros, TenStrip/LTX2.3_DMD_Lora |
| Modalidades de entrada | Texto, imagen, video y audio |
| Pasos de muestreo | 4 pasos (minimo), 8 pasos (calidad maxima) |
| Biblioteca | gguf |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia LTX Video 2.5 de Lightricks, un modelo de difusion para generacion de video con soporte de audio sincronizado. La tuberia se compone de un text encoder Gemma4 de 12B parametros, heredeado sin censura y con las proyecciones de LTX preintegradas en int8, y un modelo de difusion de aproximadamente 21.000 millones de parametros convertido a FP8 escalado para acelerar la inferencia.

El entrenamiento combina el modelo base oficial con cinco adaptadores LoRA fusionados directamente en los pesos: Eros10 NSFW para contenido explicito y coherencia, DMD Distilled para reducir pasos de generacion y mejorar la preservacion facial en imagen-a-video, el IC-LoRA oficial de LTXV para adherencia a imagenes de referencia, el IC-LoRA Detailer para control video-a-video sobre texto-a-video e imagen-a-video, y el adaptador Img2Vid de LTX-2. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (T2V), imagen (I2V), video (V2V) y audio (A2V), ademas de las modalidades FL2VA, T2VA, I2VA y REF2VA.
- Generacion de audio integrada: voz, efectos de sonido y ambiente, con control mediante etiquetas de plantilla.
- Multi-shot: el prompt puede describir cortes de plano, por ejemplo un plano cercano frontal que pasa a un plano general trasero.
- Control de audio fino con la plantilla IC-LoRA: bloques `[VISUAL]`, `[SPEECH]` y `[SOUNDS]`, y marcadores entre corchetes para vocalizaciones ([screams], [laughs], [sighs], [grunts]).
- Control de musica de fondo mediante la palabra `unscored` (el modelo ignora la negacion "no music").
- Generacion rapida en 4 pasos gracias al DMD Distilled LoRA.
- Mejor seguimiento de instrucciones y preservacion facial en imagen-a-video respecto a v1 y al modelo original.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por tratarse de un modelo generativo de video y no de un LLM conversacional.

## Casos de uso

- Generacion de video publicitario a partir de texto: con 4 a 8 pasos de muestreo y descripcion multi-shot se pueden producir planos de producto con camara controlada y musica de fondo, reduciendo el coste frente a pipelines de mayor numero de pasos.
- Animacion de retratos o personajes desde una sola imagen: el Img2Vid LoRA y el DMD Distilled estan integrados para mejorar la coherencia facial y el seguimiento de instrucciones en modo imagen-a-video.
- Doblaje y locucion sintetica en video: la modalidad texto+a+video permite generar voz hablada sincronizada con el movimiento labial descrito en el prompt, util para prototipos de contenido formativo o de entretenimiento.
- Posproduccion y retoque de video (video-a-video): el IC-LoRA Detailer a fuerza 0,45 permite aplicar estilo, iluminacion o cambios controlados sobre footage existente manteniendo la estructura temporal.
- Generacion de clips con audio ambiente y efectos: la etiqueta `[SOUNDS]` posibilita producir b-roll con sonido de motor, lluvia u otros efectos sin pista musical, usando `unscored`.
- Experimentacion artistica sin restricciones de contenido: la variante sin censura con el LoRA Eros10 esta disenada para proyectos creativos que requieren contenido adulto o explicito, siempre que la legislacion local lo permita.
- Evaluacion comparativa de cuantizaciones: al publicarse en FP8 escalado y GGUF, sirve como banco de pruebas para medir el impacto de la cuantizacion sobre coherencia temporal y fidelidad facial en modelos de video de ~21B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card se limita a indicar que 8 pasos producen la mejor calidad y que 4 pasos son suficientes, sin cifras de FVD, CLIP-score ni comparativas numericas.

## Requisitos de hardware

- Los 21.004.025.600 parametros del modelo de difusion en FP8 escalado ocupan del orden de 21 GB de VRAM solo en pesos; el text encoder Gemma4 12B en int8 anade aproximadamente 12 GB, si bien el autor no desglosa el consumo pico conjunto.
- Con cuantizacion GGUF de 4 bits, los pesos del difusor bajan a una horquilla estimada de 10-12 GB, lo que situaria el conjunto cerca de 22-24 GB con el encoder en int8; el autor no publica cifras exactas.
- GPU recomendadas: H100 o A100 de 80 GB para inferencia desahogada con todas las modalidades; series RTX 4090 o RTX Ada de 24 GB solo si se aplica GGUF y se descarga el encoder a CPU durante la fase de codificacion de texto.
- No es viable en GPU de consumo con menos de 16 GB con la configuracion publicada.
- Opciones de despliegue: la model card menciona ComfyUI en los ejemplos y el formato GGUF, lo que habilita llama.cpp/ComfyUI-GGUF; no se menciona soporte explicito de vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El unico dato es la reduccion a 4 pasos de muestreo, sostenida por el DMD Distilled LoRA.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidades | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| leinops/LTX-2.5-uncensored-v1.1-FP8 | 21,0B (difusor) + Gemma4 12B | T2V, I2V, V2V, A2V | 4-8 | Desconocida | HF, repo 166,9 GB |
| Lightricks/LTX-2.5 (base oficial) | No disponible en la informacion proporcionada | T2V, I2V, con audio | No disponible | No disponible | HF |
| TenStrip/LTX2.3-10Eros | No disponible | No disponible | No disponible | No disponible | HF |
| TenStrip/LTX2.3_DMD_Lora | No disponible (LoRA) | No disponible | No disponible | No disponible | HF |

La comparativa directa con otros modelos de video del mismo tamano (Wan, HunyuanVideo, Veo) no puede elaborarse porque la informacion proporcionada no incluye sus parametros ni resultados.

## Limitaciones y advertencias

- Licencia desconocida: no hay permiso explicito de uso comercial, lo que impide valorar si puede desplegarse en producto sin consultar al titular de la obra derivada (Lightricks/LTX-2.5).
- Riesgo de alucinacion visual y temporal: como modelo de difusion, puede generar anatomias deformadas, objetos inconsistentes entre fotogramas y texto ilegible en escena; no se publican tasas de fallo.
- El contenido es explicitamente no apto para todos los publicos (`not-for-all-audiences`); no debe exponerse en entornos sin control de edad ni desplegarse en servicios publicos sin filtrado.
- Control de audio limitado: el modelo ignora la instruccion "no music" y exige el termino `unscored`, segun la propia model card.
- Los buenos resultados dependen de respetar la plantilla IC-LoRA con `[VISUAL]`, `[SPEECH]` y `[SOUNDS]`; omitirla degrada la adherencia al prompt.
- Consumo de recursos elevado: el repositorio ocupa 166,9 GB y el difusor en FP8 requiere del orden de 21 GB de VRAM, lo que restringe el uso a estaciones de trabajo o servidores.
- Idiomas soportados no documentados; todos los ejemplos de la model card estan en ingles y no hay evidencia de calidad en castellano.
- Reputacion del autor: 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad ni evaluaciones independientes publicadas.
- Fecha de creacion y actualizacion (25 de diciembre de 2026) muy reciente; conviene verificar posibles correcciones posteriores del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/leinops/LTX-2.5-uncensored-v1.1-FP8
- Modelo base oficial: https://huggingface.co/Lightricks/LTX-2.5
- Fine-tune Eros10: https://huggingface.co/TenStrip/LTX2.3-10Eros
- LoRA DMD: https://huggingface.co/TenStrip/LTX2.3_DMD_Lora
- Repositorio de muestras citado en la model card: https://huggingface.co/ChrisColeTech/LTX-2.5-uncensored-v1.1-FP8
