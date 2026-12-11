# AI-KSK/flux3-klein-4k-reconstruction-320

## Resumen

Flux 3 Klein 4k reconstruction 320 es un paquete de flujos de trabajo (workflows) para ComfyUI publicado por el usuario AI-KSK bajo el identificador `AI-KSK/flux3-klein-4k-reconstruction-320`. No se trata de una publicacion de pesos de modelo, sino de una coleccion de tres archivos JSON que describen grafos de nodos orientados a la reconstruccion y el reescalado de imagenes hasta un objetivo de 4K, apoyandose en los pesos `flux3_image_klein_sd_int8_convrot.safetensors`, `qwen3vl_4b_int8_convrot.safetensors`, `flux2-vae.safetensors` y `RealESRGAN_x4plus.pth`, que no se incluyen en el repositorio.

Los tres flujos cubren escenarios distintos: reconstruccion de una sola imagen con captioning mediante un nodo LLM remoto (16 nodos), reconstruccion por lotes a partir de un ZIP en RunningHub (17 nodos) y reconstruccion por lotes desde una carpeta local con captions generados por un modelo GGUF (19 nodos). El paquete es relevante para quienes ya trabajan con el ecosistema ComfyUI y quieren un punto de partida reproducible para pipelines de upscaling y reconstruccion, aunque el propio autor advierte que no incluye verificacion de resultados, enlaces a pesos upstream ni requisitos de hardware.

El repositorio tiene un tamano de 0.0 GB, cero descargas y cero likes en el momento de la consulta, y no declara licencia, idiomas ni pipeline. La fecha de creacion es el 2 de noviembre de 2026 y la ultima actualizacion el 10 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (paquete de workflows para ComfyUI, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos referenciados usan sufijo `int8_convrot` y `Q4_K`/`BF16` en el caso GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no aplica: el repo contiene JSON de workflows y portadas PNG; los pesos referenciados son `.safetensors`, `.pth` y `.gguf` |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un conjunto de grafos de nodos para ComfyUI. El flujo comun pasa por un upscaler de modelo, un nodo `ImageScaleToMaxDimension` configurado con `["lanczos", 3840]` (objetivo de lado largo), un nodo `ReferenceMultiLatent` con `keep resolution`, muestreo y decodificacion VAE. El sampler almacena `[9527, "fixed", 16, 1, "euler", "simple", 1]`, que las notas del autor describen como preset de 16 pasos y CFG 1, aunque el export carece de un esquema completo de widgets con nombre.

Las dependencias de carga incluyen `flux3_image_klein_sd_int8_convrot.safetensors`, `qwen3vl_4b_int8_convrot.safetensors`, `flux2-vae.safetensors` y `RealESRGAN_x4plus.pth`. Los dos primeros flujos usan `RHLLMChatNode` (servicio remoto) y el tercero usa nodos `llama-cpp` con `Huihui-Qwen3.8-27B-abliterated-Q4_K.gguf`, `Qwen3.8-27B-mmproj-BF16.gguf` y el string de procesador `Qwen3.8`. No se proporciona informacion sobre datos de entrenamiento, RLHF/DPO ni innovaciones de decodificacion, porque el artefacto no es un modelo.

## Capacidades

- Orquestacion de pipelines de reconstruccion de imagen en ComfyUI mediante grafos JSON importables.
- Upscaling con modelo (`RealESRGAN_x4plus`) combinado con reescalado por lado largo a 3840 px mediante Lanczos.
- Captioning automatico de la imagen de entrada mediante un nodo LLM remoto (`RHLLMChatNode`) en los flujos 01 y 02.
- Captioning local mediante `llama_cpp_instruct_adv` con un VLM GGUF en el flujo 03.
- Procesamiento por lotes desde un ZIP (flujo 02) y desde una carpeta local (flujo 03), con guardado individual y en archivo comprimido.
- Comparacion original versus resultado mediante nodos de comparacion de rgthree.
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades multilingues propias: esas funciones dependen de los modelos externos referenciados.

## Casos de uso

- Restauracion de imagenes de archivo: cargar una foto antigua o de baja resolucion en el flujo 01, generar un caption con el nodo LLM remoto y producir una version reescalada a lado largo 3840 px para catalogacion o impresion.
- Preparacion de material grafico para impresion a gran formato: usar el flujo 01 sobre una unica imagen autorizada y revisar la comparacion original/resultado antes de enviar a produccion.
- Procesamiento por lotes de un catalogo de producto: empaquetar las imagenes en un ZIP, ejecutar el flujo 02 en RunningHub y obtener salida individual mas archivo ZIP con nombres emparejados, util para equipos que ya operan en esa plataforma.
- Pipeline local sin dependencia de servicios externos: usar el flujo 03 con una carpeta local y un VLM GGUF para generar captions y reconstruir imagenes en una maquina con GPU, manteniendo los datos en el entorno del usuario.
- Generacion de descripciones automaticas para accesibilidad o metadatos: aprovechar el captioning de los flujos 01 y 02 para producir texto asociado a cada imagen antes de la reconstruccion.
- Prototipado de flujos de upscaling en ComfyUI: servir como plantilla editable para ingenieros que quieran sustituir el upscaler, el sampler o el nodo de captioning por alternativas propias.
- Auditoria de calidad visual: emplear el nodo de comparacion de rgthree para revisar pares original/reconstruido en tandas pequenas antes de escalar a lotes grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el paquete no es una publicacion de pesos ni un benchmark, y que no se verifican resultados de salida, tamanos fijos como 3840x2160, preservacion de relacion de aspecto ni mejoras de calidad.

## Requisitos de hardware

- VRAM estimada: no disponible. El autor no proporciona requisitos de hardware ni lockfile de versiones probadas.
- GPU recomendadas: no disponible. Depende de los pesos externos referenciados (FLUX 3 Klein en int8, Qwen3-VL 4B en int8, Qwen3.8 27B en Q4_K), cuyos requisitos no se detallan en el repositorio.
- Compatibilidad con GPU de consumo: no verificada. El uso de un VLM de 27B en Q4_K en el flujo 03 sugiere necesidades de VRAM elevadas, pero no se confirma.
- Opciones de despliegue: ComfyUI con los nodos `RHLLMChatNode`, `ReferenceMultiLatent`, nodos de escalado, `rgthree-comfy`, `dchuk/comfyui-batch-image-processing` y `lihaoyun6/ComfyUI-llama-cpp_vlm`; el flujo 02 requiere el plugin HAIGC y configuracion del servicio RunningHub.
- Latencia y throughput: no disponibles. No se incluye ninguna medicion de tiempo ni de coste por lote.

## Comparativa con modelos similares

No disponible. El artefacto es un paquete de workflows, no un modelo, por lo que no procede compararlo con modelos de pesos. Como alternativas funcionales dentro de ComfyUI podrian citarse plantillas de upscaling con RealESRGAN o flujos de captioning con VLMs, pero la informacion proporcionada no incluye datos comparativos verificables.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, no se puede cargar con `transformers`, vLLM ni llama.cpp directamente.
- Los pesos referenciados (`flux3_image_klein_sd_int8_convrot.safetensors`, `qwen3vl_4b_int8_convrot.safetensors`, `flux2-vae.safetensors`, `RealESRGAN_x4plus.pth`) no estan incluidos y no se ofrecen enlaces upstream verificados.
- No hay lockfile de versiones de nodos ni requisitos de hardware; la compatibilidad de nodos como `ReferenceMultiLatent`, los nodos de escalado y rgthree queda a verificar por el usuario.
- El sampler almacena `[9527, "fixed", 16, 1, "euler", "simple", 1]` sin esquema completo de widgets; el autor pide confirmar la UI correspondiente en lugar de inferir mapeos de parametros.
- El flujo 01 envia imagenes a un servicio remoto (`RHLLMChatNode` con identificador `google/gemini-3.1-flash-lite-preview`); no se establece endpoint, tipo de credencial, precio ni invocacion verificada. Revisar permisos de transferencia de imagen antes de usarlo.
- El flujo 03 referencia `Huihui-Qwen3.8-27B-abliterated-Q4_K.gguf` y deja la compatibilidad del procesador a verificacion; no hay certificacion offline ni ejecucion automatica de lote confirmada.
- Las portadas son artefactos promocionales, no salidas verificadas ni entradas de inferencia por defecto.
- No se declara licencia, lo que impide confirmar condiciones de uso comercial.
- Riesgo de alucinacion en los captions generados por los modelos LLM/VLM externos; no se documenta ningun control de calidad sobre el texto devuelto.
- No se verifican preservacion de identidad, composicion, relacion de aspecto ni calidad de salida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/flux3-klein-4k-reconstruction-320
- Workflow 01 (single image + RH captioning): `workflows/01_FLUX3_Klein_4K_单图_RH_LLM自动细节增强_最终版.json`
- Workflow 02 (RunningHub ZIP): `workflows/02_FLUX3_Klein_4K_RunningHub_线上ZIP全自动批量_最终版.json`
- Workflow 03 (carpeta local + GGUF): `workflows/03_FLUX3_Klein_4K_本地文件夹批量_GGUF视觉反推_dchuk_V23_重建版.json`
- Dependencia `dchuk/comfyui-batch-image-processing`: no disponible (sin URL en la informacion proporcionada)
- Dependencia `lihaoyun6/ComfyUI-llama-cpp_vlm`: no disponible (sin URL en la informacion proporcionada)
- Dependencia `rgthree-comfy`: no disponible (sin URL en la informacion proporcionada)
