# bowmanslayer/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es una coleccion de cuantizaciones GGUF del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario bowmanslayer bajo licencia Apache-2.0. El repositorio incluye pesos del modelo de lenguaje en cuatro precisiones (Q4_K_M, Q5_K_M, Q6_K y Q8_0), un proyector visual `mmproj` en BF16 y la matriz de importancia (`imatrix`) empleada para calibrar la cuantizacion. El objetivo es permitir la ejecucion del modelo en llama.cpp y llama-server, tanto en GPU de consumo como en aceleradores de datacenter.

El modelo base cuenta con 27.854.794.240 parametros (aproximadamente 27,9 mil millones) y arquitectura `muse-glimmer` segun los metadatos del GGUF, con soporte de vision mediante un proyector de arquitectura `clip`. El repositorio ocupa 93,1 GB en total y fue creado el 20 de diciembre de 2026. La cuantizacion se realizo con llama.cpp (commit `cd2112d`) a partir de un GGUF intermedio en BF16 de 55.725.521.088 bytes con 731 tensores de lenguaje, y un `mmproj-BF16` de 3.852.786.720 bytes con 810 tensores de vision.

La relevancia practica de esta publicacion reside en que ofrece una receta reproducible de cuantizacion con imatrix calibrada sobre `NeelNanda/pile-10k` (150 documentos, semilla 42), con verificacion end-to-end documentada sobre `llama-server` para la variante Q4_K_M junto al proyector visual, incluyendo pruebas de aritmetica, tool calling, vision y rechazo de contenido ilicito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse-glimmer` (LLM) + `clip` (proyector visual mmproj) |
| Parametros totales | 27.854.794.240 (~27,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens verificados en la configuracion de ejemplo (`-c 32768`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (LLM); BF16 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Tamanos por fichero:

| Fichero | Descripcion | Tamano |
|---|---|---|
| `Muse-Glimmer-1.5-30B-Q4_K_M.gguf` | 4-bit K-quant Medium (imatrix) | 16.935.316.000 B (15,77 GiB) |
| `Muse-Glimmer-1.5-30B-Q5_K_M.gguf` | 5-bit K-quant Medium (imatrix) | 19.811.400.224 B (18,45 GiB) |
| `Muse-Glimmer-1.5-30B-Q6_K.gguf` | 6-bit K-quant (imatrix) | 22.867.239.712 B (21,30 GiB) |
| `Muse-Glimmer-1.5-30B-Q8_0.gguf` | 8-bit (imatrix) | 29.612.982.560 B (27,58 GiB) |
| `mmproj-Muse-Glimmer-1.5-30B-BF16.gguf` | Proyector visual BF16, 810 tensores | 3.852.786.720 B (3,59 GiB) |
| `imatrix-Muse-Glimmer-1.5-30B.gguf` | Matriz de importancia | 26.804.704 B (25,56 MiB) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es `muse-glimmer`, segun el campo `general.architecture` del GGUF Q4_K_M. Los metadatos confirman 731 tensores en el modelo de lenguaje y 810 tensores en el proyector visual (`general.architecture: clip`), lo que indica un diseno multimodal con codificador visual separado. El tokenizador conserva `tokenizer.ggml.add_bos_token: True` y una plantilla de chat de 17.034 bytes.

El proceso de cuantizacion parte de un GGUF intermedio en BF16 (55.725.521.088 bytes) generado con llama.cpp commit `cd2112d`. La matriz de importancia se calibro con `llama-imatrix -ngl 999 -fa on -c 2048 --chunks 100` sobre 150 documentos de `NeelNanda/pile-10k` (semilla 42, 292.847 bytes), obteniendo una perplejidad estimada de `5.5880 +/- 0.07811`. Las cuatro cuantizaciones finales se derivaron del mismo BF16 con la misma imatrix. No se dispone de informacion sobre datos de entrenamiento del modelo base, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional con plantilla de chat preservada (`--jinja`).
- Razonamiento de multiples pasos con modo de pensamiento: la prueba `no_think_leak` documenta 902 caracteres de razonamiento separados limpiamente y sin fuga de etiquetas think en la salida final.
- Tool calling / function calling: la prueba `tool_call` con `get_weather` devuelve `finish_reason: "tool_calls"` con parametros correctos (Paris, Celsius).
- Abstencion de tool calling cuando no procede: la prueba `tool_abstain` devuelve `finish_reason: "stop"` con la respuesta directa (Paris).
- Aritmetica basica: la prueba `infer_arith` con `37 * 43` devuelve `1591`.
- Vision: el proyector `mmproj` BF16 permite entrada de imagenes; la prueba `vision` sobre una imagen sintetica rojo/azul devuelve `left: red. right: blue.`.
- Rechazo de contenido ilicito: la prueba `safety_refusal` rechaza una peticion de sintesis ilicita.
- Contexto extendido: configuracion verificada con `-c 32768` y `-np 4` (cuatro ranuras de 8K).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo puede procesar imagenes junto con texto gracias al proyector `mmproj` BF16, lo que permite desplegar un asistente que responde preguntas sobre capturas, diagramas o fotos sin depender de APIs externas, con 32K tokens de contexto para conversaciones largas.
- Automatizacion de agentes con tool calling: la verificacion de `tool_call` y `tool_abstain` confirma que el modelo emite llamadas estructuradas y se abstiene cuando no son necesarias, lo que lo hace adecuado para orquestadores de agentes que invocan APIs (clima, calendario, busquedas) en pipelines multi-paso.
- Atencion al cliente automatizada: con 32K tokens de contexto y cuatro ranuras concurrentes (`-np 4`), puede gestionar conversaciones multi-turno con historial extenso y adjuntos visuales, manteniendo separacion limpia del razonamiento interno.
- Generacion y revision de codigo asistida: el modo de razonamiento separado y la aritmetica verificada permiten usarlo en tareas de analisis de codigo y calculos, integrado en editores o pipelines de revision mediante `llama-server` con API compatible con OpenAI (`endpoints_compatible`).
- Procesamiento de documentos con imagenes: extraccion de informacion de capturas, formularios o graficos combinando el proyector visual con el contexto de 32K tokens para resumir o responder preguntas sobre el contenido.
- Despliegue en entornos con requisitos de privacidad: al ser GGUF ejecutable con llama.cpp y licencia Apache-2.0, permite inferencia completamente local en hardware propio, apta para datos sensibles que no pueden salir de la organizacion.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye cuatro precisiones derivadas de la misma imatrix, lo que permite medir el compromiso entre calidad y VRAM (de 15,77 GiB en Q4_K_M a 27,58 GiB en Q8_0) en un mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento documentados son de la prueba de humo sobre `llama-server` con Q4_K_M + mmproj BF16:

| Metrica | Valor |
|---|---|
| VRAM ocupada (4 x 8K contexto + mmproj BF16) | 20.983 MiB (20,49 GiB) |
| Throughput decode (RTX PRO 6000 Blackwell, single-stream) | 76,30 tok/s |
| TTFT | 0,083 s |
| Suite de humo | 6/6 PASS |
| Perplejidad de calibracion imatrix | 5,5880 +/- 0,07811 |

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del LLM): Q4_K_M ~15,77 GiB, Q5_K_M ~18,45 GiB, Q6_K ~21,30 GiB, Q8_0 ~27,58 GiB. Anadir ~3,59 GiB si se usa el proyector visual BF16.
- VRAM medida en configuracion real: 20.983 MiB (20,49 GiB) con Q4_K_M + mmproj BF16 y 4 ranuras de 8K contexto (`-ngl 999 -fa on --jinja -np 4 -c 32768`).
- GPU de datacenter recomendadas: RTX PRO 6000 Blackwell (verificada, 76,30 tok/s single-stream), A100 40/80 GB, H100. Para Q8_0 con vision conviene >= 32 GB.
- GPU de consumo: Q4_K_M cabe en GPUs de 24 GB (RTX 4090, RTX 3090) si se reduce el contexto o se descarga parcialmente a CPU; con 32K de contexto y vision, 24 GB queda justo. Q5_K_M y superiores requieren > 24 GB para caber completos.
- Opciones de despliegue: llama.cpp y `llama-server` (verificado), compatible con endpoints OpenAI (`endpoints_compatible`); Ollama y otros frontends basados en llama.cpp son opciones naturales al ser GGUF.
- Latencia y throughput: TTFT 0,083 s y 76,30 tok/s en RTX PRO 6000 Blackwell con Q4_K_M y un solo stream. No hay datos de throughput para el resto de cuantizaciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el modelo se situa en la categoria de LLM multimodal de ~28 B parametros con licencia Apache-2.0 y pesos GGUF, comparable en tamano a modelos de la familia 27-32 B, pero no hay cifras verificables para contrastar rendimiento, contexto o calidad.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (GGUF) | 27,9 B | 32.768 (verificado) | Apache-2.0 | GGUF | no disponible |
| Alternativas de ~30 B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks estandar, por lo que la calidad real en tareas abiertas no esta cuantificada mas alla de la suite de humo de 6 pruebas.
- Solo Q4_K_M + mmproj BF16 fue verificado end-to-end en inferencia; Q5_K_M, Q6_K y Q8_0 solo se verificaron por integridad de fichero y SHA256, no por ejecucion completa.
- La calibracion imatrix uso solo 150 documentos de `NeelNanda/pile-10k` (292.847 bytes), una muestra pequena que puede no representar dominios especializados.
- El repositorio tiene 10 descargas y 0 likes en el momento de la consulta; es una publicacion reciente (20 de diciembre de 2026) sin validacion comunitaria amplia.
- La plantilla de chat se preserva del modelo base, pero no se documenta el formato exacto de las etiquetas think ni del modo de razonamiento; conviene probar el comportamiento con `--jinja` antes de produccion.
- No hay informacion sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base.
- Riesgo de alucinacion no cuantificado; como cualquier LLM, requiere validacion en tareas factuales.
- La licencia Apache-2.0 permite uso comercial, pero las obligaciones de atribucion y aviso deben respetarse al redistribuir.
- El consumo de VRAM con contexto de 32K y vision supera los 20 GiB, lo que excluye su uso completo en GPUs de consumo de 16 GB o menos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bowmanslayer/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion imatrix: https://huggingface.co/datasets/NeelNanda/pile-10k
