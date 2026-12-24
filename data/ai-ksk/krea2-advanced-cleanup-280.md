# AI-KSK/krea2-advanced-cleanup-280

## Resumen

`AI-KSK/krea2-advanced-cleanup-280` es un repositorio de ComfyUI publicado por el usuario AI-KSK (episodio 280 de su serie) que empaqueta tres grafos de trabajo para limpieza y restauracion de imagenes ("wash/cleanup" + reescalado) basados en los modelos Qwen-Image y Qwen-Image-Edit como columna vertebral del pipeline. No se trata de un modelo entrenado por el autor: el repositorio no redistribuye pesos, sino que documenta el cableado, los nodos y los ajustes utilizados en una ejecucion real.

El repo ocupa 0,0 GB, no contiene ficheros de pesos y se distribuye bajo Apache-2.0 para los grafos y notas; los pesos referenciados pertenecen a terceros y se resuelven por nombre de fichero exacto dentro de cada grafo. Incluye tres JSON de workflow (51, 57 y 66 nodos; 174 nodos en total), tres imagenes de portada extraidas de la ejecucion registrada y enlaces a copias ejecutables en RunningHub y a un espejo en ModelScope.

Su relevancia es practica: sirve como referencia reproducible de un pipeline de restauracion con deteccion de profundidad (Depth Anything 3), LoRA de control de profundidad, VAE HDR y un modelo de vision-lenguaje Qwen3-VL 4B, todo orquestado con ComfyUI-KJNodes y ComfyUI-Easy-Use. Es util para quienes quieren reconstruir un flujo de limpieza de imagen con etapa dedicada de upscale/restore, no como modelo que se pueda cargar de forma autonoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de grafos ComfyUI; los grafos se construyen sobre Qwen-Image / Qwen-Image-Edit (modelos de terceros) |
| Parametros totales | No disponible (el repositorio no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Referencias en fp8 y fp32 en los ficheros citados (`krea2_turbo_fp8.safetensors`, `qwen3vl_4b_fp8_scaled.safetensors`, `qwen_image_HDR_vae_fp32_comfy.safetensors`) |
| Idiomas soportados | Ingles y chino (segun etiquetas y model card) |
| Licencia | Apache-2.0 para grafos y notas del repo; pesos de terceros bajo sus propios terminos |
| Formato de pesos | No incluidos en el repo; referenciados como `.safetensors` y `.pth` |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Los grafos se apoyan en Qwen-Image y Qwen-Image-Edit (terceros, no redistribuidos) y componen un pipeline de edicion/restauracion con nodos especificos de Krea 2 para codificacion y aplicacion de imagen de control (`Krea2ControlImageEncode` x9, `Krea2ControlApply` x9), muestreo con `KSampler` (x9), control de flujo condicional mediante `LazySwitchKJ` (x24), `BooleanPrimitive` (x12) y `MathExpression|pysssss` (x12). El total de nodos parseados es de 174 repartidos en tres grafos: 51, 57 y 66 nodos respectivamente.

Los modelos referenciados por nombre exacto de fichero son `4x-UltraSharp.pth` (etapa de upscale), `depth-control-lora.safetensors` y `geometry_estimation/depth_anything_3_base.safetensors` (estimacion de profundidad y control), `krea2_turbo_fp8.safetensors`, `qwen3vl_4b_fp8_scaled.safetensors` y `qwen_image_HDR_vae_fp32_comfy.safetensors`. No se documenta numero de tokens de entrenamiento, composicion de dataset, ni fases de RLHF o DPO, porque el repositorio no entrena modelos. La etapa dedicada de upscale/restore es el elemento diferencial declarado por el autor.

## Capacidades

- Edicion y limpieza de imagenes fijas mediante prompts de texto y modelos Qwen-Image-Edit.
- Etapa dedicada de upscale/restauracion con `4x-UltraSharp.pth`.
- Control de geometria y profundidad mediante Depth Anything 3 base y LoRA de control de profundidad.
- Tres rutas de ejecucion: imagen unica (grafo 01), lote local (grafo 02) y lote online via RunningHub (grafo 03).
- Salida en PNG.
- Prompts en ingles y chino (segun etiquetas de idioma declaradas).
- Nodos condicionales de conmutacion (`LazySwitchKJ`, `BooleanPrimitive`) para ramificar el flujo.
- No hay soporte documentado de tool calling, agentes, audio, vision general ni modo de razonamiento en el sentido de un LLM conversacional; el modelo de vision-lenguaje Qwen3-VL 4B se emplea como componente del grafo, no como interfaz de chat.

## Casos de uso

- Restauracion de fotografia antigua: el grafo 01 aplica edicion con prompt y etapa de upscale 4x, adecuado para digitalizaciones con ruido y baja resolucion.
- Limpieza de artefactos en renders 3D de baja calidad: la combinacion de LoRA de profundidad y control de imagen permite mantener la geometria mientras se elimina ruido.
- Procesado por lotes de un catalogo de producto: el grafo 02 esta disenado para lote local y automatiza la misma secuencia de edicion y reescalado sobre multiples ficheros.
- Produccion en la nube sin GPU local: el grafo 03 se ejecuta como copia online en RunningHub, con cuatro enlaces de ejecucion publicados.
- Generacion de material base para video: la etiqueta `ai-video` sugiere uso como etapa de preparacion de fotogramas o imagenes de referencia en un flujo mayor.
- Reproduccion y depuracion de pipelines de imagen: al conservar el layout original de los nodos y los ajustes tal como se ejecutaron, sirve como caso de estudio para identificar que etapa falla en un grafo encadenado.
- Integracion como plantilla en instalaciones ComfyUI propias: los JSON se pueden adaptar reapuntando los loaders a copias locales de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no se publica ningun benchmark de tiempo de reloj y que el tiempo de ejecucion depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los grafos usan pesos fp8 y un VAE en fp32 (`qwen_image_HDR_vae_fp32_comfy.safetensors`), que suele dominar el consumo de memoria junto con el modelo Krea 2 turbo en fp8.
- GPU recomendadas: no disponibles en la documentacion; el autor indica que los resultados dependen del hardware y de la version de ComfyUI.
- Cabe en GPU de consumo: no disponible como afirmacion del autor; el uso de fp8 y los ajustes de offload mencionados sugieren que puede requerir VRAM considerable en resoluciones altas.
- Opciones de despliegue: ComfyUI (build reciente) con las extensiones ComfyUI-KJNodes y ComfyUI-Easy-Use; ejecucion online mediante RunningHub; espejo de grafos en ModelScope.
- Latencia y throughput: no disponible. Cualquier cifra sin GPU, resolucion, pasos y offload seria, segun el autor, carente de sentido.
- Requisitos de instalacion: los loaders resuelven pesos por nombre exacto de fichero, por lo que renombrar o mover ficheros exige editar los nodos.

## Comparativa con modelos similares

| Aspecto | AI-KSK/krea2-advanced-cleanup-280 | Qwen-Image-Edit (pesos originales) | Workflows ComfyUI genericos de upscale |
|---|---|---|---|
| Tipo de artefacto | Grafos y notas | Modelo de pesos | Grafos y notas |
| Parametros | No disponible | No disponible en la info | No aplica |
| Contexto | No disponible | No disponible en la info | No aplica |
| Licencia | Apache-2.0 (grafos) | Terminos del proveedor | Variable |
| Redistribucion de pesos | No | Si, por el autor original | No |
| Etapa de restore dedicada | Si (`4x-UltraSharp`) | No | Depende del grafo |
| Control de profundidad | Si (Depth Anything 3 + LoRA) | No | Habitualmente no |
| Rutas de ejecucion | Imagen unica, lote local, lote online | Inferencia directa | Variable |
| Benchmark publicado | No | No disponible en la info | No |

No hay datos de rendimiento comparativos publicados en la informacion disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin descargar los seis ficheros de terceros citados, los grafos no se ejecutan.
- Los loaders resuelven pesos por nombre exacto; renombrar ficheros o moverlos a otra subcarpeta rompe la carga de forma silenciosa o ruidosa segun el nodo.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- No se publica ningun benchmark de tiempo, calidad ni rendimiento cuantitativo.
- Los pesos referenciados tienen sus propios terminos, distintos de la Apache-2.0 del repo; para uso comercial hay que revisar cada licencia de terceros.
- La model card contiene enlaces de afiliado y menciones promocionales a la plataforma 88API; conviene separar el contenido tecnico de la promocion.
- El autor no reclama autoria sobre los modelos base y no documenta sesgos, riesgo de alucinacion ni evaluaciones de idioma, porque no entrena modelos propios.
- La etiqueta `ai-video` no implica capacidad de generacion de video verificada en la documentacion: las entradas declaradas son imagenes fijas y prompts de texto, y las salidas son PNG.
- El repositorio no incluye investigacion de seguridad ni evaluacion de contenido generado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/krea2-advanced-cleanup-280
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/krea2-advanced-cleanup-280
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1i7KU62Esg/
- Tutorial en YouTube: https://www.youtube.com/watch?v=j6EZ2I07fYs
- Copia ejecutable en RunningHub 1: https://www.runninghub.ai/post/2078868402176872450?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 2: https://www.runninghub.ai/post/2078868414222913537?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 3: https://www.runninghub.ai/post/2079074599203254274?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 4: https://www.runninghub.ai/post/2079074609300197378?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/07bdc81784ce
- Plataforma de API citada (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
