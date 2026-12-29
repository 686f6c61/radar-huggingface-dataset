# freesilicon/DesktopCoder-30B

## Resumen

DesktopCoder-30B es un derivado *clean-room* con licencia Apache 2.0 del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario `freesilicon` el 28 de diciembre de 2026. Está ajustado especificamente para programacion en escritorio local, *tool calling* con JSON estricto, flujos de CLI y seguridad, y shaders de computo Vulkan/GLSL. Se distribuye en cuantizacion Q4_K empaquetada como GGUF junto con un borrador especulativo DFlash-2 del mismo autor upstream.

El repo pesa 17,6 GB y el checkpoint principal (`DesktopCoder-30B-v4.5-Q4_K.gguf`) ocupa 15.686.287.328 bytes. La arquitectura subyacente corresponde a un transformer de aproximadamente 27,85 mil millones de parametros (segun los metadatos de pesos del Hub), empaquetado para ejecutarse con `llama-server` y la decodificacion especulativa DFlash-2. El autor declara un minimo de 24 GB de memoria unificada o VRAM.

Su relevancia ahora radica en que el autor publica cifras de evaluacion reproducibles sobre un banco interno de 810 tareas (791/810, 97,65 %) y sobre `openai/human-eval` (154/164, 93,90 % frente a 149/164 del modelo base cuantizado), con una reduccion del 41,2 % en tokens consumidos y una mejora de velocidad de 2,57 veces en Metal y de 4,94 veces en el arranque en frio con CUDA. No obstante, se trata de un modelo de publicacion muy reciente (menos de 24 horas) con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (info. del tipo no detallada por el autor); empaquetado GGUF con decodificacion especulativa DFlash-2 |
| Parametros totales | 27.854.794.240 segun metadatos del Hub (nomenclatura comercial: 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el script de referencia usa `-c 4096` en las pruebas publicadas) |
| Tipos de cuantizacion | Q4_K (GGUF); borrador DFlash-2 en INT4/Q4_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Otros artefactos incluidos en el repo:

| Archivo | Tamano (bytes) | SHA-256 |
|---|---|---|
| `DesktopCoder-30B-v4.5-Q4_K.gguf` | 15.686.287.328 | `efa27f3dc80083dc7cfcbdd72205c9dfb10161736c89d23a9259b7fe260abda3` |
| `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` | 1.883.980.192 | `f60ab6dee1087d830cea161e8b9aa0190fe4e1dd857a78caa892aa2664f461d2` |

## Arquitectura y entrenamiento

El modelo es un ajuste derivado del checkpoint `meta-models/Muse-Glimmer-1.5-30B`, con la restriccion declarada de "clean-room": el autor afirma haberlo construido estrictamente a partir de pesos upstream con licencia Apache 2.0 y datos de entrenamiento verificados en *clean room*. No se detalla en la informacion disponible la composicion del dataset de ajuste, el numero de tokens procesados ni si se empleo RLHF, DPO u otras tecnicas de alineamiento.

La innovacion tecnica destacada es el uso de `DFlash-2`, un borrador especulativo upstream tambien con licencia Apache 2.0. La inferencia con el drafter requiere flags especificos en `llama-server`: `--cache-ram 0`, `--spec-type draft-dflash2`, `--spec-draft-n-max 15` y `-ngld 999`. Segun el autor, esta configuracion incrementa el throughput en Apple M5 Max Metal de 8,09 a 14,90 tok/s (+84,2 %) con una tasa de aceptacion del borrador del 65,2 % y una longitud media de borrador de 10,79 tokens. En NVIDIA GB10 con CUDA 13.0, la misma configuracion reporta una mejora de 13,13 a 64,89 tok/s (+394,2 %).

## Capacidades

- Generacion de codigo en varios lenguajes: el autor reporta 100 % en las tareas `d4_code_150` (150/150), aunque no enumera los lenguajes soportados.
- Generacion de shaders GLSL/Vulkan: 150/150 en `d4_glsl_150` (mean_r=1,0000) y 25/30 en el subconjunto `glsl` del conjunto congelado.
- Tool calling y function calling con JSON estricto: 50/50 en `json_tool_hard`.
- Flujos agenticos y resolucion multi-paso: evaluado en `twin_eval_hard` (30/30) y `v6_hard_150` (143/150).
- Ejecucion de codigo como parte del pipeline de evaluacion: 50/50 en `code_exec`.
- Decodificacion especulativa acelerada mediante DFlash-2, con borrador del mismo autor.
- Capacidad de conversacion (tag `conversational`) y compatibilidad con `endpoints_compatible`.
- Capacidades multilingues: no disponible.
- Capacidades de vision, audio o modo de razonamiento extendido: no disponibles en la informacion proporcionada.

## Casos de uso

- **Autocompletado y pair programming en escritorio local:** el modelo esta disenado para ejecutarse integramente en local con Q4_K y 24 GB de memoria; el autor valida la ejecucion en Apple M5 Max con RSS de 15,01 GB en modo independiente y 16,97 GB con DFlash-2 a `-c 4096`. Encaja en flujos de IDE sin salida de datos a la nube.
- **Generacion de shaders GLSL y Vulkan:** es el nicho diferencial del modelo. El autor reporta 100 % de acierto en 150 tareas GLSL, lo que lo hace adecuado para desarrollo de efectos graficos, shaders de computo y pipelines de renderizado en escritorio.
- **Agentes CLI y automatizacion de terminal:** el modelo combina *tool calling* con JSON estricto y ejecucion de codigo (50/50 en `code_exec`). Puede usarse en agentes locales que invocan comandos o herramientas del sistema mediante llamadas estructuradas.
- **Asistentes de revision de seguridad de codigo:** el autor reporta 0 fallos de seguridad (`unsafe=0`) sobre el banco de 810 tareas; puede emplearse en analisis estatico asistido o deteccion de patrones peligrosos en scripts y comandos de shell.
- **Evaluacion automatizada de codigo en CI/CD:** la compatibilidad con `llama-server` y los binds de `openai/human-eval` (154/164 tareas MIT) permiten integrar el modelo como generador dentro de pipelines de evaluacion o de generacion de tests en entornos con GPU —con un rendimiento de 292,4 s para 164 tareas en NVIDIA GB10, 4 veces mas rapido que en Metal.
- **Atencion al cliente tecnica especializada en programacion:** con ventana de contexto suficientemente grande (el autor no especifica el valor maximo; en pruebas usa 4096), puede gestionar conversaciones tecnicas multi-turno con contexto de codigo pegado.
- **Servidores privados compatibles con OpenAI endpoints:** el tag `endpoints_compatible` sugiere que el modelo puede desplegarse como servidor local exponiendo una API compatible con OpenAI, lo que simplifica la sustitucion de APIs en aplicaciones existentes.

## Benchmarks y rendimiento

Todos los datos que siguen son mediciones del autor sobre `DesktopCoder-30B-v4.5-Q4_K.gguf`, salvo indicacion contraria.

| Benchmark | DesktopCoder-30B-v4.5-Q4_K | Muse-Glimmer-1.5-30B-INT4-Q4_K (base) | Notas |
|---|---|---|---|
| Banco interno total (810 tareas) | 791/810 (97,65 %) | no disponible | 0 unsafe, 0 PEG fallbacks |
| Boque congelado (360 tareas) | 348/360 (96,67 %) | no disponible | phone 193/200, glsl 25/30, json_tool_hard 50/50, twin_eval_hard 30/30, code_exec 50/50 |
| `v6_hard_150` (selladas) | 143/150 (95,33 %) | no disponible | — |
| `d4_glsl_150` (selladas) | 150/150 (100 %) | no disponible | mean_r=1,0000 |
| `d4_code_150` (selladas) | 150/150 (100 %) | no disponible | mean_r=1,0000 |
| `openai/human-eval` (164 tareas MIT, 0 solapamiento) | 154/164 (93,90 %) | 149/164 (90,85 %) | +3,05 pp; tokens 25.396 vs 43.161 (-41,2 %); 1168,1 s vs 3005,1 s (2,57×) |
| `openai/human-eval` en NVIDIA GB10 CUDA 13.0 | 153/164 (93,29 %) | no disponible | 25.362 tokens, 292,4 s (4,00× frente a Metal) |

Rendimiento de inferencia con DFlash-2 (n_max=15, `--cache-ram 0`):

| Entorno | Sin DFlash-2 | Con DFlash-2 | Mejora | Aceptacion borrador | Longitud media borrador |
|---|---|---|---|---|---|
| Apple M5 Max Metal (ejecucion inicial) | 8,09 tok/s | 14,90 tok/s | +84,2 % | 65,2 % | 10,79 |
| Apple M5 Max Metal (reproduccion limpia) | 7,96 tok/s | 13,80 tok/s | +73,4 % | 65,24 % | 10,79 |
| NVIDIA GB10 CUDA 13.0 | 13,13 tok/s | 64,89 tok/s | +394,2 % (4,94×) | no disponible | no disponible |

El autor menciona tambien un checkpoint anterior, `DesktopCoder-30B-v4-Q4_K.gguf`, con 354/360 (98,33 %), 785/810 y 8,00 → 15,06 tok/s (+88,2 %); no forma parte de este repositorio.

## Requisitos de hardware

- **Minimo declarado:** 24 GB de memoria unificada o VRAM, con margen para KV cache y sistema operativo.
- **Apple M5 Max (Metal):** RSS medido de 15,01 GB en modo independiente y 16,97 GB con DFlash-2 a `-c 4096`. Tasa de generacion de 13,80–14,90 tok/s con decodificacion especulativa.
- **NVIDIA GB10 (CUDA 13.0):** 64,89 tok/s con DFlash-2; tiempos de carga reportados de 3,02 s a 4,02 s.
- **GPU de consumo:** no hay datos del autor sobre RTX 40/50, pero un Q4_K de 15,7 GB que requiere 24 GB de memoria total queda fuera de GPUs de consumo de 12–16 GB; solo encaje posible en tarjetas de 24 GB o superiores (RTX 4090/5090) con margen limitado para KV cache.
- **Opciones de despliegue:** `llama-server` con los flags de DFlash-2 ya indicados y el script `run_desktopcoder_v4_5.sh` provisto en el repositorio. No se mencionan en la informacion disponible vLLM, TGI u Ollama.
- **Latencia y throughput:** los valores anteriores; el tiempo total para las 164 tareas de `openai/human-eval` fue de 1168,1 s en Metal y 292,4 s en GB10 CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en HumanEval (MIT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DesktopCoder-30B-v4.5 | ~27,85B (Q4_K 15,7 GB) | no disponible | 154/164 (93,90 %), 25.396 tokens | Apache 2.0 | GGUF en Hugging Face, recien publicado |
| Muse-Glimmer-1.5-30B-INT4-Q4_K | ~27,85B | no disponible | 149/164 (90,85 %), 43.161 tokens | Apache 2.0 (upstream) | GGUF upstream |
| DesktopCoder-30B-v4-Q4_K | ~27,85B | no disponible | no disponible en este repo | Apache 2.0 | Artefacto previo del mismo autor |
| Otros modelos abiertos de codigo de ~30B | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

La unica alternativa con comparacion directa en la informacion disponible es el modelo base; el autor no ofrece referencias frente a otros modelos abiertos de codigo.

## Limitaciones y advertencias

- **Publicacion muy reciente y sin traccion:** 0 descargas y 0 likes en el momento de la consulta; menos de 24 horas desde su creacion. No existe aun validacion externa independiente.
- **Benchmarks autoinformados:** las mediciones de 810 tareas provienen de un banco interno del autor, no publicado de forma independiente. Solo `openai/human-eval` corresponde a un benchmark publico, y el propio autor indica que no hay solapamiento con el entrenamiento.
- **Contexto no especificado:** el autor no declara la longitud maxima de contexto; las pruebas usan `-c 4096`. No es posible confirmar si el modelo soporta ventanas mas largas ni recomendarlas.
- **Idiomas no especificados:** no se indica cobertura multilingue, por lo que no se debe asumir rendimiento en castellano o en idiomas distintos del ingles.
- **Requisito de memoria elevado:** 24 GB minimo de VRAM o memria unificada excluye la mayoria de GPUs de consumo; el despliegue en equipos de sobremesa con GPU de 12–16 GB no es viable en Q4_K.
- **Dependencia del drafter DFlash-2:** la aceleracion de throughput solo se materializa si se usa el borrador upstream con los flags especificos de `llama-server`; sin el, el rendimiento cae a 8,09–13,13 tok/s segun plataforma.
- **Restricciones de licencia:** Apache 2.0 permite uso comercial; no obstante, el autor invoca construccion *clean room*, y el usuario debe verificar el cumplimiento de las obligaciones de atribucion (LICENSE y NOTICE) y del modelo base upstream.
- **Alucinacion y sesgos:** no se publican datos de evaluacion de sesgos ni tasas de alucinacion; se debe tratar como un modelo de codigo de uso acotado y validar sus salidas antes de llevarlas a produccion.
- **Ausencia de informacion sobre arquitectura interna:** el autor no detalla si el modelo base es transformer puro, MoE o hibrido; los metadatos hub solo indican el conteo de parametros totales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freesilicon/DesktopCoder-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF (referenciado en la model card)
- Benchmark `openai/human-eval`: https://huggingface.co/openai/human-eval (referenciado)
