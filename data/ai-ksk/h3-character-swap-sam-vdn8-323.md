# AI-KSK/h3-character-swap-sam-vdn8-323

## Resumen

AI-KSK/h3-character-swap-sam-vdn8-323 no es un modelo de pesos, sino un repositorio de flujo de trabajo (workflow) para ComfyUI publicado por AI-KSK dentro de su serie de episodios tecnicos. Concretamente, corresponde al episodio 323 y contiene un unico grafo JSON de 47 nodos disenado para realizar reemplazo de personajes en video guiado por imagenes de referencia, con seguimiento de sujeto, recorte dinamico, procesamiento de latentes de audio y video enmascarados y composicion por regiones locales. El repositorio incluye ademas una imagen de portada extraida de una ejecucion real.

El grafo se construye sobre modelos de terceros: principalmente MiniMax H3 (reference-to-video), junto con SAM 3.1 para segmentacion y seguimiento, un VAE de audio, un VAE ligero y un codificador multimodal basado en Qwen3-VL de 32B. AI-KSK no entrena ni redistribuye estos pesos; su aportacion es el cableado de nodos, los ajustes concretos y el registro de lo que funciono y lo que no.

Su relevancia es practica: ofrece una ruta reproducible (aunque dependiente de versiones) para tareas de character swap en video con sincronizacion labial por audio y repintado enmascarado, un caso de uso cada vez mas demandado en produccion audiovisual generativa. El tamano del repositorio es de 0,0 GB porque solo contiene el JSON del workflow y la imagen de portada, no los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: workflow de ComfyUI (47 nodos) sobre MiniMax H3 (reference-to-video), SAM 3.1 y Qwen3-VL 32B |
| Parametros totales | No disponible (los pesos son de terceros y no se redistribuyen) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Los grafos referencian variantes int8 (`int8-convrot`) y fp16/fp32 de los modelos de terceros |
| Idiomas soportados | Ingles (`en`) y chino (`zh`) segun los tags de la model card |
| Licencia | Apache-2.0 para el contenido del repositorio (grafos y notas); los modelos referenciados tienen sus propias licencias |
| Formato de pesos | No aplica al repo; los loaders esperan archivos `.safetensors` de terceros referenciados por nombre exacto |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, por lo que no hay arquitectura propia ni datos de entrenamiento que describir. Lo que contiene es un grafo de ComfyUI con 47 nodos que orquesta varios modelos de terceros. La composicion de nodos incluye, entre otros, dos `MarkdownNote`, dos `VAELoader`, dos `SetLatentNoiseMask`, dos `PreviewAnimation`, dos `ResolutionSelector` y dos `LoadImage`. El flujo incorpora un nodo cargador de LoRA para intercambiar adaptadores sin recablear el grafo.

Los modelos referenciados por nombre de archivo dentro del grafo son: `MiniMax-H3-Ref2VA-int8-convrot.safetensors`, `h3_character_swap_v1.5.safetensors`, `minimax_h3_audio_vae_fp32.safetensors`, `minimax_h3_lynnreal_light_vae_int8_convrot.safetensors`, `qwen3vl_32b_minimax_h3_int8_convrot.safetensors`, `sam3.1_multiplex_fp16.safetensors` y `taeh3.safetensors`. El grafo los resuelve por nombre exacto, de modo que renombrar archivos o moverlos de subcarpeta rompe los loaders.

La innovacion tecnica del aporte es la orquestacion: seguimiento de sujeto con SAM 3.1, recorte dinamico de la region de interes, procesamiento de latentes de audio y video con mascaras, sincronizacion labial guiada por audio y ensamblado final a MP4 mediante VideoHelperSuite.

## Capacidades

- Reemplazo de personaje en video guiado por una o varias imagenes de referencia.
- Seguimiento de sujeto mediante SAM 3.1 con segmentacion multiplex.
- Recorte dinamico (dynamic cropping) para concentrar el computo en la region del personaje.
- Procesamiento de latentes de audio y video con mascaras (`SetLatentNoiseMask`).
- Sincronizacion labial guiada por audio.
- Repintado enmascarado (masked repaint) de regiones locales.
- Composicion por regiones locales para integrar el personaje generado en el video original.
- Carga de adaptadores LoRA sin recablear el grafo.
- Ensamblado de salida a MP4 via `VHS_VideoCombine`.
- Entradas: imagenes fijas, video fuente y prompts de texto.
- Salida: video MP4.

## Casos de uso

- Reemplazo de personaje en material de archivo: se carga un video fuente y una imagen de referencia del nuevo personaje; SAM 3.1 sigue al sujeto original y el grafo repinta la region enmascarada, util para doblaje o sustitucion de actores en piezas promocionales.
- Sincronizacion labial para doblaje: el VAE de audio y el procesamiento de latentes enmascarados permiten ajustar el movimiento de labios al audio nuevo, adecuado para localizacion de videos a ingles o chino.
- Prototipado de avatares en produccion audiovisual: el recorte dinamico reduce el coste computacional al concentrarse en el personaje, lo que facilita iterar sobre variantes de vestuario o apariencia con LoRAs intercambiables.
- Creacion de contenido para redes sociales: el flujo produce MP4 directamente via VideoHelperSuite, encajando en pipelines de generacion de clips cortos con un personaje consistente a partir de una referencia.
- Composicion de escenas con multiples tomas: la composicion por regiones locales permite integrar el personaje generado sobre el fondo original sin regenerar toda la escena.
- Investigacion en tecnicas de edicion de video generativa: el grafo deja visibles los ajustes intermedios y los nodos de previsualizacion, util para estudiar el efecto de mascaras, recortes y pasos de difusion sobre el resultado.
- Ejecucion en la nube sin infraestructura propia: existen copias ejecutables en RunningHub enlazadas desde la model card, utiles para probar el flujo sin montar ComfyUI localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo de reloj, y que el tiempo de ejecucion depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por los modelos referenciados (Qwen3-VL 32B en int8, MiniMax H3 int8, SAM 3.1 fp16, VAE de audio fp32) cabe esperar requisitos elevados, pero no se publica una cifra concreta.
- GPU recomendadas: no disponible. La model card no especifica GPU concretas.
- Compatibilidad con GPU de consumo: no disponible; no se confirma que quepa en RTX 4090 u otras consumer.
- Opciones de despliegue: ComfyUI (build reciente) con ComfyUI-VideoHelperSuite, nodos nativos LTX-2 de ComfyUI, ComfyUI-KJNodes y ComfyMath / JSON extract nodes. Tambien hay copias ejecutables en RunningHub.
- Latencia y throughput: no disponible; la model card declina publicar cifras sin parametros de GPU, resolucion, pasos y offload.

## Comparativa con modelos similares

No disponible. El repositorio es un workflow de ComfyUI, no un modelo con pesos propios, y la informacion proporcionada no incluye workflows comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de archivo; renombrar o mover los archivos rompe los loaders, de forma silenciosa o ruidosa segun el nodo.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- Los pesos referenciados son de terceros y no se redistribuyen; sus licencias y terminos son independientes de la Apache-2.0 del repositorio.
- El repositorio no incluye los modelos, solo el JSON del workflow y una imagen de portada, por lo que no es autocontenido.
- No se publican benchmarks de rendimiento ni requisitos de hardware verificados.
- El contenido del repositorio es un grafo y notas; no hay garantia de mantenimiento ni de compatibilidad futura con nuevas versiones de ComfyUI o de los modelos referenciados.
- La model card incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; conviene tenerlo en cuenta al evaluar los recursos recomendados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/h3-character-swap-sam-vdn8-323
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1GLnH6NEPC/
- Tutorial en YouTube: https://www.youtube.com/watch?v=iuEmeHgHGIg
- Copia ejecutable en RunningHub (1): https://www.runninghub.ai/post/2113162325590102018?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (2): https://www.runninghub.ai/post/2113278202089521154?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/9ec095b95838
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
