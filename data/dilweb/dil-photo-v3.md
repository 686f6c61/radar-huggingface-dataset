# DilWeb/dil-photo-v3

## Resumen

DIL Photo v3 es un modelo de generacion de imagenes texto-a-imagen publicado por DilWeb Agency, agencia con sede en Casablanca y Paris, especializada en IA local y offline para Marruecos. Se trata de un ajuste fino mediante LoRA sobre la arquitectura Stable Diffusion 1.5, fusionado en un unico checkpoint de 2,16 GB en formato safetensors. El modelo esta orientado a la generacion de ilustraciones y estilo cartoon con colores vivos y composiciones limpias.

El modelo resuelve el caso de uso de generacion de ilustraciones ligeras que puedan ejecutarse tanto en local como en la nube, con requisitos de hardware modestos gracias a su base SD 1.5. No incorpora innovaciones arquitectonicas: es un derivado directo de Stable Diffusion 1.5, por lo que hereda sus capacidades y limitaciones, incluyendo la resolucion nativa de 512x512 y las conocidas dificultades con manos, texto en imagen y escenas complejas.

Es relevante para desarrolladores que necesiten un modelo de ilustracion ligero, con licencia CreativeML Open RAIL-M y compatible con ComfyUI, Automatic1111 y Diffusers, especialmente en entornos con recursos limitados o en despliegues locales sin conexion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP), ajuste LoRA fusionado en checkpoint completo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el prompt de texto se tokeniza con el encoder CLIP de SD 1.5, limite estandar de 77 tokens) |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors; se usa en float16 en los ejemplos de la model card) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (fichero unico `dil-photo-v3.safetensors`, 2.159.824.238 bytes) |
| Resolucion recomendada | 512x512 |
| SHA-256 | `2994c55a75b59066e97a85bf0ba3f99fcc15bace3c37693c033e8aeaf4a1c540` |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Stable Diffusion 1.5, compuesta por un UNet de difusion, un VAE y un text encoder CLIP. Segun la model card, se realizo un ajuste fino con LoRA sobre esta base y posteriormente se fusiono en un unico checkpoint completo, lo que simplifica su despliegue al no requerir cargar adaptadores por separado.

No se proporcionan datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el numero de pasos de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en modelos de difusion de este tipo). Tampoco se detalla la configuracion del entrenamiento LoRA (rango, alpha, learning rate). La unica informacion tecnica concreta es el tamano del fichero resultante y el hash SHA-256 para verificacion de integridad.

## Capacidades

- Generacion de imagenes texto-a-imagen en estilo ilustracion y cartoon con colores vivos.
- Composiciones limpias orientadas a un unico sujeto principal por imagen.
- Generacion de escenas tematicas, como patios de riad marroqui con azulejos zellij, segun los prompts de ejemplo.
- Compatibilidad con ComfyUI, Automatic1111 y la libreria Diffusers de Hugging Face.
- Soporte de prompt negativo para filtrar artefactos (desenfoque, baja calidad, deformaciones, marcas de agua, texto).
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision de entrada ni audio.
- Capacidades multilingues: no disponibles; los ejemplos de la model card estan en ingles.

## Casos de uso

- Ilustracion para contenido web y redes sociales: el modelo genera personajes cartoon y escenas coloridas a 512x512 con 25-30 pasos, adecuado para producir ilustraciones rapidas en entornos de marketing o blogs.
- Generacion de assets para videojuegos indie: personajes y elementos de escenario en estilo cartoon con composiciones limpias, utiles como base o referencia para arte 2D.
- Prototipado visual en local sin conexion: al ser un checkpoint ligero de 2,16 GB, puede ejecutarse en estaciones de trabajo modestas o en entornos offline, alineado con la propuesta de IA local de DilWeb.
- Contenido cultural tematico: los prompts de ejemplo muestran capacidad para representar arquitectura y decoracion marroqui (riads, zellij), util para material divulgativo o turistico estilizado.
- Integracion en pipelines de generacion por lotes con Diffusers: el ejemplo de codigo de la model card permite automatizar la generacion de imagenes desde scripts Python en produccion.
- Educacion y demostraciones: modelo ligero y de licencia abierta adecuado para ensenar tecnicas de difusion, ajuste LoRA o flujos de trabajo en ComfyUI sin requerir hardware de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como FID, CLIP score ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por la base SD 1.5 en float16, el checkpoint de 2,16 GB sugiere un consumo en torno a 4-6 GB de VRAM, aunque este dato no lo confirma el autor.
- GPU recomendadas: no especificadas por el autor; la model card indica que es "ligero para GPUs modestas y rapido en GPUs modernas".
- Cabe en GPU de consumo: si, segun el autor, aunque no se enumeran modelos concretos.
- Opciones de despliegue: Diffusers (ejemplo oficial con `StableDiffusionPipeline.from_single_file`), ComfyUI y Automatic1111.
- Latencia y throughput estimados: no disponibles.
- Ajustes sugeridos: 512x512, 25-30 pasos, CFG/guidance 7-8, samplers Euler a o DPM++ 2M.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DIL Photo v3 | SD 1.5 + LoRA fusionado | no disponible (checkpoint 2,16 GB) | 512x512 | CreativeML Open RAIL-M | Hugging Face |
| Stable Diffusion 1.5 (base) | SD 1.5 | no disponible | 512x512 | CreativeML Open RAIL-M | Hugging Face |
| Modelos de ilustracion cartoon sobre SD 1.5 | SD 1.5 + LoRA | no disponible | 512x512 | variable (habitualmente CreativeML Open RAIL-M) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre DIL Photo v3 y alternativas; la comparativa se limita a arquitectura, licencia y resolucion. No se han identificado en la informacion proporcionada modelos comparables concretos con metricas publicadas.

## Limitaciones y advertencias

- Mejor rendimiento con un unico sujeto claro por imagen; con varios sujetos pueden mezclarse rasgos o desaparecer alguno.
- Al ser un modelo SD 1.5 pequeno, las manos, el texto dentro de la imagen y las escenas complejas pueden contener errores.
- No reproduce rostros de personas reales.
- Resolucion nativa limitada a 512x512; no se documenta soporte para resoluciones mayores.
- Idiomas soportados no documentados; los ejemplos estan en ingles, por lo que el comportamiento con prompts en castellano no esta verificado.
- Sesgos conocidos: no documentados por el autor; al heredar de SD 1.5, es previsible que arrastre sesgos de representacion del dataset original, aunque no se detalla.
- Riesgo de alucinacion visual (artefactos, elementos inexistentes) inherente a los modelos de difusion; el autor recomienda prompt negativo para mitigarlo.
- Licencia CreativeML Open RAIL-M: permite uso comercial pero incluye restricciones de uso; es necesario revisar la lista de usos prohibidos de la licencia antes de desplegar en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DilWeb/dil-photo-v3
- Checkpoint directo: https://huggingface.co/DilWeb/dil-photo-v3/resolve/main/dil-photo-v3.safetensors
- Sitio web de DilWeb Agency: https://dilweb.site
- Modelo Darija de DilWeb: https://huggingface.co/DilWeb4Agency/dilweb-ai-local-v4-expert-darija
