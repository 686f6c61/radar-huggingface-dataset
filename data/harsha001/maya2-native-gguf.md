# Harsha001/Maya2-Native-GGUF

## Resumen

Maya2-Native-GGUF es la version cuantizada en formato GGUF del modelo de sintesis de voz (text-to-speech) maya-research/maya2-native, publicada por el usuario Harsha001. El modelo original es un sistema TTS multilingue centrado en lenguas indicas, con soporte para doce idiomas (asames, bengali, ingles, gujarati, hindi, kannada, malayalam, marati, oriya, punyabi, tamil y telugu) y veinte voces predefinidas. Esta publicacion empaqueta el backbone y los modulos auxiliares en ficheros GGUF para ejecutarse con el fork ROCmFPX de llama.cpp, un runtime nativo en C++ (ggml) sin dependencias de Python ni PyTorch.

El pipeline completo consta de tres piezas: un backbone basado en Qwen3 de 28 capas que predice el primer codigo de cada trama de audio, un decodificador de profundidad con 44 capas transformer agrupadas en 11 bloques que predice los codigos 1 a 31 de la trama, y el decodificador de audio Mimi de kyutai que convierte los 32 codigos por trama en audio a 24 kHz. El modelo completo suma 1.812.042.752 parametros y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que permite ejecutar TTS indico de calidad en hardware modesto, incluido CPU, Vulkan (AMD Strix Halo y otras GPU) y CUDA, con ficheros de backbone de entre 1,3 GB y 3,6 GB segun cuantizacion. El autor reporta velocidades de unas 40 tramas por segundo en una NVIDIA GB10, es decir, 3,2 veces mas rapido que tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3 de 28 capas + decodificador de profundidad (44 capas transformer en 11 grupos) + decodificador de audio Mimi (kyutai) |
| Parametros totales | 1.812.042.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (ROCmFPX 8-bit), Q6_K (ROCmFPX 6-bit), Q4_0 (ROCmFP4-FAST 4-bit para Strix Halo), BF16, F32 (referencia) |
| Idiomas soportados | as, bn, en, gu, hi, kn, ml, mr, or, pa, ta, te (12 idiomas) |
| Licencia | Apache 2.0 (modelo); CC-BY 4.0 (decodificador Mimi); MIT (runtime ROCmFPX/llama.cpp) |
| Formato de pesos | GGUF (backbone y mmproj separados) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de generacion de audio por tramas con dos etapas autoregresivas. El backbone, derivado de Qwen3 con 28 capas, recibe el texto y predice el codigo 0 de cada trama de audio. A continuacion, el decodificador de profundidad, compuesto por 44 capas transformer pequenas organizadas en 11 grupos, predice los codigos 1 a 31 de la misma trama de forma condicionada. Finalmente, el decodificador Mimi de kyutai transforma los 32 codigos por trama en audio a 24 kHz. El modelo genera 12,5 tramas por segundo de audio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que los ajustes de muestreo y la regla de parada siguen la implementacion de referencia del modelo original. La publicacion GGUF no introduce cambios en la arquitectura, sino que cuantiza el modelo base y lo adapta al runtime ROCmFPX, un fork de llama.cpp que anade escalas por tensor para las cuantizaciones ROCmFPX.

## Capacidades

- Sintesis de voz (text-to-speech) multilingue en 12 idiomas: asames, bengali, ingles, gujarati, hindi, kannada, malayalam, marati, oriya, punyabi, tamil y telugu.
- Veinte voces predefinidas seleccionables mediante prefijo en el prompt: Ahana (por defecto), Vaidehi, Malini, Charvi, Jahnavi, Anirban, Nakul, Vasant, Siddhant, Satvik, Abhay, Nivedita, Ishwari, Ritvik, Vrinda, Sreekar, Kayal, Shaunak, Akshat y Tanushree.
- Generacion determinista mediante semilla (`-s <seed>`), que produce el mismo audio en ejecuciones repetidas.
- Ejecucion nativa en C++ (ggml) sin Python ni PyTorch, sobre CPU, Vulkan (incluido AMD Strix Halo) y CUDA.
- Salida de audio a 24 kHz mediante el decodificador Mimi.
- No se mencionan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; el modelo esta especializado exclusivamente en TTS.

## Casos de uso

- Audiolibros y narracion en lenguas indicas: el modelo permite generar narracion en hindi, tamil, telugu, bengali y otros ocho idiomas con veinte voces distintas, lo que facilita producir audiolibros con voces diferenciadas por personaje o seccion usando el prefijo de voz en el prompt.
- Sistemas de atencion al cliente en India: al soportar doce idiomas y ejecutarse en CPU o GPU modestas, puede integrarse en centralitas telefonicas o chatbots para sintetizar respuestas en el idioma del usuario sin depender de servicios en la nube.
- Accesibilidad y lectura de contenido: conversion de articulos, noticias o documentacion a audio en ingles y lenguas indicas para usuarios con discapacidad visual o para consumo en movilidad.
- Generacion de locuciones para video y publicidad: produccion de pistas de voz para videos explicativos, anuncios o contenido educativo en varios idiomas con una sola infraestructura, seleccionando la voz mas adecuada al registro.
- Integracion en pipelines de CI/CD para pruebas de audio: la generacion determinista con semilla y la ejecucion nativa sin Python permiten crear pruebas automatizadas de regresion de audio en entornos de integracion continua.
- Despliegue en hardware de consumo y mini-PC: los ficheros de 1,3 GB (4-bit) y 1,5 GB (6-bit) permiten ejecutar TTS en equipos con AMD Strix Halo o GPU consumer mediante Vulkan, sin necesidad de GPU de datacenter.
- Prototipado de asistentes de voz locales y privados: al no requerir servicios externos, el modelo encaja en escenarios con requisitos de privacidad o conectividad limitada, como dispositivos edge o entornos sanitarios y educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica una tabla de fidelidad frente a la referencia en PyTorch (teacher forcing, frase de prueba en ingles, 54 tramas):

| Backbone / mmproj | Coseno logits backbone | Coseno logits depth | Coseno audio | Coincidencias top choice |
|---|---|---|---|---|
| F32 / F32 | 0,9999998 | 0,9999999 | 0,9999999 | 55 / 55 |
| BF16 / BF16 | 0,999997 | 0,99999 | 0,9999995 | 55 / 55 |
| Q8_0 / Q8_0 | 0,9997 | 0,9995 | 0,99999 | 54 / 55 |
| Q4_K_M / Q8_0 | 0,986 | 0,994 | 0,99999 | 50 / 55 |

El autor indica que Whisper transcribe palabra por palabra la salida libre en ingles de todas las cuantizaciones. En hindi se comprobo con tres semillas. Para los backbones ROCmFPX (20 de noviembre, mmproj Q8_0, semilla 1, CPU), Whisper small reconocio palabra por palabra dos frases en ingles generadas con los ficheros BF16, 6-bit y 4-bit de Strix; con el fichero 8-bit escucho "With a quick brown fox" en lugar de "The quick brown fox" (2 de 37 palabras). El autor advierte que la tabla de teacher forcing no se ha repetido aun para los ficheros ROCmFPX.

En cuanto a velocidad, en una NVIDIA GB10 con CUDA y Q4_K_M se alcanzan unas 40 tramas por segundo, 3,2 veces mas rapido que tiempo real (el modelo genera 12,5 tramas por segundo de audio). No se dispone de cifras de latencia o throughput para Strix Halo Vulkan.

## Requisitos de hardware

- VRAM/tamano en disco estimado: backbone Q4_0 ROCmFP4-FAST 1,3 GB; backbone Q6_K ROCmFPX 1,5 GB; backbone Q8_0 ROCmFPX 1,9 GB; backbone BF16 3,6 GB. El mmproj ocupa 0,8 GB en Q8_0 o 1,5 GB en BF16. Se necesita un backbone y un mmproj.
- GPU recomendadas: NVIDIA GB10 (medido a ~40 tramas/s con CUDA y Q4_K_M), AMD Strix Halo con Vulkan (soporte nativo de los ficheros ROCmFP4-FAST), y cualquier GPU con soporte Vulkan o CUDA.
- GPU consumer: si cabe en GPU consumer y en iGPU de Strix Halo; el fichero de 4-bit (1,3 GB) mas mmproj Q8_0 (0,8 GB) suma unos 2,1 GB, asequible para GPUs consumer de gama media y para memoria unificada de Strix Halo.
- Opciones de despliegue: ROCmFPX (fork de llama.cpp con binario `llama-tts`), compilado con `-DGGML_VULKAN=ON` o CUDA. Los backbones ROCmFPX requieren este fork por sus escalas por tensor; los ficheros Q8_0 y Q4_K_M anteriores al 20 de noviembre son compatibles con llama.cpp estandar. No se menciona soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: ~40 tramas/s en GB10 con CUDA y Q4_K_M (3,2x tiempo real). Cifras de Strix Halo Vulkan pendientes de la comunidad.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas. Como referencia de categoria, el modelo original maya-research/maya2-native es la unica alternativa directa documentada; no se han encontrado en la informacion disponible otros modelos TTS indicos comparables con datos de rendimiento verificables.

## Limitaciones y advertencias

- La evaluacion de fidelidad se ha realizado con una unica frase de prueba en ingles (54 tramas) y con tres semillas en hindi; no hay evaluacion sistematica en los otros diez idiomas.
- La generacion es estocastica: el autor advierte que ficheros distintos producen muestras distintas incluso con la misma semilla, y que el fichero 8-bit ROCmFPX mostro un error de transcripcion de 2 palabras de 37 en la prueba con Whisper.
- La tabla de fidelidad de teacher forcing no se ha repetido para los backbones ROCmFPX, por lo que su degradacion respecto a la referencia no esta cuantificada.
- Los backbones ROCmFPX requieren el fork ROCmFPX de llama.cpp; no funcionan con llama.cpp estandar.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de robustez; al ser un modelo TTS, el riesgo de alucinacion se manifiesta como errores de pronunciacion o transcripcion, no como contenido inventado.
- Licencias: el modelo es Apache 2.0, pero el decodificador Mimi de kyutai es CC-BY 4.0, lo que exige atribucion; el runtime ROCmFPX/llama.cpp es MIT. Verificar el cumplimiento de la atribucion CC-BY en despliegues comerciales.
- No hay datos publicados de longitud de contexto ni de latencia en Strix Halo Vulkan.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Harsha001/Maya2-Native-GGUF
- Modelo base: https://huggingface.co/maya-research/maya2-native
- Runtime ROCmFPX: https://github.com/HV3002/ROCmFPX
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Decodificador de audio Mimi: https://huggingface.co/kyutai/mimi
- Modelo relacionado mencionado en la model card (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
