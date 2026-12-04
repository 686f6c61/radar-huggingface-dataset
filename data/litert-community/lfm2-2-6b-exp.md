# litert-community/LFM2-2.6B-Exp

## Resumen

LFM2-2.6B-Exp es un checkpoint experimental de Liquid AI construido sobre la arquitectura LFM2-2.6B y entrenado mediante refuerzo puro (reinforcement learning) sobre instrucciones, conocimiento y matemáticas. El modelo original se distribuye bajo licencia LFM1.0 y esta ficha describe la conversion realizada por la comunidad litert-community al formato LiteRT-LM (`.litertlm`), pensado para ejecucion on-device en dispositivos edge como moviles Android, Macs con Apple Silicon y otras plataformas compatibles con el runtime de Google.

La arquitectura combina 30 capas con 22 capas convolucionales y 8 de atencion, con embeddings atados y un vocabulario de 65.536 tokens. El modelo cuenta con 2.569.272.320 parametros y un contexto nativo de 32.768 tokens, aunque la configuracion de esta conversion limita el contexto a 4.096 tokens. Soporta ocho idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.

La relevancia de esta conversion radica en que permite ejecutar un modelo de 2.6B parametros en hardware de consumo y telefonos de gama alta mediante cuantizacion int4 e int8, con velocidades de decodificacion medidas de hasta 219,6 tok/s en la GPU de un Mac M4 Max y 31,0 tok/s en la GPU de un Galaxy S26. Liquid AI recomienda el modelo para tareas agenticas, extraccion de datos, RAG, escritura creativa y conversaciones multi-turno, no para tareas intensivas en conocimiento ni programacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (22 capas convolucionales + 8 capas de atencion), 30 capas |
| Parametros totales | 2.569.272.320 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativo; 4.096 tokens en esta conversion |
| Tipos de cuantizacion | int4 (blockwise-32 + OCTAV, int8 lm_head + embedding), int8 (dynamic en linears + int8 embedding), bf16 original |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, japones, coreano, espanol |
| Licencia | LFM1.0 (lfm1.0, "other") |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en safetensors |

## Arquitectura y entrenamiento

LFM2-2.6B-Exp emplea una arquitectura hibrida que combina capas convolucionales y de atencion en una pila de 30 capas (22 convolucionales, 8 de atencion), con embeddings atados y un vocabulario de 65.536 tokens. Esta mezcla busca reducir el coste computacional de la atencion tradicional manteniendo calidad en tareas de instruccion. El checkpoint se entreno con reinforcement learning puro sobre tareas de seguimiento de instrucciones, conocimiento y matematicas, segun la descripcion de Liquid AI.

La conversion a LiteRT-LM se realizo con litert-torch e incluye variantes especificas para GPU y CPU, con composites de GPU en algunas exportaciones. Las recetas de cuantizacion incluyen int4 blockwise-32 con OCTAV en linears, int8 en lm_head y embeddings, y canales de estado ShortConv en formato channels-last para las versiones optimizadas para GPU. La model card menciona que el modelo a veces genera un rastro de razonamiento entre etiquetas think, aunque la tarjeta de Liquid AI no lo documenta explicitamente.

## Capacidades

- Generacion de texto en ocho idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Seguimiento de instrucciones y razonamiento basico derivado del entrenamiento con RL.
- Razonamiento matematico (entrenado explicitamente en tareas de matematicas).
- Extraccion de datos estructurados (fechas, entidades) a partir de texto.
- Conversaciones multi-turno con contexto de hasta 4.096 tokens en esta conversion.
- Escritura creativa y generacion de contenido.
- Uso en pipelines de RAG (retrieval-augmented generation).
- Capacidades agenticas y de extraccion segun la recomendacion de Liquid AI.
- Generacion ocasional de rastro de razonamiento entre etiquetas think.
- No soporta explicitamente tool calling ni function calling segun la informacion disponible.
- No dispone de vision ni audio.

## Casos de uso

- Extraccion de datos en el dispositivo: el modelo puede procesar texto localmente para extraer fechas, entidades o campos estructurados, como demuestra el ejemplo de la model card con "The meeting moved from May 3 to May 17". Adecuado por su tamano reducido y su capacidad de ejecucion offline.
- Asistentes conversacionales on-device: con 4.096 tokens de contexto y soporte multilingue en ocho idiomas, puede gestionar conversaciones multi-turno en aplicaciones moviles sin enviar datos a la nube.
- RAG en el borde: combinado con una base de conocimiento local, el modelo puede responder preguntas sobre documentos sin conexion, aprovechando su ventana de contexto y su entrenamiento en seguimiento de instrucciones.
- Escritura creativa asistida: generacion de borradores, resumenes o textos creativos en movil o portatil, con latencia baja gracias a la decodificacion de hasta 219,6 tok/s en GPU de Mac M4 Max.
- Procesamiento de documentos multilingues: extraccion y resumen de informacion en ingles, arabe, chino, frances, aleman, japones, coreano y espanol en entornos sin conectividad.
- Prototipado de agentes ligeros: aunque no se documenta tool calling, su entrenamiento con RL y su capacidad de seguir instrucciones permiten usarlo en flujos agenticos simples de extraccion y transformacion de texto.
- Educacion y demostraciones: su formato `.litertlm` y su ejecucion via `litert-lm` facilitan desplegar demos en Android, Mac y otras plataformas compatibles con LiteRT-LM.

## Benchmarks y rendimiento

La model card menciona evaluaciones en GSM8K (n=100) e IFEval-lite (n=120), indicando que los ficheros int8 e int4 quedan a menos de dos items del modelo bf16, pero no se proporcionan los valores numericos concretos en la informacion disponible.

| Metrica | Valor |
|---|---|
| GSM8K (n=100) | No disponible (solo se indica que int8/int4 quedan a menos de 2 items del bf16) |
| IFEval-lite (n=120) | No disponible (solo se indica que int8/int4 quedan a menos de 2 items del bf16) |
| Throughput GPU Mac M4 Max (int4, LiteRT-LM 0.20.0) | 219,6 tok/s |
| Throughput GPU Mac M4 Max (int8, LiteRT-LM 0.20.0) | 149,1 tok/s |
| Throughput GPU Galaxy S26 (int4 `_v0190`, LiteRT-LM 0.19.1) | 31,0 tok/s |
| Throughput GPU Galaxy S26 (int4 `LFM2-2.6B-Exp_int4.litertlm`) | 26,7 tok/s |

## Requisitos de hardware

- VRAM/tamano en disco: 1,53 GB para las variantes int4 (`.litertlm`); 2,72-2,73 GB para las variantes int8.
- GPU recomendadas: Apple Silicon (M4 Max probado), GPU de moviles de gama alta (Galaxy S26 probado); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo y en telefonos: si, con las variantes int4 e int8; la model card confirma ejecucion en Galaxy S26 y Mac M4 Max.
- Opciones de despliegue: runtime LiteRT-LM (via `litert-lm` de PyPI, version 0.20.0 recomendada para GPU; 0.19.0-0.19.2 con el fichero `_v0190`), binario Android prebuilt. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 219,6 tok/s (int4) y 149,1 tok/s (int8) en GPU de Mac M4 Max con LiteRT-LM 0.20.0; 31,0 tok/s (int4 `_v0190`) en GPU de Galaxy S26 con LiteRT-LM 0.19.1.
- Requisito de Python: 3.10 o superior para `litert-lm` 0.20.0 desde PyPI.
- No probado en iOS ni en otros telefonos segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM2-2.6B-Exp (LiteRT-LM) | 2.569.272.320 | 4.096 (32.768 nativo) | LFM1.0 | `.litertlm`, on-device | Conversion de litert-community para LiteRT-LM |
| LiquidAI/LFM2-2.6B-Exp | 2.569.272.320 | 32.768 | LFM1.0 | safetensors | Modelo base original de Liquid AI |
| Modelos comparables de 2-3B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de benchmarks comparativos en la informacion |

No se han publicado en la informacion disponible datos de benchmarks que permitan una comparacion cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- El contexto en esta conversion esta limitado a 4.096 tokens, muy por debajo de los 32.768 nativos del modelo base.
- No recomendado por Liquid AI para tareas intensivas en conocimiento ni para programacion.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan tasas concretas.
- Posibles sesgos derivados de los datos de entrenamiento; no se detallan en la model card.
- Licencia LFM1.0: es necesario revisar los terminos en el enlace de licencia antes de uso comercial.
- Incompatibilidades de runtime documentadas: los ficheros `_v0200` en GPU con LiteRT-LM 0.19.2 generan texto corrupto sin error; el fichero `_v0190` es rechazado en GPU por LiteRT-LM 0.20.0; en LiteRT-LM 0.17.1 el int8 respondio como si no hubiera pregunta.
- En CPU, el fichero int4 puede repetir lineas; se recomienda int8 para CPU.
- No probado en iOS ni en telefonos distintos del Galaxy S26 y Pixel 8a.
- No se documenta soporte de tool calling, vision ni audio.
- El modelo a veces genera rastros de razonamiento entre etiquetas think, lo que puede complicar el parseo de salidas en produccion.

## Enlaces

- Repositorio Hugging Face de la conversion: https://huggingface.co/litert-community/LFM2-2.6B-Exp
- Modelo base original: https://huggingface.co/LiquidAI/LFM2-2.6B-Exp
- Licencia LFM1.0: https://huggingface.co/LiquidAI/LFM2-2.6B-Exp/blob/main/LICENSE
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Paquete PyPI litert-lm: https://pypi.org/project/litert-lm/
