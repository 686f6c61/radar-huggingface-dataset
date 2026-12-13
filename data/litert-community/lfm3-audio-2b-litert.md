# litert-community/LFM3-Audio-2B-LiteRT

## Resumen

LFM3-Audio-2B es un modelo de audio any-to-any desarrollado por Liquid AI que acepta texto o voz como entrada y produce texto, voz o ambos. Esta ficha concreta, publicada por la comunidad litert-community, es la conversion del modelo original a LiteRT-LM y TFLite para ejecucion completamente local en dispositivos moviles y Mac, sin conexion de red. El paquete incluye el decodificador en un unico fichero `.litertlm` y cuatro grafos adicionales para la sintesis de voz, ya que LiteRT-LM por si solo no genera audio.

El modelo resuelve tareas de reconocimiento automatico del habla (ASR), sintesis de voz (TTS), conversacion por voz, preguntas sobre grabaciones y llamadas a herramientas. Con 2.000 millones de parametros y una ventana de contexto de 2.048 tokens, esta pensado para inferencia en el borde (edge): el decodificador en int4 ocupa 1,53 GB y corre sobre CPU o GPU de telefonos Android y Mac. La relevancia actual reside en que permite desplegar un modelo de audio multimodal en hardware de consumo sin depender de la nube.

La model card reporta metricas concretas de rendimiento en dispositivos: 40,61 tokens/s de decodificacion en un Galaxy S26 (GPU) y 12,95 tokens/s en un Pixel 8a (GPU), con sintesis de voz a 0,40 s por segundo de audio en el primero y 0,81 s en el segundo. La licencia es LFM1.0, distinta de las licencias permisivas habituales, y el modelo solo ha sido verificado en ingles por el autor de la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de audio any-to-any de Liquid AI, convertido a LiteRT-LM; decodificador con proyeccion de profundidad para codecs de audio |
| Parametros totales | 2B (2.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | int4 (decodificador), int8 (embedder), fp16 (pesos lineales del encoder de audio), int8 y float32 en los grafos de sintesis |
| Idiomas soportados | Ingles (verificado en la conversion); la model card original de Liquid AI declara 18 idiomas para transcripcion, sintesis y traduccion, y conversacion por voz solo en ingles |
| Licencia | LFM1.0 (lfm1.0) |
| Formato de pesos | `.litertlm` (1,53 GB) y `.tflite` para los grafos de sintesis de voz |
| Tamano del repositorio | 24,2 GB |
| Pipeline | any-to-any |
| Libreria | litert-lm 0.18.1, LiteRT 2.3.0 |

## Arquitectura y entrenamiento

La conversion parte de LiquidAI/LFM3-Audio-2B, un modelo de audio de Liquid AI, y se ha realizado con litert-torch y litert-lm-builder 0.18.1. El fichero principal contiene el decodificador en int4, el embedder en int8, el encoder de audio con pesos lineales en fp16, el tokenizer y la plantilla de chat. La sintesis de voz no la realiza LiteRT-LM directamente: requiere cuatro grafos TFLite adicionales (proyeccion de profundidad, pasada del decodificador de profundidad, embedding de frame y decodificador del codec de audio) y un bucle propio en la aplicacion, porque en modo voz la siguiente entrada es una suma de 12 embeddings de codebook que LiteRT-LM no puede alimentar.

El modelo original de Liquid AI es un modelo de audio que combina reconocimiento, sintesis y conversacion; la model card de la conversion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO. Tampoco se documentan innovaciones de decodificacion especulativa ni atencion lineal en la informacion disponible. Los grafos de sintesis incluyen variantes int8 y float32, ademas de una version compilada ahead-of-time (AOT) para la NPU Snapdragon SM8850 y paquetes precompilados para Google Tensor G6 y CPU con int8 dinamico.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles verificado; la model card original declara hasta 18 idiomas para transcripcion.
- Sintesis de voz (TTS) mediante los grafos TFLite adicionales y un bucle de aplicacion; el codec genera audio a 24 kHz.
- Conversacion por voz (voice chat) en ingles, con entrada de voz y respuesta hablada o escrita.
- Preguntas sobre una grabacion: el encoder procesa ventanas de 30 s de audio (94,4 ms por ventana en Galaxy S26).
- Generacion de texto a partir de texto o de voz.
- Soporte de tool calling / function calling segun la model card del modelo original.
- Salida mixta: texto y voz en la misma respuesta.
- Capacidades multilingues limitadas en la conversion: solo ingles verificado.

## Casos de uso

- Transcripcion local en movil: el modelo convierte voz a texto sin red, con el encoder procesando ventanas de 30 s a 94,4 ms por ventana en un Galaxy S26, adecuado para notas de voz y dictado offline.
- Asistentes de voz en el dispositivo: la conversacion por voz en ingles con respuesta hablada a 0,40 s por segundo de audio permite interfaces manos libres sin enviar audio a la nube.
- Preguntas sobre grabaciones: el modelo responde a preguntas sobre un audio de hasta 30 s por ventana, util para resumir reuniones o revisar mensajes de voz.
- Accesibilidad: sintesis de voz local para lectores de pantalla y aplicaciones de comunicacion aumentativa, con latencia de primer audio de 0,71 s en Galaxy S26.
- Traduccion y transcripcion multilingue (segun la model card original): util para aplicaciones de viaje o atencion al cliente en 18 idiomas, aunque la conversion solo verifica ingles.
- Automatizacion con tool calling: integracion en asistentes que invocan funciones del sistema (calendario, clima, busqueda) a partir de comandos de voz, ejecutandose en el propio telefono.
- Prototipado en Mac: con 167,88 tokens/s de decodificacion en GPU WebGPU de un M4 Max, sirve para desarrollar y validar flujos de audio antes de desplegar en Android.

## Benchmarks y rendimiento

Datos de rendimiento en dispositivo reportados por la model card (no son benchmarks academicos):

| Dispositivo | Tarea | Resultado |
|---|---|---|
| Galaxy S26 (Snapdragon SM8850, GPU) | Prefill 1.024 tokens + 256 tokens | prefill 1.295,4 tokens/s, decodificacion 40,61 tokens/s, primer token 0,81-0,82 s |
| Galaxy S26 | Audio de entrada, ventana de 30 s | 94,4 ms por ventana (3,1 ms por segundo de audio) |
| Galaxy S26 | Sintesis de voz | 0,40 s por segundo de audio, factor de tiempo real 0,44, primer audio 0,71 s |
| Pixel 8a (Tensor G3, GPU) | Respuestas a preguntas cortas | decodificacion 12,95 tokens/s (mediana de 7 respuestas), primer token 1,14 s |
| Pixel 8a | Audio de entrada, ventana de 30 s | 360,7 ms por ventana (12 ms por segundo de audio) |
| Pixel 8a | Sintesis de voz | 0,81 s por segundo de audio, factor de tiempo real 0,88, primer audio 1,50 s |
| Mac M4 Max (GPU WebGPU) | Prefill 1.024 tokens + 256 tokens | prefill 3.898 tokens/s, decodificacion 167,88 tokens/s, primer token 0,27 s |
| Mac M4 Max (CPU) | Prefill 1.024 tokens + 256 tokens | prefill 354 tokens/s (decodificacion no disponible en la informacion) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero `.litertlm` ocupa 1,53 GB; los grafos de sintesis suman entre 84 MB y 334 MB cada uno segun la variante. El repositorio completo son 24,2 GB por incluir todas las variantes.
- GPU recomendadas: GPU integrada de Snapdragon SM8850 (Galaxy S26) y Tensor G3 (Pixel 8a); en Mac, GPU WebGPU de Apple M4 Max. No se documentan requisitos para A100, H100 o RTX 4090.
- Cabe en hardware de consumo: si, en telefonos Android de gama alta y en Mac; no se documenta soporte para GPU de escritorio dedicadas.
- Opciones de despliegue: LiteRT-LM 0.18.1 con LiteRT 2.3.0; los grafos de sintesis se ejecutan con un bucle propio en la aplicacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 40,61 tokens/s en Galaxy S26, 12,95 tokens/s en Pixel 8a, 167,88 tokens/s en Mac M4 Max; sintesis de voz a 0,40 s y 0,81 s por segundo de audio respectivamente.
- Aceleracion NPU: existe una variante AOT para la NPU Snapdragon SM8850 y paquetes para Google Tensor G6.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| LFM3-Audio-2B-LiteRT | 2B | 2.048 tokens | Ingles verificado (18 en el original) | LFM1.0 | LiteRT-LM, TFLite, movil y Mac |
| LiquidAI/LFM3-Audio-2B | 2B | no disponible | 18 (voz solo ingles) | LFM1.0 | Framework original de Liquid AI |
| Otros modelos de audio any-to-any | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no incluye comparaciones con modelos alternativos de la misma categoria, por lo que no se pueden aportar cifras de rendimiento comparadas.

## Limitaciones y advertencias

- Solo se ha verificado el ingles en esta conversion; el soporte multilingue de la model card original no esta confirmado.
- La ventana de contexto es de solo 2.048 tokens, lo que limita conversaciones largas y documentos extensos.
- LiteRT-LM no genera voz por si solo: la sintesis requiere cuatro grafos adicionales y un bucle de aplicacion, lo que aumenta la complejidad de integracion.
- El audio de entrada se procesa en ventanas de 30 s, lo que condiciona el diseno para grabaciones largas.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de sesgo en la informacion disponible.
- La licencia LFM1.0 no es permisiva por defecto: es necesario revisar el fichero LICENSE antes de un uso comercial.
- Las cifras de rendimiento dependen del dispositivo y de la variante de grafo utilizada (int8, float32 o NPU AOT).
- No se documentan requisitos ni soporte para GPUs de escritorio (A100, H100, RTX 4090).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/LFM3-Audio-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Licencia: https://huggingface.co/litert-community/LFM3-Audio-2B-LiteRT/blob/main/LICENSE
- Manifiesto LiteRT-LM: https://huggingface.co/litert-community/LFM3-Audio-2B-LiteRT/blob/main/litertlm_manifest.json
