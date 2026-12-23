# litert-community/granite-4.0-micro

## Resumen

Granite-4.0-Micro en formato LiteRT-LM es la conversion del modelo `ibm-granite/granite-4.0-micro` de IBM al formato `.litertlm` para el runtime LiteRT-LM de Google, orientado a inferencia on-device y en el borde. El modelo base es un transformer decoder-only denso de 3.402.836.480 parametros, 40 capas, hidden size 2560, 40 cabezas de atencion con 8 KV heads (GQA), vocabulario de 100.352 tokens con embeddings atados y una ventana de contexto nativa de 128K tokens (recortada a 4096 en estos ficheros). IBM lo describe como un modelo instruct de contexto largo con foco en seguimiento de instrucciones y tool calling para asistentes y agentes.

La relevancia de esta conversion radica en que permite ejecutar un modelo de 3B parametros en dispositivos moviles y portatiles mediante LiteRT-LM, con dos recetas de cuantizacion (int8 e int4) y grafos GPU-composite. La model card reporta mediciones en Mac M4 Max, Galaxy S26 y Pixel 8a, asi como resultados de GSM8K, lo que la convierte en una referencia practica para despliegue en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (GQA, RoPE, SwiGLU, RMSNorm) |
| Parametros totales | 3.402.836.480 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K en el modelo base; 4096 en estos ficheros LiteRT-LM |
| Tipos de cuantizacion | int8 dynamic en lineales con activaciones float; int4 blockwise-32 + OCTAV en lineales con embedding int8 |
| Idiomas soportados | 12 segun IBM (de ingles a chino); lista completa no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base en safetensors |

Otros datos: 40 capas, hidden size 2560, 40 cabezas de atencion con 8 KV heads, vocabulario de 100.352 tokens con embeddings atados. Tamano del repo: 22,3 GB. Ficheros: `granite-4.0-micro_int8.litertlm` (3,77 GB) y `granite-4.0-micro_int4.litertlm` (2,20 GB).

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso con atencion por grupos de consultas (GQA), codificacion posicional rotatoria (RoPE), activacion SwiGLU y normalizacion RMSNorm. IBM lo publica bajo la clase hybrid-MoE con 40 capas de atencion y sin expertos; para la exportacion se reescribio a la clase Granite estandar sin modificar los pesos. El checkpoint fue finetuneado desde Granite-4.0-Micro-Base con mejoras en seguimiento de instrucciones y tool calling.

La conversion a LiteRT-LM no altera los pesos: aplica cuantizacion post-entrenamiento. La receta int8 usa cuantizacion dinamica en las capas lineales con activaciones en float y la tabla de embeddings en una seccion separada; la receta int4 usa cuantizacion blockwise de bloque 32 mas OCTAV en lineales y embeddings en int8. Ambos ficheros incorporan grafo GPU-composite (desde el 2026-10-16 en el int8 y reexportado el 2026-12-14 en el int4). No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en modo instruct, con enfasis en seguimiento de instrucciones.
- Tool calling y function calling, segun la descripcion de IBM del modelo base.
- Soporte para asistentes y agentes con uso de herramientas.
- Razonamiento multi-paso y conversaciones multi-turno (verificadas en tres turnos en CPU y GPU).
- Capacidades multilingues: 12 idiomas segun IBM, de ingles a chino.
- Ejecucion on-device en CPU y GPU mediante LiteRT-LM, con grafos delegados a OpenCL en Android.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Asistentes on-device en moviles Android: el fichero int4 (2,20 GB) cabe en un Pixel 8a o Galaxy S26 y responde en GPU con latencias de 16,70 s y 47,92 s para 1024 tokens de prefill mas 256 de decodificacion, lo que permite asistentes locales sin conexion.
- Tool calling en agentes de borde: el modelo base esta entrenado para invocar funciones, por lo que puede orquestar APIs locales (calendario, contactos, ficheros) en un telefono sin enviar datos a la nube.
- Procesamiento de documentos largos en portatil: con contexto de 4096 tokens en estos ficheros (y 128K en el base), sirve para resumir y extraer informacion de contratos o informes en un Mac M4 Max con tiempos de 3,04 s (int4 GPU) para el workload de referencia.
- Clasificacion y extraccion estructurada en pipelines de datos: el modelo puede generar JSON o campos estructurados a partir de texto, ejecutandose en CPU con el fichero int8 (17,30 s en Mac M4 Max) para lotes moderados.
- Chatbot de atencion al cliente embebido: conversaciones multi-turno verificadas en CPU y GPU, adecuado para aplicaciones de escritorio o moviles que requieren privacidad y funcionamiento offline.
- Evaluacion de razonamiento matematico en entornos educativos: con GSM8K de 84-90 segun configuracion, puede resolver problemas aritmeticos paso a paso en un dispositivo sin coste de API.
- Prototipado de agentes en investigacion: al ser Apache-2.0 y ejecutable en hardware consumer, facilita experimentos reproducibles con LiteRT-LM 0.18.0.

## Benchmarks y rendimiento

GSM8K (n=100, preguntas 0-99, instruccion paso a paso, greedy, maximo 1024 tokens de salida, proceso nuevo por pregunta, litert-lm 0.18.0 Python API; bf16 en transformers sobre MPS):

| Configuracion | GSM8K (n=100) |
|---|---|
| bf16 referencia (transformers, MPS) | 86 |
| int8, litert-lm CPU | 84 |
| int8, litert-lm GPU | 90 |
| int4, litert-lm GPU | 84 |

Tiempos para 1024 tokens de prefill mas 256 de decodificacion a contexto 2048:

| Segundos | Mac M4 Max | Galaxy S26 | Pixel 8a |
|---|---|---|---|
| int4 GPU | 3,04 | 16,70 | 47,92 |
| int8 GPU | 3,61 | 21,83 | no disponible |
| int8 CPU | 17,30 | 42,25 | 157,45 |
| int4 CPU | 20,84 | 46,03 | 167,05 |

El grafo composite reduce el tiempo un 17 % (int4) y un 16 % (int8) en GPU de Mac, y un 13 % (int4) en Galaxy S26 GPU. IFEval-lite no se ejecuto. Los resultados no son comparables con el 85,45 de IBM (8-shot, protocolo distinto).

## Requisitos de hardware

- VRAM/RAM estimada: int8 ocupa 3,77 GB en disco; int4 ocupa 2,20 GB (41,6 % menor). En ejecucion se suma el estado KV para contexto hasta 4096.
- GPU recomendadas: Mac M4 Max (GPU Apple), Galaxy S26 (OpenCL) y Pixel 8a (OpenCL) son los dispositivos medidos. No se reportan datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer y moviles: si, el int4 cabe en un Pixel 8a y en un Galaxy S26; el int8 no tiene fila de rendimiento en Pixel 8a GPU.
- Opciones de despliegue: LiteRT-LM (runtime objetivo, version 0.18.0 probada), con CPU y GPU (OpenCL en Android, GPU Apple en Mac). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver tabla de rendimiento; el int4 es mas rapido en GPU y el int8 en CPU. No se reporta throughput en tokens por segundo de forma explicita.
- iOS: no medido; la seccion principal de pesos del int8 supera 2 GiB, con la tabla de embeddings en una seccion separada de 265.343.328 bytes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| granite-4.0-micro (LiteRT-LM, este) | 3,4B | 4096 (128K en base) | `.litertlm` | Apache-2.0 | Conversion on-device, int8/int4 |
| granite-4.1-3b (LiteRT-LM) | no disponible | no disponible | `.litertlm` | no disponible | Conversion similar; su card explica la limitacion de iOS |
| ibm-granite/granite-4.0-micro (base) | 3,4B | 128K | safetensors | Apache-2.0 | Modelo original, requiere runtime estandar |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Posible fallo en GPU con prompts de mas de ~2048 tokens: los ficheros pueden copiar mal numeros largos o entrar en repeticion sin error; se recomienda usar CPU si los prompts pueden ser largos.
- El contexto efectivo en estos ficheros es 4096 tokens, no los 128K del modelo base.
- IFEval-lite no se ejecuto; la evaluacion de seguimiento de instrucciones es limitada.
- Los resultados de GSM8K no son comparables con los de IBM por diferencias de protocolo.
- No medido en iOS; el int8 supera 2 GiB en su seccion principal de pesos.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base de IBM.
- El modelo fue reescrito de la clase hybrid-MoE a la clase Granite estandar antes de la exportacion; los pesos no cambiaron, pero conviene verificar compatibilidad con herramientas que esperen la clase original.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/granite-4.0-micro
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-micro
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Conversion relacionada: https://huggingface.co/litert-community/granite-4.1-3b
- Script de verificacion de calidad: https://github.com/john-rocky/hf-to-litertlm/blob/main/scripts/verify_quality.py
