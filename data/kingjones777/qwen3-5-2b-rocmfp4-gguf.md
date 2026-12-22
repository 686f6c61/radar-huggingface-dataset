# kingjones777/Qwen3.5-2B-ROCmFP4-GGUF

## Resumen

Qwen3.5-2B-ROCmFP4-GGUF es una cuantizacion comunitaria del modelo multimodal Qwen/Qwen3.5-2B, publicada por el usuario kingjones777. El modelo base lo desarrolla Qwen (Alibaba) y esta orientado a tareas de imagen-texto-a-texto, con un total de 1.881.825.088 parametros y licencia Apache 2.0. Esta ficha describe la variante cuantizada en formato GGUF con tecnicas ROCmFP4 y ROCmFPX, disenada especificamente para acelerar la inferencia sobre GPUs AMD Strix Halo (gfx1151), en concreto el Ryzen AI Max+ 395.

La relevancia de esta publicacion radica en que es la primera cuantizacion ROCmFP4/ROCmFPX de Qwen3.5-2B, construida a partir del GGUF BF16 del Hub sin reconversion y verificada en hardware real. Incluye cuatro variantes de cuantizacion, un proyector multimodal `mmproj-BF16.gguf` para entrada de imagen y soporte de contexto de hasta 131072 tokens. El modelo esta pensado para despliegue local en equipos con memoria unificada, no para servidores convencionales con GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-2B, multimodal imagen-texto-a-texto) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 131072 tokens (cargado y verificado en el ejemplo de ejecucion) |
| Tipos de cuantizacion | ROCmFP4 (ftype 102, Q4_0), ROCmFPX (ftypes 111, 114, 115: Q8_0, Q6_0 AGENT, Q8_0 AGENT) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector multimodal `mmproj-BF16.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen3.5-2B en la informacion proporcionada. La model card indica que es un modelo multimodal de tipo imagen-texto-a-texto, con embeddings atados (tied embeddings: no existe el tensor `output.weight`), lo que obliga a proteger la cabeza mediante `--token-embedding-type` en lugar de `--output-tensor-type`. El modelo base se distribuye en BF16 y esta cuantizacion se genera a partir de ese GGUF sin reconversion.

El proceso de cuantizacion emplea la pila ROCmFPX, un fork de llama.cpp orientado a formatos ROCm-FP4 para GPUs AMD. Se generan cuatro variantes con distintos ftypes y recetas (COHERENT y AGENT), cada una auditada por nombre exacto de tensor y verificada en hardware real. La receta AGENT esta pensada para aumentar la aceptacion de borradores especulativos, pero Qwen3.5-2B no incluye drafter MTP/EAGLE, por lo que ese beneficio no se aplica. No se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline `conversational`, `endpoints_compatible`).
- Entrada de imagen mediante el proyector `mmproj-BF16.gguf` (requiere `-fa off`); la model card advierte que la vision no esta soportada por la build medida.
- Modo de razonamiento ("thinking") configurable por peticion con `chat_template_kwargs.enable_thinking`; en el ejemplo se desactiva con `--think off`.
- Soporte de tool calling / function calling: la model card reporta 7/8 en llamadas obligatorias y 7/8 en automaticas.
- Cache de prompt: en el segundo turno se reutilizaron 6962 de 6986 tokens de prompt.
- Contexto largo de hasta 131072 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en equipos Strix Halo: el modelo gestiona conversaciones multi-turno con cache de prompt eficiente (6962/6986 tokens reutilizados en el segundo turno) y contexto de hasta 131072 tokens, adecuado para sesiones largas en escritorio.
- Generacion de codigo en local: la model card mide 129.2 tok/s en generacion de codigo (media de dos prompts), lo que permite autocompletado y generacion de fragmentos en un flujo de desarrollo sin conexion.
- Agentes con tool calling: con 7/8 de exito en llamadas obligatorias y automaticas, puede integrarse en pipelines de agentes que invocan funciones o APIs en un entorno controlado.
- Procesamiento de imagenes en local: mediante `mmproj-BF16.gguf` y `-fa off`, el modelo acepta entrada de imagen para tareas de descripcion o extraccion de informacion, siempre que la build de llama.cpp lo soporte.
- Prototipado de aplicaciones multimodales en AMD: sirve como banco de pruebas para desarrolladores que quieran validar flujos imagen-texto en gfx1151 antes de escalar a modelos mayores.
- Despliegue en memoria unificada de 128 GB: al ocupar solo 1.12 GiB en la variante 4-bit, deja amplio margen para otros procesos y para cargar el proyector multimodal y el contexto extendido.
- Integracion con Lemonade: la model card documenta `lemonade pull Qwen3.5-2B-ROCmFP4` y `lemonade chat`, lo que facilita su uso en entornos de escritorio con configuracion minima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si incluye mediciones de rendimiento en hardware real (Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0, una peticion a la vez, medidas el 2026-11-23):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 1 s |
| Prompt tok/s (p1k) | 3865.5 |
| Prompt tok/s (p8k) | 515.8 |
| Generacion tok/s (p1k) | 127.0 |
| Generacion tok/s (p8k) | 110.15 |
| Generacion de codigo tok/s | 129.2 (media de 2 prompts) |
| Tool calls (obligatorias / automaticas) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheado / prompt) | 6962 / 6986 |
| Contexto cargado | 131072 tokens |
| Vision | no soportada por esta build |
| Drafter | desactivado |

Rendimiento por variante (hardware Ryzen AI MAX+ 395, `-ngl 999 -c 4096 -fa on -fit off`, 300 tokens, mediana de 3 ejecuciones):

| Fichero | Ftype | Tamano | `token_embd` | Decode | Correctitud |
|---|---|---|---|---|---|
| `Qwen3.5-2B-Q4_0_ROCMFP4_COHERENT.gguf` | 102 | 1.12 GiB | Q6_K | 106.44 t/s | 3/3 |
| `Qwen3.5-2B-Q6_0_ROCMFPX_AGENT.gguf` | 114 | 1.68 GiB | Q8_0 | 75.05 t/s | 3/3 |
| `Qwen3.5-2B-Q8_0_ROCMFPX.gguf` | 111 | 1.83 GiB | Q8_0 | 77.38 t/s | 3/3 |
| `Qwen3.5-2B-Q8_0_ROCMFPX_AGENT.gguf` | 115 | 1.85 GiB | Q8_0 | 76.77 t/s | 3/3 |

## Requisitos de hardware

- VRAM/memoria necesaria: la variante 4-bit ocupa 1.12 GiB; las variantes 8-bit ocupan entre 1.83 y 1.85 GiB. El repositorio completo pesa 7.6 GB.
- GPU objetivo: AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 con 128 GB de memoria unificada. La model card indica una build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas para esos chips.
- No cabe en el ecosistema estandar de llama.cpp/Ollama/LM Studio: requiere una build de llama.cpp compatible con ROCmFPX. En GPUs con menos memoria que el modelo, algunas capas pueden quedarse en memoria del sistema a menor velocidad.
- Despliegue: Super Roc (`superroc serve`), Lemonade (`lemonade pull Qwen3.5-2B-ROCmFP4`) y la build de vista previa de Super Roc para otras GPUs AMD. No es compatible con vLLM, TGI ni Ollama de stock.
- Latencia y throughput: 127.0 tok/s de generacion en p1k y 110.15 tok/s en p8k; 3865.5 tok/s de prompt en p1k y 515.8 tok/s en p8k; 106.44 tok/s de decode en la variante 4-bit con contexto de 4096.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada. Como referencia dentro del propio repositorio, la comparativa entre variantes es la siguiente:

| Variante | Ftype | Tamano | Decode (t/s) | Nota |
|---|---|---|---|---|
| Q4_0 ROCMFP4 COHERENT | 102 | 1.12 GiB | 106.44 | Recomendada: mas rapida y pequena, mismas respuestas que las 8-bit |
| Q6_0 ROCMFPX AGENT | 114 | 1.68 GiB | 75.05 | Desaconsejada: mas grande que la 4-bit y mas lenta que la 8-bit |
| Q8_0 ROCMFPX | 111 | 1.83 GiB | 77.38 | Opcion de mayor precision |
| Q8_0 ROCMFPX AGENT | 115 | 1.85 GiB | 76.77 | Receta AGENT sin beneficio por falta de drafter |

## Limitaciones y advertencias

- Requiere una build de llama.cpp compatible con ROCmFPX; no carga en llama.cpp estandar, Ollama ni LM Studio.
- La vision no esta soportada por la build medida, pese a que el pipeline declarado es imagen-texto-a-texto y se incluye `mmproj-BF16.gguf`.
- No se publican velocidades para GPUs AMD distintas de Strix Halo; el rendimiento en RDNA 3, RDNA 3.5 y RDNA 4 es desconocido.
- La receta AGENT no aporta beneficio porque Qwen3.5-2B no incluye drafter MTP/EAGLE.
- Los embeddings estan atados: `--output-tensor-type` es un no-op silencioso y solo `--token-embedding-type` protege la cabeza.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero las builds necesarias (Super Roc, ROCmFPX) tienen sus propias condiciones que deben revisarse.
- Las mediciones se realizaron con una sola peticion a la vez; el throughput en concurrencia no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-2B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- ROCmFPX (stack de cuantizacion): https://github.com/charlie12345/ROCmFPX
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Build de vista previa para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
