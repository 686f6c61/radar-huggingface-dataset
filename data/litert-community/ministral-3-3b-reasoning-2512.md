# litert-community/Ministral-3-3B-Reasoning-2512

## Resumen

Ministral-3-3B-Reasoning-2512 (LiteRT-LM) es una conversion del modelo de razonamiento Ministral-3-3B-Reasoning-2512 de Mistral AI al formato `.litertlm` de Google, preparada por la comunidad `litert-community` para inferencia en dispositivo (on-device) y entornos edge. El paquete resultante es solo texto: se conserva el decodificador de texto de Ministral-3 y se descarta la torre de vision Pixtral del modelo original.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de 3.000 millones de parametros en telefonos Android (Galaxy S26, Pixel 11 Pro) y en navegador via WebGPU, con cuantizacion int4 por bloques de 32 y cache KV de 4096 tokens. El archivo pesa 2,34 GB, lo que lo hace viable en memoria movil y en descargas web de un solo fichero.

Al tratarse de una conversion cuantizada y no de un modelo nuevo, no hay entrenamiento adicional ni datos propios de evaluacion: las cifras de rendimiento disponibles son mediciones de throughput del runtime LiteRT-LM, no resultados de benchmarks academicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (decodificador de texto de Ministral-3; torre de vision Pixtral eliminada en la conversion) |
| Parametros totales | 3B (modelo base Ministral-3-3B-Reasoning-2512) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 (cache KV) |
| Tipos de cuantizacion | int4 por bloques (blockwise, bloque 32), simetrica, con clipping OCTAV; embedding/lm_head compartidos en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM con tokenizer y plantilla de prompt incluidos) |

## Arquitectura y entrenamiento

El modelo base es Ministral-3-3B-Reasoning-2512 de Mistral AI, un transformer decoder-only de 3.000 millones de parametros especializado en razonamiento paso a paso. Esta ficha corresponde a una conversion comunitaria al formato LiteRT-LM, no a un reentrenamiento: los pesos provienen del modelo original y solo se transforman para el runtime de Google.

La cuantizacion aplicada es int4 por bloques de 32 elementos, simetrica, con clipping OCTAV, y el embedding y la lm_head (compartidos) se mantienen en INT8. El bundle incluye tokenizer y plantilla de prompt nativa de Mistral (`[INST] ... [/INST]`, token de parada `</s>`). El 16 de noviembre de 2026 se sustituyo el archivo por una version con el grafo de prefill/decode reescrito para GPU, sin cambios en los pesos; segun el autor, esa revision decodifica entre 1,40 y 1,43 veces mas rapido y hace prefill entre 1,22 y 1,30 veces mas rapido en la GPU del Galaxy S26 respecto al archivo anterior.

## Capacidades

- Generacion de texto con modo de razonamiento: el modelo elabora el problema paso a paso antes de dar la respuesta final (etiquetas think en la salida).
- Razonamiento aritmetico y resolucion de problemas de varios pasos (el ejemplo de la model card resuelve un problema de sumas de fracciones).
- Generacion de codigo y texto general, heredada del modelo base Ministral-3.
- Soporte de conversacion multi-turno mediante la plantilla Mistral `[INST] ... [/INST]` incluida en el bundle.
- Ejecucion en dispositivo: GPU movil (Android con LiteRT-LM 0.19.0 o superior), CPU y navegador via WebGPU.
- Capacidades de vision: no disponibles en esta conversion (la torre Pixtral se elimino).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Asistente de razonamiento offline en movil: el modelo cabe en un telefono Android moderno (2,34 GB de archivo, 4096 tokens de contexto) y puede resolver problemas matematicos o logicos sin conexion, usando la GPU del dispositivo con LiteRT-LM 0.19.0 o superior.
- Demo interactiva en navegador: la rama `web` del repositorio permite cargar `model.litertlm` (descarga de 2,34 GB) y ejecutarlo con WebGPU en la demo oficial de LiteRT-LM, util para prototipos y evaluacion rapida sin instalacion local.
- Tutoria educativa paso a paso: el modo de razonamiento muestra el desarrollo intermedio entre las etiquetas think, lo que resulta adecuado para explicar la resolucion de ejercicios de aritmetica y algebra en aplicaciones de aprendizaje.
- Procesamiento de texto en edge sin nube: aplicaciones de privacidad (notas, correo, documentos locales) donde no se quiere enviar datos a un servidor; el modelo corre en CPU o GPU del dispositivo con 4096 tokens de ventana.
- Integracion en pipelines de CI para validacion de runtimes: el bundle y el CLI `litert-lm` permiten comprobar de forma reproducible el comportamiento de LiteRT-LM (prefill, decode, memoria) sobre un modelo de razonamiento pequeno.
- Prototipado de agentes locales de un solo paso: con la plantilla de chat incluida se pueden construir asistentes conversacionales sencillos en Mac o Android; para flujos multi-paso con herramientas no hay soporte documentado en esta ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, GSM8K, HumanEval, etc.) en la informacion disponible. Las unicas cifras son mediciones de throughput del runtime LiteRT-LM:

| Medicion | Valor | Dispositivo / runtime |
|---|---|---|
| Decodificacion | 22,3 tokens/s | Galaxy S26 GPU, LiteRT-LM v0.19.0 |
| Prefill | 213 tokens/s (1.024 tokens) | Galaxy S26 GPU, LiteRT-LM v0.19.0 |
| Mejora frente al archivo anterior (decode) | 1,40-1,43x | Galaxy S26 GPU |
| Mejora frente al archivo anterior (prefill) | 1,22-1,30x | Galaxy S26 GPU |
| Mejora frente al archivo anterior (decode) | 1,31-1,40x | Pixel 11 Pro GPU |
| Memoria GPU (kgsl_page_alloc) | 4,35 GB | Galaxy S26 GPU |
| Memoria pico CPU (VmHWM) | 4,69 GB | Galaxy S26 CPU |

## Requisitos de hardware

- VRAM/memoria: el archivo ocupa 2,34 GB; en GPU del Galaxy S26 la asignacion GPU del telefono subio 4,35 GB durante la ejecucion, y en CPU el pico de memoria (VmHWM) fue de 4,69 GB.
- GPU recomendadas: GPU integrada de moviles Android (Galaxy S26, Pixel 11 Pro) con LiteRT-LM 0.19.0 o superior; en Mac se ejecuto con LiteRT-LM 0.19.1-0.19.2; en navegador via WebGPU.
- Cabe en hardware consumer: si, en telefonos de gama alta y en portatiles con WebGPU; no se documentan pruebas en GPUs de escritorio dedicadas ni en iOS.
- Opciones de despliegue: runtime LiteRT-LM (`litert-lm` CLI y `litert_lm_main`), demo web oficial con WebGPU. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 22,3 tokens/s de decode y 213 tokens/s de prefill en Galaxy S26 GPU; en CPU del Galaxy S26 el decode fue 1,00-1,02x respecto al archivo anterior (sin valor absoluto publicado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ministral-3-3B-Reasoning-2512 (LiteRT-LM) | 3B | 4096 | `.litertlm`, int4 blockwise | Apache-2.0 | Conversion solo texto, on-device y WebGPU |
| mistralai/Ministral-3-3B-Reasoning-2512 | 3B | no disponible | safetensors (formato original) | Apache-2.0 | Modelo base, incluye torre de vision Pixtral |
| Otros modelos de 3B para edge | no disponible | no disponible | no disponible | no disponible | No hay datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Posible fallo silencioso en GPU con prompts largos: con la configuracion por defecto, si el prompt supera unos 2.048 tokens (incluidos system prompt y turnos previos), el modelo puede copiar mal numeros largos o entrar en repeticiones sin dar error; el autor recomienda usar CPU en esos casos.
- El modo de razonamiento no se desactiva: con litert-lm 0.19.2, `--thinking false` no funciono, por lo que conviene fijar un limite de tokens alto.
- Timeout fijo en el runtime: en litert-lm 0.18.x y 0.19.0, un `send_message` bloqueante que siga generando tras 10 minutos falla con `DEADLINE_EXCEEDED` y la generacion residual puede tumbar el proceso.
- Cache de descargas del CLI: litert-lm 0.14.0-0.19.2 reutiliza un `model.litertlm` descargado previamente sin comprobarlo contra el repositorio, por lo que copias antiguas o incompletas siguen en uso.
- Sin vision: la torre Pixtral fue eliminada en la conversion, de modo que no procesa imagenes.
- Sin datos de idiomas ni de sesgos: la informacion disponible no documenta cobertura linguistica ni sesgos conocidos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y el runtime LiteRT-LM tienen sus propias condiciones que conviene revisar.
- No probado en iOS y solo validado con LiteRT-LM 0.19.0-0.19.2; runtimes anteriores no se probaron con este archivo.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad o tasas de alucinacion para esta conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Ministral-3-3B-Reasoning-2512
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Reasoning-2512
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Ministral-3-3B-Reasoning-2512
