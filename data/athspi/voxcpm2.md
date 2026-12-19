# Athspi/VoxCPM2

## Resumen

VoxCPM2 es un modelo de texto a voz (TTS) de codigo abierto desarrollado por el equipo OpenBMB, publicado en el repositorio de Hugging Face bajo el identificador Athspi/VoxCPM2. Se trata de un modelo de difusion autorregresivo sin tokenizador de texto, con aproximadamente 2.290 millones de parametros, disenado para sintesis de voz multilingue de alta fidelidad con salida a 48 kHz. Su propuesta principal es combinar clonacion de voz controlable, diseno de voz a partir de descripciones en lenguaje natural y sintesis consciente del contexto, todo ello sin necesidad de etiquetas de idioma en la entrada.

El modelo resuelve un problema clasico en TTS de produccion: obtener voces naturales y expresivas en muchos idiomas sin depender de un tokenizador fonetico especifico por lengua y sin requerir audio de referencia para generar una voz nueva. Para ello integra un backbone basado en MiniCPM-4, un modulo de diseno de voz y un VAE de audio asimetrico (AudioVAE V2) que acepta referencias de 16 kHz y produce audio de 48 kHz mediante superresolucion integrada.

Es relevante ahora porque se distribuye con licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales, y porque ofrece streaming en tiempo real con un factor de tiempo real (RTF) de aproximadamente 0,30 en una RTX 4090, reducible a ~0,13 con Nano-VLLM. El modelo fue entrenado con mas de 2 millones de horas de audio multilingue y cubre 30 idiomas, incluidos varios dialectos del chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion autorregresiva sin tokenizador (LocEnc -> TSLM -> RALM -> LocDiT), backbone MiniCPM-4 |
| Parametros totales | 2.290.004.544 (~2,29 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens de secuencia maxima (tasa de tokens LM de 6,25 Hz) |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | 30 idiomas: arabe, birmano, chino, danes, neerlandes, ingles, finlandes, frances, aleman, griego, hebreo, hindi, indonesio, italiano, japones, jemer, coreano, lao, malayo, noruego, polaco, portugues, ruso, espanol, suajili, sueco, tagalo, tailandes, turco y vietnamita; mas dialectos del chino (sichuanes, cantoness, wu, dongbei, henan, shaanxi, shandong, tianjin, minnan) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 5,0 GB) |

## Arquitectura y entrenamiento

VoxCPM2 emplea una arquitectura de difusion autorregresiva sin tokenizador de texto, compuesta por cuatro modulos encadenados: LocEnc (codificador local), TSLM (modelo de lenguaje de texto a habla), RALM (modelo de lenguaje autorregresivo de audio) y LocDiT (difusion local). El backbone esta basado en MiniCPM-4 y suma en total unos 2,29 mil millones de parametros. La salida de audio se gestiona mediante AudioVAE V2, un VAE asimetrico que codifica referencias a 16 kHz y decodifica a 48 kHz con superresolucion integrada, de modo que no hace falta un upsampler externo para obtener audio de calidad de estudio.

El modelo fue entrenado con mas de 2 millones de horas de habla multilingue. La tasa de tokens del modelo de lenguaje es de 6,25 Hz y la longitud maxima de secuencia es de 8192 tokens. La inferencia se controla con parametros como `cfg_value` (por defecto 2,0) e `inference_timesteps` (por defecto 10), lo que permite ajustar el compromiso entre calidad y velocidad. El modelo soporta streaming nativo mediante `generate_streaming` y se distribuye con la libreria `voxcpm`, que requiere Python >= 3.10, PyTorch >= 2.5.0 y CUDA >= 12.0. No se documenta en la informacion disponible si hubo RLHF o DPO durante el entrenamiento.

## Capacidades

- Sintesis de voz multilingue en 30 idiomas sin necesidad de etiqueta de idioma: el texto de entrada se procesa directamente en el idioma detectado.
- Diseno de voz (voice design): genera una voz nueva a partir de una descripcion en lenguaje natural (genero, edad, tono, emocion, ritmo) sin audio de referencia.
- Clonacion de voz controlable: clona una voz a partir de un clip corto y permite guiar estilo (emocion, ritmo, expresion) preservando el timbre.
- Clonacion de maxima fidelidad ("ultimate cloning"): acepta audio de referencia junto con su transcripcion exacta para clonacion por continuacion de audio, reproduciendo matices vocales.
- Salida de audio a 48 kHz de calidad de estudio con superresolucion integrada desde referencias de 16 kHz.
- Sintesis consciente del contexto: infiere prosodia y expresividad a partir del contenido del texto.
- Streaming en tiempo real con RTF de ~0,30 en RTX 4090 y ~0,13 con Nano-VLLM.
- Soporte de dialectos del chino (sichuanes, cantoness, wu, dongbei, henan, shaanxi, shandong, tianjin, minnan).
- No se documentan capacidades de vision, audio de entrada distinto de la referencia de voz, tool calling ni razonamiento multi-paso, ya que es un modelo especificamente de texto a voz.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede generar respuestas habladas naturales en 30 idiomas con prosodia adaptada al contenido, y su streaming en tiempo real permite integrarlo en sistemas de respuesta por voz con latencia baja.
- Audiolibros y narracion: con 48 kHz de salida y sintesis consciente del contexto, es adecuado para narrar textos largos con entonacion expresiva y sin necesidad de etiquetas de idioma por fragmento.
- Clonacion de voz para doblaje y localizacion: la clonacion controlable permite reproducir el timbre de un locutor y ajustar emocion y ritmo para doblar contenido en varios idiomas manteniendo consistencia de voz.
- Diseno de voces para asistentes y personajes: el diseno de voz a partir de descripciones en lenguaje natural permite crear voces nuevas (genero, edad, tono) sin disponer de grabaciones previas, util en videojuegos, IVR y contenidos interactivos.
- Accesibilidad y lectura de contenidos: conversion de texto a voz de alta fidelidad para lectores de pantalla, articulos y documentacion, con soporte de 30 idiomas y dialectos del chino.
- Generacion de audio para medios y publicidad: produccion de locuciones y piezas de audio con control de estilo (ritmo, emocion) mediante guias entre parentesis en el texto, reduciendo la dependencia de estudios de grabacion.
- Prototipado de experiencias conversacionales: el streaming y el RTF bajo (~0,13 con Nano-VLLM) permiten construir demos y prototipos de agentes de voz en tiempo real sobre una unica GPU consumer de gama alta.

## Benchmarks y rendimiento

La model card indica que VoxCPM2 alcanza resultados estado del arte o competitivos en los principales benchmarks de TTS zero-shot y controlable (Seed-TTS-eval, CV3-eval, InstructTTSEval, MiniMax Multilingual Test), pero remite al repositorio de GitHub para las tablas completas. En la informacion proporcionada no se incluyen los valores numericos de esos benchmarks.

| Benchmark | Resultado | Notas |
|---|---|---|
| Seed-TTS-eval | No disponible en la informacion proporcionada | Remite al repositorio de GitHub |
| CV3-eval | No disponible en la informacion proporcionada | Remite al repositorio de GitHub |
| InstructTTSEval | No disponible en la informacion proporcionada | Remite al repositorio de GitHub |
| MiniMax Multilingual Test | No disponible en la informacion proporcionada | Remite al repositorio de GitHub |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB segun la model card, con pesos en bfloat16.
- GPU recomendadas: NVIDIA RTX 4090 para el rendimiento de referencia (RTF ~0,30 estandar y ~0,13 con Nano-VLLM). No se documentan resultados en A100, H100 ni otras GPU en la informacion disponible.
- Cabe en GPU consumer: si, con ~8 GB de VRAM es compatible con tarjetas consumer de gama alta como la RTX 4090; no se especifican modelos de gama media o baja.
- Opciones de despliegue: libreria oficial `voxcpm` (pip install voxcpm), con soporte de streaming mediante `generate_streaming`; aceleracion con Nano-VLLM (repositorio nanovllm-voxcpm). No se documentan integraciones con vLLM estandar, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: RTF de ~0,30 en RTX 4090 en modo estandar y ~0,13 con Nano-VLLM, lo que indica generacion mas rapida que el tiempo real. No se proporcionan valores absolutos de latencia ni throughput en segundos de audio por segundo.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (TTS multilingue con clonacion y diseno de voz) para construir una comparativa con cifras verificables. La model card menciona benchmarks frente a otros sistemas (Seed-TTS-eval, CV3-eval, InstructTTSEval, MiniMax Multilingual Test), pero no incluye los nombres ni los valores de los modelos comparados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxCPM2 | ~2,29 B | 8192 tokens | No disponible (remite a GitHub) | Apache-2.0 | Hugging Face (Athspi/VoxCPM2) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado con 2 millones de horas de habla multilingue, es razonable esperar sesgos derivados de la distribucion del corpus, pero no se cuantifican.
- Riesgo de alucinacion: no se documenta para TTS, aunque en sintesis de voz el riesgo se manifiesta como prosodia incorrecta, pronunciacion erronea o artefactos en textos fuera de dominio; no hay datos publicados al respecto.
- Limitaciones de contexto o idioma: la secuencia maxima es de 8192 tokens a 6,25 Hz, lo que limita la duracion de las sintesis por llamada; el soporte se limita a los 30 idiomas y dialectos listados, sin garantia para otros.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones adicionales, pero conviene verificar las obligaciones de atribucion y las condiciones de la libreria `voxcpm` y de Nano-VLLM.
- Caveats para produccion: el modelo requiere Python >= 3.10, PyTorch >= 2.5.0 y CUDA >= 12.0; el repositorio tiene 5,0 GB; no se documentan cuantizaciones oficiales (GGUF u otras) para reducir VRAM por debajo de ~8 GB; la clonacion de voz plantea consideraciones legales y eticas sobre consentimiento y uso de la voz de terceros que deben gestionarse en produccion.
- El identificador del repositorio (Athspi/VoxCPM2) no coincide con el usado en los ejemplos de la model card (`openbmb/VoxCPM2`), por lo que conviene verificar la ruta correcta de descarga antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Athspi/VoxCPM2
- GitHub: https://github.com/OpenBMB/VoxCPM
- Documentacion: https://voxcpm.readthedocs.io/en/latest/
- Demo en vivo: https://huggingface.co/spaces/OpenBMB/VoxCPM-Demo
- Pagina de muestras de audio: https://openbmb.github.io/voxcpm2-demopage
- Discord: https://discord.gg/KZUx7tVNwz
- Nano-VLLM para VoxCPM: https://github.com/a710128/nanovllm-voxcpm
- Wiki de MiniCPM: https://openbmb.cn/docs/
- Paper (arXiv): 2509.24650
