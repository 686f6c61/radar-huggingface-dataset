# kil0rk/NemoChonk-Nano-95B-A7B-Preview-FLARE

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FLARE es un empaquetado de runtime firmado («Flare core») del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, operado por el usuario kil0rk en Hugging Face. El modelo base es un Mixture-of-Experts (MoE) de 95,2 mil millones de parámetros totales con 6,7 mil millones activos por token, que acepta entrada de texto e imagen y declara una ventana de contexto de 1.048.576 tokens. Este repositorio no contiene un ajuste de pesos al uso, sino dos exportaciones de despliegue (ramas `gb203-tp1` y `gb203-tp2`) optimizadas para GPUs Blackwell `gb203` / SM120 de 32 GiB (clase RTX PRO 4500), con descarga en capas de los expertos MoE entre VRAM, RAM del host fijada y almacenamiento NVMe.

La relevancia de este empaquetado radica en que permite servir un MoE de ~95B con solo 32 GiB de VRAM por GPU mediante offload por niveles (tiered-MoE), cuantización online MXFP8 para las proyecciones GDP, cabecera de borrador NVFP4 para decodificación especulativa MTP y un caché de prefijo en host de 40 GiB. El repositorio ocupa 180,2 GB y lleva publicado desde el 19 de diciembre de 2026, con última actualización el 25 de diciembre de 2026 y 99 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de tipo transformer con cabecera de predicción multi-token (MTP) y capacidad de visión; tipo exacto de atención no disponible |
| Parametros totales | 95,2 mil millones (según la model card del empaquetado) |
| Parametros activos | 6,7 mil millones |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP8 (GDP online) y NVFP4 (cabecera de borrador MTP); precisión base del modelo no disponible |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | safetensors (`model.safetensors`), con segmentos de extensión MoE en `weights/` para el runtime Flare |
| Pipeline | image-text-to-text (texto e imagen) |
| Tamano del repositorio | 180,2 GB |
| Ramas de despliegue | `gb203-tp1` (1 GPU) y `gb203-tp2` (2 GPUs) |
| Concurrencia maxima | 4 peticiones |
| Tamano de chunk de prefill | 8.192 tokens |
| Ranuras de imagen | 4 |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (commit `9cd610c3f4de49ebdaed5ca745acee74757713d6`) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 95,2B de parámetros totales y 6,7B activos por token, según los datos declarados en la model card. El empaquetado FLARE añade un runtime especializado: los expertos se distribuyen en segmentos externos («extents») que se mapean por niveles entre VRAM, RAM fijada del host y almacenamiento NVMe. En la variante TP1 (una GPU) los expertos externos suman 46,22 GiB distribuidos en 15 extents; en TP2 (dos GPU) son 23,11 GiB y 6 extents por rango. La VRAM dedicada al pool de expertos es de 16 GiB en TP1 (15,28 GiB efectivos) y de 18 GiB por GPU en TP2 (36 GiB totales).

La decodificación especulativa se apoya en una predicción multi-token (MTP) de profundidad 3 con cabecera de borrador cuantizada en NVFP4 y anchos de especulación 1, 2, 3 y 4. Las proyecciones GDP usan cuantización MXFP8 en línea. Los contratos de exportación (`ignition export`) fijan `--max-concurrency 4`, `--prefill-chunk-size 8192`, `--mtp-draft-tokens 3`, `--speculative-token-capacity 8`, `--image-concurrency 4` y `--offload-only`. La model card advierte explícitamente de que estos núcleos no son exportaciones bit-exactas respecto a la precisión stock. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con ventana de contexto de 1.048.576 tokens.
- Entrada multimodal de imagen y texto (`image-text-to-text`), con hasta 4 ranuras de imagen simultáneas.
- Decodificación especulativa mediante MTP de profundidad 3 con cabecera de borrador NVFP4.
- Concurrencia de hasta 4 peticiones simultáneas con caché de prefijo en host de 40 GiB (35 GiB en ranuras y 5 GiB en entradas CPU).
- Capacidad de precarga por fragmentos de 8.192 tokens (prefill chunking).
- Despliegue con offload por niveles de los expertos MoE entre VRAM, RAM y NVMe.
- Soporte explícito de tool calling, agentes o modo razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: al disponer de una ventana de 1.048.576 tokens, el modelo puede gestionar conversaciones multi-turno muy largas o procesar historiales completos sin truncar. La concurrencia de 4 y el caché de prefijo reducen coste en peticiones repetidas.
- Procesamiento de documentos extensos con imágenes: al combinar entrada de imagen con contexto de un millón de tokens, permite analizar informes, facturas o expedientes con figuras sin recortes agresivos.
- Asistente de código en un servidor local de 32 GiB: el MoE con 6,7B parámetros activos y offload a NVMe permite servir el modelo en una única RTX PRO 4500 sin adquirir GPUs de más capacidad.
- Despliegue en dos RTX PRO 4500 con 2M de tokens KV: la variante TP2 aloja 2.097.152 tokens de caché KV (12,7 GiB, 328 ranuras), suficiente para dos contextos completos de 1M, útil en servidores multi-inquilino pequeños.
- Chat multimodal con varias imágenes por sesión: las 4 ranuras de imagen y la ventana de contexto permiten subir varias figuras o capturas y hacer preguntas cruzadas.
- Evaluación e investigación sobre MoE con offload: el runtime Flare y los scripts `try-gb203-tp1.sh` y `try-gb203-tp2.sh` sirven para estudiar latencia y rendimiento de un MoE de 95B en hardware consumer/prosumer, aunque con limitaciones de licencia.
- Generación de resúmenes largos o análisis histórico sobre corpus de 1M tokens: la variante TP1 mantiene 4.096 tokens KV de margen sobre un contexto completo, suficiente para tareas batch de un solo usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM mínima por GPU: 32 GiB (`gb203` / SM120, clase RTX PRO 4500). El empaquetado está específicamente exportado para esta arquitectura; no cubre `gb10` ni `gb202`.
- VRAM libre adicional: pool de expertos configurable de 16 GiB (TP1) o 18 GiB por GPU (TP2).
- RAM del host: al menos 48 GiB de pool (`--pool-ram=48GiB`) y 40 GiB para el caché de prefijo.
- Almacenamiento: 180,2 GB para el repositorio, más espacio para los extents MoE externos (46,22 GiB).
- Configuración TP1: 1 × RTX PRO 4500 (32 GiB). Asignación fija de dispositivo 8,70 GiB, mapeo host 4,61 GiB, 1.052.672 tokens de caché KV (6,5 GiB, 168 ranuras).
- Configuración TP2: 2 × RTX PRO 4500. Asignación fija 6,09 GiB por rango, mapeo host 3,09 GiB por rango, asignación entre pares 0,31 GiB por rango, 2.097.152 tokens KV (12,7 GiB, 328 ranuras).
- Opciones de despliegue: runtime NVIDIA/hyperflare-inference (binario `flare-ro-optional-20261223`), ramas `gb203-tp1` y `gb203-tp2`, scripts `try-gb203-tp1.sh` y `try-gb203-tp2.sh`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requiere parche local `NVreg_EnablePCIERelaxedOrderingMode`-optional según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / 6,7B activos | 1.048.576 | Mistral 5 Ecosystem Open-Weight License | Disponible en `mistralai/NemoChonk-Nano-95B-A7B-Preview` |
| NemoChonk-Nano-95B-A7B-Preview-FLARE (este) | 95,2B totales / 6,7B activos | 1.048.576 | Mistral 5 Ecosystem Open-Weight License | Disponible con runtime Flare `gb203` |
| Otros modelos comparables de ~95B MoE | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros modelos de la misma categoría (MoE ~95B con visión, contexto de 1M y runtime específico para GPUs Blackwell de 32 GiB).

## Limitaciones y advertencias

- Los núcleos exportados no son bit-exactos respecto a la precisión stock del modelo base; el rendimiento y la calidad pueden diferir del original.
- No se soportan despliegues `gb10` ni `gb202`; el empaquetado está restringido a `gb203` / SM120.
- El repositorio pertenece a un publicador tercero (`kil0rk`), no al desarrollador oficial del modelo base. La model card indica que Flare puede pedir revisar y aceptar la licencia del modelo base y el espacio del publicador.
- Requisito de hardware atípico: 32 GiB de VRAM por GPU y 48 GiB de RAM del host, además de 180,2 GB de almacenamiento; no cabe en GPUs consumer convencionales de 24 GiB.
- Licencia `Mistral 5 Ecosystem Open-Weight License`: conviene revisar `LICENSE.md` antes de cualquier uso comercial, ya que no es una licencia permisiva estándar.
- Riesgo de alucinación y sesgos del modelo base: no hay datos publicados en la información disponible.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingüe amplia.
- La concurrencia limitada a 4 peticiones y el caché de prefijo de 40 GiB reducen el rendimiento en cargas de producción concurrentes.
- Los números de `Export core ID` y las firmas criptográficas de `publisher.json` se refieren a los núcleos concretos del 25-12-2026; una actualización del repositorio puede invalidar la reproducibilidad de los mismos.

## Enlaces

- Hugging Face: https://huggingface.co/kil0rk/NemoChonk-Nano-95B-A7B-Preview-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Commit base citado: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Rama `gb203-tp1`: https://huggingface.co/kil0rk/NemoChonk-Nano-95B-A7B-Preview-FLARE/tree/gb203-tp1
- Rama `gb203-tp2`: https://huggingface.co/kil0rk/NemoChonk-Nano-95B-A7B-Preview-FLARE/tree/gb203-tp2
- Runtime NVIDIA/hyperflare-inference: https://github.com/NVIDIA/hyperflare-inference
- Commit del runtime citado: https://github.com/NVIDIA/hyperflare-inference/commit/93e364880904bc54a4276884cb95db15ea88933e
- `publisher.json`: https://huggingface.co/kil0rk/NemoChonk-Nano-95B-A7B-Preview-FLARE/blob/main/publisher.json
- Licencia: https://huggingface.co/kil0rk/NemoChonk-Nano-95B-A7B-Preview-FLARE/blob/main/LICENSE.md
