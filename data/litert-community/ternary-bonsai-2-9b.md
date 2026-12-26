# litert-community/Ternary-Bonsai-2-9B

## Resumen

Ternary-Bonsai-2-9B es una cuantizacion de Prism ML Bonsai 2 (9B parametros, familia Qwen 3.5) a pesos ternarios int2 con tamano de bloque 128, empaquetada en un unico fichero LiteRT-LM de 4,30 GB para ejecutar en la GPU de dispositivos Android. La mantiene la comunidad litert-community y esta pensada para inferencia multimodal imagen-texto completamente local, sin conexion, en dispositivos de consumo.

La relevancia del modelo esta en su huella: comprime los pesos lineales del transformer a 2 bits con una escala compartida por cada 128 pesos, lo que permite cargar un modelo de 9B en un telefono. El autor reporta ejecuciones correctas en la GPU de un Galaxy S26, de un Pixel 11 Pro XL (via Google AI Edge Gallery) y de un Mac con M4 Max, con salidas que coinciden con la referencia en float32 en 8 de 8 preguntas cortas sobre telefono y 7 de 8 sobre Mac.

La limitacion practica principal es el backend: solo funciona en GPU. Los kernels de CPU de litert-lm 0.20.1 y 0.21.0 rechazan el tipo INT2 (`unsupported datatype (INT2)` en XNNPACK y `allow_blockwise was not true.`), con lo que el despliegue en servidor o en CPU queda descartado con este fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen 3.5) con encoder de vision; pesos lineales ternarios int2 con bloque de escala 128 |
| Parametros totales | 9B (segun nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no es un MoE, segun la informacion disponible) |
| Longitud de contexto | 2048 tokens (valor usado en todas las pruebas del autor; no se confirma un maximo mayor) |
| Tipos de cuantizacion | int2 ternario con scale por bloque de 128 pesos (cuantizacion de Gemm/Lineal); activaciones en fp16 o fp32 configurables |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`, 4.297.097.216 bytes, 4,30 GB); modelo base en safetensors/MLX (`prism-ml/Ternary-Bonsai-2-9B-mlx-2bit`) |

Datos de repo: SHA-256 del fichero `Ternary-Bonsai-2-9B_int2_gpu.litertlm` = `a586a89d52486dc8ea081d39370d1ecf0d4caf722c269c21d0103d3a4536ba15`. Tamano del repo: 4,3 GB. Descargas: 811. Likes: 0.

## Arquitectura y entrenamiento

Es un transformer denso de 9B parametros de la familia Qwen 3.5, al que se le acoplan capacidades de vision mediante un encoder que procesa imagenes y genera embeddings que se inyectan en la secuencia de texto. Sobre el modelo base de Prism ML (`prism-ml/Ternary-Bonsai-2-9B-mlx-2bit`, a su vez cuantizacion de Bonsai 2 a 2 bits) litert-community ha aplicado la conversion a LiteRT-LM, sustituyendo las capas lineales por pesos ternarios de 2 bits con una escala por cada 128 pesos, y ha empaquetado el modelo junto al encoder de vision en un unico `.litertlm`.

No se dispone de informacion sobre el corpus de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO) ni sobre una fase de "ternary-aware training" mas alla de que el modelo base ya es una cuantizacion de Bonsai 2. La model card no describe innovaciones de atencion ni decodificacion especulativa. El template de chat trae la variable `enable_thinking` (etiquetas think) que el autor desactiva en todos los ejemplos y pruebas.

## Capacidades

- Generacion de texto y respuesta a preguntas cortas: las 8 preguntas de prueba en Galaxy S26 coinciden literalmente con la referencia en float32.
- Descripcion y comprension de imagenes (image-text-to-text): etiquetado de objetos principales a partir de fotos, con descripciones que aciertan objetos pero no son identicas a la referencia.
- Conversacion multi-turno con memoria del contexto reciente: en la prueba de 3 turnos, el modelo recupera nombre y ciudad aportados por el usuario en el turno 2.
- Razonamiento breve y matematicas elementales: el ejemplo de la CLI plantea `17 + 25`, aunque las pruebas publicadas no reportan si el resultado es correcto sobre GPU.
- Modo thinking desactivable mediante `ThinkingConfig` y mediante la variable `enable_thinking` del chat template.
- Inferencia local en dispositivo (Android y macOS) con el API Python de LiteRT-LM o la API Kotlin de Android.
- Tool calling y function calling: no disponible (no se menciona en la model card).
- Capacidades de agente o multi-step reasoning planificado: no disponible.
- Idiomas: no disponibles; todas las pruebas publicadas son en ingles.

## Casos de uso

- Tutoria visual sin conexion: una aplicacion Android que recibe una foto (por ejemplo, un objeto o una captura) y responde preguntas sobre ella en local, con un fichero LiteRT-LM de 4,30 GB y la GPU del telefono como unico recurso de computo.
- Asistente de camara para accesibilidad: el modelo describe los objetos principales de una foto en una frase; el flujo de la script de ejemplo (imagen + pregunta "What is in this image?") encaja con la generacion de descripciones cortas a baja latencia.
- Chat multi-turno corto en aplicaciones de mensajeria: el contexto de 2048 tokens es suficiente para conversaciones de 2-3 intercambios, como la prueba publicada en la que el modelo recuerda nombre y ciudad del usuario.
- Integracion en Google AI Edge Gallery: el autor confirma que un usuario lo ejecuto en la GPU de un Pixel 11 Pro XL dentro de esta aplicacion, por lo que el modelo sirve como demostracion o evaluacion de modelos on-device.
- Informe local de capturas en escritorio macOS: con el API Python y `backend=lm.Backend.GPU()`, cabe un asistente de analisis de imagenes puntual en un Mac con M4 Max sin depender de la nube.
- Prototipado rapido en Python sobre LiteRT-LM: el script de ejemplo ejecuta tal cual con litert-lm 0.20.1 y litert-lm-api 0.21.0, util para validar decisiones de formato o latencia antes de portar a Android.
- Contexto: no es adecuado para pipelines de servidor en CPU ni para cargas multiusuario, porque el fichero solo funciona en GPU y los kernels de CPU rechazan int2.

## Benchmarks y rendimiento

| Prueba | Plataforma | Resultado frente a referencia float32 |
|---|---|---|
| 8 preguntas cortas | Galaxy S26 GPU (LiteRT-LM v0.20.2 CLI) | 8/8 respuestas identicas en texto |
| 8 preguntas cortas | Mac M4 Max GPU (litert-lm-api 0.21.0) | 7/8 identicas; una correcta con redaccion mas larga |
| 2 fotos | Galaxy S26 GPU | Descripcion con muchos de los mismos objetos principales, distinta redaccion |
| 2 fotos | Mac M4 Max GPU | Descripcion con muchos de los mismos objetos principales, distinta redaccion |
| Chat de 3 turnos | Galaxy S26 GPU | Turnos 1 y 2 identicos; turno 3 diverge |
| Chat de 3 turnos | Mac M4 Max GPU | Turnos 2 y 3 iguales que en telefono |
| Activaion fp32 vs fp16 | Mac M4 Max GPU | Las 8 respuestas iguales en ambos casos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. Las pruebas publicadas usan decodificacion greedy (top-k 1), thinking desactivado, contexto de 2048 tokens y salidas limitadas a 64 tokens (96 en el chat).

## Requisitos de hardware

- VRAM/RAM: del orden de 4,30 GB para cargar el fichero en memoria de la GPU; no se publica pico de memoria durante la inferencia.
- GPU validadas: Galaxy S26 (SM-S942Q), Pixel 11 Pro XL (via Google AI Edge Gallery), Mac con M4 Max.
- GPU de servidor (A100, H100, RTX 4090): no probadas en la informacion disponible; el backend debe ser GPU y el fichero esta orientado a Android.
- CPU: no soportada. litert-lm 0.20.1 falla al crear el engine (`unsupported datatype (INT2)` de XNNPACK) y litert-lm 0.21.0 falla en el primer mensaje (`allow_blockwise was not true.`); en ambos casos termina con `Failed to allocate tensors` y, en un caso publicado, con codigo de salida 0 y solo `An error occurred` en stdout.
- Despliegue: LiteRT-LM API Python (backend GPU y `vision_backend` GPU), CLI `litert_lm_advanced_main`, API Kotlin de Android y la app Google AI Edge Gallery.
- Ajustes relevantes: `max_num_tokens=2048`, `SamplerConfig(top_k=1, temperature=0.0, seed=0)`, `ThinkingConfig(enable_thinking=False)`; se recomienda un engine por conversacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / precision | Contexto | Licencia | Ejecucion local | Observaciones |
|---|---|---|---|---|---|
| litert-community/Ternary-Bonsai-2-9B | 9B, int2 ternario con bloque 128 | 2048 tokens (setup probado) | Apache 2.0 | GPU de telefono Android y macOS; CPU no soportada | Multimodal imagen-texto; fichero unico de 4,30 GB |
| prism-ml/Ternary-Bonsai-2-9B-mlx-2bit | 9B, 2 bits (MLX) | no disponible | no disponible | Apple Silicon vía MLX | Modelo base del que este repo es cuantizacion para LiteRT-LM |
| Bonsai 2 9B (float, Prism ML) | 9B, fp32 de referencia | no disponible | no disponible | Hugging Face Transformers | Usado como referencia de calidad; las respuestas de este modelo coinciden casi siempre |
| Otros modelos Qwen 3.5 9B en LiteRT-LM | 9B, cuantizacion tipica int4 | no disponible | Apache 2.0 (familia) | GPU de Android | No hay datos de comparativa publicados en este repo; la ventaja declarada de este fichero es la huella de 4,30 GB con un modelo de 9B |

Nota: la comparativa se limita a lo declarado en la model card; no se han encontrado tablas de rendimiento frente a otros modelos 9B.

## Limitaciones y advertencias

- Solo GPU: el binario publicado no arranca en CPU con litert-lm 0.20.1 ni 0.21.0; cualquier despliegue en servidor x86-64 necesita GPU.
- Falsos positivos de ejecucion: en las pruebas CSV el comando puede imprimir `An error occurred` y salir con codigo 0; hay que inspeccionar el texto de la respuesta, no el codigo de salida.
- Divergencia en turnos largos: en la prueba de chat de 3 turnos en Galaxy S26, el turno 3 difiere de la referencia float32.
- Descripciones de imagenes aproximadas: los objetos principales se nombran, pero el texto no coincide con la referencia; no es fiable para tareas con requisitos de exactitud literal.
- Contexto corto: las pruebas usan 2048 tokens y no se documenta una longitud maxima mayor; no sirve para documentos extensos ni conversaciones largas.
- Idiomas: no disponibles; solo se ha verificado ingles en las pruebas publicadas.
- Modo thinking: viene activado por defecto en el template y hay que desactivarlo explicitamente por dos vias; si no, el coste por respuesta sube.
- Un engine por conversacion: la model card advierte contra reutilizar un mismo engine para varias conversaciones encadenadas; pide mantener el patron del ejemplo.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Prism ML y del propietario de Bonsai 2, no documentadas en este repo.
- Robustez: no hay datos de sesgo, seguridad o tasa de alucinacion; con greedy y temperatura 0 la salida es determinista, pero no hay evaluacion de calidad en tareas abiertas.
- Repo con 811 descargas y 0 likes: no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Ternary-Bonsai-2-9B
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- LiteRT-LM (libreria y API): https://ai.google.dev/edge/litert (no se enlaza un repositorio concreto en la model card)
- Google AI Edge Gallery (app para Android): https://ai.google.dev/edge/gallery
