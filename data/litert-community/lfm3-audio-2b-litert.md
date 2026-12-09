# litert-community/LFM3-Audio-2B-LiteRT

## Resumen
LFM3-Audio-2B es un modelo any-to-any de Liquid AI que acepta texto o voz como entrada y produce texto, voz o ambos. Esta ficha corresponde a la conversion a LiteRT realizada por la comunidad litert-community, pensada para ejecucion local en dispositivos Android y Mac sin conexion de red. El modelo cubre reconocimiento de voz, sintesis de voz, conversacion por voz y preguntas sobre grabaciones, ademas de tool calling.

La version LiteRT se distribuye como un unico fichero `.litertlm` de 1,53 GB que contiene el decodificador en int4, el embedder en int8, el encoder de audio con pesos lineales en fp16, el tokenizer y la plantilla de chat, con una ventana de contexto de 2.048 tokens. La salida de voz no la genera LiteRT-LM por si solo: requiere cuatro grafos LiteRT adicionales y un bucle implementado en la aplicacion, ya que la siguiente entrada en modo voz es un embedding (suma de 12 embeddings de codebook) que LiteRT-LM no puede alimentar directamente.

La relevancia actual esta en el rendimiento medido en hardware de consumo: 40,61 tokens/s de decodificacion en un Galaxy S26 y 12,95 tokens/s en un Pixel 8a, con sintesis de voz a 0,40 s y 0,81 s por segundo de audio respectivamente. El modelo base declara 18 idiomas para transcripcion, sintesis y traduccion, aunque la conversion LiteRT solo se ha verificado en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Liquid AI; decodificador transformer convertido a LiteRT con encoder de audio y codec de voz) |
| Parametros totales | 2B (segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | int4 (decodificador), int8 (embedder y depth decoder), fp16 (pesos lineales del encoder de audio), float32 (activaciones y codec) |
| Idiomas soportados | Ingles (verificado en la conversion LiteRT); el modelo base declara 18 idiomas para transcripcion, sintesis y traduccion, y voz solo en ingles |
| Licencia | LFM 1.0 (lfm1.0, licencia "other") |
| Formato de pesos | `.litertlm` (LiteRT-LM) y `.tflite` (grafos de voz); no safetensors ni GGUF |

## Arquitectura y entrenamiento
La conversion LiteRT parte de LiquidAI/LFM3-Audio-2B y se ha generado con litert-torch y litert-lm-builder 0.18.1, ejecutandose con LiteRT 2.3.0. El fichero principal empaqueta un decodificador cuantizado a int4 con embedder int8, un encoder de audio con pesos lineales en fp16, el tokenizer (copia byte a byte del `tokenizer.json` del repositorio fuente) y la plantilla de chat. El contexto queda fijado en 2.048 tokens en esta conversion.

La salida de voz se articula mediante un conjunto de grafos separados: una proyeccion del ultimo estado oculto del decodificador (`depth_proj`), una pasada del depth decoder (en float32, int8 o compilada ahead-of-time para la NPU Snapdragon SM8850), un embedder de trama que convierte los 12 codigos de una trama en la siguiente entrada del decodificador, y un decoder de codec que transforma 12 tramas (0,96 s) de codigos en audio a 24 kHz. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades
- Generacion de texto a partir de texto, con razonamiento y respuesta conversacional.
- Reconocimiento automatico de voz (ASR) y transcripcion a texto.
- Sintesis de voz (TTS) y respuestas habladas, mediante bucle de aplicacion con los grafos `.tflite`.
- Conversacion por voz (voice chat) en ingles.
- Preguntas sobre una grabacion de audio (comprension de audio).
- Tool calling / function calling, segun la model card del modelo base.
- Entrada any-to-any: texto o voz de entrada; texto, voz o ambos de salida.
- Capacidades multilingues en el modelo base (18 idiomas para transcripcion, sintesis y traduccion); la conversion LiteRT solo se ha verificado en ingles.

## Casos de uso
- Asistente de voz sin conexion en Android: la aplicacion usa el `.litertlm` con LiteRT-LM y el bucle de voz para responder hablando, sin red, con un coste de 0,40 s por segundo de audio en un Galaxy S26.
- Transcripcion local de reuniones o notas de voz: el encoder de audio procesa ventanas de 30 s en 94,4 ms (Galaxy S26) o 360,7 ms (Pixel 8a), lo que permite transcribir grabaciones en el propio dispositivo sin enviar audio a la nube.
- Preguntas sobre una grabacion: el modelo acepta audio como entrada y responde en texto, util para consultar el contenido de una entrevista o un audio de campo.
- Dictado y accesibilidad: sintesis de voz local para lectores de pantalla o interfaces manos libres, con primer audio tras 0,71 s en Galaxy S26 y 1,50 s en Pixel 8a.
- Agentes locales con tool calling: integrado en una app Android que invoca funciones del sistema (calendario, clima, ajustes) sin salir del dispositivo.
- Procesamiento en Mac para prototipado: con LiteRT-LM en un M4 Max se alcanzan 167,88 tokens/s en GPU (WebGPU) y 64,19 tokens/s en CPU, adecuado para desarrollar y validar flujos antes de portarlos a movil.
- Traduccion y sintesis en el modelo base: los 18 idiomas declarados permiten transcripcion, sintesis y traduccion, aunque la conversion LiteRT solo esta verificada en ingles.

## Benchmarks y rendimiento
Rendimiento medido en la conversion LiteRT (no son benchmarks academicos):

| Dispositivo | Tarea | Ejecucion | Resultado |
|---|---|---|---|
| Galaxy S26 (SM8850) | Texto: prefill 1.024 tokens + 256 tokens | GPU | prefill 1.295,4 tokens/s; decode 40,61 tokens/s; primer token 0,81-0,82 s |
| Galaxy S26 | Audio de entrada: ventana de 30 s | GPU | 94,4 ms por ventana (3,1 ms por segundo de audio) |
| Galaxy S26 | Salida de voz | decodificador CPU, depth pass NPU, codec GPU | 0,40 s por segundo de audio; RTF 0,44; primer audio 0,71 s |
| Pixel 8a (Tensor G3) | Texto: respuestas cortas | GPU | decode 12,95 tokens/s; primer token 1,14 s |
| Pixel 8a | Audio de entrada: ventana de 30 s | GPU | 360,7 ms por ventana (12 ms por segundo de audio) |
| Pixel 8a | Salida de voz | decodificador y depth decoder CPU (int8), codec GPU | 0,81 s por segundo de audio; RTF 0,88; primer audio 1,50 s |
| Mac (M4 Max) | Texto: prefill 1.024 + 256 tokens | GPU (WebGPU) | prefill 3.898 tokens/s; decode 167,88 tokens/s; primer token 0,27 s |
| Mac (M4 Max) | Texto: prefill 1.024 + 256 tokens | CPU | prefill 354 tokens/s; decode 64,19 tokens/s; primer token 2,90 s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM y memoria: el fichero principal ocupa 1,53 GB; el conjunto completo de grafos de voz suma aproximadamente 1,14 GB adicionales (depth_proj 100,7 MB, depth pass float32 334,1 MB o int8 84,6 MB, NPU 169,6 MB, frame embed 198,3 MB, codec decoder 152,5 MB). El repositorio completo ocupa 13,0 GB.
- GPU recomendadas: GPU integrada de Snapdragon SM8850 (Galaxy S26) y Tensor G3 (Pixel 8a) para movil; GPU de Apple M4 Max para Mac. La NPU SM8850 admite el grafo depth pass compilado ahead-of-time.
- Cabe en hardware de consumo: si, en telefonos Android modernos y Mac; no se documenta soporte para GPU de escritorio dedicadas (A100, H100, RTX 4090).
- Opciones de despliegue: LiteRT-LM 0.18.1 (CPU o GPU) para texto y audio de entrada; bucle de aplicacion propio con LiteRT 2.3.0 para salida de voz. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en Galaxy S26 el decode es de 40,61 tokens/s y la sintesis de voz de 0,40 s por segundo de audio (RTF 0,44); en Pixel 8a, 12,95 tokens/s y 0,81 s por segundo de audio (RTF 0,88).

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (audio any-to-any en formato LiteRT para dispositivo) con parametros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias
- La conversion LiteRT solo se ha verificado en ingles; el soporte multilingue del modelo base (18 idiomas) no esta validado en esta version.
- La ventana de contexto esta limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- LiteRT-LM por si solo no genera voz: la sintesis requiere implementar un bucle de aplicacion con cuatro grafos adicionales, lo que anade complejidad de integracion.
- El grafo depth pass compilado para NPU solo funciona en Snapdragon SM8850 (Galaxy S26); en otros dispositivos hay que usar la variante int8 en CPU.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia LFM 1.0 (lfm1.0, "other"): es necesario revisar el fichero LICENSE antes de un uso comercial; no se detallan aqui las restricciones.
- Los sufijos de los nombres de fichero son etiquetas de build y la aplicacion debe leerlos tal cual; no deben renombrarse.
- El rendimiento medido corresponde a fechas concretas (29 y 31 de octubre de 2026) y a versiones especificas de LiteRT-LM y LiteRT; puede variar con otras versiones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/litert-community/LFM3-Audio-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Licencia: https://huggingface.co/litert-community/LFM3-Audio-2B-LiteRT/blob/main/LICENSE
- Manifiesto del fichero `.litertlm`: https://huggingface.co/litert-community/LFM3-Audio-2B-LiteRT/blob/main/litertlm_manifest.json
