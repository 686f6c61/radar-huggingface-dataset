# AI-KSK/moss-image-five-workflows-324

## Resumen

`AI-KSK/moss-image-five-workflows-324` no es un modelo de pesos, sino una coleccion de cinco flujos de trabajo (workflows) en formato JSON para ComfyUI, publicada por el usuario AI-KSK como episodio 324 de su serie. Los grafos estan construidos sobre la familia de modelos de imagen FLUX y sus variantes MOSS referenciadas por nombre de fichero, que son pesos de terceros no redistribuidos en este repositorio. El repositorio ocupa 0.0 GB porque solo contiene los JSON de los grafos y cinco imagenes de portada.

La coleccion cubre cinco rutas distintas: control de color mediante LoRA, comparativa de tres presets de aceleracion (50 pasos, 8 pasos DMD y 4 pasos Turbo), comparativa Base frente a SFT, entrada de layout estructurado en JSON y un flujo SFT sencillo de texto a imagen. En total suman 70 nodos, incluidos cinco nodos de notas, con un desglose dominado por `CLIPTextEncode` (11), `KSampler` (8), `VAEDecode` (8), `SaveImage` (8), `UNETLoader` (6) y `SkipLayerGuidanceDiTSimple` (6).

Su relevancia es practica: sirve como referencia reproducible de configuraciones reales de ComfyUI para modelos de imagen FLUX/MOSS, incluyendo los ajustes que el autor dejo tal cual tras sus pruebas, en lugar de una version "limpia" reconstruida. No aporta pesos ni entrenamiento propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (coleccion de grafos ComfyUI sobre modelos de imagen FLUX/MOSS de terceros) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos referencian ficheros int8 y bf16 de terceros) |
| Idiomas soportados | Ingles y chino (segun tags de la model card) |
| Licencia | Apache-2.0 (contenido del repositorio: grafos y notas) |
| Formato de pesos | No aplica: el repositorio no contiene pesos; solo JSON de workflows e imagenes PNG |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica ningun modelo. Lo que contiene son cinco grafos de ComfyUI construidos sobre la familia FLUX de modelos de imagen, con pesos de terceros referenciados por nombre exacto de fichero: `MOSS_DMD_8STEP_QKV_FORGE_FIX.safetensors`, `flux2-vae.safetensors`, `moss_image_base_int8_convrot.safetensors`, `moss_image_color_depth_control.safetensors`, `moss_image_sft_4step_v2.0.safetensors`, `moss_image_sft_int8_convrot.safetensors` y `qwen3.5_9b_bf16.safetensors`. El autor declara explicitamente que no ha entrenado esos modelos ni redistribuye sus pesos, y que su aportacion es el cableado de nodos, los ajustes y el registro de lo que fallo.

La estructura de los grafos incluye tres nodos cargadores de LoRA (para intercambiar adaptadores sin recablear), seis `UNETLoader`, seis `SkipLayerGuidanceDiTSimple` y ocho `KSampler`/`VAEDecode`/`SaveImage`. Los cinco ficheros JSON tienen 12, 20, 16, 11 y 11 nodos respectivamente. No hay innovaciones tecnicas propias declaradas mas alla del uso de decodificacion acelerada DMD (8 pasos) y Turbo (4 pasos) frente al flujo base de 50 pasos.

## Capacidades

- Generacion de imagenes texto a imagen (PNG como salida) mediante grafos ComfyUI sobre modelos FLUX/MOSS.
- Control de color y profundidad mediante LoRA (`moss_image_color_depth_control.safetensors`).
- Comparativa de presets de aceleracion: 50 pasos base, 8 pasos DMD y 4 pasos Turbo en un mismo grafo.
- Comparativa de calidad entre variantes Base y SFT con los mismos parametros.
- Entrada de layout estructurado en JSON para control de composicion grafica y tipografica.
- Flujo SFT de texto a imagen de 50 pasos pensado como punto de partida para principiantes.
- Soporte de prompt en texto; no se declaran capacidades de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Evaluacion de aceleracion de inferencia: el grafo de tres presets (50 pasos, 8 pasos DMD, 4 pasos Turbo) permite comparar calidad y tiempo de generacion sobre la misma semilla y prompt, util para decidir el compromiso calidad/latencia en produccion.
- Ajuste de color y profundidad en imagenes generadas: el flujo con LoRA de control de color permite experimentar con iluminacion y paleta sin recablear el grafo, gracias al nodo cargador de LoRA dedicado.
- Composicion grafica controlada por layout: el grafo de entrada JSON permite definir disposiciones estructuradas de texto e imagen, adecuado para portadas, carteles o maquetas donde la posicion importa.
- Comparativa de modelos Base frente a SFT: el grafo de doble modelo con parametros identicos sirve para auditar diferencias de calidad entre checkpoints antes de fijar uno en un pipeline.
- Punto de partida para nuevos usuarios de ComfyUI: el flujo SFT de 50 pasos con 11 nodos es una plantilla minima para aprender la cadena `UNETLoader` → `CLIPTextEncode` → `KSampler` → `VAEDecode` → `SaveImage`.
- Reproduccion de experimentos documentados: los grafos conservan los ajustes originales de la ejecucion registrada, lo que permite reproducir exactamente lo que el autor ejecuto, incluidos los parametros incomodos.
- Integracion en pipelines de generacion de imagen: al ser JSON exportados de ComfyUI, pueden cargarse mediante la API de ComfyUI o plataformas como RunningHub para ejecucion remota.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no publica ningun benchmark de tiempo de pared, y que el tiempo de ejecucion depende de GPU, resolucion, numero de pasos y ajustes de offload, por lo que cualquier cifra sin esos parametros seria engañosa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende de los pesos FLUX/MOSS de terceros referenciados (incluidos ficheros int8 y bf16) y de la resolucion de salida.
- GPU recomendadas: no disponible. La model card no especifica GPU concretas.
- Cabe en GPU consumer: no disponible como dato declarado; el uso de variantes int8 y de presets de 4 y 8 pasos sugiere que el autor busca reducir requisitos, pero no se aportan cifras.
- Opciones de despliegue: ComfyUI (build reciente) con los nodos personalizados que aparecen en los grafos; copias ejecutables en RunningHub enlazadas en la model card.
- Latencia y throughput estimados: no disponibles; la model card declara que no publica benchmark de tiempo de pared.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo sino una coleccion de workflows, por lo que no hay comparativa directa con modelos de la misma categoria en la informacion proporcionada. Como referencia de categoria, los grafos se apoyan en la familia FLUX de modelos de imagen de terceros.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero; si los ficheros locales se renombran o se colocan en otra subcarpeta, los cargadores fallan, de forma silenciosa o ruidosa segun el nodo. Es la causa mas comun de fallo segun el autor.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; se recomienda cargar un solo movimiento o estilo cada vez.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- El repositorio no redistribuye pesos: los modelos referenciados son de terceros y se rigen por sus propios terminos, que el usuario debe verificar antes de uso comercial.
- La licencia Apache-2.0 cubre solo los grafos y notas del repositorio, no los modelos de terceros.
- No se declaran sesgos conocidos ni tasas de alucinacion, pero al tratarse de modelos de generacion de imagen de terceros, esas evaluaciones corresponden a los modelos referenciados, no a este repositorio.
- La model card incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; no afecta al contenido tecnico pero conviene tenerlo en cuenta.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia de uso comunitario extendido.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/moss-image-five-workflows-324
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1ZHHP6FEVZ/
- Tutorial en YouTube: https://www.youtube.com/watch?v=09qEF5oo8Gc
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2113513200267382785?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2113906843746922497?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2113906846670061569?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2113906849406201857?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2113906852581289985?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2113906855339978754?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/20e19307e8ef
- Espejo en Civitai (MOSS Image: 50-step vs 8-step DMD vs 4-step Turbo): https://civitai.com/models/3060749
- Plataforma API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
