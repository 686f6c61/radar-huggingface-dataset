# litert-community/Phi-4-mini-reasoning

## Resumen

Phi-4-mini-reasoning es un modelo denso de 3.800 millones de parametros desarrollado por Microsoft, orientado a razonamiento matematico y cadenas de pensamiento. Esta ficha corresponde a la conversion publicada por la comunidad litert-community al formato LiteRT-LM (`.litertlm`), el runtime on-device de Google sucesor de TensorFlow Lite, pensado para ejecucion en dispositivos edge como telefonos Android, Macs con Apple Silicon y CPUs x86-64.

La conversion cuantiza los pesos a int4 en bloques de 32 con clipping optimo OCTAV y embeddings en INT8, reduciendo el modelo a unos 2,79 GB en disco. El paquete soporta una ventana de contexto de 4096 tokens y ejecucion con delegacion completa de operadores en GPU (1706 operaciones delegadas en los dispositivos medidos).

Es relevante ahora porque demuestra que un modelo de razonamiento de casi 4.000 millones de parametros puede ejecutarse en un telefono o en un portatil sin conexion a la nube, con velocidades de decodificacion medibles (13,1 tok/s en un Galaxy S26 y 114,9 tok/s en un Mac Studio M4 Max). La comunidad ha documentado y corregido dos defectos conocidos del archivo original mediante `model_long_prompt_fix.litertlm`, que mismo pesos pero tokenizador sin truncado incorrecto en mensajes largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Phi3ForCausalLM, 32 capas) |
| Parametros totales | 3,8B (modelo base Phi-4-mini-reasoning) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (cache KV) |
| Tipos de cuantizacion | int4 en bloques de 32 con OCTAV optimal-clipping; embeddings INT8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM), 2,79 GB (`model_long_prompt_fix.litertlm`) |

## Arquitectura y entrenamiento

El modelo base es Phi-4-mini-reasoning de Microsoft, un transformer denso implementado como `Phi3ForCausalLM` con 32 capas. Resuelve problemas generando una cadena de pensamiento delimitada por etiquetas think seguida de la respuesta final. La conversion a LiteRT-LM no modifica la arquitectura: aplica cuantizacion de pesos int4 simetrica en bloques de 32 con clipping optimo OCTAV, mantiene los embeddings en INT8 en una seccion externalizada y pasa el grafo a computo entero para el runtime de Google.

El paquete `model.litertlm` recibio el 2026-10-06 una reescritura del grafo GPU: las dos escrituras dinamicas `DYNAMIC_UPDATE_SLICE` de la cache KV por capa se fusionaron en una `STABLEHLO_COMPOSITE odml.cache_update`, las productos de atencion `BATCH_MATMUL(adjY)` pasaron a `odml.runtime_bmm` y se anadio una entrada de firma `param_tensor` INT32[1,1,1,7] para que el runtime rellene inicio y fin. La mascara de atencion se aplica como ADD sobre una vista `[bk, g, T, C]` de los logits. El archivo resultante mide 2.784.187.376 bytes (sha256 `d507262ca3d01d93d59c573a82e6f2eeb3aec21d9a67c31fb4c0f93d17225b8f`). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento paso a paso mediante cadenas de pensamiento.
- Resolucion de problemas matematicos escolares y aritmetica de precision (copia y operacion con numeros largos, incluidos numeros de 48 digitos en prompts largos).
- Generacion de cadenas de razonamiento con etiquetas think antes de la respuesta final.
- Ejecucion local en dispositivo sin conexion a la nube, con delegacion de operadores en GPU o CPU.
- Soporte de chat multi-turno mediante plantilla de conversacion, con temperatura recomendada 0.8, top-p 0.95 y top-k 50 para preguntas cortas.
- Capacidad de copiar y manejar numeros largos en prompts de hasta decenas de miles de caracteres con el archivo `model_long_prompt_fix.litertlm`.
- Tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Tutoria matematica offline en telefonos Android: el modelo resuelve problemas escolares con cadena de pensamiento en un Galaxy S26 a 13,1 tok/s de decodificacion en GPU, sin depender de conectividad.
- Asistente de calculo en portatil sin internet: en un Mac con Apple Silicon se obtienen 114,9 tok/s de decodificacion y un TTFT de 213 ms, adecuado para dialogos interactivos de ejercicios y verificacion de resultados.
- Aplicaciones educativas embebidas: con 2,79 GB en disco y licencia MIT, puede integrarse en apps de escritorio o moviles que corrigen problemas paso a paso y muestran el razonamiento.
- Procesado por lotes en CPUs x86-64: el archivo `model_long_prompt_fix.litertlm` respondio 3 de 3 preguntas matematicas al final de mensajes de unos 1.900 tokens en CPU Linux, util para automatizacion de correccion en servidores sin GPU.
- Inferencia en navegador con WebGPU: la demo LiteRT-LM Web chat carga el modelo directamente en el navegador y permite probar razonamiento matematico sin instalacion.
- Extraccion y verificacion de numeros largos en documentos: el modelo copia correctamente numeros de 48 digitos desde prompts de 2.300 a 3.700 tokens en 8 de 9 pruebas, util para tareas de contabilidad o auditoria de datos locales.
- Prototipado de agentes de razonamiento en edge con ventana de 4096 tokens: permite encadenar razonamiento multi-paso en entornos con privacidad de datos, siempre que el prompt encaje en la ventana configurada.

## Benchmarks y rendimiento

Rendimiento medido en dispositivo (grafos `model.litertlm`, LiteRT-LM 0.17.1 / prebuilt-adac974b, 2026-10-05):

| Dispositivo | Modo | Decode (tok/s) | Prefill (tok/s) | TTFT |
|---|---|---|---|---|
| Galaxy S26 | GPU | 13,1 | 321 | 3,26 s |
| Galaxy S26 | CPU | 7,0 | 52 | 20,82 s |
| Mac Studio M4 Max | GPU | 114,9 | 1254 | 213 ms |

Calidad en pruebas del autor con `model_long_prompt_fix.litertlm`:

| Prueba | Resultado |
|---|---|
| 16 preguntas matematicas al final de un mensaje de ~1.900 tokens (Mac Studio M5 Max) | 14/16 correctas |
| 16 preguntas matematicas al inicio de un mensaje de ~1.900 tokens (Mac Studio M5 Max) | 11/16 correctas |
| Mismas 32 pruebas con `model.litertlm` | 0/32 correctas |
| Copia de un numero de 48 digitos desde 9 prompts de 2.300 a 3.700 tokens (Mac Studio M4 Max) | 8/9 correctas (el fallo anadio tres digitos al final) |
| 3 preguntas matematicas al final de un mensaje de ~1.900 tokens (CPU Linux x86-64) | 3/3 correctas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La velocidad de `model_long_prompt_fix.litertlm` no fue medida y no se ejecuto en telefono.

## Requisitos de hardware

- Almacenamiento: 2,79 GB para `model_long_prompt_fix.litertlm`; el repositorio completo ocupa 22,3 GB por incluir varios archivos.
- Memoria: el modelo es int4 con embeddings INT8 y cache KV de 4096 tokens; no se detalla la RAM exacta requerida, pero cabe en dispositivos de 8 GB o mas.
- GPU recomendadas: Apple Silicon (Mac Studio M4 Max y M5 Max medidos), GPU de Galaxy S26 con todos los operadores delegados; CPU x86-64 Linux funciona como alternativa.
- Cabe en GPU de consumo: si, en GPUs integradas de Apple Silicon y Adreno de telefonos de gama alta; no se han medido GPUs de escritorio dedicadas (RTX, A100, H100).
- Opciones de despliegue: runtime LiteRT-LM (v0.17.1 a v0.21.0 medidos), WebGPU en navegador mediante la demo oficial, y conversion desde PyTorch con `litert_torch.convert` (antes `ai-edge-torch`).
- Latencia y throughput estimados: segun las mediciones en dispositivo anteriores; el throughput en telefonos es de 13,1 tok/s en GPU frente a 7,0 tok/s en CPU, con un TTFT de 3,26 s frente a 20,82 s.
- No se han probado vLLM, llama.cpp, Ollama ni TGI con este formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion edge |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning (litert-community) | 3,8B denso | 4096 (KV) | `.litertlm` int4 | MIT | Si, LiteRT-LM en Android/Mac/CPU |
| microsoft/Phi-4-mini-reasoning (original) | 3,8B denso | no disponible | safetensors | MIT | No, requiere runtime PyTorch/GGUF externo |
| Modelos comparables de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no incluye resultados comparativos de rendimiento frente a otros modelos de razonamiento de ~4B, como podrian ser las variantes de Qwen o Llama, por lo que la comparativa se limita al modelo base original.

## Limitaciones y advertencias

- El archivo `model.litertlm` original trunca el tokenizador a 1.024 tokens por mensaje sin aviso, eliminando el final del mensaje y produciendo respuestas incorrectas; se recomienda usar `model_long_prompt_fix.litertlm`, que corrige este limite.
- Con `model.litertlm` en GPU y configuracion por defecto, la copia de numeros largos falla cuando el prompt supera aproximadamente 2.048 tokens sin emitir error; el archivo corregido elimina esta causa.
- Incluso con la correccion, en prompts largos al inicio del mensaje la tasa de acierto cae notablemente (11/16 frente a 14/16 al final).
- La ventana de contexto efectiva es de 4096 tokens segun la cache KV; prompts ahi dentro pueden aun sufrir degradacion segun la posicion de la pregunta.
- No se ha ejecutado en telefonos con el archivo corregido ni medido su velocidad; los datos de velocidad corresponden a `model.litertlm`.
- Riesgo de alucinacion en razonamiento matematico no cuantificado con benchmarks estandar en esta informacion; no hay datos de sesgos.
- Idiomas soportados no disponibles; la plantilla de chat y el tokenizador estan orientados al ingles segun la informacion limitada disponible.
- Uso comercial permitido por licencia MIT, pero las mediciones son de una comunidad no oficial y el mantenimiento depende de litert-community, no de Microsoft.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Phi-4-mini-reasoning
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Archivo recomendado: https://huggingface.co/litert-community/Phi-4-mini-reasoning/blob/main/model_long_prompt_fix.litertlm
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=hf://litert-community/Phi-4-mini-reasoning@main/model_long_prompt_fix.litertlm
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Carta de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/phi4-mini-reasoning/CARD.md
- Bench Android three runtimes: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
