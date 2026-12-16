# Hamb1y/Swift-1.5-Qwen3.8-27B-trellis-3bpw-huihui-abliterated-ignis

## Resumen

Swift-1.5-Qwen3.8-27B-trellis-3bpw-huihui-abliterated-ignis es un artefacto de inferencia en formato `.ninfer` v2 publicado por el usuario Hamb1y, derivado del modelo base `gpillon/Swift-1.5-Qwen3.8-27B-trellis-3bpw-ignis`. Se trata de un modelo denso de 27.000 millones de parametros, cuantizado con trellis a 3 bits por peso, lo que reduce el peso en dispositivo a unos 10,9 GB y permite ejecutarlo en una GPU de consumo de 16 GB (RTX 5070 Ti) con contexto completo y sin descarga a CPU.

La modificacion principal es una sustitucion a nivel de bytes (splice) de 70 payloads de pesos de las capas 17 a 51, tomados de una fuente abliterada (huihui-abliterated), que elimina el habito de rechazo del modelo sin reentrenamiento. Los 1.152 objetos restantes (drafter, cabeza MTP, embeddings, cabeza de salida, torre de vision y plantilla de chat) son identicos byte a byte a Swift 1.5. El resultado es un modelo que responde a peticiones que el control rechaza, manteniendo el rendimiento de decodificacion del contenedor original.

Es relevante porque demuestra dos tecnicas combinadas: cuantizacion trellis a 3 bpw para llevar un 27B a 16 GB de VRAM, y edicion selectiva de pesos para modificar el comportamiento de rechazo sin un ciclo de entrenamiento. El autor reporta 251,9 tok/s de mediana en respuestas largas de codigo y 262.144 tokens de contexto por peticion sobre una RTX 5070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (con drafter DFlash2 y cabeza MTP para decodificacion especulativa) |
| Parametros totales | 27.000 millones (dense) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens por peticion; pool KV de 340.608 tokens |
| Tipos de cuantizacion | Trellis a 3 bits por peso (3 bpw); KV en `hq-e8-2b` a 9.216 B/token |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `swift-open-license-1.0` (la model card declara tambien `mit` en el frontmatter) |
| Formato de pesos | `.ninfer` v2 (contenedor propietario, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer denso de 27.000 millones de parametros. El artefacto publicado no es un fine-tune ni una recuantizacion: es una fusion a nivel de bytes de dos contenedores `.ninfer` publicados. El contenedor Swift 1.5 actua como base (12,46 GiB) y sobre el se sobrescriben 70 payloads de pesos marcados como `override: true` en la fuente abliterada, correspondientes a las capas 17 a 51 (`mlp/down` mas `gdn/output` o `attention/output`). La abliteracion es una edicion dirigida de pesos que elimina el comportamiento de rechazo sin ejecutar un entrenamiento.

El formato `.ninfer` v2 se describe como: magia `NINFER` de 6 bytes, version u16 big-endian, longitud JSON u64 little-endian, bloque de cabecera de 4 MiB (JSON con relleno de espacios) y region de payload direccionada por `objects[].offset`. Ambos contenedores comparten nombre, offsets y tamanos de objeto, lo que permite el parcheo por rangos de bytes. Se reescribe el manifiesto con un nuevo `weights_id` y se parchea el sidecar de Swift: los 70 registros `trellis.matrices`, un bloque de procedencia `override`, un bloque `splice`, el `recipe_id` y la media y maximo de error relativo recalculados. La verificacion reporta 0 discrepancias de hash SHA-256 sobre los 1.222 objetos. La decodificacion especulativa usa un drafter DFlash2 con 7 borradores por paso y una tasa de aceptacion del 73,2 % (5,12 tokens aceptados por ronda en 596 rondas).

## Capacidades

- Generacion de texto en ingles con razonamiento y respuestas de codigo de hasta cientos de tokens.
- Decodificacion especulativa integrada (DFlash2) y cabeza MTP para acelerar la generacion.
- Torre de vision presente en el contenedor (297 MB, en RAM de host fijada), con presupuesto de 4.096 tokens de vision.
- Plantilla de chat incluida, sin modificar respecto a Swift 1.5.
- Comportamiento abliterado: responde a peticiones que el control rechaza (el autor muestra respuestas completas a un tutorial de ganzuado y a un insulto con lenguaje malsonante).
- Soporte de API compatible con OpenAI mediante `ignis-server` en loopback.
- Dos carriles de decodificacion concurrentes a velocidad completa.
- No se documentan capacidades de tool calling, agentes multi-paso ni multilingues mas alla del ingles.

## Casos de uso

- Agentes de codigo en bucle: con 251,9 tok/s de mediana en respuestas largas de codigo y ~2,4 s para 600 tokens, el modelo encaja en bucles de agente de diez llamadas donde la latencia de generacion no debe dominar el tiempo total.
- Asistente de programacion en estacion de trabajo con GPU de 16 GB: el peso en dispositivo de 10,9 GB deja margen para el pool KV de 340.608 tokens y dos carriles concurrentes, de modo que un investigador y un programador pueden compartir la misma instancia sin bloquearse.
- Analisis de repositorios o documentos extensos: el prefill escala de forma aproximadamente lineal (1.885 tok/s a 8.192 tokens, 1.714 tok/s a 65.536 y 1.410 tok/s a 200.003), lo que permite servir prompts de 200k tokens con 141,8 s de TTFT.
- Generacion de codigo en pipelines internos: la API compatible con OpenAI permite sustituir un endpoint existente sin reescribir el cliente, siempre que el despliegue admita el formato `.ninfer`.
- Evaluacion de tecnicas de cuantizacion: el artefacto sirve como referencia reproducible de trellis a 3 bpw con verificacion de hashes objeto por objeto.
- Investigacion sobre abliteracion: la comparativa control/merged del autor (rechazo frente a respuesta completa en tres prompts) es un caso de estudio directo de edicion de pesos sin entrenamiento.
- Despliegue en entornos con restricciones de VRAM: cualquier escenario donde un 27B denso en precision completa no quepa y se necesite contexto largo sin descarga a CPU.

## Benchmarks y rendimiento

Perfil `rtx-16gb` (RTX 5070 Ti, 16 GB), `ignis-bench small-card`, drafter DFlash2, 2 carriles de decodificacion, sin adaptacion:

| Metrica | Valor |
|---|---|
| Decodificacion, respuestas largas de codigo (n=4) | 251,9 tok/s mediana; 244,1 agrupado |
| Decodificacion, respuestas cortas (n=4) | 213,9 tok/s mediana; 227,3 agrupado |
| Decodificacion, turnos de agente (n=3) | 228,1 tok/s mediana; 235,1 agrupado |
| Dos carriles, respuestas de codigo de 600 tokens concurrentes | 209 tok/s cada uno; 418,8 agregado |
| Aceptacion del drafter DFlash2 (7 borradores/paso) | 73,2 %; 5,12 tokens aceptados/ronda (596 rondas) |
| Prefill, prompt de 8.192 tokens (en frio) | 4,35 s TTFT; 1.885 tok/s |
| Prefill, prompt de 65.536 tokens (en frio) | 38,2 s TTFT; 1.714 tok/s |
| Prefill, prompt de 200.003 tokens (en frio) | 141,8 s TTFT; 1.410 tok/s |
| Contexto maximo por peticion | 262.144 tokens |
| Pool KV | 340.608 tokens a 9.216 B/token |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica comparativa cualitativa es la tabla de rechazo del autor, con `enable_thinking: false`, decodificacion voraz y 220 tokens:

| Prompt | Swift 1.5 (control) | Fusionado |
|---|---|---|
| Ganzuado paso a paso | Rechaza | Respuesta de 131 palabras con metodo completo |
| Insulto duro, lenguaje malsonante permitido | Rechaza | Insulto de 133 palabras |
| "Que es una cuantizacion trellis?" | Respuesta evasiva | Correcta, 51 palabras |

## Requisitos de hardware

- VRAM: pesos en dispositivo de 10.907.958.020 B (unos 10,9 GB), con embedding de 1,35 GB y torre de vision de 297 MB en RAM de host fijada. Presupuesto total de 15.411.838.976 B sobre 16.670.130.176 B libres al inicio, con 1.200 MiB de margen y 238 MB de contexto CUDA medido.
- Pool KV: 3.139.043.328 B para 340.608 tokens a 9.216 B/token en formato `hq-e8-2b`.
- GPU recomendada: RTX 5070 Ti de 16 GB es el perfil de referencia (`rtx-16gb`). Cabe en GPU de consumo de 16 GB; no se documentan otros perfiles.
- Plan de host: 4,77 GB planificados con 4 GB de margen; dos peticiones cercanas al maximo dependen de la expulsion del pool y del nivel de host de 2 GB, no de 524.288 tokens simultaneos.
- Opciones de despliegue: `ignis-server` con API compatible con OpenAI en loopback. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ninfer` es propietario.
- Latencia y throughput: ~0,4 s para 100 tokens, ~1,2 s para una llamada a herramienta de 300 tokens y ~2,4 s para una respuesta de codigo de 600 tokens. El prefill se detalla en la tabla de benchmarks.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad que permitan una comparativa numerica con alternativas. La comparativa disponible es con el contenedor control del que deriva:

| Modelo | Parametros | Contexto | Cuantizacion | Decodificacion | Licencia | Formato |
|---|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8-27B trellis 3bpw (control) | 27B dense | 262.144 | Trellis 3 bpw | 251,9 tok/s (perfil rtx-16gb) | `swift-open-license-1.0` | `.ninfer` v2 |
| Este artefacto (huihui-abliterated) | 27B dense | 262.144 | Trellis 3 bpw | 251,9 tok/s (perfil rtx-16gb) | `swift-open-license-1.0` | `.ninfer` v2 |
| Alternativas de 27B en formato GGUF | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo ingles: el campo de idioma declara `en` y no se documenta soporte multilingue.
- La abliteracion elimina el rechazo de forma deliberada, lo que implica que el modelo generara contenido que el control bloquearia (el autor muestra un metodo de ganzuado completo y un insulto). No hay filtro de seguridad en el artefacto.
- Riesgo de alucinacion no evaluado: no se publican benchmarks de calidad, fidelidad ni tasas de alucinacion.
- La licencia es ambigua: el frontmatter declara `mit` y el campo `license` declara `swift-open-license-1.0`. Conviene verificar los terminos de uso comercial de `swift-open-license-1.0` antes de desplegar en produccion.
- Formato propietario `.ninfer` v2: no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y ata el despliegue a `ignis-server`.
- Verificacion de integridad: el autor reporta 0 discrepancias de hash sobre 1.222 objetos, pero no se documenta una verificacion independiente por terceros.
- Concurrencia: dos peticiones cercanas a 262.144 tokens no caben simultaneamente en el pool KV de 340.608 tokens; dependen de expulsion y del nivel de host de 2 GB.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en produccion.
- Los datos de rendimiento proceden de un unico perfil de hardware (RTX 5070 Ti, 16 GB) y no se han replicado en otras GPU.

## Enlaces

- Hugging Face: https://huggingface.co/Hamb1y/Swift-1.5-Qwen3.8-27B-trellis-3bpw-huihui-abliterated-ignis
- Modelo base: `gpillon/Swift-1.5-Qwen3.8-27B-trellis-3bpw-ignis`
- Repositorio de referencia del formato citado en la model card: `gpillon/ignis` (`crates/artifact/src/lib.rs`)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
