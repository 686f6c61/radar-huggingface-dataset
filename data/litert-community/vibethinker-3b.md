# litert-community/VibeThinker-3B

## Resumen

VibeThinker-3B en formato LiteRT-LM es la conversion del modelo denso de 3.000 millones de parametros WeiboAI/VibeThinker-3B al formato `.litertlm` de Google, pensado para inferencia on-device con el runtime LiteRT-LM (el motor que hay detras de los modelos oficiales `litert-community/*`). El modelo base es un `Qwen2ForCausalLM` de 36 capas especializado en matematicas y razonamiento, que resuelve problemas mediante una cadena de pensamiento inline y devuelve la respuesta final en un bloque `\boxed{}`.

La relevancia de esta ficha es que demuestra que un modelo de razonamiento de 3B puede ejecutarse en movil y en portatiles con GPU integrada: el paquete `model.litertlm` ocupa unos 2,06 GB gracias a una cuantizacion int4 por bloques de 32 con embeddings en INT8, y se ha medido a 25,2 tok/s de decodificacion en un Galaxy S26, 7,6 tok/s en un Pixel 8a y 125,6 tok/s en un Mac Studio M4 Max. El modelo se distribuye con licencia MIT y tambien esta disponible como demo web ejecutable en el navegador con WebGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (`Qwen2ForCausalLM`), 36 capas |
| Parametros totales | 3B (modelo base WeiboAI/VibeThinker-3B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 (cache KV) |
| Tipos de cuantizacion | int4 simetrico por bloques de 32 con OCTAV (optimal clipping); embeddings INT8 en seccion externalizada; computo entero |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `model.litertlm` (LiteRT-LM); el modelo base en Hugging Face esta en formato safetensors |
| Tamano del paquete | 2.059.236.272 bytes (~2,06 GB) |
| Repo en Hugging Face | 14,4 GB |
| Runtime | LiteRT-LM (antes TensorFlow Lite) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de arquitectura Qwen2 con 36 capas, sin mezcla de expertos. Al ser una arquitectura Qwen2 estandar, la conversion a LiteRT-LM reutiliza directamente el conversor y el runtime existentes sin modificaciones estructurales del grafo. La cuantizacion aplicada en el paquete `.litertlm` es int4 simetrico con bloques de 32 y clipping optimo OCTAV, con los embeddings en INT8 en una seccion externalizada y computo en precision entera.

La version del 6 de octubre de 2026 reescribio el grafo de GPU de `model.litertlm`: las dos escrituras `DYNAMIC_UPDATE_SLICE` de la cache KV por capa se fusionaron en un `STABLEHLO_COMPOSITE` `odml.cache_update`, los productos de atencion `BATCH_MATMUL(adjY)` pasaron a `odml.runtime_bmm` y se anadio una entrada de firma `param_tensor` INT32[1,1,1,7] que el runtime rellena con inicio y fin. Tambien se anadio una firma de prefill de 16 tokens (`prefill_16`) que comparte todos los buffers de pesos con `prefill_128`. El resto de secciones del bundle y la region de pesos del grafo son identicas byte a byte a la version anterior.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base se entreno con RLHF o DPO.

## Capacidades

- Generacion de texto con razonamiento paso a paso mediante cadena de pensamiento inline y respuesta final en `\boxed{}`.
- Razonamiento matematico y problemas de enunciado (aritmetica, problemas verbales).
- Razonamiento multi-paso: el modelo necesita espacio para pensar y se recomienda `max_tokens` >= 2048.
- Soporte de chat con plantilla de conversacion (actualizada para aceptar la forma de content-parts de la version 0.18).
- Ejecucion on-device en Android (GPU con delegacion completa de operadores), macOS (WebGPU sobre Metal y CPU con XNNPACK) y navegador via WebGPU.
- Capacidades multilingues: no disponible (no se especifican idiomas soportados).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking explicito: no disponible; el razonamiento se emite como texto inline.

## Casos de uso

- Tutoria de matematicas en movil: el modelo puede resolver problemas de aritmetica y enunciados paso a paso en un telefono Android con GPU, mostrando la cadena de razonamiento al estudiante. Es adecuado porque el paquete ocupa ~2 GB y se ejecuta a 25,2 tok/s en un Galaxy S26 con todos los operadores delegados.
- Asistente offline en el navegador: la demo web de LiteRT-LM carga `model.litertlm` (~2,06 GB) y lo ejecuta con WebGPU, lo que permite ofrecer un asistente de razonamiento sin backend ni coste de servidor.
- Verificacion de calculos en aplicaciones de escritorio: en un Mac Studio M4 Max el modelo alcanza 125,6 tok/s de decodificacion y 1459 tok/s de prefill, suficiente para comprobar expresiones y problemas en herramientas locales con latencia interactiva (TTFT de 35 ms con prefill de 16 tokens).
- Prototipado de agentes de razonamiento en edge: con contexto de 4096 tokens y cadena de pensamiento, sirve para experimentar con pipelines multi-paso en dispositivos sin conexion a la nube.
- Evaluacion de cuantizacion int4 en produccion: el paquete sirve como referencia para medir el impacto de int4 con bloques de 32 y OCTAV frente al modelo base, con comparativas publicadas de respuestas identicas byte a byte entre versiones del grafo.
- Generacion de explicaciones educativas en Raspberry Pi 5 o dispositivos de bajo consumo: el runtime LiteRT-LM con XNNPACK permite desplegar el modelo en hardware sin GPU dedicada, aunque con throughput reducido.

## Benchmarks y rendimiento

Datos medidos por el autor del paquete en el archivo nuevo (6 de octubre de 2026), con activaciones fp16 y `max_tokens` 2048 cuando se indica:

| Prueba | Resultado |
|---|---|
| GSM8K, 30 preguntas, greedy, max tokens 2048 (Mac M4 Max, GPU) | 30/30 |
| 8 preguntas de control, respuestas finales correctas (Mac M4 Max, GPU) | 8/8 |
| Prefill 256 tokens (Mac M4 Max, GPU) | 1459 tok/s |
| Decode 256 tokens (Mac M4 Max, GPU) | 125,6 tok/s |
| TTFT con prefill de 16 tokens (Mac M4 Max, GPU) | 0,035 s |
| Galaxy S26, LiteRT-LM prebuilt-adac974b, GPU | decode 25,2 tok/s, prefill 388 tok/s, TTFT 2,68 s, 1636 ops delegados |
| Pixel 8a, LiteRT-LM 0.16.0, GPU | decode 7,6 tok/s, prefill 13 tok/s, TTFT 1,48 s, 1603 ops delegados |
| Mac Studio M4 Max, LiteRT-LM 0.17.1, GPU | decode 125,6 tok/s, prefill 1459 tok/s, TTFT 186 ms, 1636 ops delegados |

La fila del Mac Studio M4 Max con TTFT de 186 ms corresponde a mediciones previas con otro protocolo; la fila de 0,035 s es la medicion del archivo nuevo con prefill de 16 tokens. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento para inferencia: el paquete `model.litertlm` ocupa ~2,06 GB, por lo que cabe en dispositivos con 4 GB de RAM o mas.
- GPU recomendadas: Galaxy S26 (GPU con delegacion completa), Pixel 8a (GPU), Mac Studio M4 Max (WebGPU sobre Metal) y cualquier GPU compatible con WebGPU para la demo en navegador.
- Cabe en GPU de consumo: si, en Mac con Apple Silicon (M4 Max medido) y en telefonos Android de gama alta; no hay datos de GPUs NVIDIA de consumo para este formato.
- Opciones de despliegue: LiteRT-LM (CLI y runtime), demo web con WebGPU, y el modelo base WeiboAI/VibeThinker-3B en formato safetensors para otros runtimes.
- Latencia y throughput: decode de 125,6 tok/s y prefill de 1459 tok/s en Mac Studio M4 Max con GPU; 25,2 tok/s en Galaxy S26; 7,6 tok/s en Pixel 8a. TTFT de 35 ms con prefill de 16 tokens en M4 Max.
- CPU: XNNPACK como backend alternativo en macOS (mediciones de CPU no incluidas en la informacion disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| litert-community/VibeThinker-3B | 3B denso | 4096 | `.litertlm` / LiteRT-LM | MIT | GSM8K 30/30; 125,6 tok/s en M4 Max |
| WeiboAI/VibeThinker-3B (base) | 3B denso | no disponible | safetensors | MIT | no disponible |
| Qwen2-3B (arquitectura base) | 3B denso | no disponible | safetensors / GGUF | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Es un modelo de razonamiento: hay que ejecutarlo con `max_tokens` >= 2048, porque con un limite corto se corta antes de emitir la respuesta en `\boxed{}`.
- Problema conocido del paquete `model.litertlm`: en GPU con la configuracion por defecto, con prompts de mas de ~2048 tokens (incluyendo texto de sistema y turnos previos en un chat) puede copiar mal numeros largos o entrar en repeticion sin dar error. En las pruebas del autor copio mal un numero de 48 digitos desde prompts de ~1200 tokens.
- Con activaciones fp16 por defecto, un prompt largo dio una respuesta final incorrecta en el archivo nuevo frente al intermedio; con activaciones fp32 las respuestas fueron identicas byte a byte.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre sesgos ni evaluaciones de seguridad en la informacion disponible.
- Idiomas soportados: no disponible; no se garantiza un rendimiento multilingue fuera de lo que soporte el modelo base.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial; no obstante, el modelo base y sus datos de entrenamiento no se detallan en la informacion proporcionada.
- Caveat de produccion: la cuantizacion int4 con bloques de 32 puede degradar precision en tareas de copia literal de cadenas largas; conviene validar con prompts representativos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/VibeThinker-3B
- Modelo base: https://huggingface.co/WeiboAI/VibeThinker-3B
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/VibeThinker-3B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Benchmark edge-compat (card del modelo): https://github.com/john-rocky/edge-compat/blob/main/cards/vibethinker-3b/CARD.md
- Benchmark apple-silicon-llm-bench (medicion de conversion): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
