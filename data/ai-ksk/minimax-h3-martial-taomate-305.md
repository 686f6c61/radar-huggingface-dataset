# AI-KSK/minimax-h3-martial-taomate-305

## Resumen

AI-KSK/minimax-h3-martial-taomate-305 no es un modelo de pesos, sino un repositorio de flujos de trabajo (workflows) en formato JSON para ComfyUI, correspondiente al episodio 305 de la serie AI-KSK. El repositorio empaqueta dos grafos independientes orientados a la generacion de video con MiniMax H3, una arquitectura de referencia-a-video de terceros que el autor no entrena ni redistribuye. El tamano del repositorio es de 0,0 GB, lo que confirma que solo contiene JSON, notas e imagenes de portada.

El interes practico del repositorio reside en la configuracion: 352 nodos repartidos en dos grafos (113 y 239 nodos respectivamente), con 55 nodos `LoraLoaderModelOnly`, sincronizacion labial guiada por audio, una etapa dedicada de reescalado/restauracion y ensamblado MP4 mediante VideoHelperSuite. Los grafos referencian 16 archivos de pesos de terceros por nombre exacto, lo que convierte al repositorio en una plantilla reproducible mas que en un modelo desplegable.

Es relevante ahora porque documenta un pipeline completo de video generativo con LoRAs apilables (combate de artes marciales, fisica espacial, reparacion de movimiento) sobre MiniMax H3, incluyendo los ajustes que fallaron, algo poco habitual en repositorios de workflows.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: repositorio de workflows ComfyUI sobre MiniMax H3 (referencia-a-video) |
| Parametros totales | No disponible (los pesos son de terceros y no se redistribuyen) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los nombres de archivo sugieren BF16, FP16, FP32 e INT8 en distintas piezas) |
| Idiomas soportados | Ingles y chino (etiquetas de la model card) |
| Licencia | Apache-2.0 para el contenido del repositorio; los pesos referenciados tienen sus propias condiciones |
| Formato de pesos | JSON (grafos ComfyUI); los pesos referenciados son safetensors |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento ni arquitectura propia. Los grafos se construyen sobre MiniMax H3, un modelo de referencia-a-video de terceros, y sobre un conjunto de adaptadores LoRA y VAE auxiliares. La composicion de nodos de los grafos analizados es: `PrimitiveFloat` x58, `LoraLoaderModelOnly` x45, `GetNode` x26, `SetNode` x24, `VAELoader` x16 y `LoadImage` x15, entre otros.

Los pesos referenciados por nombre exacto incluyen el modelo base (`minimax_h3_hybrid_fl2va_ref2va_b25-49-bf16-v1.01.safetensors`), variantes turbo de 8 pasos a 768p, VAE de audio y video, un upscaler latente 3D, un codificador Qwen3-VL de 32B en INT8 y varios LoRA especificos de wushu, combate, movimiento de camara y fisica espacial. El autor declara explicitamente que no entreno estos modelos ni reclama autoria sobre ellos; su aportacion es el cableado, los ajustes y el registro de fallos.

## Capacidades

- Generacion de video a partir de una o varias imagenes fijas, un video fuente y una pista de audio.
- Sincronizacion labial guiada por audio.
- Etapa dedicada de reescalado y restauracion mediante upscaler latente 3D.
- Ensamblado de salida en MP4 a traves de `VHS_VideoCombine` (VideoHelperSuite).
- Apilamiento de LoRAs mediante 55 nodos `LoraLoaderModelOnly`, intercambiables sin recablear el grafo.
- Control de movimiento de camara mediante LoRA especifico.
- Reproduccion de ejecuciones concretas fijando la semilla.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Prototipado de video de artes marciales: el grafo `minimaxH38StepWushuMotion_v10.json` (113 nodos) encadena el modelo base con LoRAs de wushu y fisica espacial para generar secuencias de combate a partir de imagenes fijas, con control de movimiento de camara.
- Sincronizacion labial para doblaje: la pista de audio se introduce como entrada y el pipeline alinea la boca del personaje generado, util para localizacion de contenido audiovisual en ingles y chino.
- Restauracion y reescalado de clips generados: la etapa de upscaler latente 3D y el LoRA `Motion_Repair` permiten recuperar tomas con artefactos antes de la exportacion final a MP4.
- Reproduccion de experimentos: al conservar los JSON tal como se ejecutaron, con semilla y ajustes incomodos incluidos, sirve como referencia auditable para comparar configuraciones de pasos y LoRAs.
- Integracion en pipelines ComfyUI existentes: los grafos usan nodos nativos LTX-2, KJNodes, Easy-Use, rgthree-comfy y LayerStyle, por lo que se pueden injertar en instalaciones ya montadas.
- Ejecucion en la nube sin GPU local: las cuatro copias en RunningHub permiten lanzar los mismos grafos sin descargar los pesos de terceros.
- Base para adaptar flujos a otros dominios: la estructura de 239 nodos del grafo TaoMate (3 pasos) sirve de plantilla para sustituir LoRAs de combate por otros estilos o movimientos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no publica mediciones de tiempo de reloj porque el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload, y que cualquier cifra sin esos parametros careceria de sentido.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende del modelo base MiniMax H3, del codificador Qwen3-VL 32B en INT8 y del numero de LoRAs cargados simultaneamente.
- GPU recomendadas: no disponible en la documentacion. El uso de BF16/FP16 en el modelo base y de un codificador de 32B en INT8 sugiere GPUs de gama alta con al menos 24 GB, aunque no hay cifras confirmadas.
- Cabe en GPU de consumo: no confirmado; los grafos incluyen ajustes de offload cuyo efecto depende del hardware.
- Opciones de despliegue: ComfyUI (build reciente) con ComfyUI-VideoHelperSuite, nodos nativos LTX-2, ComfyUI-KJNodes, ComfyUI-Easy-Use, rgthree-comfy, ComfyUI-LayerStyle y ComfyMath/JSON extract. Alternativa en la nube mediante RunningHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo con pesos propios, por lo que no hay comparacion directa de parametros, contexto o rendimiento con alternativas. Como referencia de categoria, los grafos compiten con otros pipelines de video generativo en ComfyUI (por ejemplo, flujos basados en LTX-2 o en modelos de referencia-a-video equivalentes), pero no se aportan datos comparativos.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de archivo exacto; renombrar o mover los safetensors rompe los loaders, de forma silenciosa o ruidosa segun el nodo.
- Apilar varios LoRAs multiplica su efecto en lugar de mezclarlo; el autor recomienda cargar un solo movimiento o estilo a la vez.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- El repositorio no redistribuye pesos: el usuario debe obtener los 16 archivos de terceros por su cuenta y bajo sus propias licencias.
- La licencia Apache-2.0 cubre solo los grafos y notas; no se extiende a los modelos referenciados.
- No hay benchmarks ni mediciones de rendimiento publicadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- La model card incluye un enlace de afiliado a una plataforma de API (88API); debe tratarse como contenido promocional.
- El campo de pipeline e idiomas en Hugging Face aparece como no disponible, aunque la model card declara ingles y chino.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-martial-taomate-305
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/minimax-h3-martial-taomate-305
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1MYec6uEoN/
- Tutorial en YouTube: https://www.youtube.com/watch?v=bXFhG_OlEUU
- Copia ejecutable en RunningHub (1): https://www.runninghub.ai/post/2099873466462855169?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (2): https://www.runninghub.ai/post/2099893746019168258?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (3): https://www.runninghub.ai/post/2100146680422281217?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (4): https://www.runninghub.ai/post/2100147178424578050?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/9ec095b95838
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
