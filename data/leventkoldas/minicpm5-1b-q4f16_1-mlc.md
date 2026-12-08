# leventkoldas/MiniCPM5-1B-q4f16_1-MLC

## Resumen

MiniCPM5-1B-q4f16_1-MLC es una distribucion cuantizada y compilada del modelo openbmb/MiniCPM5-1B, empaquetada por leventkoldas en el formato MLC-LLM para su ejecucion en navegador mediante WebLLM y WebGPU. El modelo base es un transformer denso de 1.000 millones de parametros con arquitectura LlamaForCausalLM (24 capas, hidden size 1536, 16 cabezas de atencion con 2 cabezas KV), lo que permite reutilizar el runtime generico de MLC sin codigo especifico del modelo. El repositorio incluye pesos cuantizados en int4 con compute fp16 (esquema q4f16_1, grupo de 32), una libreria WebGPU precompilada en WebAssembly y un registro de modelo listo para WebLLM v0.2.87.

La relevancia de esta ficha radica en que demuestra un caso completo de inferencia de un LLM de 1B en el navegador del cliente, sin servidor, con un payload de pesos de 608 MB repartido en 15 shards y una ventana de contexto de 4096 tokens. El modelo conserva el modo de razonamiento nativo (thinking) del MiniCPM5 original, que puede desactivarse mediante `extra_body.enable_thinking = false`, y usa una plantilla de chat ChatML con tokens especiales propios (BOS 0, stop 1 y 130073).

Se trata, por tanto, de un artefacto de despliegue mas que de un modelo nuevo: el autor no entrena ni modifica los pesos, solo los cuantiza y compila para el target WebGPU. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial, aunque las capacidades reales quedan acotadas por el tamano de 1B y por las limitaciones del template MLC empleado (por ejemplo, ausencia de tool calling).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, LlamaForCausalLM (24 capas, hidden 1536, 16 Q / 2 KV heads, head_dim 128) |
| Parametros totales | 1B (aproximado, segun nombre del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (valor por defecto en compilacion), prefill chunk 1024 |
| Tipos de cuantizacion | q4f16_1 (int4 pesos, fp16 compute, group size 32, ~4.5 bits/param) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC (tensor-cache.json + params_shard_*.bin), libreria WebGPU .wasm |
| Tamano del repo | 1.2 GB (payload de pesos 608 MB en 15 shards) |
| Libreria de inferencia | mlc-llm / web-llm v0.2.87 |
| VRAM requerida | 1500 MB (declarada en el model record) |
| Tokenizer | byte-level, vocab 130560 |
| Plantilla de chat | ChatML (`<|im_start|>role\n…<|im_end|>\n`) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-1B es un transformer denso con arquitectura estandar LlamaForCausalLM: 24 capas, dimension oculta 1536, 16 cabezas de consulta y 2 cabezas KV (GQA con ratio 8:1), head_dim explicito de 128 y precision bf16 en origen. Al no introducir operaciones especificas, el runtime generico de MLC-LLM puede ejecutarlo sin kernels personalizados, lo que simplifica la compilacion a WebAssembly y WebGPU. Esta ficha no dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, fases de RLHF/DPO), por lo que esos datos se consideran no disponibles.

La innovacion tecnica de este repositorio no esta en el entrenamiento, sino en el pipeline de despliegue: cuantizacion q4f16_1 con grupo de 32, compilacion con MLC-LLM en el commit `44fd06d` y TVM/relax en `629cc65`, toolchain Emscripten 3.1.56 y una ABI verificada como identica a las librerias oficiales de WebLLM v0.2.87 (11 imports y 92 exports). El resultado es una libreria `.wasm` de 6,66 MB (md5 `c188ffa267d9eee0dc366100ae9fc371`) que se carga junto a los shards de pesos y expone la API de chat de WebLLM. El modo thinking se controla mediante `extra_body.enable_thinking`: al desactivarlo se pre-rellena el prompt nativo sin razonamiento (bloque think vacio), y al dejarlo activado el modelo genera su cadena de razonamiento antes de responder.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de 4096 tokens.
- Razonamiento explicito en modo thinking, con la posibilidad de desactivarlo para reducir latencia.
- Aritmetica basica y tareas de conocimiento general (verificado por el autor: `84 * 3 / 2` devuelve 60 y la capital de Francia devuelve Paris).
- Inferencia local en navegador sobre WebGPU, sin backend ni API remota.
- Soporte de streaming y de API compatible con OpenAI a traves de WebLLM (`engine.chat.completions.create`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no soportado por la plantilla de conversacion MLC empleada.
- Vision, audio y otras modalidades: no disponibles en este artefacto (es text-generation).

## Casos de uso

- Asistentes embebidos en aplicaciones web: integrar el modelo con WebLLM permite ofrecer un chat privado que se ejecuta en la GPU del usuario, sin enviar datos a un servidor y con un coste marginal de inferencia nulo para el operador.
- Demos y prototipos de producto: un equipo puede validar flujos conversacionales en el navegador antes de decidir si migra a un modelo mayor en servidor, reutilizando la misma API compatible con OpenAI.
- Herramientas educativas interactivas: el modo thinking permite mostrar al estudiante el razonamiento paso a paso en ejercicios de aritmetica o logica sencilla, con la ventaja de que todo ocurre en local.
- Procesamiento de texto sensible en entornos regulados: al no salir los datos del dispositivo, encaja en escenarios donde no se permite enviar informacion a APIs externas (sanidad, legal, RRHH) para tareas de resumen o reescritura de textos cortos.
- Generacion de texto offline en aplicaciones de escritorio o PWA: con 608 MB de pesos y 1,5 GB de VRAM, el modelo puede precargarse y funcionar sin conexion una vez cacheado.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas para medir throughput de WebGPU en distintos navegadores y GPUs integradas, gracias a las tasas de decodificacion reportadas (39-52 tok/s en Intel Iris Xe).
- Filtrado y clasificacion ligera en cliente: respuestas cortas, etiquetado o reformulacion de textos en formularios web sin coste de backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta pruebas cualitativas de humo (aritmetica simple y conocimiento general) y una tasa de decodificacion de aproximadamente 39-52 tokens por segundo en Chrome for Testing 158 sobre una GPU integrada Intel Iris Xe con backend Vulkan.

## Requisitos de hardware

- VRAM estimada: 1500 MB segun el model record del autor (pesos de 608 MB mas cache KV y buffers de runtime).
- GPU recomendadas: cualquier GPU con soporte WebGPU estable; el autor valido el artefacto en Intel Iris Xe (integrada). Se espera funcionamiento en GPUs de escritorio y portatiles modernas (NVIDIA, AMD, Apple Silicon) con navegadores Chromium recientes.
- Cabe en GPU consumer: si, incluidas graficas integradas, siempre que el navegador exponga WebGPU.
- Opciones de despliegue: WebLLM v0.2.87 en navegador (ruta principal); el formato MLC tambien puede ejecutarse con el runtime MLC-LLM nativo, aunque esta ficha no documenta ese flujo.
- Latencia y throughput: ~39-52 tok/s de decodificacion en Intel Iris Xe con Chrome 158; no se dispone de datos de prefill ni de latencia total por turno.
- Almacenamiento: 1,2 GB de repositorio; los pesos se cachean en el navegador tras la primera descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-1B-q4f16_1-MLC (este) | 1B denso | 4096 | MLC / WebLLM, WebGPU | Apache 2.0 | Pensado para inferencia en navegador |
| openbmb/MiniCPM5-1B (base) | 1B denso | no disponible | safetensors, bf16 | Apache 2.0 | Requiere runtime de servidor o GPU local |
| Llama 3.2 1B Instruct | 1,24B denso | 128k | safetensors, GGUF, MLC | Llama 3.2 Community License | Mayor contexto, licencia con restricciones |
| Qwen2.5-1.5B-Instruct | 1,54B denso | 32k | safetensors, GGUF, MLC | Apache 2.0 | Mas parametros y contexto; no hay artefacto WebGPU verificado en esta ficha |

La comparacion con Llama 3.2 1B y Qwen2.5-1.5B se ofrece como referencia de categoria; no se dispone de resultados de benchmarks que permitan comparar rendimiento real entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de 1B parametros: la precision en aritmetica y tareas de razonamiento es limitada, especialmente en modo sin thinking con temperatura 0,9, como advierte el propio autor.
- Tool calling no soportado por la plantilla de conversacion MLC utilizada, lo que impide integrarlo en pipelines de agentes que dependan de function calling.
- Contexto de 4096 tokens fijado en compilacion; no es ampliable sin recompilar el artefacto.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado ni evaluado.
- Riesgo de alucinacion inherente a modelos de este tamano, agravado en dominios especializados.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Dependencia de WebGPU: navegadores sin soporte estable (o con implementaciones parciales) no podran ejecutar el modelo.
- Artefacto de terceros: aunque la licencia Apache 2.0 permite uso comercial, la verificacion de la compilacion y de la ABI corre a cargo del autor del repositorio, no de openbmb ni de MLC.
- El repositorio tiene un uso muy bajo (20 descargas, 0 likes) en el momento de la consulta, por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/leventkoldas/MiniCPM5-1B-q4f16_1-MLC
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- WebLLM: https://github.com/mlc-ai/web-llm
- MLC-LLM: https://github.com/mlc-ai/mlc-llm
- Documentacion de WebGPU: https://developer.mozilla.org/es/docs/Web/API/WebGPU_API
