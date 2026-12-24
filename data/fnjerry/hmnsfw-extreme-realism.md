# fnjerry/HMNSFW-Extreme-Realism

## Resumen

HMNSFW-Extreme-Realism (V3) es un adaptador LoRA de concepto publicado por fnjerry en Hugging Face, orientado a la generación de vídeo con contenido sexual explícito sobre el modelo base MiniMax H3 en su variante fl2va int8 convrot. El repositorio ocupa 0,6 GB y se distribuye bajo licencia "other", con etiquetas de concepto (`concept`, `minimax`, `penetration`, `sex`) y sin palabras disparadoras: el autor indica que basta con escribir prosa descriptiva.

El LoRA permite convertir prompts de texto en escenas con movimiento y audio sobre MiniMax H3, tanto en modo texto-a-vídeo (T2V) como imagen-a-vídeo (I2V), cubriendo un catálogo acotado de posiciones y acciones. La versión V3 se presenta como "Extreme Realism" y el autor la describe como la última iteración mayor prevista; la model card menciona también V2.5 (cerca de 1000 vídeos y más de 40 horas de entrenamiento) y versiones anteriores con la palabra disparadora `hmmotion`.

La relevancia es acotada: no es un modelo de lenguaje ni un modelo fundacional, sino un adaptador de estilo/concepto para un pipeline de vídeo generativo. Su interés técnico reside en las recomendaciones concretas de inferencia (fuerza 0.6–1.0, muestreador Euler, beta, 18 pasos, shift 12) y en las limitaciones documentadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de concepto sobre modelo de generación de vídeo (MiniMax H3 fl2va int8 convrot); arquitectura del modelo base no disponible |
| Parametros totales | no disponible (el repositorio pesa 0,6 GB, tamaño de los pesos LoRA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo, no de texto) |
| Tipos de cuantizacion | Base citada como fl2va int8 convrot; cuantizaciones del LoRA no disponibles |
| Idiomas soportados | no disponible |
| Licencia | other (términos no detallados en la información disponible) |
| Formato de pesos | no disponible (repositorio de 0,6 GB; formato de fichero no especificado) |

## Arquitectura y entrenamiento

Se trata de un LoRA (Low-Rank Adaptation) de concepto entrenado sobre MiniMax H3, un modelo de generación de vídeo con audio. El adaptador modifica el comportamiento del modelo base para producir escenas sexuales explícitas realistas a partir de prompts en prosa; el autor indica que no requiere palabras disparadoras en la V3 (en V2 y v1.0 se usaba `hmmotion`). La model card no detalla rango del LoRA, capas objetivo, hiperparámetros ni composición del dataset.

Sobre el entrenamiento solo hay cifras parciales referidas a V2.5: cerca de 1000 vídeos, unas 15 veces el dataset de V2, y más de 40 horas de entrenamiento. Para V3 no se publican datos de entrenamiento, ni si hubo etapas de refuerzo o preferencias. El autor recomienda usar el adaptador con fuerza 0.6–1.0, muestreador Euler con scheduler Beta (Simple y Normal también funcionan), 18 pasos y shift 12, sin Turbo LoRA (aunque señala que también funciona con Turbo LoRA). Para reescalado e interpolación de fotogramas propone los nodos RTX Super Resolution.

## Capacidades

- Generación de vídeo texto-a-vídeo (T2V) e imagen-a-vídeo (I2V) con contenido sexual explícito sobre MiniMax H3.
- Generación de audio asociado a la escena (según la descripción de la model card: "realistic sex scenes with audio and motion").
- Cobertura de un conjunto acotado de acciones y posturas: cowgirl, reverse cowgirl, doggy style, missionary, felaciones, monta de dildo, juego con dildo y masturbación.
- Respuesta a prompts en prosa descriptiva sin palabras disparadoras en V3.
- Control de intensidad del concepto mediante la fuerza del LoRA (0.6–1.0 en V3; 0.5–0.9 en V2.5).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Creación de clips para plataformas de contenido para adultos: el LoRA se aplica sobre MiniMax H3 con prompts en prosa detallada y los ajustes recomendados (Euler/Beta, 18 pasos, shift 12) para generar escenas con movimiento y audio.
- Pipelines de imagen-a-vídeo a partir de fotogramas clave: la model card señala que V2.5 obtiene buenos resultados en I2V con anatomía y movimiento coherentes, por lo que se puede partir de una imagen fija y animarla con el adaptador.
- Prototipado de flujos ComfyUI: el autor publica workflows gratuitos, plantillas de Runpod y guías de prompting automático, de modo que el LoRA puede integrarse en esos grafos para iterar prompts y fuerza del adaptador.
- Generación de variantes controladas por semilla: ante artefactos documentados (fallos anatómicos o grano), el flujo recomendado es cambiar la semilla manteniendo prompt y ajustes, lo que encaja en un proceso por lotes de búsqueda de semillas.
- Reelaboración de prompts largos y cinematográficos: el ejemplo de la model card muestra prompts con cámara, iluminación, diálogo y sonido ambiente, de modo que el adaptador sirve para pruebas de prompt engineering con descripciones de escena extensas.
- Integración con Turbo LoRA para reducir pasos de muestreo: el autor indica que funciona bien con Turbo LoRA, útil en entornos con presupuesto de cómputo limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el LoRA; el repositorio de pesos ocupa 0,6 GB, pero la VRAM depende del modelo base MiniMax H3, cuyo tamaño no se especifica en la información disponible.
- GPU recomendadas: no disponible a partir de la información; el autor publica una plantilla para desplegar MiniMax H3 en Runpod.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con workflows del autor, plantilla de Runpod y nodos RTX Super Resolution para reescalado e interpolación de fotogramas.
- Latencia y throughput: no disponibles. Ajustes de muestreo recomendados por el autor: Euler, Beta (Simple y Normal también válidos), 18 pasos, shift 12, fuerza del LoRA 0.6–1.0.

## Comparativa con modelos similares

| Modelo | Base | Versión / notas | Licencia | Disponibilidad |
|---|---|---|---|---|
| HMNSFW V3 – Extreme Realism | MiniMax H3 fl2va int8 convrot | Fuerza 0.6–1.0, sin trigger; considera última iteración mayor | other | Hugging Face y CivitAI |
| HMNSFW V2.5 | MiniMax H3 | Cerca de 1000 vídeos, más de 40 h de entrenamiento; I2V bueno | other | CivitAI |
| HMNSFW V2 (I2V/T2V) | MiniMax H3 | Trigger `hmmotion`; T2V con genitales deformados | other | CivitAI |
| HMNSFW v1.0 | MiniMax H3 | Primera versión; trigger `hmmotion` | other | CivitAI |

No se dispone de información sobre LoRAs de concepto equivalentes de otros autores para comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El autor documenta artefactos observados en pruebas: puede omitir el ano, tartamudear en el movimiento a fuerzas altas y generar vídeo con grano; la recomendación es cambiar la semilla y reintentar.
- En V2 con texto-a-vídeo el problema principal eran genitales deformados; la model card no garantiza que V3 elimine por completo ese riesgo en T2V.
- Los resultados varían según entorno, modelo base, prompting y fuerza del adaptador; no hay evaluación cuantitativa publicada.
- Contenido sexual explícito: el uso requiere verificación de edad y cumplimiento de la normativa aplicable; existen además restricciones de las plataformas de distribución y de la infraestructura de despliegue.
- Licencia "other" sin términos detallados en la información disponible: no puede asumirse permiso de uso comercial ni redistribución sin consultar el repositorio original y la licencia del modelo base.
- Idiomas soportados no especificados; la model card está en inglés.
- Modelo orientado a generación de vídeo: no es un LLM y no soporta tool calling, agentes ni razonamiento textual.
- La model card contiene enlaces promocionales y de afiliación del autor; deben tratarse como publicidad, no como documentación técnica.

## Enlaces

- Hugging Face: https://huggingface.co/fnjerry/HMNSFW-Extreme-Realism
- Página del modelo en CivitAI: https://civitai.com/models/2834417?modelVersionId=3446189
- Archivo en CivArchive: https://civarchive.com/models/2834417?modelVersionId=3446189
- Perfil del autor en CivitAI: https://civitai.com/user/HearmemanAI
- Workflows, plantillas y guías: https://hearmemanai.com
- Discord del autor: https://discord.gg/ZVWVhT43GW
- Plantilla de Runpod para MiniMax H3: https://get.runpod.io/minimax-template
- Tutorial de despliegue: https://civitai.red/articles/34593/deploying-minimax-h3-to-runpod-with-comfyui-workflows-and-auto-prompting
- Kit promocional "InfluencerMaxxing": https://hearmemanai.com/influencer-maxxing/?utm_source=civitai&utm_medium=referral&utm_campaign=influencer-maxxing
