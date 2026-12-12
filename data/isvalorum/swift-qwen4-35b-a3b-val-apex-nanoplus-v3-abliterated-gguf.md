# IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF

## Resumen

Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF es una cuantizacion GGUF del modelo base ukisai/Swift-Qwen4-35B-A3B, publicada por el usuario IsValorum dentro de su serie APEX. Se trata de una variante "abliterated" (eliminacion de direcciones de rechazo en el espacio de activaciones) y "NanoPlus", que corresponde al tier de 11,58 GiB de la familia VAL-APEX. El modelo esta pensado para ejecucion local con llama.cpp y herramientas compatibles.

El modelo base se presenta como una arquitectura MoE (mixture of experts) de la familia Qwen4, con 55.518.065.792 parametros totales segun los safetensors del modelo de origen, y una designacion comercial de "35B-A3B" que sugiere aproximadamente 35.000 millones de parametros con unos 3.000 millones activos por token. La model card menciona componentes SSM y recurrentes (tensores `ple_conv1d`), lo que apunta a una arquitectura hibrida con capas de atencion y capas de estado recurrente.

La relevancia de esta ficha radica en que documenta una publicacion de cuantizacion de muy bajo peso (11,58 GiB para un modelo de mas de 55.000 millones de parametros) que aspira a ejecutarse en hardware de consumo, con un pipeline declarado image-text-to-text. No obstante, la informacion publica disponible es escasa: cero descargas, cero likes, sin datos de benchmarks y sin model card detallada del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con componentes SSM/recurrentes (segun tensores de la model card); detalles no disponibles |
| Parametros totales | 55.518.065.792 (safetensors del modelo base) |
| Parametros activos | no disponible (la designacion "A3B" sugiere ~3B activos, sin confirmacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS, IQ2_S, IQ2_XXS (etiquetas); mezcla por tensor con Q8_0, Q6_K, Q5_K, Q4_K y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 104,3 GB |

## Arquitectura y entrenamiento

La model card describe una arquitectura con capas de atencion (`attn_q`, `attn_k`, `attn_v`, `attn_output`, `attn_qkv_gate`) y componentes recurrentes o de estado (`ple_conv1d`), lo que indica un diseno hibrido entre atencion transformer y rutas SSM. El mapa de cuantizacion por tensor revela 30 capas con `attn_qkv_gate` en Q4_K y 10 capas con proyecciones de atencion en Q8_0, ademas de embeddings en Q5_K y la capa de salida en Q6_K. La presencia de `attn_qkv_gate` en 30 capas sugiere un esquema de atencion con compuerta por capa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar en el modelo base. La variante "abliterated" implica un post-procesado de modificacion de pesos para reducir el comportamiento de rechazo, y la etiqueta "heretic" apunta a herramientas de ese tipo. El proceso de cuantizacion usa imatrix (etiqueta `imatrix`) y una asignacion de precision por grupo de tensores documentada como "auditada" a partir del GGUF fisico.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` y el pipeline declarado.
- Razonamiento (etiqueta `reasoning`), presumiblemente con modo de pensamiento, aunque la model card no detalla etiquetas especificas.
- Procesamiento image-text-to-text segun el `pipeline_tag`, si bien no se documenta el proyector visual ni su cuantizacion.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes multi-paso: la model card promociona V-Agent, un agente de escritorio, pero no confirma capacidades nativas del modelo.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible en la informacion (las etiquetas de razonamiento no se detallan).

## Casos de uso

- Inferencia local en equipos de consumo: con 11,58 GiB en el tier NanoPlus, el modelo puede cargarse en GPUs con 12-16 GB de VRAM o en configuraciones CPU+GPU con llama.cpp, lo que permite experimentar con un modelo de mas de 55.000 millones de parametros en hardware asequible.
- Prototipado de agentes de escritorio: la model card promociona V-Agent con servidores MCP para busqueda web, ficheros y navegador; el modelo puede usarse como motor local de ese agente para tareas de automatizacion.
- Asistencia conversacional sin censura: la variante abliterated reduce los rechazos, lo que resulta util en entornos de investigacion sobre seguridad y alineacion donde se necesita estudiar respuestas sin filtros.
- Evaluacion de tecnicas de cuantizacion extrema: los tiers MicroPlus, NanoPlus y MiniPlus permiten comparar el impacto de distintas mezclas de precision (IQ2_XXS frente a IQ3_XXS) sobre la calidad, util para investigadores que estudian compresion de modelos.
- Tareas multimodales ligeras: el pipeline image-text-to-text sugiere uso en descripcion de imagenes o VQA, aunque sin datos de contexto ni resolucion no puede recomendarse en produccion.
- Experimentacion con arquitecturas hibridas MoE/SSM: util para investigadores que quieran inspeccionar el comportamiento de capas recurrentes en un modelo cuantizado de bajo peso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero NanoPlus ocupa 11,58 GiB; la inferencia completa requiere margen para el contexto KV, por lo que se recomiendan 14-16 GB de VRAM.
- GPUs recomendadas: RTX 4080/4090 (16-24 GB), RTX 3090 (24 GB), A100/H100 para despliegues con contexto largo o lotes mayores.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores con el tier NanoPlus; los tiers MicroPlus (9,94 GiB) y MiniPlus (14,39 GiB) amplian o reducen el margen.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (motor propio del autor), y presumiblemente Ollama o LM Studio por compatibilidad GGUF; vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B VAL-APEX NanoPlus (este) | 55,5B totales | no disponible | Apache 2.0 | GGUF | Abliterated, 11,58 GiB |
| Swift-Qwen4-35B-A3B VAL-APEX MiniPlus | 55,5B totales | no disponible | Apache 2.0 | GGUF | Mismo base, 14,39 GiB, mayor precision |
| Swift-Qwen4-35B-A3B VAL-APEX MicroPlus | 55,5B totales | no disponible | Apache 2.0 | GGUF | Mismo base, 9,94 GiB, menor precision |
| Modelo base ukisai/Swift-Qwen4-35B-A3B | 55,5B totales | no disponible | Apache 2.0 | safetensors | Sin cuantizar ni abliterated |

No se dispone de datos de rendimiento para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- La variante abliterated elimina direcciones de rechazo, lo que puede aumentar la probabilidad de contenido danino, sesgado o fuera de politica; no es adecuada para aplicaciones orientadas al publico sin moderacion adicional.
- No hay benchmarks publicados que permitan estimar la perdida de calidad frente al modelo base; las cuantizaciones IQ2_XXS e IQ2_S son especialmente agresivas y pueden degradar el razonamiento.
- El repositorio tiene cero descargas y cero likes, y fue creado y actualizado el mismo dia; no hay evidencia de validacion por parte de la comunidad.
- El pipeline declarado image-text-to-text no esta respaldado por documentacion sobre el proyector visual ni sobre como se cuantizo.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento en contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cadena de derivacion deberian verificarse de forma independiente.
- El tama\u00f1o del repo (104,3 GB) incluye todos los tiers y ficheros auxiliares; descargar solo el fichero NanoPlus deseado.
- La model card incluye enlaces de donacion y promocion de software del autor; no constituyen aval tecnico del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Mapa de tensores: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF/blob/main/tensor-map.tsv
- Variante MiniPlus base: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante MiniPlus abliterated: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante NanoPlus base: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante MicroPlus base: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Variante MicroPlus abliterated: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- V-Agent (ultima release): https://github.com/IsValorum/V-Agent/releases/latest
- V-Agent (arquitectura): https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
