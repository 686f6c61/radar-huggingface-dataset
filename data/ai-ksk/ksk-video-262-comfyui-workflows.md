# AI-KSK/ksk-video-262-comfyui-workflows

## Resumen

AI-KSK Episode 262 es un repositorio de flujos de trabajo (workflows) para ComfyUI centrado en la generacion de video con referencia multi-imagen mediante un render en tres etapas. No contiene pesos de modelo: es un paquete de grafos, notas y capturas de pantalla en torno a LTX-2.3, el stack de video de LTX con 19-22B de parametros y un codificador de texto Gemma-3 de 12B. El autor, AI-KSK, no entrena ni redistribuye los modelos base, que son de terceros, y se limita a documentar el cableado de nodos, los ajustes y los fallos encontrados.

El interes tecnico del repositorio esta en la ruta de referencia multi-imagen (MSR) con memoria visual y restricciones de consistencia, mas una ruta universal mediante IC-LoRA y uniones de audio para lip-sync, con una etapa final de upscale y restauracion. Es relevante para quien ya opera LTX-2.3 en ComfyUI y quiere reproducir una configuracion concreta de render por etapas. El repo tiene 0.0 GB de tamano y no incluye los checkpoints necesarios: hay que obtenerlos por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LTX-2.3 (stack de generacion de video a partir de difusion, con codificador de texto Gemma-3 12B) |
| Parametros totales | Repositorio sin pesos; los checkpoints referenciados van de 12B (encoder Gemma-3) a 19-22B (modelos de video LTX-2.3) |
| Parametros activos | no disponible (no es un MoE documentado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | other (contenidos del repo: Apache-2.0; modelos referenciados bajo sus propios terminos) |
| Formato de pesos | safetensors (los pesos los aporta el usuario; no se redistribuyen) |

## Arquitectura y entrenamiento

El repositorio no define un modelo propio sino un grafo de ComfyUI construido sobre LTX-2.3. El grafo principal contiene 66 nodos, con formacion tipica de difusion: cinco `LoadImage`, cinco `ImageResizeKJv2`, tres `CFGGuider`, tres `RandomNoise`, tres `KSamplerSelect` y tres `ManualSigmas` (las tres etapas del render), mas un cargador de LoRA para intercambiar adaptadores sin recablear. Se referencian cinco checkpoints por nombre de archivo: `LTX-2.3-Licon-MSR-V1.safetensors`, `Singularity-LTX-2.3_OmniCine_V1.safetensors`, `gemma_3_12B_it.safetensors`, `ltx-2.3-22b-dev-dare-ties-distilled-1.1.safetensors` y `ltx-2.3-spatial-upscaler-x2-1.1.safetensors`. El sufijo `dare-ties-distilled` sugiere un modelo destilado mediante DARE/TIES, pero la model card no documenta entrenamiento, volumen de datos ni proceso de alineacion.

Las innovaciones del flujo son de orquestacion, no de arquitectura: referencia multi-imagen (MSR), ruta universal con IC-LoRA, restricciones de consistencia y memoria visual entre imagenes, lip-sync guiado por audio y una etapa final dedicada de upscale/restauracion con el modelo `ltx-2.3-spatial-upscaler-x2-1.1`. La model card declara explicitamente que no se publican numeros de rendimiento en tiempo de pared, porque dependen de GPU, resolucion, pasos y offload.

## Capacidades

- Generacion de video de texto a video (text-to-video) e imagen a video en ComfyUI usando los nodos nativos de LTX-2.
- Referencia multi-imagen (MSR): varias imagenes de entrada condicionan una misma salida, con restricciones de consistencia entre ellas.
- Ruta universal de adaptacion mediante IC-LoRA, con un cargador de LoRA dedicado.
- Render en tres etapas con sigmas manuales, permitiendo inspeccionar resultados intermedios antes de la etapa final.
- Etapa de upscale/restauracion espacial x2 separada.
- Lip-sync guiado por audio.
- Carga de adaptadores sin recablear el grafo.
- Prompts de texto en ingles (unico idioma declarado).
- No se documentan capacidades de tool calling, funcion calling, razonamiento multi-paso ni agentes: no disponible.

## Casos de uso

- Generacion de video publicitario con coherencia de producto: se introducen varias fotos del articulo como referencia multi-imagen y el modelo mantiene la apariencia en todos los planos, reduciendo el retoque manual.
- Creacion de personajes recurrentes para series o anuncios: las imagenes de referencia fijan rostro y vestuario, y la ruta IC-LoRA permite adaptar el estilo sin reentrenar.
- Doblaje o sincronizacion de boca con audio: el nodo de lip-sync permite alinear el habla con un video generado y evitar edicion manual por fotograma.
- Prototipado de planos en tres etapas: se inspeccionan los previews intermedios y solo se rerrenderiza la etapa que falla, ahorrando compute en pruebas iterativas.
- Restauracion y reescalado de clips: la etapa de upscale espacial x2 sobre LTX-2.3 permite entregar salida de mayor resolucion sin salir de ComfyUI.
- Reproduccion de configuraciones para investigacion: el repo conserva los grafos tal como se ejecutaron, con sus ajustes raros incluidos, lo que sirve como referencia reproducible de que configuracion funciono y cual no.
- Punto de partida para integraciones propias: al ser un grafo exportado con nodos nativos de ComfyUI, se puede portar a un pipeline automatizado mediante la API de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica ademas que no hay medicion de tiempo de pared, dado que el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion publicada. Por los modelos referenciados (22B en video, Gemma-3 12B como encoder y un upscaler aparte), se espera un regimen de alta VRAM, pero no hay cifras oficiales.
- GPU recomendadas: no disponible. La model card no enumera GPU concretas.
- Cabe en GPU de consumo: no disponible; sin cifras de VRAM no se puede confirmar.
- Despliegue: ComfyUI reciente con nodos nativos de LTX-2 y ComfyUI-KJNodes; existen copias ejecutables en RunningHub.
- Latencia y throughput: no disponible. La card advierte que cualquier numero sin indicar GPU, resolucion, pasos y offload carece de sentido.
- Requisito practico: obtener aparte los cinco checkpoints y colocarlos con los nombres exactos en las subcarpetas que esperan los loaders; los grafos resuelven los pesos por nombre de archivo.

## Comparativa con modelos similares

No disponible. La model card no ofrece comparaciones con otros modelos y el repositorio no publica metricas de calidad que permitan contrastarlo con otros flujos de LTX-2.3 (por ejemplo, o con stacks de video alternativos). Como referencia interna del propio repositorio, se cita un espejo del mismo grafo en ModelScope y una ficha en Civitai, que son duplicados y no variantes comparables.

## Limitaciones y advertencias

- Repositorio sin pesos: no es un modelo descargable y ejecutable por si mismo; exige conseguir cinco checkpoints de terceros.
- Resolucion de pesos por nombre exacto de archivo: renombrar los checkpoints o moverlos de subcarpeta rompe los loaders, a veces de forma silenciosa.
- Dependencia de version de ComfyUI: un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- Alta dependencia de hardware: el rendimiento cambia con GPU, resolucion, pasos y offload.
- Idioma: la card solo declara ingles; no hay garantia de calidad en castellano.
- Licencia: los grafos y notas son Apache-2.0, pero los modelos referenciados tienen sus propios terminos (la ficha indica "other"); verificar antes de uso comercial.
- Riesgo de alucinacion visual y de deriva de identidad entre imagenes: la card no aporta metricas de consistencia, solo describe restricciones de consistencia y memoria visual en el flujo.
- Este aviso aparece en la model card: "No workflow JSON shipped" (no se incluye JSON de workflow), en contradiccion con la seccion de estructura que declara un archivo de 66 nodos; conviene verificar los archivos reales antes de desplegar.
- Advertencia de afiliacion: la card incluye un enlace de referido a la plataforma 88API, con divulgacion de posible comision; no afecta al uso tecnico, pero conviene tenerlo presente.
- Los archivos de trabajo estan documentados en ingles y chino (nombre del archivo, tutoriales en Bilibili); no hay documentacion en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-262-comfyui-workflows
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-262-comfyui-workflows
- Civitai: https://civitai.com/models/3051809
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1xsJw6YEg6/
- Tutorial en YouTube: https://www.youtube.com/watch?v=P-D1niNdJ4w
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2065743626793209857?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072998851633782784?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/20c6f6f8d87b
- Plataforma 88API (enlace de referido declarado): https://88api.ai/sign-up?aff=usx3
