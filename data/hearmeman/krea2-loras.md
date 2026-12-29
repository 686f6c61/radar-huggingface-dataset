# Hearmeman/krea2-loras

## Resumen

`Hearmeman/krea2-loras` es una coleccion de adaptadores LoRA (Low-Rank Adaptation) para el modelo base de generacion text-to-image `krea/Krea-2-Raw`, publicada por el usuario Hearmeman (HearmemanAI) en Hugging Face. El repositorio funciona como espejo de los LoRA que el autor distribuye en CivitAI: cada fichero mantiene el mismo SHA-256 que su version original y se expone mediante URLs `resolve` directas para poder descargarlos sin cuenta.

Los adaptadores son de concepto unico, orientados a contenido para adultos (etiquetados `not-for-all-audiences` y `nsfw`), y estan disenados para apilarse entre si: un adaptador de escena, adaptadores de cuerpo y anatomia, y adaptadores de realismo fotografico. El repo ocupa 4,3 GB y contiene ficheros safetensors individuales de entre 114 MB y 895 MB, con fuerzas de aplicacion recomendadas por el autor (por ejemplo 0,85 para el adaptador all-in-one, 1,5-2,0 para el de cuerpo).

Su relevancia es acotada y practica: es una via sencilla de obtener pesos LoRA para flujos de ComfyUI sobre Krea 2, con requisitos de cuenta minimos, aunque con las limitaciones evidentes de una licencia comunitaria derivada y de un contenido explicitamente restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre el modelo base Krea 2 (`krea/Krea-2-Raw`) |
| Parametros totales | no disponible (pesos de adaptador de 114 MB a 895 MB por fichero) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos distribuidos en safetensors |
| Idiomas soportados | no disponible |
| Licencia | krea-2-community-license (etiquetada como `other` en el repo) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se han publicado pruebas de entrenamiento (mecanismo de LoRA, rango, numero de pasos, dataset) en la informacion disponible. Por los nombres de fichero se infiere que se entrenaron con Low-Rank Adaptation: aparecen rango 16 (`krea2_innie_r16_step704.safetensors`) y checkpoints por epoca (`epoch30`, `epoch12`, `epoch10`, `e10`), lo que sugiere ciclos de entrenamiento con guardado periodico.

El modelo base es `krea/Krea-2-Raw`, un modelo text-to-image. No se detalla en la informacion proporcionada su arquitectura (difusion, transformer de flujo, etc.), su tamano de parametros ni los datos de entrenamiento. Los adaptadores se distribuyen como ficheros sueltos que se cargan en la pestana LoRA de la aplicacion ComfyUI, con una fuerza de aplicacion tipica por adaptador y, en varios casos, una palabra de activacion (por ejemplo `SBBT`, `HMBody`, `HMNSFW`).

## Capacidades

- Generacion de imagen a partir de texto (pipeline `text-to-image`) con el modelo base Krea 2, condicionada por los LoRA del repositorio.
- Composicion por capas: los adaptadores de escena, cuerpo/anatomia y realismo se apilan para controlar cada dimension por separado.
- Palabras de activacion por adaptador (`SBBT`, `HMBody`, `HMNSFW`, `HMCum`, `HMCockFace`, `HMBreasts`, `HM1Girl`, `Vagina`, `innie vagina`, entre otras).
- Ajuste de fuerza por LoRA: el autor indica valores como 0,75, 0,8, 0,85, 0,9 y 1,5-2,0 segun el adaptador.
- Integracion con ComfyUI mediante la programacion de flujos de trabajo del autor y plantillas Runpod.
- Contenido para adultos explicito: el repositorio esta marcado `not-for-all-audiences` y `nsfw`.
- No se documentan capacidades de texto, codigo, razonamiento, tool calling, agentes, vision ni audio.

## Casos de uso

- Ajuste de estilo y anatomia en ComfyUI: cargar un LoRA de anatomia con su fuerza recomendada junto al modelo base para controlar la representacion del cuerpo en una generacion.
- Composicion por apilado: combinar un adaptador de escena, uno de cuerpo y uno de realismo para conseguir una imagen fotografica consistente con una escena concreta.
- Realismo tipo camara de movil: usar el adaptador de realismo (`HM1Girl`) para desplazar el resultado hacia una estetica de fotografia de telefono en lugar de render sintetico.
- Despliegue en la nube: arrancar la plantilla Runpod del autor, instalar Krea 2 en la aplicacion y pegar la URL `resolve` de un LoRA en la pestana LoRA, sin depender de una cuenta en CivitAI.
- Experimentacion con fuerzas de LoRA: barrer el valor de fuerza (0,75-2,0) para evaluar el equilibrio entre el concepto del adaptador y el estilo del modelo base.
- Reproduccion verificable: usar los checksums SHA-256 listados en la model card para confirmar que el peso descargado coincide con la version publicada en CivitAI.
- Flujos con restricciones de red: descargar los pesos directamente por URL `resolve` en un entorno automatizado o con autenticacion restringida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, etc.) ni comparativas con otros LoRA o modelos.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base: no disponible en la informacion proporcionada.
- Memoria para el adaptador: los ficheros pesan entre 114 MB y 895 MB; los mayores son el all-in-one (`Krea2_AIO_NSFW_v2.safetensors`, 895 MB) y los helpers de cuerpo (`HMBreasts_V2.0.safetensors`, 469 MB; `HMBody_D_e10.safetensors`, 457 MB). El espacio adicional en VRAM al cargar el LoRA debe considerarse como un margen sobre el modelo base, pero su cuantia exacta no esta documentada.
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (documentado por el autor) y plantilla Runpod all-in-one del autor; llama.cpp, vLLM, Ollama y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables con datos suficientes. La tabla queda marcada como no disponible:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hearmeman/krea2-loras` | no disponible (adaptadores de 114 MB a 895 MB) | no aplica | no disponible | krea-2-community-license | Hugging Face y CivitAI |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contenido explicito: el repositorio esta etiquetado `not-for-all-audiences` y `nsfw`; no es apto para entornos de produccion sin politicas de filtrado estrictas.
- Licencia comunitaria: la licencia `krea-2-community-license` (derivada de los terminos del modelo base) puede imponer restricciones al uso comercial; conviene revisar el enlace de licencia antes de reutilizar los pesos.
- Modelo derivado: el comportamiento depende del modelo base `krea/Krea-2-Raw`; la informacion proporcionada no detalla sus limitaciones de contexto, idioma o sesgos.
- Sin datos de entrenamiento: se desconocen el numero de pasos, la composicion del dataset y los riesgos especificos de sesgo o sobreajuste de cada adaptador.
- Riesgo de alucinacion visual y artefactos: no se aportan evaluaciones de calidad ni tasas de fallo.
- Dependencia de plantasforma y herramientas: el flujo documentado pasa por ComfyUI y Runpod; no se indican alternativas de despliegue ni versiones compatibles del modelo base.
- Espejo de terceros: el autor indica que el repositorio replica pesos de CivitAI y mantiene los checksums; verifyar el SHA-256 antes de usar en produccion.
- Advertencia de seguridad: los ficheros safetensors pueden contener cargadores personalizados; para integracion en pipelines conviene auditar el codigo de carga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hearmeman/krea2-loras
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Licencia (enlace indicado en la model card): https://huggingface.co/krea/Krea-2-Raw
- Fichero `Krea2_AIO_NSFW_v2.safetensors`: https://huggingface.co/Hearmeman/krea2-loras/resolve/main/Krea2_AIO_NSFW_v2.safetensors
- Fichero `SBBT-V2-HearmemanAI.safetensors`: https://huggingface.co/Hearmeman/krea2-loras/resolve/main/SBBT-V2-HearmemanAI.safetensors
- Fichero `HMBreasts_V2.0.safetensors`: https://huggingface.co/Hearmeman/krea2-loras/resolve/main/HMBreasts_V2.0.safetensors
- Fichero `krea2_innie_r16_step704.safetensors`: https://huggingface.co/Hearmeman/krea2-loras/resolve/main/krea2_innie_r16_step704.safetensors
- Fichero `HM1Girl-V1.safetensors`: https://huggingface.co/Hearmeman/krea2-loras/resolve/main/HM1Girl-V1.safetensors
- Perfil del autor en CivitAI: https://civitai.com/user/HearmemanAI
- Plantilla Runpod all-in-one: https://get.runpod.io/comfyui-all-in-one
- Guia escrita: https://civitai.com/articles/42096
- Video de configuracion: https://www.youtube.com/watch?v=IFBi1PAi0tk
- Discord del autor: https://discord.gg/ZVWVhT43GW
- Web del autor: https://hearmemanai.com/
- Otros LoRA (MiniMax H3): https://huggingface.co/Hearmeman/minimax-h3-loras
- Ficha en CivitAI de Krea2 AIO NSFW V2: https://civitai.com/models/2732306?modelVersionId=3537193
- Ficha en CivitAI de SBBT V2: https://civitai.com/models/2811208?modelVersionId=3529556
- Ficha en CivitAI de HMBreasts V2.0: https://civitai.com/models/2740401?modelVersionId=3520386
