# aitamedia/NemoChonk-Flash-422B-EXL3-3.0bpw-vision-graft

## Resumen

NemoChonk-Flash-422B-EXL3-3.0bpw-vision-graft es un paquete de parches publicado por aitamedia que añade capacidad de vision al modelo cuantizado NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw de Mia-AiLab. No es un modelo completo: es un conjunto de ficheros que deben aplicarse sobre el modelo base para incorporar la torre de vision oficial de la familia Pixtral, extraida byte a byte del checkpoint `mistralai/NemoChonk-Flash-422B-A24B-Preview`.

El paquete contiene los 276 tensores BF16 de la torre de vision (3.394.281.472 bytes de payload), un índice de pesos actualizado con 276 entradas nuevas y un `params.json` que fusiona el bloque `vision_encoder` de la release (30 capas, hidden 2048, patch 14, spatial_merge 2, tamaño máximo de imagen 1540). El objetivo es habilitar entrada multimodal sobre una cuantizacion EXL3 de 3.0 bits por peso pensada para hardware DGX Spark GB10.

Su relevancia radica en que permite servir un modelo de 422B parametros en formato cuantizado de bajos bits con vision activa, algo poco habitual en cuantizaciones EXL3, y documenta un procedimiento reproducible mediante un script idempotente (`graft_vision.py`) que realiza peticiones HTTP por rangos sin descargar el fichero completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso o MoE no especificado; cuantizacion EXL3 con torre de vision Pixtral (30 capas, hidden 2048, patch 14, spatial_merge 2) |
| Parametros totales | 422B (segun el nombre del modelo base); el parche aporta 276 tensores BF16 de la torre de vision, 3,39 GB en BF16 |
| Parametros activos | 24B (segun el sufijo A24B del modelo base, ciertamente MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3.0 bpw (el modelo base); la torre de vision carga en BF16 (`quantize_nvfp4=False`) |
| Idiomas soportados | no disponible |
| Licencia | mistral-research-license (etiquetada como `other`) |
| Formato de pesos | safetensors (con `model.safetensors.index.json`; el parche incluye `vision-tower.safetensors`, `params.json` y `graft_vision.py`) |

## Arquitectura y entrenamiento

El paquete es un parche de vision, no un modelo entrenado de nuevo. La torre de vision procede de `mistralai/NemoChonk-Flash-422B-A24B-Preview` (commit `5941d164b2d55751022d52304750b9878eafac29`, shard 13) y se extrae byte a byte, concretamente los 276 tensores BF16 que corresponden al bloque `vision_encoder` de la release. Esa torre sigue la arquitectura de la familia Pixtral: 30 capas, dimension oculta 2048, patch de 14, spatial_merge de 2 y tamaño máximo de imagen de 1540.

El `params.json` fusiona los identificadores especiales de imagen de la release (`image_token_id` 10, `break` 12, `end` 13), de modo que el modelo base aprende a procesar tokens de imagen intercalados. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO en la informacion disponible. Se menciona tambien un mecanismo MTP (multi-token prediction) mediante el fichero canonico `model-mtp.safetensors` (6.521.895.112 bytes, sha256 `dce873752f689a5af6b3bc41c4d66daa0c5c4cd4c0703a3bdc71633a35223816`), necesario para servir con `--mtp-draft-tokens >= 1`.

## Capacidades

- Vision por imagenes: la torre Pixtral permite procesar imagenes con tokens especiales de imagen intercalados en el texto.
- Tecnica de graft: el script `graft_vision.py` realiza la union de forma idempotente mediante peticiones HTTP por rangos, sin descargar el fichero completo.
- Compatibilidad con el modelo base: mantiene las capacidades de generacion, razonamiento y codigo del modelo NemoChonk-Flash-422B-A24B subyacente (no detalladas en la informacion disponible).
- Soporte MTP: opcional mediante el fichero `model-mtp.safetensors` con `--mtp-draft-tokens >= 1`.
- Despliegue verificado en TP2 sobre 2x DGX Spark GB10; las pruebas de cat portrait, red square, stripes y half-screen color probes fueron correctas.
- Soporte de tool calling, agentes, multilingueismo y thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Auditoria de imagenes en pipelines de QA: la torre de vision permite clasificar y describir imagenes con las que ya se sirve el modelo cuantizado EXL3, sin cambiar de arquitectura ni de servidor.
- Despliegue en DGX Spark GB10: segun la model card, la configuracion compacta de GB10 limita una imagen a 1.024 patches (unos 448x448 px), adecuada para tareas de vision de resolucion moderada en hardware local.
- Percepcion multimodal en entornos de investigacion con licencia de investigacion Mistral: el paquete reproduce la torre oficial de la release sin reentrenar, ideal para experimentos reproducibles.
- Inferencia con decodificacion especulativa: combinado con `model-mtp.safetensors` y `--mtp-draft-tokens >= 1`, se puede reducir la latencia de generacion de descripciones de imagen al emitir varios tokens por paso.
- Integracion via parche en lugar de reemplazo: al no ser un modelo completo, permite actualizar un despliegue ya funcionando del modelo base cuantizado EXL3 sin re-descargar los pesos completos.
- Verificacion de integridad de pesos: el hash sha256 y los rangos exactos del shard 13 permiten auditar que la torre de vision es identica a la de la release oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El paquete ocupa 3,4 GB en el repositorio (torre de vision BF16 en safetensors mas ficheros auxiliares).
- El modelo base cuantizado EXL3 3.0 bpw de 422B parametros requiere, segun estimacion habitual de 3.0 bpw mas overhead, del orden de 160-180 GB de pesos; el `metadata.total_size` del indice actualizado es de 175.431.667.914 bytes.
- Despliegue verificado en TP2 sobre 2x DGX Spark GB10 (HyperFlare m5-flash), con la torre de vision cargada en BF16 (`quantize_nvfp4=False`).
- En DGX Spark GB10, la configuracion compacta limita una imagen a 1.024 patches (aprox. 448x448 px).
- Opciones de despliegue: el formato safetensors con `model.safetensors.index.json` es compatible con motores de inferencia que soporten EXL3; no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-EXL3-3.0bpw-vision-graft | 422B totales / 24B activos (base) | no disponible | Si (Pixtral, parche) | mistral-research-license | Hugging Face (aitamedia) |
| NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw | 422B totales / 24B activos | no disponible | No (base sin torre) | no disponible | Hugging Face (Mia-AiLab) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible | Parcial (segun release) | no disponible | Hugging Face (mistralai) |

No se dispone de datos de rendimiento comparado ni de otros modelos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo completo: requiere fusionarse con `Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw`; no debe servirse por si solo.
- La licencia es `mistral-research-license`, lo que restringe el uso comercial; conviene revisar los terminos antes de desplegar en produccion.
- En DGX Spark GB10 la imagen se limita a 1.024 patches (aprox. 448x448 px), lo que reduce la resolucion efectiva.
- El soporte MTP exige verificar el sha256 de `model-mtp.safetensors` antes de usar `--mtp-draft-tokens >= 1`; no hacerlo puede degradar la calidad.
- No hay informacion sobre sesgos, alucinacion, idiomas soportados ni longitud de contexto.
- El numero de descargas y likes registrados es 0, lo que sugiere que el paquete es reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aitamedia/NemoChonk-Flash-422B-EXL3-3.0bpw-vision-graft
- Recetas de despliegue (sparkrun-recipes): https://github.com/styles01/sparkrun-recipes -> `packs/nemochonk-flash-422b-exl3-3.0bpw/`
- Modelo base citado: `mistralai/NemoChonk-Flash-422B-A24B-Preview` @ commit `5941d164b2d55751022d52304750b9878eafac29```
