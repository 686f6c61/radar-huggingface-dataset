# Hearmeman/minimax-h3-loras

## Resumen

MiniMax-H3 NSFW LoRAs es una coleccion de adaptadores LoRA publicada por el usuario Hearmeman (HearmemanAI) sobre el modelo base MiniMax-H3, un modelo de generacion de video texto-a-video e imagen-a-video de MiniMax. El repositorio no contiene un modelo autonomo, sino un conjunto de adaptadores de bajo rango que ensenan al modelo base conceptos especificos de anatomia y acciones de caracter explicito. Los adaptadores se dividen en dos familias: adaptadores de anatomia entrenados sobre imagenes fijas y adaptadores de accion entrenados sobre video.

El repositorio actua como espejo de los LoRA publicados en CivitAI, con sumas de comprobacion SHA-256 identicas, para permitir la descarga directa mediante URL `resolve` sin necesidad de cuenta. El tamano total del repositorio es de 5,4 GB y acumula 96.073 descargas y 181 me gusta en el momento de la consulta. La libreria declarada es `minimax-h3` y el pipeline es `text-to-video`.

La relevancia de esta ficha es doble: por un lado documenta el ecosistema de adaptadores que ha crecido alrededor de MiniMax-H3; por otro, sirve de ejemplo de las practicas de publicacion de contenido para adultos en Hugging Face, con etiquetado `not-for-all-audiences` y una licencia comunitaria especifica. No se dispone de informacion sobre la arquitectura interna del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre el modelo base MiniMax-H3; arquitectura del base no disponible |
| Parametros totales | no disponible (adaptadores individuales de 78 MB a 626 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores LoRA, no un modelo completo. Cada archivo `.safetensors` es un adaptador de bajo rango que se carga sobre el modelo base MiniMax-H3. La model card distingue explicitamente dos tipos de adaptador segun el material de entrenamiento: los adaptadores de anatomia estan entrenados sobre imagenes fijas (stills-trained) y los adaptadores de accion estan entrenados sobre video (video-trained). Esta distincion es relevante porque determina el comportamiento esperado: los primeros fijan la apariencia de una parte del cuerpo, los segundos ensenan movimiento.

Los adaptadores son de concepto unico y estan disenados para apilarse, de modo que se combinan con LoRA de personaje o de escena ya existentes. La model card indica que los archivos con coincidencia en CivitAI tienen sumas SHA-256 identicas, lo que permite verificar la integridad de las descargas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas del modelo base. Tampoco se detalla el rango ni el alpha de los adaptadores.

## Capacidades

- Generacion de video a partir de texto (text-to-video) mediante el modelo base MiniMax-H3.
- Generacion de video a partir de imagen (image-to-video), segun las etiquetas del repositorio.
- Ensenanza de conceptos de anatomia con adaptadores entrenados sobre imagenes fijas.
- Ensenanza de acciones y movimiento con adaptadores entrenados sobre video.
- Apilamiento de adaptadores: los LoRA de anatomia y accion se combinan con LoRA de personaje o escena.
- Control de intensidad mediante el parametro de fuerza (strength), con rangos publicados por adaptador (por ejemplo 0,6 a 1,0 para HMNSFW V3, o 0,5 o menos para HMNSFW V2).
- Uso de palabras de activacion (trigger words) especificas por adaptador, como `hmmotion`, `cumshot`, `hmsquirt`, `pussy`, `inniepussy`, `tits` o `HMPenis`.
- Integracion con ComfyUI, segun las etiquetas del repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues para estos adaptadores.

## Casos de uso

- Produccion de video para adultos con ComfyUI: el adaptador se carga en el grafo de ComfyUI sobre el modelo base MiniMax-H3 y se activa con la palabra clave correspondiente para generar clips de tematica concreta.
- Creacion de personajes consistentes en series de video: al apilar un LoRA de anatomia con un LoRA de personaje, se mantiene la coherencia visual del personaje a lo largo de varias generaciones.
- Control de movimiento en escenas de video: los adaptadores de accion entrenados sobre video permiten dirigir el movimiento del cuerpo con una fuerza ajustable entre 0,5 y 1,0, lo que facilita variaciones graduales del resultado.
- Investigacion sobre apilamiento de LoRA: el repositorio ofrece un caso documentado de combinacion de adaptadores de concepto unico con fuerzas distintas, util para estudiar la interferencia entre adaptadores.
- Verificacion de integridad de pesos: las sumas SHA-256 publicadas permiten comprobar que los archivos descargados coinciden con las versiones de CivitAI, util en pipelines automatizados de descarga.
- Despliegue en infraestructura cloud: la model card enlaza una plantilla de Runpod para desplegar MiniMax-H3, lo que facilita ejecutar los adaptadores en GPU alquiladas sin montar el entorno localmente.
- Espejo de descarga sin cuenta: el repositorio permite obtener los pesos con una URL `resolve` directa, util para scripts de CI o entornos sin autenticacion en CivitAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base MiniMax-H3, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible. La model card enlaza una plantilla de Runpod, lo que sugiere despliegue en GPU cloud, pero no especifica modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (etiqueta del repositorio) y plantilla de Runpod enlazada en la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Espacio en disco: el repositorio completo ocupa 5,4 GB; los adaptadores individuales van de 78 MB a 626 MB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hearmeman/minimax-h3-loras | Coleccion de LoRA sobre MiniMax-H3 | no disponible | no disponible | minimax-h3-community-license | Hugging Face y CivitAI |
| MiniMaxAI/MiniMax-H3 | Modelo base texto-a-video | no disponible | no disponible | minimax-h3-community-license | Hugging Face |
| Otros LoRA de la comunidad sobre MiniMax-H3 | Adaptadores | no disponible | no disponible | variable | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Contenido para adultos: el repositorio esta etiquetado `not-for-all-audiences` y contiene material explicito; no es apto para uso general ni para entornos sin control de edad.
- Licencia restrictiva: la licencia `minimax-h3-community-license` impone condiciones que deben revisarse antes de cualquier uso comercial; no se detallan en la informacion proporcionada.
- Dependencia del modelo base: los adaptadores no funcionan de forma autonoma; requieren MiniMax-H3 y su licencia.
- Riesgo de alucinacion y artefactos: no se documentan tasas de fallo ni de artefactos visuales en la generacion.
- Fuerza de apilamiento sensible: la model card advierte que los adaptadores se apilan y que la fuerza debe ajustarse por adaptador; valores fuera de rango pueden degradar el resultado.
- Cobertura de idiomas no documentada: no se especifica que idiomas admiten las palabras de activacion ni los prompts.
- Sin benchmarks: no hay datos publicados de calidad, fidelidad o coherencia temporal que permitan evaluar objetivamente los adaptadores.
- Contenido no replicado: algunos adaptadores listados en CivitAI no estan espejados en el repositorio, lo que puede romper scripts de descarga que asuman paridad completa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hearmeman/minimax-h3-loras
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Sitio del autor (workflows, plantillas y guias): https://hearmemanai.com/
- Discord del autor: https://discord.gg/ZVWVhT43GW
- Plantilla de Runpod: https://get.runpod.io/minimax-template
- Perfil del autor en CivitAI: https://civitai.com/user/HearmemanAI
- HMNSFW V3 (CivitAI): https://civitai.com/models/2834417?modelVersionId=3446189
- HMNSFW V2.5 (CivitAI): https://civitai.com/models/2834417?modelVersionId=3268303
- HMNSFW V2 (CivitAI): https://civitai.com/models/2834417?modelVersionId=3206518
- HMCumshot V3 (CivitAI): https://civitai.com/models/2857340?modelVersionId=3512095
- HMCumshot v1.0 (CivitAI): https://civitai.com/models/2857340?modelVersionId=3329529
- HMCumshot V0.5 (CivitAI): https://civitai.com/models/2857340?modelVersionId=3238531
- HMMasturbation v2.0 (CivitAI): https://civitai.com/models/2893742?modelVersionId=3310312
- HMSquirt v0.1 (CivitAI): https://civitai.com/models/2893742?modelVersionId=3271912
- HMPussy V2 (CivitAI): https://civitai.com/models/2846342?modelVersionId=3436891
- HMPussy V1 (CivitAI): https://civitai.com/models/2846342?modelVersionId=3252213
- HMPussy v0.5 (CivitAI): https://civitai.com/models/2846342?modelVersionId=3215304
- HMInnie v1.0 (CivitAI): https://civitai.com/models/2853405?modelVersionId=3222484
- HMBreasts V2 (CivitAI): https://civitai.com/models/2848799?modelVersionId=3268969
- HMBreasts V1.0 (CivitAI): https://civitai.com/models/2848799?modelVersionId=3216751
- HMPenis v1.0 (CivitAI): https://civitai.com/models/2849923?modelVersionId=3218160
- HMMisDog v1.0 (CivitAI, pesos no espejados): https://civitai.com/models/2924146?modelVersionId=3308736
