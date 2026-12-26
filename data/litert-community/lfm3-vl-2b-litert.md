# litert-community/LFM3-VL-2B-LiteRT

## Resumen

LFM3-VL-2B-LiteRT es la conversion a LiteRT-LM del modelo vision-lenguaje LFM3-VL-2B de Liquid AI, orientado a inferencia en dispositivo (on-device) en moviles, ordenadores portatiles y Mac. El modelo original tiene 1.92B de parametros en total: un decodificador de lenguaje LFM3 de 1.73B, un codificador de vision de 164M y un proyector de 25M, y procesa texto e imagenes (el video no esta incluido en estos ficheros).

La relevancia de esta publicacion radica en que ofrece pesos ya cuantizados en formato `.litertlm` listos para ejecutarse con LiteRT-LM en GPUs de telefono, GPUs de Mac y CPU, con ficheros de entorno a 2 GB en int4 frente a 4.44 GB en fp16. Segun la model card, en una GPU de Galaxy S26 el fichero int4 decodifica 37.88 tokens/s tras un prefill de 1.024 tokens, frente a 14.96 tokens/s del fichero fp16, lo que permite desplegar un VLM multimodal con razonamiento en modo "think" en hardware de consumo.

El repositorio (47.7 GB en total, con cuatro ficheros `.litertlm`, paquetes AOT para NPU y paquetes de CPU) esta mantenido por litert-community sobre el modelo base LiquidAI/LFM3-VL-2B, con licencia LFM 1.0 y soporte declarado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje hibrida: decodificador LFM3 de 24 capas (13 convoluciones cortas con compuerta, 5 atenciones de ventana deslizante, 6 atenciones globales), codificador de vision de 14 capas (8 convoluciones 2D con profundidad y compuerta, 6 atenciones bidireccionales) y proyector |
| Parametros totales | 1.92B (1.73B decodificador de texto + 164M codificador de vision + 25M proyector) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 2.048 tokens en `LFM3-VL-2B_int4.litertlm`, `_int4_gpu_composite_v0210` y `_f16`; 4.096 tokens en `LFM3-VL-2B_int4_ctx4096.litertlm`. Una imagen equivale a 256 tokens a 512 x 512 |
| Tipos de cuantizacion | int4 (pesos en bloques de 32) con proyeccion de salida int8 y tabla de embeddings en int8; fp16 para pesos del decodificador; vision encoder en fp32 y adaptador en fp16; paquetes AOT con int8 dinamico para CPU |
| Idiomas soportados | Ingles (`en`) |
| Licencia | LFM 1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | `.litertlm` (LiteRT-LM / TFLite), mas manifiesto `litertlm_manifest.json` |

Ficheros principales:

| Fichero | Uso recomendado | Tamano |
|---|---|---|
| `LFM3-VL-2B_int4.litertlm` | GPU de telefono y CPU de ordenador | 2.07 GB |
| `LFM3-VL-2B_int4_ctx4096.litertlm` | Igual que el anterior, con contexto de 4.096 tokens | 2.07 GB |
| `LFM3-VL-2B_int4_gpu_composite_v0210.litertlm` | GPU de Mac con LiteRT-LM 0.21.0 o superior | 2.08 GB |
| `LFM3-VL-2B_f16.litertlm` | Referencia en precision fp16 | 4.44 GB |

## Arquitectura y entrenamiento

El decodificador de lenguaje sigue un diseno hibrido de 24 capas que combina 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atencion de ventana deslizante y 6 capas de atencion global. Esta mezcla reduce el coste de la atencion completa y encaja con el despliegue en GPU y NPU de movil. El codificador de vision tiene 14 capas: 8 convoluciones 2D con profundidad y compuerta seguidas de 6 capas de atencion bidireccional; un proyector de 25M conecta las representaciones visuales con el espacio del decodificador de texto.

La conversion a LiteRT-LM se ha realizado con `litert-torch` (release 0.10.0 para el codificador de vision y commit f61d0b7 de la rama main para el decodificador de texto) y `litert-lm-builder` 0.18.1 para LiteRT-LM 0.18.1, mas una exportacion adicional con operaciones composite de GPU para LiteRT-LM 0.21.0. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El modelo tiene por defecto un modo de razonamiento que piensa dentro de un bloque de etiquetas think antes de responder; la model card indica que el modelo fue evaluado con el pensamiento activado y desactivado.

## Capacidades

- Comprension de texto e imagenes (image-text-to-text); una imagen se tokeniza en 256 tokens a 512 x 512.
- Generacion de texto y razonamiento multimodal, con modo de pensamiento (etiquetas think) activado por defecto que puede desactivarse.
- Respuesta a preguntas visuales de respuesta unica: segun la model card, el modelo acerto el 100% de las 7 preguntas planteadas en Galaxy S26, 7 en Pixel 8a y 18 en un Mac, tanto con pensamiento activado como desactivado.
- Tareas espaciales sobre imagen: con el fichero de contexto 4.096 y pensamiento activado, acerto 21 de 30 peticiones de localizacion de objetos en una foto, frente a 17 de 30 del fichero de 2.048 tokens.
- El modelo base lee texto, imagenes y video; los ficheros LiteRT de este repositorio no incluyen video.
- Soporte de tool calling, function calling o agentes: no disponible en la informacion proporcionada.
- Idiomas: ingles unicamente.

## Casos de uso

- Asistente visual en aplicaciones moviles: integracion en apps Android/iOS mediante LiteRT-LM para describir fotos, leer texto en imagenes o responder preguntas sobre una imagen capturada, con 2 GB de pesos int4 que caben en la memoria de un telefono de gama alta.
- Accesibilidad en el dispositivo: lectura en voz alta del contenido de imagenes o documentos fotografios sin enviar datos a la nube, usando el codigo abierto del fichero int4 y el modo de pensar desactivado para minimizar latencia.
- Router o filtro visual en pipelines de camara: clasificacion y descripcion rapida de fotogramas en una GPU de movil (37.88 tokens/s de decodificacion tras prefill en Galaxy S26), apta para asistentes de camara que describen escenas en tiempo casi real.
- Localizacion de objetos en imagenes para interfaces de realidad aumentada: el fichero `int4_ctx4096` responde donde colocar o localizar un objeto (21 de 30 aciertos en la prueba de la model card) gracias al contexto de 4.096 tokens que evita quedarse sin espacio en cadenas de razonamiento largas.
- Despliegue en portatil de desarrollo sin GPU dedicada: con el fichero int4 en CPU, un desarrollador puede prototipar una aplicacion multimodal local en Mac o PC para validar prompts y plantillas antes de portarlo a movil.
- Redaccion de descripciones de producto a partir de fotos: un flujo automatizado que consume la imagen de producto (512 x 512, 256 tokens) y genera texto descriptivo en ingles; el modelo es adecuado por su tamano reducido y su consumo de memoria de 2 GB en int4.
- Evaluacion de documentacion escaneada en entornos sin conectividad: el modelo, al procesar texto e imagen, puede extraer y resumir contenido de capturas o formularios en dispositivos aislados, con las limitaciones de idioma (solo ingles) y de resolucion de imagen (512 x 512).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados son medidas de decodificacion y de exactitud sobre pruebas propias:

| Medicion | Valor | Hardware / fichero |
|---|---|---|
| Decodificacion tras prefill de 1.024 tokens | 37.88 tokens/s | Galaxy S26 GPU, `LFM3-VL-2B_int4.litertlm` (2026-10-31) |
| Decodificacion tras prefill de 1.024 tokens | 14.96 tokens/s | Galaxy S26 GPU, `LFM3-VL-2B_f16.litertlm` (2026-10-31) |
| Decodificacion tras prefill de 1.024 tokens | 34.35 tokens/s | Galaxy S26 GPU, `LFM3-VL-2B_int4_ctx4096.litertlm` (2026-11-01) |
| Decodificacion tras prefill de 1.024 tokens | 37.65 tokens/s | Galaxy S26 GPU, `LFM3-VL-2B_int4.litertlm` (2026-11-01) |
| Preguntas visuales con respuesta unica | 7/7 (Galaxy S26), 7/7 (Pixel 8a), 18/18 (Mac) | Con pensamiento activado y desactivado |
| Localizacion de objetos en foto | 21/30 con contexto 4.096, 17/30 con contexto 2.048 | Mac GPU, 2026-11-01 |

## Requisitos de hardware

- Memoria necesaria en inferencia: 2.07 GB para los ficheros int4 y 4.44 GB para el fichero fp16, segun el tamano de los `.litertlm`.
- GPU de telefono: Galaxy S26 (GPU) y Pixel 8a (GPU) son los dispositivos de prueba de la model card; en Pixel 8a el fichero fp16 queda al limite de la memoria del telefono.
- GPU de Mac: el fichero `LFM3-VL-2B_int4_gpu_composite_v0210.litertlm` esta pensado para GPU de Mac con LiteRT-LM 0.21.0 o superior; los ficheros int4 sin composite funcionan en LiteRT-LM 0.20.2 o anterior.
- CPU: existe un paquete AOT de CPU con int8 dinamico para ejecucion en ordenadores sin GPU; en Mac, el fichero int4 decodifica mas rapido que el fp16, aunque hace el prefill de un prompt de texto de 1.024 tokens mas lento.
- NPU de telefono: paquetes AOT precompilados para Snapdragon SM8850 y Google Tensor G6 (no se detalla su tamano en la informacion disponible).
- Frameworks de despliegue: LiteRT-LM (libreria `litert-lm`, versiones 0.18.1 y 0.21.0 mencionadas), con `litert-torch` y `litert-lm-builder` como herramientas de conversion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 37.88 tokens/s en GPU de Galaxy S26 con el fichero int4 tras prefill de 1.024 tokens; sin datos de latencia extremo a extremo ni de NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-LiteRT (esta ficha) | 1.92B totales | 2.048 o 4.096 tokens | LFM 1.0 | LiteRT-LM, ficheros `.litertlm` de 2.07 GB | Conversion cuantizada para on-device de LiquidAI/LFM3-VL-2B |
| LiquidAI/LFM3-VL-2B | 1.92B totales | No disponible | LFM 1.0 | Hugging Face, pesos del modelo base | Modelo de origen; lee texto, imagen y video |
| LFM3-VL-2B en fp16 (fichero `_f16.litertlm`) | 1.92B totales | 2.048 tokens | LFM 1.0 | En el mismo repositorio, 4.44 GB | Decodifica 14.96 tokens/s en Galaxy S26 GPU frente a 37.88 del int4 |

No se dispone en la informacion proporcionada de comparativas con otros VLM de tamano similar (por ejemplo, modelos de 2B de otros autores).

## Limitaciones y advertencias

- Idioma: solo ingles; no hay soporte declarado de castellano ni de otros idiomas.
- Video: aunque el modelo base LFM3-VL-2B lee texto, imagenes y video, los ficheros LiteRT de este repositorio solo aceptan texto e imagen.
- Resolucion de imagen: cada imagen se reduce a 256 tokens a 512 x 512, lo que limita la lectura de texto pequeno o detalles finos.
- Contexto: los ficheros por defecto tienen 2.048 tokens; con pensamiento activado, las respuestas largas pueden agotar el contexto (en la prueba de localizacion, el fichero de 2.048 tokens se quedo sin espacio en 7 de 30 peticiones). Solo `int4_ctx4096` dispone de 4.096 tokens.
- Licencia LFM 1.0: es una licencia propia con condiciones; debe revisarse antes de uso comercial. Los paquetes NPU AOT estan restringidos a Snapdragon SM8850 y Google Tensor G6.
- Cifras de exactitud: las pruebas de la model card se basan en conjuntos pequenos (7, 7, 18 y 30 peticiones) y no sustituyen a una evaluacion con benchmarks estandar.
- Riesgo de alucinacion: no se documenta ningun estudio especifico; como en cualquier VLM de 2B en int4, conviene validar las respuestas en produccion.
- Compatibilidad de ficheros: mezclar el fichero composite con versiones de LiteRT-LM anteriores a 0.21.0 o usar el fichero estandar con el motor de GPU composite puede no funcionar; hay que elegir el fichero segun la version del runtime.
- Repositorio de 47.7 GB: incluye paquetes AOT y artefactos auxiliares; descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Licencia: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT/blob/main/LICENSE
- Fichero `LFM3-VL-2B_int4.litertlm`: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT/blob/main/LFM3-VL-2B_int4.litertlm
- Fichero `LFM3-VL-2B_int4_gpu_composite_v0210.litertlm`: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT/blob/main/LFM3-VL-2B_int4_gpu_composite_v0210.litertlm
- Manifiesto de ficheros: `litertlm_manifest.json` en el repositorio (https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT/blob/main/litertlm_manifest.json)
- Imagenes de demostracion: carpeta `fixtures/` del repositorio
