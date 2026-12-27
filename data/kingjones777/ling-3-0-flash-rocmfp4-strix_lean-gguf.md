# kingjones777/Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF es una cuantizacion de 4 bits en formato GGUF del modelo inclusionAI/Ling-3.0-flash, publicada por el usuario kingjones777. El modelo se ha convertido a un tipo de tensor propio de AMD denominado ROCmFP4 (ftype 106, Q4_0_ROCMFP4_STRIX_LEAN), disenado para ejecutarse en GPUs AMD con arquitectura RDNA 3.5 (gfx1151, Ryzen AI Max+ 395 "Strix Halo") con 128 GB de memoria unificada. La arquitectura declarada en los metadatos es bailingmoe3, con 43 bloques, 938 tensores, contexto maximo de 262.144 tokens y un total de 127.486.405.600 parametros.

La relevancia de esta publicacion radica en que ofrece un paquete autocontenido (dos ficheros, 68,13 GB y 69,69 GB) para ejecutar un modelo MoE de ~127.000 millones de parametros en un equipo de sobremesa con GPU integrada AMD de gran capacidad de memoria unificada. El autor documenta medidas reales en Super Roc 0.20.0: 459,1 tok/s de prompt processing a 1k de contexto, 202,6 tok/s a 8k, y entre 39,79 y 45,19 tok/s de generacion segun la longitud de contexto. La licencia es MIT, tanto del modelo base como de esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (bailingmoe3), transformer, con cabecera MTP (nextn_predict_layers = 1, bloque 42) |
| Parametros totales | 127.486.405.600 (~127,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (metadatos GGUF); 131.072 cargados en las pruebas medidas |
| Tipos de cuantizacion | ROCmFP4 (4,25-4,5 bits por peso), Q8_0, Q5_K, Q6_K, FP32 en routers |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp / ggml), ftype 106 |

Desglose por fichero:

| Fichero | Cuantizacion | Bits por peso (media) | Tamano |
|---|---|---:|---:|
| `Ling-3.0-flash-I-ROCmFP4-STRIX_LEAN.gguf` | 4-bit ROCmFP4 | 4,28 | 68,13 GB |
| `Ling-3.0-flash-ROCmFP4-STRIX-MTP-Q4_0.gguf` | 4-bit ROCmFP4 + Q8_0 en expertos | 4,37 | 69,69 GB |

Tensores destacados verificados por el autor:

| Tensor (nombre exacto) | Tipo |
|---|---|
| `output.weight` | Q6_K (14), protegido |
| `token_embd.weight` | Q5_K (13) |
| Routers | FP32 |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Ling-3.0-flash, de arquitectura bailingmoe3 segun los metadatos del GGUF. El fichero contiene 43 bloques (blk.0 a blk.42), con `nextn_predict_layers = 1`, lo que implica una cabecera de prediccion multi-token (MTP) en el ultimo bloque que puede actuar como drafter para decodificacion especulativa. El numero total de tensores es 938 y el contexto nativo declarado en metadatos es de 262.144 tokens. Los metadatos indican `tie_word_embeddings = false`, es decir, `output.weight` es un tensor independiente de `token_embd.weight`, lo que permite cuantizar la cabeza de salida de forma diferenciada.

Esta publicacion no modifica los pesos del modelo base: es una recuantizacion a un formato de 4 bits especifico de AMD. ROCmFP4 usa 4,25 bits por peso con una escala por cada 32 pesos, o 4,5 bits por peso con dos escalas por cada 32 pesos. Los routers se mantienen en FP32 y la cabeza LM (`output.weight`) se fuerza a Q6_K mediante la opcion `--output-tensor-type`, verificada por nombre exacto de tensor; los embeddings de tokens (`token_embd.weight`) se fijan en Q5_K. El autor advierte que el ftype 106 por si solo no protege la cabeza LM: si se omite el flag al reconstruir el fichero se obtiene una cabeza en 4 bits y peor calidad con apariencia identica. No se dispone de informacion sobre volumen de datos de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en modo instruct.
- Razonamiento con modo "thinking" conmutable por peticion mediante `chat_template_kwargs.enable_thinking` (etiquetas think). En las pruebas medidas se lanzo con `--think off`.
- Generacion de codigo: el autor reporta 41,6 tok/s en generacion de codigo (media de dos prompts).
- Tool calling / function calling: el autor reporta 7/8 en tool calls requeridos y 7/8 en modo auto.
- Soporte de agentes y razonamiento multi-paso: encaje por la ventana de contexto de 131k-262k y el soporte de tool calling; el repo incluye ademas un build de investigacion Q6 AGENT (114) para mayor fidelidad.
- Decodificacion especulativa potencial mediante la cabecera MTP (bloque 42), aunque en las medidas publicadas el drafter estaba desactivado.
- Aprovechamiento de cache de prompt: el autor reporta 6.972 de 6.996 tokens de prompt en cache en el segundo turno.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo local en equipos Strix Halo: con 68,13 GB de fichero y 131k de contexto cargado, el modelo cabe completo en los 128 GB de memoria unificada de un Ryzen AI Max+ 395. El autor mide 41,6 tok/s generando codigo, suficiente para autocompletado y refactorizacion interactiva sin salida a la nube.
- Agentes con tool calling en local: el modelo obtiene 7/8 en tool calls requeridos y en modo automatico, y soporta ventanas de contexto largas que permiten mantener historiales de herramientas y resultados extensos en sesiones multi-paso.
- Procesamiento de documentos largos: con 131.072 tokens cargados y 262.144 de contexto nativo, permite resumir, consultar o extraer informacion de contratos, codigos completos o transcripciones extensas en una sola pasada.
- Backend de chat conversacional privado: servido mediante Super Roc (`superroc serve`), con endpoint compatible con OpenAI (`endpoints_compatible` en los tags) y 45,19 tok/s a 1k de contexto; adecuado para uso individual o en equipo pequeno sin datos fuera del puesto.
- Cache de prompt para conversaciones multi-turno: el autor reporta 6.972 de 6.996 tokens reutilizados en la cache al segundo turno, lo que reduce el coste de reenvio de historial en sesiones largas.
- Modo thinking conmutable para tareas de razonamiento: activando `enable_thinking` por peticion se puede usar el modo de razonamiento solo en consultas complejas y desactivarlo en las simples para ahorrar latencia.
- Evaluacion o pruebas experimentales de precision de cuantizacion: el repositorio ofrece tres builds (106 STRIX_LEAN, Research 106 y Research Q6 AGENT 114) a partir del mismo checkpoint alineado, lo que permite comparar fidelidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de inferencia medidas en Ryzen AI Max+ 395 con 128 GB, Super Roc 0.20.0 (release candidate), una peticion simultanea, fecha 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 203 s |
| Prompt tok/s (p1k) | 459,1 |
| Prompt tok/s (p8k) | 202,6 |
| Generacion tok/s (p1k) | 45,19 |
| Generacion tok/s (p8k) | 39,79 |
| Generacion de codigo tok/s | 41,6 (media de 2 prompts) |
| Tool calls (requerido / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (en cache / tokens de prompt) | 6.972 / 6.996 |
| Contexto cargado | 131.072 tokens |
| Drafter | desactivado |

Metadatos de integridad del fichero principal:

| Campo | Valor |
|---|---|
| Bytes | 68.136.565.408 |
| SHA-256 | `cbf2521b08a6dca0bddf386ae418436b87a0569fc23b380ee2abc83cf093abd4` |
| `general.file_type` | 106 |
| Arquitectura / tensores / ctx | bailingmoe3 / 938 / 262.144 |
| Bloques | 43, `nextn_predict_layers = 1` (MTP en blk.42) |

## Requisitos de hardware

- VRAM: no cabe en GPU consumer de 24 GB. El fichero principal ocupa 68,13 GB y el de MTP 69,69 GB; se necesita un dispositivo con al menos ~70 GB de memoria utilizable para carga completa en GPU.
- GPU objetivo: Ryzen AI Max+ 395 (gfx1151, Strix Halo) con 128 GB de memoria unificada. El autor indica que un build de previsualizacion funciona en RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas todavia para esas chips.
- Si la GPU tiene menos memoria que el modelo, algunos capas pueden quedarse en memoria del sistema a menor velocidad (offload parcial documentado por el autor).
- No se puede ejecutar en GPU NVIDIA ni en CPU en stock llama.cpp: los tipos de tensor `Q4_0_ROCMFP4_*` y `Q*_0_ROCMFPX*` no estan en el repositorio principal y requieren un build de llama.cpp compatible con ROCmFPX.
- Opciones de despliegue: motor Super Roc (servidor propio compatible con endpoints) e integracion con Lemonade mediante `lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`, `lemonade pull` y `lemonade chat`. No funciona en Ollama ni en LM Studio en version stock.
- Ejemplo de lanzamiento: `superroc serve --host 127.0.0.1 --port 8080 llm --model Ling-3.0-flash-ROCmFP4-STRIX-MTP-Q4_0-00001-of-00002.gguf --served-model-name ling-3.0-flash --context 131072 -t 0 --presence-penalty 0 --think off`.
- Latencia y rendimiento: carga 203 s, 459,1 tok/s de prompt a 1k, 202,6 tok/s a 8k; 45,19 tok/s de generacion a 1k y 39,79 tok/s a 8k (valores medidos en un solo hilo y una peticion a la vez).

## Comparativa con modelos similares

El modelo base pertenece a la familia inclusionAI/Ling-3.0-flash; no hay datos de otros modelos comparables en la informacion proporcionada. Se compara contra los otros builds del mismo autor y su modelo base no cuantizado:

| Modelo | Parametros | Contexto | Formato / bits | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-flash-ROCmFP4-STRIX_LEAN (106) | ~127,5 B | 262.144 | GGUF ROCmFP4, 4,28 bpw | MIT | Publico en Hugging Face (1.133 descargas, 2 likes) |
| Ling-3.0-flash-ROCmFP4-STRIX-MTP-Q4_0 | ~127,5 B | 262.144 | GGUF ROCmFP4 Q8_0 en expertos, 4,37 bpw | MIT | En el mismo repo |
| Research 106 (receta experimental del autor) | ~127,5 B | 262.144 | GGUF ROCmFP4, sin cabeza protegida | MIT | Mencionado por el autor; ficha no confirma enlace |
| Research Q6 AGENT (114) | ~127,5 B | 262.144 | GGUF ~8-bit, mayor tamano y menor velocidad | MIT | Mencionado por el autor; ficha no confirma enlace |
| inclusionAI/Ling-3.0-flash (base) | ~127,5 B | no disponible | pesos originales | MIT | Publico en Hugging Face |

Otros modelos comparables de la misma categoria (MoE ~100 B activables en local): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad muy restringida: los tipos de tensor ROCmFP4/ROCmFPX no existen en llama.cpp principal, por lo que este GGUF no carga en llama.cpp stock, Ollama ni LM Studio. Requiere un build con ROCmFPX o Super Roc.
- Dependencia de Super Roc (repo de kingjones30) y de un kernel y driver ROCm concretos para gfx1151; no hay soporte oficial de AMD ni de inclusionAI.
- Riesgo de perdida de calidad por cuantizacion agresiva a 4,25-4,5 bits por peso; el autor recomienda Q6 AGENT (114) para maxima fidelidad, a costa de mayor tamano y menor velocidad.
- La cabeza LM en Q6_K y los embeddings en Q5_K son protecciones puestas por el autor. Reconstruir el fichero sin `--output-tensor-type` deja la cabeza en 4 bits y degrada la calidad de forma silenciosa; el sha256 y `general.file_type = 106` no detectan ese fallo.
- Sesgos conocidos: no disponible. No se documenta alineacion ni filtrado de seguridad adicional en esta cuantizacion; hereda los del modelo base inclusionAI/Ling-3.0-flash.
- Riesgo de alucinacion: no documentado por el autor. Al ser un modelo instruct con tool calling, conviene validar llamadas a herramientas y salidas de codigo en produccion.
- Idiomas soportados: no disponible. La model card no declara cobertura multilingue.
- Tool calling imperfecto: 7/8 en llamadas requeridas y en modo automatico; conviene implementar reintentos y validacion de esquema.
- Rendimiento solo validado en Ryzen AI Max+ 395 con 128 GB; en otros chips AMD las cifras no estan publicadas y el autor pide reportes en el issue #4.
- Licencia MIT, permisiva para uso comercial, pero la cuantizacion no tiene verificacion independiente ni auditoria de seguridad.
- Tamanos de commit de 68,13 GB y 69,69 GB: el repositorio ocupa 137,8 GB, con problemas de descarga y disco en clientes con menos de ~150 GB libres.
- Fecha de creacion 2026-08-23 y actualizacion 2026-12-27; el modelo base puede evolucionar y este cuantizado queda fijado a un checkpoint anterior.

## Enlaces

- Hugging Face (repositorio de esta cuantizacion): https://huggingface.co/kingjones777/Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base en Hugging Face: https://huggingface.co/inclusionAI/Ling-3.0-flash
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Build de previsualizacion para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issue para reportes de GPU: https://github.com/kingjones30/superroc/issues/4
- ROCmFPX (formatos ROCm-FP4 y trabajo previo sobre llama.cpp): https://github.com/charlie12345/ROCmFPX
- Perfil del contribuidor Carlo Pasquale: https://github.com/charlie12345
- Perfil del contribuidor Donato Capitella: https://github.com/kyuz0
