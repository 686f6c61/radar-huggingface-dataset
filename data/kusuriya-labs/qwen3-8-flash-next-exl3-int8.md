# kusuriya-labs/Qwen3.8-Flash-Next-EXL3-INT8

## Resumen

Qwen3.8-Flash-Next-EXL3-INT8 es una cuantizacion del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por el usuario kusuriya-labs. El repositorio no contiene pesos en formato estandar, sino artefactos empaquetados especificamente para `shelf`, el motor de inferencia C++ del propio autor, e incluye tanto el cuerpo del modelo cuantizado en formato EXL3-INT8 como una tabla PLE (Per-Layer Embedding / N-gram) complementaria y obligatoria para su funcionamiento.

La relevancia de esta publicacion es doble: por un lado ofrece dos niveles de compresion (4.0 bpw y 3.05 bpw) del modelo base, y por otro documenta un formato propietario (`mul1 = 0x00DCD12D` para EXL3-INT8 y `ngram-q` v1 para la tabla PLE) que no es cargable por Transformers, vLLM ni ExLlamaV3 upstream. Esto la convierte en una pieza util solo dentro del ecosistema `shelf`, no como sustituto general del modelo original.

El repositorio ocupa 67.1 GB e incluye tres ramas Git (`4bpw`, `3.05bpw` y `ple-ngram4`), ademas de `main`, que solo contiene documentacion y licencia. El modelo base es multimodal (pipeline `image-text-to-text`) y declara soporte de ingles y japones. La licencia aplicada es Qwen Community License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal del modelo base Qwen3.8-Flash-Next (detalles del backbone no disponibles); incluye modulos de vision y MTP (multi-token prediction) segun los formatos de cuantizacion declarados |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base se describe como Flash, pero la model card no confirma si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 a 4.0 bpw (rama `4bpw`) y 3.05 bpw (rama `3.05bpw`); LM head a 6-bit / 5-bit respectivamente; vision a 6-bit / 4-bit; MTP a 4-bit / 3-bit; `embed_tokens` en `Int8W32`; tabla PLE en `ngram-q` v1 (4-bit Lloyd-Max con escala FP16 por fila) |
| Idiomas soportados | ingles (`en`) y japones (`ja`) |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`, etiquetada como `other`) |
| Formato de pesos | safetensors empaquetados para `shelf`; EXL3-INT8 con `mul1 = 0x00DCD12D`; tabla PLE en formato `ngram-q` v1 con manifiesto `ngram_manifest.json` y checksums `SHA256SUMS.ngram4.txt` |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: es una publicacion de pesos cuantizados. La arquitectura subyacente corresponde al modelo base Qwen3.8-Flash-Next, del que la model card solo indica que es multimodal (`image-text-to-text`) y que incorpora un modulo MTP (multi-token prediction) tratado de forma independiente en la cuantizacion. No se detalla en la informacion disponible el numero de capas, dimensiones, atencion ni si el backbone es denso o MoE; el flag `--moe-host-experts` del servidor `shelf` sugiere que el modelo base podria tener expertos, pero no se confirma explicitamente.

La innovacion tecnica del artefacto es el pipeline de cuantizacion. El cuerpo se comprime con EXL3-INT8 a dos niveles de bits por peso, con precisiones diferenciadas por submodulo (LM head, vision y MTP reciben tratamientos distintos). Ademas, se publica una tabla PLE de N-gramas de 4 bits con cuantizacion Lloyd-Max por fila y escala FP16, con 16 cabeceras de 160 dimensiones y 320.001.446 filas, que debe extraerse en el mismo directorio que el cuerpo. El autor reporta un error relativo L2 de la tabla PLE de 0,0923 de media y 0,0926 maximo. No hay informacion sobre datos de entrenamiento, RLHF/DPO ni composicion del dataset.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto, heredadas del modelo base Qwen3.8-Flash-Next (pipeline `image-text-to-text`).
- Soporte de razonamiento y codigo: no confirmado explicitamente en la model card, pero esperable en la familia Qwen; se debe verificar contra el modelo base.
- Prediccion multi-token (MTP): el repositorio incluye pesos MTP cuantizados, lo que sugiere soporte de decodificacion especulativa o generacion multi-token en `shelf`.
- Capacidades multilingues limitadas a ingles y japones segun los metadatos declarados.
- Integracion con el motor `shelf` mediante `shelf-server`, con validacion de checksums y verificacion de la tabla PLE.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware AMD ROCm: el tag `rocm` y la mencion a la GPU R9700 sugieren que la rama `3.05bpw` esta pensada para ejecutar el modelo en una unica GPU de consumo profesional AMD con `--moe-host-experts`. Util para equipos con estaciones AMD que no pueden usar CUDA.
- Inferencia multimodal con presupuesto de VRAM ajustado: la rama `3.05bpw` (48,37 GiB) permite cargar el modelo completo en GPUs de 48 GB o, con offload de expertos a host, en configuraciones mas modestas.
- Servicio HTTP interno de baja concurrencia: `shelf-server` expone el modelo en un puerto local (por defecto 8080), adecuado para prototipos o entornos de investigacion cerrados donde no se requiere un servidor de produccion tipo vLLM.
- Evaluacion comparativa de cuantizacion: al publicar dos niveles (4.0 bpw y 3.05 bpw) con el mismo pipeline, permite medir la perdida de calidad frente al modelo original en tareas de vision y texto.
- Investigacion de formatos de cuantizacion propietarios: el formato `ngram-q` v1 y el `mul1` de EXL3-INT8 son documentados con checksums, lo que facilita su estudio o reimplementacion.
- Archivado reproducible: los `SHA256SUMS` y el manifiesto `ngram_manifest.json` permiten validar integridad de los pesos en pipelines de ML reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 62,48 GiB para la rama `4bpw`; 48,37 GiB para la rama `3.05bpw`; mas 24,44 GiB adicionales de la tabla `ple-ngram4` que debe residir en el mismo directorio (parte de ella puede mapearse a memoria host segun la configuracion de `shelf`).
- GPU recomendadas: el autor menciona explicitamente la AMD Radeon PRO R9700 (48 GB) como objetivo para la rama `3.05bpw` con `--moe-host-experts 384`. Para la rama `4bpw` se requiere una GPU de al menos 64 GB o configuracion multi-GPU.
- GPU de consumo: la rama `3.05bpw` no cabe en GPUs consumer de 24 GB (RTX 4090) sin offload agresivo a host; la rama `4bpw` tampoco.
- Opciones de despliegue: exclusivamente `shelf` (servidor C++ del autor, `./build/shelf-server`). No es compatible con Transformers, vLLM, TGI, llama.cpp, Ollama ni ExLlamaV3 upstream.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-EXL3-INT8 (este) | no disponible | no disponible | EXL3-INT8 + ngram-q (shelf) | Qwen Community 1.0 | Solo `shelf` |
| Qwen/Qwen3.8-Flash-Next (original) | no disponible | no disponible | safetensors estandar | Qwen Community 1.0 | Transformers, vLLM, TGI, etc. |
| Cuantizaciones GGUF/AWQ del mismo base | no disponible | no disponible | GGUF / AWQ / GPTQ | segun autor | llama.cpp, vLLM, etc. |

La comparativa cuantitativa con alternativas no puede completarse: la model card no publica parametros, contexto ni benchmarks del modelo base, y no se dispone de datos de otras cuantizaciones del mismo modelo en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos no son cargables por Transformers, vLLM ni ExLlamaV3 upstream; solo funcionan con `shelf`. Esto limita gravemente su uso en produccion estandar.
- Dependencia obligatoria de la tabla PLE: sin `ple-ngram4` extraida en el mismo directorio, el modelo no funciona correctamente. Es un paso adicional que se olvida con facilidad.
- Idiomas limitados a ingles y japones; el castellano no esta declarado como soportado.
- Licencia Qwen Community License 1.0: contiene terminos especificos de la familia Qwen (restricciones de uso, atribucion y posiblemente limites de despliegue comercial). Es imprescindible revisar `LICENSE` antes de cualquier uso productivo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la degradacion introducida por la cuantizacion a 4.0 bpw o 3.05 bpw frente al modelo original.
- Riesgo de alucinacion: inherente al modelo base; no se documenta mitigacion especifica.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad sobre la calidad del artefacto.
- Fecha de creacion en 2026-12-09: verificar que la version de `shelf` referenciada sigue siendo compatible con el formato `mul1 = 0x00DCD12D` y `ngram-q` v1, ya que son formatos propietarios sujetos a cambios.
- El modelo base no esta descrito en detalle en la model card: se desconoce si es denso o MoE, su numero de parametros y su ventana de contexto real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kusuriya-labs/Qwen3.8-Flash-Next-EXL3-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor `shelf`: https://github.com/kusuriya-labs/shelf
- Licencia (referenciada en el repo): `LICENSE` dentro del repositorio
- Model card del modelo base (copia en el repo): `SOURCE_MODEL_CARD.md`
