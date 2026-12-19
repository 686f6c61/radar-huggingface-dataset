# jam/Qwen4-35B-A3B-abliterated-mobile-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-mobile-GGUF es una build experimental derivada de Qwen4-35B-A3B (un modelo de mezcla de expertos de Qwen) publicada por el usuario jam. Se trata de una version "abliterated" —es decir, con el comportamiento de rechazo eliminado aguas arriba— que ha sido podada, destilada y reentrenada con precision mixta para ejecutarse en CPU unicamente sobre un telefono Android de gama alta de 2025 con 16 GB de RAM. El artefacto resultante ocupa 12,5 GB en disco y se distribuye en formato GGUF con una arquitectura personalizada (`qwen4exp`) de 36 bloques y 224 expertos por bloque, de los cuales se activan 4 por token.

El modelo no es un lanzamiento oficial de Qwen, sino un artefacto de investigacion: requiere un motor parcheado (BigMoeOnEdge en el commit `49c9a72` con tres parches aplicados), no funciona con llama.cpp estandar y sacrifica calidad medible frente al modelo original. Su relevancia reside en demostrar que un MoE de ~35B parametros puede ejecutarse en hardware movil mediante carga selectiva de expertos, tablas de embeddings n-gram con cuantizacion de 1 bit y una cabeza MTP opcional para decodificacion especulativa.

Los metadatos del Hub indican 48.286.364.032 parametros de pesos completos, aunque el nombre comercial hace referencia a 35B-A3B (35B totales, 3B activos). El repositorio ocupa 13,4 GB e incluye dos particiones del modelo principal y una cabeza MTP separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con mixers recurrentes y capa de embeddings n-gram; arquitectura GGUF `qwen4exp`, 36 bloques, 224 expertos por bloque, 4 activos por token, 797 tensores |
| Parametros totales | 48.286.364.032 (metadatos del Hub); el nombre indica 35B-A3B |
| Parametros activos | 4 de 224 expertos por bloque (aproximadamente 3B activos segun el nombre del modelo) |
| Longitud de contexto | 4096 tokens (configuracion de ejecucion documentada con `-c 4096`) |
| Tipos de cuantizacion | Precision mixta; capa de salida en 4 bits (150.276 filas); tabla n-gram a 1 bit por valor (160.003.584 filas x 128 valores); expertos entre 0,68 y 1,35 MB segun el ancho de bits del bloque |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dividido en dos partes (`mild-00001-of-00002.gguf`, `mild-00002-of-00002.gguf`) mas cabeza MTP opcional (`mild-mtp-head.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B y ha sido procesado en tres etapas segun los tags del repositorio: destilacion, poda y reentrenamiento con precision mixta. La arquitectura es un transformer MoE con 36 bloques y 224 expertos por bloque, donde cada token enruta a 4 expertos. Ademas de los expertos enrutados, incorpora pesos de hiper-conexion, expertos compartidos, routers y proyecciones de una capa n-gram que se almacena en un archivo separado con cuantizacion de 1 bit (2,88 GB para 160 millones de filas de 128 valores). El modelo base fue sometido a un proceso de abliteration (eliminacion del comportamiento de rechazo) antes de esta build, propiedad que se conserva.

El desglose de bytes leidos por token es revelador: de los 12,5 GB en disco, cada token toca aproximadamente 1,53 GB, de los cuales 1.388 MB corresponden a pesos siempre leidos (attention y mixers recurrentes: 838,4 MB; capa de salida: 173,1 MB; hiper-conexiones: 167,4 MB; expertos compartidos: 120,6 MB; routers: 66,1 MB; proyecciones n-gram: 22,4 MB) y solo 141,6 MB de media a expertos enrutados. Esto implica que reducir expertos por token de 8 a 4 apenas ahorra 142 MB por token, mientras que la parte siempre leida es diez veces mayor. El modelo incluye una cabeza de prediccion multi-token (MTP) opcional extraida del modelo original como draft head para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen4-35B-A3B, aunque degradadas por la poda y cuantizacion agresiva).
- Modo de pensamiento (thinking) disponible mediante `chat_template_kwargs: {"enable_thinking": true}`, aunque el autor advierte que no fue medido.
- Decodificacion especulativa opcional mediante la cabeza MTP separada (`--mtp --mtp-head models/mild-mtp-head.gguf --draft 1`).
- Ejecucion en CPU sin GPU sobre hardware movil (Android de gama alta con 16 GB de RAM) y en portatil (verificado en Apple M3 de 24 GB, solo CPU).
- Servidor compatible con la API OpenAI chat-completions a traves de `bmoe-server`.
- Comportamiento sin rechazos (abliterated) heredado del modelo base.
- Capacidad multilingue limitada a ingles y chino.

## Casos de uso

- Investigacion sobre inferencia MoE en dispositivos moviles: el modelo sirve como banco de pruebas para estudiar tecnicas de carga selectiva de expertos, cuantizacion mixta y tablas n-gram de 1 bit en hardware con RAM limitada. Es adecuado porque el autor documenta el desglose exacto de bytes leidos por token y las opciones del motor.
- Experimentos de decodificacion especulativa con cabeza MTP: la cabeza separada permite medir el impacto de `--draft 1` en latencia y throughput sobre CPU, comparando con y sin draft head.
- Evaluacion de trade-offs de poda y destilacion: al comparar el modelo contra Qwen4-35B-A3B original y las builds intermedias de SC117, se puede cuantificar la perdida de calidad frente a la reduccion de tamano.
- Prototipado de asistentes conversacionales offline en Android: con 4096 tokens de contexto y API compatible con OpenAI, se puede integrar en una app movil que no dependa de la nube, aceptando la lentitud documentada.
- Estudio de abliteration y sus efectos: el modelo permite analizar como la eliminacion del rechazo interactua con la cuantizacion agresiva y la poda, y si el comportamiento sin filtros se mantiene tras el reentrenamiento.
- Servidor local en portatil para pruebas de integracion: en un Apple M3 de 24 GB con CPU unicamente, el servidor `bmoe-server` expone una API OpenAI que permite probar pipelines de agentes o herramientas antes de desplegar en hardware mayor.
- Analisis de arquitecturas hibridas con mixers recurrentes y capa n-gram: el modelo es un caso practico de diseno que combina attention, mixers recurrentes y una tabla de embeddings n-gram cuantizada a 1 bit, util para investigacion arquitectonica.

## Benchmarks y rendimiento

El autor menciona que "quality and laptop speed are measured below" y que "all exam scores below were taken with it on" (refiriendose a `--expert-substitute 0.1`), pero los datos concretos de benchmarks no aparecen en la informacion proporcionada. Tampoco se publican cifras de velocidad en telefono ("we ran it on the phone but do not publish phone speed figures").

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el modelo ocupa 12,5 GB en disco (13,4 GB el repositorio completo). Cada token lee aproximadamente 1,53 GB, de los cuales 1.388 MB son pesos siempre leidos. La configuracion documentada usa `--cache-mb 1950` con `BMOE_UNPACK_EXPERTS=1`, lo que implica al menos ~2 GB de cache mas los pesos siempre leidos en RAM.
- Hardware objetivo: telefono Android de gama alta de 2025 con 16 GB de RAM, ejecucion CPU-only.
- Hardware verificado: Apple M3 con 24 GB, solo CPU (build y ejecucion comprobados el 2026-12-19 desde un clon limpio).
- GPU: no se documenta uso de GPU; el build de referencia usa `-DGGML_METAL=OFF` y `--devices cpu --prefill-device cpu`. No hay datos de soporte CUDA.
- Opciones de despliegue: exclusivamente BigMoeOnEdge en el commit `49c9a72` con tres parches (`BigMoeOnEdge-49c9a72.patch`, `BigMoeOnEdge-third_party-llama.cpp-135fff3.patch`, `BigMoeOnEdge-third_party-llama.cpp-135fff3-local-gemm.patch`). No funciona en llama.cpp estandar ("loading in stock llama.cpp was not tested and is not expected to work"). No hay soporte documentado para vLLM, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de velocidad en telefono. El autor afirma que "it is slow on a phone" y que la velocidad en portatil se mide en la model card, pero los numeros no estan en la informacion proporcionada.
- Parametros de ejecucion documentados: `--threads 4`, `--moe-stream`, `--overlap`, `--cache-mb 1950`, `--dense-weights anon`, `--dense-mapped 'token_embd.weight;per_layer_token_embd.weight'`, `-c 4096`, `--ubatch 512`, `--n-expert-used 4`, `--expert-substitute 0.1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-mobile-GGUF (este) | 48,3B totales / ~3B activos (4 de 224 expertos) | 4096 | Apache 2.0 | GGUF, motor BigMoeOnEdge parcheado | Poda, destilacion y cuantizacion mixta para movil |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | no disponible | Hugging Face | Modelo original sin abliteration ni poda |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | GGUF | Build abliterated intermedia, sin poda movil |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | no disponible | no disponible | no disponible | GGUF | Build abliterated intermedia, sin poda movil |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion, no un modelo listo para produccion: requiere un motor parcheado y no funciona en llama.cpp estandar.
- Sacrifica calidad medible frente al modelo original Qwen4-35B-A3B ("it gives up measurable quality against the model it was made from").
- Es lento en telefono; el autor no publica cifras de velocidad movil.
- La opcion `--expert-substitute 0.1` es lossy (prefiere expertos ya en cache), por lo que todas las mediciones la incluyen y el rendimiento real puede variar con otros ajustes.
- El comportamiento con thinking activado no fue medido.
- Solo soporta ingles y chino.
- El modelo es abliterated: el comportamiento de rechazo fue eliminado, lo que implica riesgos de generar contenido inapropiado o danino. El autor remite a la seccion "Responsible use" de la model card.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las builds intermedias pueden tener condiciones adicionales no detalladas en la informacion disponible.
- La capa de salida esta recortada, lo que exige el cambio de loader incluido en los parches.
- El build para Android no se repitio para esta release; solo se verifico en Apple M3.
- El contexto maximo documentado es de 4096 tokens, limitado para tareas que requieran ventanas largas.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jam/Qwen4-35B-A3B-abliterated-mobile-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build intermedia GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Build intermedia UD: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Motor BigMoeOnEdge: https://github.com/Helldez/BigMoeOnEdge (commit `49c9a72`)
- Instrucciones de build: `patches/BUILD.md` dentro del repositorio de Hugging Face
