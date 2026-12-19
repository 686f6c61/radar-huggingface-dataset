# Hearmeman/minimax-h3-loras

## Resumen

`Hearmeman/minimax-h3-loras` es una coleccion de adaptadores LoRA para el modelo de generacion de video MiniMax-H3, publicada por el usuario Hearmeman (HearmemanAI). No es un modelo base: son pesos adicionales en formato safetensors que se cargan sobre MiniMax-H3 para ensenar al modelo conceptos concretos de contenido explicito para adultos (anatomia y acciones), empaquetados como espejo de las publicaciones del autor en CivitAI.

El repositorio ocupa 6,8 GB e incluye mas de una docena de adaptadores individuales, con tamanos que van de 78 MB a 626 MB segun la version. Cada LoRA es de concepto unico y esta disenado para apilarse sobre LoRAs de personaje o escena ya existentes, de modo que el usuario pueda combinar identidad y accion. La model card documenta triggers, fuerzas recomendadas y checksums SHA-256 que coinciden con las versiones publicadas en CivitAI.

Su relevancia practica es acotada pero real para quien ya trabaja con MiniMax-H3: ofrece acceso directo a los pesos mediante URLs `resolve` sin necesidad de cuenta, algo que CivitAI no facilita. El contenido es explicitamente NSFW y la licencia es la MiniMax-H3 Community License, no una licencia abierta estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax-H3; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (adaptadores de 78 MB a 626 MB por fichero) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community-license (etiquetada como "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los ficheros son adaptadores LoRA que modifican los pesos de MiniMax-H3, un modelo de generacion de video texto-a-video e imagen-a-video. La model card distingue dos familias segun el tipo de entrenamiento: adaptadores de accion entrenados sobre video (por ejemplo HMNSFW V3, HMCumshot V4, HMSquirt v0.1) y adaptadores de anatomia entrenados sobre imagenes fijas (HMPussy V2, Vagina_minimax-h3_epoch20). Los tamanos de fichero reflejan esa diferencia: los de anatomia rondan 78 MB y los de accion llegan a 596-626 MB, lo que sugiere distinto rango o numero de modulos adaptados.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas del adaptador. La model card si especifica parametros de inferencia por adaptador: palabras trigger (por ejemplo `hmmotion`, `cumshot`, `hmsquirt`, `Pussy`), fuerzas recomendadas entre 0,35 y 1,0, y en un caso la necesidad de cargar dos ficheros simultaneamente (`vagassist_e40.safetensors` y `hmpussy_v6_epoch30.safetensors`). Los checksums SHA-256 coinciden con las versiones publicadas en CivitAI.

## Capacidades

- Generacion de video a partir de texto e imagen sobre MiniMax-H3, con contenido explicito para adultos.
- Ensenanza de conceptos de anatomia (adaptadores stills-trained) y de acciones (adaptadores video-trained).
- Apilamiento con LoRAs de personaje o escena existentes, ya que cada adaptador es de concepto unico.
- Control de intensidad mediante fuerza de LoRA, con rangos documentados por adaptador.
- Integracion con ComfyUI: la model card enlaza workflows de ComfyUI para imagen-a-video con MiniMax-H3.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues; el modelo base es de video, no de texto.

## Casos de uso

- Produccion de video para adultos en flujos ComfyUI: cargar un adaptador de accion sobre MiniMax-H3 con la fuerza indicada (0,6-1,0 en HMNSFW V3) y anadirlo a un LoRA de personaje para generar clips coherentes con una identidad fija.
- Creacion de contenido para plataformas de suscripcion: combinar un adaptador de anatomia (HMPussy V2) con un LoRA de personaje para mantener consistencia visual entre tomas y episodios.
- Prototipado rapido de escenas: usar los adaptadores de accion con trigger `hmmotion` a fuerza 0,5-0,9 para iterar sobre movimientos concretos sin reentrenar el modelo base.
- Automatizacion de pipelines de generacion por lotes: descargar los pesos via URL `resolve` sin cuenta y alimentar un runner en Runpod con la plantilla que el autor publica.
- Investigacion sobre apilamiento de LoRAs: el repositorio ofrece pares de adaptadores con fuerzas documentadas y checksums verificables, util para estudiar interferencia entre adaptadores de concepto unico.
- Evaluacion de contenido NSFW en entornos controlados: usar los adaptadores para probar filtros y clasificadores de seguridad sobre salidas de MiniMax-H3 con contenido explicito conocido.
- Reproduccion de resultados de CivitAI: los checksums SHA-256 permiten verificar que los pesos descargados coinciden exactamente con las versiones publicadas, util para auditoria de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base MiniMax-H3 y de la precision de carga, no de los LoRA (que anaden solo 78-626 MB por adaptador).
- GPU recomendadas: no disponible. El autor menciona plantillas de despliegue en Runpod, lo que sugiere GPUs de datacenter o cloud, pero no especifica modelos.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: ComfyUI (con workflows publicados por el autor), Runpod (plantilla del autor). No se documentan vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no aplican a un modelo de video.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hearmeman/minimax-h3-loras | LoRA NSFW sobre MiniMax-H3 | 78-626 MB por adaptador | No disponible | minimax-h3-community-license | Hugging Face y CivitAI |
| MiniMaxAI/MiniMax-H3 | Modelo base texto-a-video | No disponible | No disponible | minimax-h3-community-license | Hugging Face |
| LoRAs NSFW de otros autores para MiniMax-H3 | LoRA | No disponible | No disponible | variable | CivitAI principalmente |

No se dispone de datos de rendimiento ni de parametros del modelo base en la informacion proporcionada, por lo que la comparativa se limita a tipo, licencia y canal de distribucion.

## Limitaciones y advertencias

- Contenido explicitamente NSFW: el repositorio esta etiquetado `not-for-all-audiences` y `nsfw`; no es apto para entornos de produccion generalistas ni para usuarios no verificados.
- Licencia restrictiva: la MiniMax-H3 Community License no es una licencia abierta estandar; hay que revisar sus terminos antes de cualquier uso comercial.
- Dependencia total del modelo base: los LoRA no funcionan sin MiniMax-H3 y heredan todas sus limitaciones de contexto, resolucion y duracion de video.
- Riesgo de alucinacion y artefactos: como cualquier LoRA de concepto unico, puede producir deformaciones anatomicas o transiciones incoherentes, especialmente con fuerzas altas o al apilar varios adaptadores.
- Fuerzas y triggers especificos: usar valores fuera de los rangos documentados (por ejemplo `hmmotion` por encima de 0,9) puede degradar la calidad; algunos adaptadores requieren cargar dos ficheros a la vez.
- Un adaptador no esta espejado: HMMisDog v1.0 solo esta en CivitAI, no en este repositorio.
- Sin datos de sesgos, idiomas ni benchmarks: no se puede evaluar el comportamiento multilingue ni la calidad objetiva de las salidas con la informacion disponible.
- Model card con fines promocionales: incluye enlaces a productos y plantillas de pago del autor; no debe interpretarse como documentacion tecnica neutral.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hearmeman/minimax-h3-loras
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Perfil del autor en CivitAI: https://civitai.com/user/HearmemanAI
- HMNSFW V4 en CivitAI: https://civitai.com/models/2834417?modelVersionId=3516839
- HMCumshot V4 en CivitAI: https://civitai.com/models/2857340?modelVersionId=3515758
- HMMasturbation v2.0 en CivitAI: https://civitai.com/models/2893742?modelVersionId=3310312
- HMMisDog v1.0 en CivitAI: https://civitai.com/models/2924146?modelVersionId=3308736
- HMPussy V2 en CivitAI: https://civitai.com/models/2846342?modelVersionId=3436891
- Workflow ComfyUI imagen-a-video: https://hearmemanai.com/comfyui-workflows/minimax-h3-image-to-video/
- Plantilla de Runpod: https://get.runpod.io/minimax-template
- Discord del autor: https://discord.gg/ZVWVhT43GW
- Sitio del autor: https://hearmemanai.com/
