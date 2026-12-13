# exa-quants/Stylus-4B-oQ6e

## Resumen

Stylus 4B oQ6e es una cuantizacion de 6 bits del modelo Stylus 4B, un reescritor de prompts especializado desarrollado por exalandru y distribuido en formato cuantizado por exa-quants. El modelo transforma una idea escrita en lenguaje natural, en cualquier idioma, en el prompt final que espera un modelo generativo concreto (imagen, video, musica o audio), respetando las reglas de formato de cada destino: parrafo descriptivo, lista de etiquetas, caption estructurado o JSON.

El modelo base se presenta como una variante de 4B parametros orientada a ejecucion local en portatiles. Esta version concreta emplea cuantizacion oQ6e (aproximadamente 6 bits por peso) en formato MLX, pensada para Apple Silicon, con un total real de 7.463.013.418 parametros almacenados y un repositorio de 6,3 GB. La licencia es Apache 2.0.

Su relevancia practica radica en la especializacion: cubre 34 modelos destino con reglas de formato propias y esta integrado en las aplicaciones Quantum Image Studio y Quantum Music Composer como reescritor de prompts. No es un modelo conversacional general, sino una herramienta de un solo turno cuyo objetivo es devolver unicamente el prompt final, sin preambulos ni explicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta gemma4 en el repositorio; detalles no disponibles) |
| Parametros totales | 7.463.013.418 (pesos almacenados en safetensors) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e, aproximadamente 6 bits por peso (variantes oQ4e y oQ5e publicadas por separado) |
| Idiomas soportados | no disponible; acepta ideas de entrada en cualquier idioma segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de la etiqueta gemma4 asociada al modelo base, por lo que se trata presumiblemente de una familia transformer de tipo Gemma, sin confirmacion explicita de capas, atencion o dimensiones. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El dato verificable es el proceso de cuantizacion: esta version aplica cuantizacion oQ6e sobre el modelo exalandru/Stylus-4B, generando pesos MLX optimizados para Apple Silicon.

El comportamiento del modelo esta fuertemente condicionado por su plantilla de chat: el system prompt es fijo y define el rol de reescritor de prompts, el mensaje de usuario sigue el formato `Target: <modelo>` seguido de una linea en blanco y la idea original, y la respuesta debe contener solo el prompt final. Las etiquetas think estan deshabilitadas en la plantilla de chat, de modo que activarlas en un cliente no tiene efecto. La model card recomienda temperatura 0.2, top_p 0.95 y top_k 64, y advierte de que valores cercanos a 1 hacen que el modelo invente detalles.

## Capacidades

- Reescritura de prompts para 34 modelos destino de imagen, video, cancion y musica, cada uno con su formato propio.
- Generacion de prompts en prosa descriptiva, listas de etiquetas, captions estructurados y JSON.
- Entrada multilingue: acepta la idea en cualquier idioma y produce el prompt en el formato que espera el destino.
- Salida estrictamente limitada al prompt, sin preambulos, explicaciones ni advertencias.
- Respuesta a preguntas sobre si mismo y sobre la Quantum Suite cuando la peticion no incluye linea `Target:`.
- Ejecucion local en portatiles gracias a su tamano y a la cuantizacion de 6 bits.
- Sin soporte documentado de tool calling, function calling, agentes, vision ni audio de entrada.

## Casos de uso

- Generacion de imagenes con modelos de difusion: el usuario escribe una idea breve y el modelo la expande en un parrafo descriptivo con encuadre, iluminacion, paleta y composicion, listo para pegar en el modelo de imagen.
- Creacion de video generativo: con destinos como ltx y una duracion indicada, produce prompts de 1.100 tokens aproximadamente adaptados a las convenciones del modelo de video.
- Composicion musical y de canciones: genera prompts de hasta 1.400 tokens para modelos de musica, respetando la estructura que cada destino espera.
- Prompts en formato JSON: para destinos que requieren estructuras de hasta 1.800 tokens, el modelo emite el JSON completo sin texto adicional.
- Traduccion de ideas entre idiomas y formatos: un usuario que escribe en frances o espanol obtiene el prompt final en el formato y registro que exige un modelo concreto.
- Integracion en aplicaciones de escritorio: Quantum Image Studio y Quantum Music Composer lo usan como reescritor integrado, descargandolo desde la hoja de modelos de la app.
- Automatizacion de pipelines creativos: mediante una API compatible con OpenAI servida localmente, se puede encadenar la reescritura de prompts con la generacion posterior sin intervencion manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 6,3 GB, por lo que se necesita espacio suficiente para cargar los pesos; en Apple Silicon se emplea memoria unificada.
- GPU recomendadas: no hay datos especificos; el formato MLX esta orientado a Apple Silicon (series M1, M2, M3 y M4).
- Cabe en hardware de consumo: la model card indica que funciona en un portatil; las variantes oQ4e (4,48 GB) y oQ5e reducen aun mas el requisito.
- Opciones de despliegue: mlx-lm directamente en Python, oMLX u otro servidor con API compatible con OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stylus-4B-oQ6e | 7.463.013.418 pesos almacenados | no disponible | MLX safetensors, 6 bits | Apache 2.0 | Hugging Face |
| Stylus-4B-oQ5e | no disponible | no disponible | MLX safetensors, 5 bits | Apache 2.0 | Hugging Face |
| Stylus-4B-oQ4e | no disponible | no disponible | MLX safetensors, 4,801 bits por peso | Apache 2.0 | Hugging Face |
| exalandru/Stylus-4B | 4B (nominal) | no disponible | safetensors sin cuantizar | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre modelos de reescritura de prompts comparables de otros autores.

## Limitaciones y advertencias

- Modelo de proposito muy especifico: no es un asistente general y su utilidad fuera de la reescritura de prompts es limitada.
- Riesgo de invencion de detalles con temperaturas altas; la model card recomienda evitar el valor por defecto de 1 en clientes de chat.
- Las etiquetas think estan deshabilitadas en la plantilla de chat y no pueden activarse desde el cliente.
- No escribe parametros de generacion como aspect ratio, duracion o semilla en el prompt; deben pasarse al modelo destino por separado.
- No hay informacion sobre sesgos, idiomas soportados de forma verificada ni evaluaciones de calidad.
- La cuantizacion de 6 bits puede degradar ligeramente la fidelidad respecto al modelo base sin cuantizar.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base exalandru/Stylus-4B.
- El formato MLX limita el despliegue a entornos Apple Silicon o a servidores que lo soporten.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exa-quants/Stylus-4B-oQ6e
- Modelo base: https://huggingface.co/exalandru/Stylus-4B
- Variante oQ4e: https://huggingface.co/exa-quants/Stylus-4B-oQ4e
- Pagina de producto: https://exalandru.com/stylus-4b
