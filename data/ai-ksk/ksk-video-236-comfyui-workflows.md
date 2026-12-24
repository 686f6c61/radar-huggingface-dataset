# AI-KSK/ksk-video-236-comfyui-workflows

## Resumen

AI-KSK/ksk-video-236-comfyui-workflows no es un modelo de pesos, sino un paquete de flujos de trabajo (workflows) de ComfyUI publicados por el usuario AI-KSK dentro de su serie "Episode 236". El repositorio contiene tres archivos JSON de grafos de nodos (281 nodos en total) y siete imagenes de portada, orientados a la generacion de video con referencias multi-imagen usando la pila LTX-2.3, un modelo de video de 19B parametros con codificador de texto Gemma-3.

El objetivo declarado es separar fondo, personaje y props como entradas de imagen independientes, indexadas de 0 a 3 con peso 1, y usar un mecanismo llamado Prompt Relay para controlar cuando entra cada elemento en el plano. Los flujos incluyen etapas de sincronizacion labial guiada por audio, reescalado/restauracion y ensamblado de MP4 mediante VideoHelperSuite.

Es relevante porque documenta una configuracion concreta y reproducible (los grafos se guardan tal como se ejecutaron, con sus ajustes incomodos incluidos), pero debe quedar claro que AI-KSK no entrena ni redistribuye los modelos subyacentes: solo aporta el cableado, los ajustes y el registro de fallos. El repo ocupa 0.0 GB, tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de workflows JSON para ComfyUI; los grafos se construyen sobre LTX-2, pila de video de 19B con codificador de texto Gemma-3) |
| Parametros totales | No disponible (los pesos son de terceros y no se redistribuyen) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos referencian pesos en safetensors, incluido un MelBandRoformer en fp16) |
| Idiomas soportados | Ingles (etiqueta `language: en`); los tutoriales estan en chino e ingles |
| Licencia | `other` en la metadata de Hugging Face; el contenido del repositorio (grafos y notas) se declara Apache-2.0; los modelos referenciados son de terceros bajo sus propios terminos |
| Formato de pesos | JSON (grafos de ComfyUI); los pesos referenciados son safetensors de terceros |

## Arquitectura y entrenamiento

No hay entrenamiento propio. El repositorio es un conjunto de grafos de nodos para ComfyUI, no un modelo. Los grafos se apoyan en la pila LTX-2 (LTX-2 19B con codificador de texto Gemma-3) y en modelos auxiliares de terceros referenciados por nombre de archivo exacto: `LTX2.3_Crisp_Enhance.safetensors`, `Ltx2.3-Licon-VBVR-I2V-390K-R32.safetensors`, `MelBandRoformer_fp16.safetensors`, `gemma_3_12B_it.safetensors`, `ltx-2.3-22b-dev-dare-merged-distilled-1.1.safetensors` y `ltx-2.3-spatial-upscaler-x2-1.1.safetensors`.

La composicion de nodos de los grafos analizados es: `PrimitiveFloat` x16, `PreviewImage` x15, `LTXVPreprocess` x14, `LoadImage` x14, `Int` x12 e `ImageResizeKJv2` x11, entre otros. Los tres grafos incluidos son `3图参考.json` (86 nodos), `4图参考.json` (88 nodos) y `4图参考音频驱动.json` (107 nodos). Se incluyen seis nodos de carga de LoRA para intercambiar adaptadores sin recablear el grafo, y una etapa dedicada de reescalado/restauracion junto con repintado enmascarado y sincronizacion labial por audio.

## Capacidades

- Generacion de video a partir de imagenes fijas, audio y prompts de texto, con salida en MP4 (via `VHS_VideoCombine`) y PNG.
- Referencia multi-imagen con fondo, personaje y props como entradas separadas, indexadas de 0 a 3 con peso 1.
- Control temporal de la entrada de cada elemento en el plano mediante Prompt Relay.
- Sincronizacion labial guiada por pista de audio.
- Etapa de reescalado y restauracion espacial (upscaler x2 de LTX 2.3).
- Repintado enmascarado (masked repaint) para editar regiones concretas.
- Carga de adaptadores LoRA (seis nodos de carga) para estilos o movimientos.
- No es un modelo de lenguaje: no ofrece tool calling, function calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Produccion de clips con personaje consistente: se carga una imagen de personaje como referencia indexada y se genera video manteniendo su apariencia entre planos, gracias a la referencia multi-imagen con peso 1.
- Escenas con fondo y props independientes: se separan fondo, personaje y objeto en entradas distintas para controlar cuando aparece cada uno en el plano mediante Prompt Relay, util para animaticos y prevision de rodaje.
- Doblaje y sincronizacion labial: el grafo `4图参考音频驱动.json` (107 nodos) usa una pista de audio para guiar el movimiento de boca, adecuado para localizacion de contenido o avatares.
- Restauracion y mejora de planos generados: la etapa de upscale x2 y el repintado enmascarado permiten corregir regiones concretas sin regenerar el clip completo.
- Prototipado de estilo con LoRA: los seis nodos de carga permiten intercambiar adaptadores de estilo o movimiento sin recablear el grafo, util para iterar rapido en preproduccion.
- Automatizacion en ComfyUI: al ser grafos JSON, se pueden encolar por lotes con distintos seeds e imagenes de entrada para generar variantes de un mismo plano.
- Documentacion de fallos y depuracion: los grafos se guardan tal como se ejecutaron, lo que sirve como referencia de configuraciones que funcionan y de las que fallan en una build concreta de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio autor indica que no publica mediciones de tiempo de reloj porque el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload, y que cualquier cifra sin esos parametros carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende de los pesos LTX-2.3 referenciados (uno de ellos de 22B en version destilada) y del upscaler, pero el repositorio no publica cifras.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el autor solo senala que los resultados dependen del hardware y de la version de ComfyUI.
- Opciones de despliegue: ComfyUI (build reciente) con los nodos nativos LTX-2, ComfyUI-VideoHelperSuite, ComfyUI-KJNodes, ComfyUI-Easy-Use y ComfyUI-LayerStyle. Tambien hay copias ejecutables en RunningHub.
- Latencia y throughput: no disponible; el autor declina publicar tiempos sin parametros de ejecucion.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo sino un paquete de workflows para LTX-2.3; no se proporcionan datos de modelos comparables ni metricas que permitan una comparativa con alternativas.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de archivo exacto; si los archivos se renombran o se colocan en otra subcarpeta, los loaders fallan de forma silenciosa o ruidosa segun el nodo. Es la causa mas comun de fallo segun el autor.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; se recomienda cargar un movimiento o un estilo cada vez.
- Los resultados dependen del hardware y de la version: un grafo que funciona en una build de ComfyUI puede fallar en otra sin cambios en el JSON.
- Licencia: el contenido del repositorio se declara Apache-2.0, pero los modelos referenciados son de terceros bajo sus propios terminos; la metadata de Hugging Face figura como `other`. Verificar los terminos de cada peso antes de uso comercial.
- El repositorio no redistribuye pesos y AI-KSK no reclama autoria sobre los modelos subyacentes.
- No hay benchmarks ni mediciones de rendimiento publicadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad registrada.
- La model card incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; no afecta al contenido tecnico pero conviene tenerlo en cuenta.
- No es un modelo de lenguaje: no aplica para tareas de texto, razonamiento, codigo o tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-236-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1DERQBeEm1/
- Tutorial en YouTube: https://www.youtube.com/watch?v=4Obats2LZMY
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072998994915401728?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999002293182464?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999003639554048?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/20c6f6f8d87b
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-236-comfyui-workflows
- Civitai (LTX 2.3 Four-Image Reference Audio-Driven Video Workflow): https://civitai.com/models/2615415
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
