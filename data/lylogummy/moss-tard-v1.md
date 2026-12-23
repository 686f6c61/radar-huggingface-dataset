# lylogummy/MOSS-TARD-v1

## Resumen

MOSS-TARD v1.0 (Transformative Artist Retrieval Diffusion) es un checkpoint de difusion para generacion de imagenes de estilo anime, desarrollado por el usuario lylogummy y publicado en Hugging Face. No es un modelo de lenguaje, sino un modelo de difusion de imagenes orientado a transferencia de estilo: incrusta directamente en el checkpoint una tabla de 5.002 "engrams" de artistas de Danbooru, lo que permite invocar estilos de artistas concretos mediante sintaxis de texto (`by artista`, `@artista` o el nombre desnudo) sin ficheros auxiliares externos.

El modelo se construye sobre `MossYume_v02`, un finetune de la familia MOSS-Image, y anade la tabla de engrams de artistas (formato K=4, 900 pasos de entrenamiento por artista en BF16 exacto) con un coste adicional de solo 164 MB (+1,7 %). Se distribuye en dos variantes: BF16 (10,33 GB) e INT8 ConvRot (5,58 GB), esta ultima con aproximadamente la mitad de VRAM y unas 2,5 veces mas rapida, con calidad casi identica.

Su relevancia actual radica en que resuelve de forma empaquetada un problema habitual en la generacion de anime: disponer de miles de estilos de artista invocables por nombre, con mezcla de estilos (concatenacion o blending ponderado con preservacion de norma), tolerancia a erratas y busqueda difusa, y sin fugas de firmas o marcas de agua. Incluye nodos personalizados para ComfyUI y una extension para SD WebUI Forge Neo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de imagenes (familia MOSS-Image, base `MossYume_v02`) con tabla de engrams de artistas incrustada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de texto) |
| Tipos de cuantizacion | BF16 y INT8 ConvRot (cuantizacion nativa int8 con rotacion) |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | other (licencia personalizada; consultar terminos del autor) |
| Formato de pesos | safetensors (checkpoint completo y tabla de engrams independiente) |

## Arquitectura y entrenamiento

El modelo parte de `MossYume_v02`, un checkpoint de difusion de la familia MOSS-Image especializado en imagenes de estilo anime. Sobre esa base se incrusta una tabla de engrams de artistas en formato K=4: 5.002 artistas de Danbooru, cada uno entrenado durante 900 pasos en BF16 exacto, mas dos artistas VIP adicionales (`tianliang duohe fangdongye` y `diives`). El entrenamiento se realizo en 7 GPU NVIDIA B200 durante aproximadamente 37 GPU-horas (unas 5,2 horas de reloj), con un coste estimado de unos 326 USD en Runpod.

La innovacion tecnica principal es el empaquetado de los engrams dentro del propio checkpoint (solo +164 MB, +1,7 %) con vocabulario incrustado, de modo que no se requieren ficheros sidecar. El sistema resuelve tres sintaxis de disparo (`by artista`, `@artista` y nombre desnudo) de forma identica, con 0,00 % de falsos positivos sobre 9.869 tags generales de Danbooru, y tolera erratas mediante busqueda difusa en menos de 10 ms. Para evitar firmas y marcas de agua se aplica una mascara de perdida poligonal basada en PP-OCRv4 y condicionamiento explicito de marcas de agua. La variante INT8 ConvRot emplea cuantizacion int8 con rotacion para acelerar la inferencia y reducir el uso de VRAM.

## Capacidades

- Generacion de imagenes de estilo anime a partir de prompts de texto, con resoluciones de ejemplo como 832x1024 y 1024x1728.
- Transferencia de estilo mediante 5.002 artistas de Danbooru invocables por nombre, con tres sintaxis equivalentes (`by artista`, `@artista`, nombre desnudo).
- Mezcla de estilos: concatenacion (`by mika pikazo, by wlop`) y fusion ponderada con preservacion de norma (`(by chen bin:0.65), (@terada tera:0.65)`).
- Busqueda difusa tolerante a erratas en nombres de artistas, con resolucion en menos de 10 ms.
- Supresion de firmas, banners de Patreon y superposiciones de texto mediante mascara de perdida OCR y condicionamiento de marcas de agua.
- Compatibilidad con otros finetunes de MOSS-Image mediante la tabla de engrams independiente (`MossTard_v1_engrams_only_bf16.safetensors`).
- Integracion con ComfyUI (nodo personalizado y workflow listo para arrastrar) y con SD WebUI Forge Neo (extension).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de vision o audio: es un modelo de generacion de imagenes.

## Casos de uso

- Generacion de ilustraciones anime con estilo de artista concreto: el usuario escribe `by dairi` o `@wlop` en el prompt y el modelo aplica el estilo del artista gracias a los engrams incrustados, sin descargar LoRAs ni ficheros adicionales.
- Mezcla de estilos en produccion artistica: combinar dos o mas artistas con `concat` o `blend` ponderado permite crear estilos hibridos controlables, util para estudios que buscan una identidad visual propia.
- Creacion de arte para proyectos personales o comunitarios en ComfyUI: el workflow incluido (`MOSS-TARD_v1_ComfyUI_Workflow.json`) permite arrastrar y generar directamente con `CLIPTextEncode` y `KSampler` estandar.
- Integracion en SD WebUI Forge Neo: la extension `sd-forge-mosstard` permite usar los triggers y la mezcla de artistas dentro de la interfaz de Forge Neo, con la variante INT8 ConvRot para equipos con menos VRAM.
- Prototipado rapido de escenas con estilos multiples: con la variante INT8 ConvRot se pueden renderizar imagenes de 832x1024 en 20 pasos en unos 5,1 segundos en una RTX 4090, lo que facilita iterar sobre prompts y estilos.
- Reutilizacion de la tabla de engrams en otros finetunes de MOSS-Image: adjuntar `MossTard_v1_engrams_only_bf16.safetensors` (164 MB) a otro modelo de la familia en unos 5 segundos permite dotar de los 5.002 estilos a checkpoints ya existentes.
- Generacion de imagenes limpias sin marcas de agua: la supresion de firmas y banners es util para crear material visual sin elementos superpuestos no deseados, incluso con prompt negativo vacio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comparativas visuales (paridad BF16 frente a INT8 ConvRot, comparacion entre OneObsession v2 y MossYume v0.2, y demostraciones de paridad de sintaxis de triggers) pero no cifras de metricas objetivas como FID, CLIP score o similares.

Datos de rendimiento declarados en la model card:

| Metrica | Valor |
|---|---|
| Resolucion y pasos de referencia | 832x1024, 20 pasos |
| Tiempo en RTX 4090 (SD Forge Neo, INT8 ConvRot) | 5,1 segundos |
| Velocidad en ComfyUI (INT8 ConvRot) | 3,70 it/s |
| Aceleracion INT8 ConvRot frente a BF16 | ~2,5x |
| Reduccion de VRAM INT8 ConvRot frente a BF16 | ~50 % |
| Coste de entrenamiento | ~37 GPU-horas en 7x B200 (~326 USD) |

## Requisitos de hardware

- VRAM estimada para inferencia: la variante BF16 pesa 10,33 GB en disco y la INT8 ConvRot 5,58 GB; el uso real de VRAM depende de la resolucion, el batch y el backend, pero la variante INT8 ConvRot reduce el consumo aproximadamente a la mitad respecto a BF16.
- GPU recomendadas: NVIDIA B200 para entrenamiento; para inferencia la model card cita una RTX 4090 con la variante INT8 ConvRot (5,1 s para 832x1024 en 20 pasos). No se han publicado datos para A100, H100 u otras GPU.
- Cabe en GPU de consumo: si, la variante INT8 ConvRot (5,58 GB) esta pensada para GPU de consumo como la RTX 4090; la BF16 (10,33 GB) requiere al menos 12 GB de VRAM aproximadamente, aunque el dato exacto no esta disponible.
- Opciones de despliegue: ComfyUI (nodo personalizado `ComfyUI-MossTard` con workflow incluido) y SD WebUI Forge Neo (extension `sd-forge-mosstard`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de imagenes.
- Latencia y throughput: 5,1 segundos por imagen de 832x1024 a 20 pasos en RTX 4090 con INT8 ConvRot en SD Forge Neo; 3,70 it/s en ComfyUI con la misma variante.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de la misma categoria en la informacion proporcionada. La model card menciona comparaciones visuales frente a `OneObsession v2` (otro finetune de MOSS-Image) y frente al `MossYume_v02` base, pero sin cifras de parametros, contexto ni benchmarks que permitan una tabla comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-TARD v1.0 | no disponible | no aplica (imagen) | no disponible (solo datos de latencia) | other | Hugging Face |
| OneObsession v2 | no disponible | no aplica (imagen) | no disponible | no disponible | no disponible |
| MossYume_v02 | no disponible | no aplica (imagen) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre artistas de Danbooru, el modelo hereda los sesgos y la distribucion estilistica del dataset, orientado a anime y a `rating:s`; no se documentan sesgos especificos.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero la generacion puede producir artefactos visuales propios de los modelos de difusion; no se documentan tasas de fallo.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; los prompts de ejemplo estan en ingles y no se documenta soporte multilingue. La resolucion y el numero de pasos recomendados no se detallan mas alla de los ejemplos de la model card.
- Restricciones de licencia: la licencia es "other", una licencia personalizada del autor; la model card indica que el uso es gratuito para la comunidad, pero no se detallan los terminos exactos para uso comercial, por lo que conviene revisar la licencia antes de emplearlo en produccion.
- Caveats para produccion: el modelo esta entrenado especificamente para `MossYume_v02`; su uso con otros finetunes de MOSS-Image requiere adjuntar la tabla de engrams independiente y no se garantiza paridad de calidad. La variante INT8 ConvRot introduce una cuantizacion que, aunque la model card describe como de calidad casi identica, puede presentar diferencias menores frente a BF16. El repositorio tiene 0 descargas y 16 likes en el momento de la consulta, por lo que el ecosistema y el soporte comunitario son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/lylogummy/MOSS-TARD-v1
- Nodo personalizado para ComfyUI: https://github.com/GumGum10/ComfyUI-MossTard
- Extension para SD WebUI Forge Neo: https://github.com/GumGum10/sd-forge-mosstard
