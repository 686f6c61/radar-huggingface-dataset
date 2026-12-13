# exa-quants/Stylus-4B-oQ8e

## Resumen

Stylus-4B-oQ8e es una cuantizacion de 8 bits del modelo Stylus-4B, desarrollado por exalandru y distribuido en formato cuantizado por exa-quants. Stylus es un reescritor de prompts especializado: recibe una idea vaga escrita en cualquier idioma, junto con el nombre del modelo de generacion objetivo, y devuelve el prompt final en el formato exacto que ese modelo espera (parrafo descriptivo, lista de tags, caption estructurado o JSON). El modelo base es de tipo gemma4 segun los tags del repositorio.

La relevancia de este modelo radica en su especializacion y su tamano contenido: con 4B parametros (7.463.013.418 parametros reales en los safetensors) puede ejecutarse en local sobre Apple Silicon mediante la libreria MLX, lo que lo hace adecuado para integrarse en aplicaciones de escritorio de generacion de imagen, video y audio. Cubre 34 modelos objetivo distintos, cada uno con sus propias reglas de formato.

Esta variante concreta, oQ8e, es una cuantizacion de 8 bits (aproximadamente 8 bits por peso) publicada en formato MLX/safetensors, con un tamano de repositorio de 8.0 GB. Esta pensada para inferencia en hardware Apple con el stack MLX u oMLX, y mantiene la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia gemma4, segun tags del repo) |
| Parametros totales | 7.463.013.418 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e (8 bits por peso); existen variantes oQ4e (4.801 bits/peso, 4.48 GB) y oQ5e en el mismo espacio de nombres |
| Idiomas soportados | no disponible (la model card afirma soporte de "cualquier idioma" de entrada, sin listado oficial) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base mas alla de los tags del repositorio, que lo etiquetan como "gemma4". Se trata, por tanto, de un transformer de la familia Gemma en su cuarta iteracion segun dicha etiqueta, aunque la model card no documenta la configuracion de capas, dimensiones ocultas ni mecanismos de atencion concretos.

Tampoco se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. La model card describe el comportamiento esperado (reescritura de prompts hacia 34 objetivos distintos) y las instrucciones de uso, pero no el proceso de entrenamiento. La cuantizacion oQ8e aplicada por exa-quants reduce los pesos a 8 bits para inference en MLX, sin que se detallen las tecnicas exactas de cuantizacion (por ejemplo, si es post-entrenamiento con calibracion o con outliers preservados).

## Capacidades

- Reescritura de prompts para 34 modelos objetivo de imagen, video, cancion y musica, cada uno con su formato propio (prosa descriptiva, tags, caption estructurado o JSON).
- Acepta entrada en cualquier idioma y produce la salida en el formato que espera el modelo destino.
- Salida limpia: solo el prompt, sin preambulo, explicacion ni advertencias.
- Conversacion de un solo turno por peticion, con un system prompt fijo.
- Responde preguntas sobre si mismo y sobre la Quantum Suite cuando la peticion no incluye linea `Target:`.
- Modo thinking deshabilitado en la plantilla de chat (las etiquetas think no tienen efecto si se activan en el cliente).
- No escribe parametros de generacion (aspect ratio, duracion, seed) dentro del prompt; esos se pasan aparte al modelo destino.
- Capacidades de generacion de texto generales heredadas del modelo base, aunque el ajuste esta orientado a la tarea de reescritura.

## Casos de uso

- Integracion en aplicaciones de generacion de imagen: Quantum Image Studio usa Stylus como reescritor de prompts integrado; el modelo transforma una idea breve en el prompt detallado que espera el modelo de difusion, con descarga e instalacion automatica desde la hoja de Models.
- Composicion musical asistida: Quantum Music Composer emplea Stylus para convertir descripciones vagas en prompts adaptados a modelos de cancion y musica, con presupuesto de tokens especifico (1.400 para musica y canciones).
- Generacion de video: con objetivos como ltx y opciones de duracion, Stylus produce prompts de video con un presupuesto de 1.100 tokens, adecuado para pipelines de texto-a-video.
- Herramienta local de escritorio para creadores: al ejecutarse en un portatil Apple Silicon via MLX, permite reescribir prompts sin conexion ni coste de API, con temperatura 0.2 y top_p 0.95 como ajustes recomendados.
- Automatizacion de pipelines creativos por lotes: mediante la API compatible con OpenAI de oMLX, se puede invocar el modelo desde scripts para procesar lotes de ideas y generar prompts en formato JSON (presupuesto de 1.800 tokens) para objetivos que lo requieran.
- Prototipado de interfaces conversacionales especializadas: el system prompt fijo y la convencion `Target: <modelo>` facilitan construir un frontend ligero que enrute peticiones a distintos modelos generativos segun el objetivo indicado.
- Educacion y experimentacion con cuantizacion: la disponibilidad de variantes oQ4e, oQ5e y oQ8e permite estudiar el compromiso entre tamano (4.48 GB frente a 8.0 GB) y calidad de salida en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 8.0 GB en oQ8e; en Apple Silicon se necesita memoria unificada suficiente para cargar los pesos mas el contexto (orientativamente 10-12 GB libres).
- Hardware objetivo: Apple Silicon con MLX; la model card indica que "runs on a laptop" (4B parametros).
- GPU dedicadas: no se documenta soporte CUDA en la informacion disponible; el formato es MLX/safetensors para Apple Silicon.
- Opciones de despliegue: mlx-lm (Python), oMLX u otro servidor con API compatible con OpenAI, y las aplicaciones Quantum Image Studio y Quantum Music Composer.
- Latencia y throughput: no disponibles.
- Presupuestos de tokens recomendados: 700 para prosa de imagen y tags, 1.800 para objetivos JSON, 1.100 para video, 1.400 para musica y canciones; penalizacion de repeticion de 1.1 sobre los ultimos 64 tokens solo para el objetivo `anima`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Stylus-4B-oQ8e | 7.463.013.418 (4B nominales) | no disponible | MLX safetensors, 8 bits | apache-2.0 | Reescritor de prompts para 34 objetivos |
| Stylus-4B-oQ4e | no disponible | no disponible | MLX safetensors, 4.801 bits/peso | apache-2.0 | Variante mas ligera (4.48 GB) del mismo modelo |
| Stylus-4B-oQ5e | no disponible | no disponible | MLX safetensors, 5 bits | apache-2.0 | Variante intermedia del mismo modelo |

No se dispone de informacion sobre modelos alternativos de reescritura de prompts con los que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera de la tarea de reescritura de prompts no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion de detalles: la propia model card advierte que con temperatura 1 (el valor por defecto habitual en clientes de chat) "Stylus starts inventing details"; se recomienda 0.2 o 0.
- El modo thinking esta deshabilitado en la plantilla de chat; activarlo en el cliente no tiene efecto.
- No gestiona parametros de generacion (aspect ratio, duracion, seed): deben pasarse por separado al modelo destino.
- Idiomas soportados no listados oficialmente, aunque se afirma entrada en cualquier idioma.
- Longitud de contexto no documentada; los presupuestos de tokens de salida son especificos por tipo de objetivo.
- Licencia Apache 2.0 permite uso comercial, pero se desconoce si el modelo base impone restricciones adicionales no reflejadas en el repo cuantizado.
- Variante ligada a Apple Silicon (MLX): no es directamente desplegable en stacks CUDA sin conversion.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/Stylus-4B-oQ8e
- Modelo base: https://huggingface.co/exalandru/Stylus-4B
- Variante oQ4e: https://huggingface.co/exa-quants/Stylus-4B-oQ4e
- Pagina de producto: https://exalandru.com/stylus-4b
- Logo del modelo: https://huggingface.co/exalandru/Stylus-4B/resolve/main/assets/stylus-4b-logo.png
