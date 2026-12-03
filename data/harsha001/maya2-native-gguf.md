# Harsha001/Maya2-Native-GGUF

## Resumen

Maya2-Native-GGUF es una distribucion en formato GGUF del modelo de sintesis de voz (text-to-speech) multilingue maya-research/maya2-native, publicada por el usuario Harsha001. El modelo original esta orientado a la generacion de audio en 12 idiomas, con especial enfasis en lenguas indias (hindi, bengali, tamil, telugu, kannada, malayalam, marati, guyarati, punyabi, oriya, asames) ademas del ingles. Esta version GGUF permite ejecutar el modelo sin Python ni PyTorch, mediante un runtime nativo en C++ (ggml) a traves de un fork de llama.cpp denominado ROCmFPX.

El modelo emplea una arquitectura en tres etapas: un backbone basado en Qwen3 de 28 capas que predice el primer codigo de cada fotograma de audio, un decodificador de profundidad compuesto por 44 capas transformer pequenas agrupadas en 11 grupos que predice los codigos 1 a 31 del fotograma, y el decodificador de audio Mimi de Kyutai que convierte los 32 codigos por fotograma en audio a 24 kHz. El total de parametros del modelo es de aproximadamente 1.812 millones.

La relevancia de esta publicacion radica en que facilita el despliegue del modelo en hardware de consumo y en GPUs AMD mediante Vulkan, sin depender del stack de PyTorch. Incluye cuantizaciones especificas para Strix Halo (ROCmFP4-FAST) y variantes de 8 y 6 bits, ademas de versiones en BF16. El repositorio acumula 3400 descargas y esta licenciado bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3 (28 capas) + decodificador de profundidad (44 capas en 11 grupos) + decodificador de audio Mimi (Kyutai) |
| Parametros totales | 1.812.042.752 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_0 (ROCmFP4-FAST para Strix Halo), BF16 |
| Idiomas soportados | as, bn, en, gu, hi, kn, ml, mr, or, pa, ta, te |
| Licencia | Apache 2.0 (modelo); Mimi: CC-BY 4.0; runtime ROCmFPX: MIT |
| Formato de pesos | GGUF (llama.cpp / ROCmFPX) |

## Arquitectura y entrenamiento

El modelo es un sistema TTS de dos etapas neuronales mas un decodificador de audio. El backbone, basado en Qwen3 con 28 capas, procesa el texto de entrada y predice el codigo 0 de cada fotograma de audio. Un decodificador de profundidad, formado por 44 capas transformer pequenas organizadas en 11 grupos, predice los codigos 1 a 31 del mismo fotograma. Finalmente, el decodificador Mimi de Kyutai transforma los 32 codigos por fotograma en audio PCM a 24 kHz. El modelo genera 12,5 fotogramas de audio por segundo.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que los ajustes de muestreo y la regla de parada siguen la implementacion de referencia del modelo original.

La innovacion principal de esta publicacion es la portabilidad del runtime: la implementacion ROCmFPX, construida sobre llama.cpp, permite ejecutar el modelo en CPU, Vulkan (incluida AMD Strix Halo) y CUDA sin Python ni PyTorch. Las cuantizaciones ROCmFPX incorporan escalas por tensor que requieren el fork especifico. La model card reporta una validacion por teacher forcing frente a la referencia en PyTorch: con Q8_0/Q8_0 la similitud coseno de logits del backbone es 0,9997 y coinciden 54 de 55 elecciones top; con Q4_K_M/Q8_0 la similitud baja a 0,986 y coinciden 50 de 55.

## Capacidades

- Sintesis de voz multilingue en 12 idiomas: ingles, hindi, bengali, tamil, telugu, kannada, malayalam, marati, guyarati, punyabi, oriya y asames.
- Generacion de audio a 24 kHz mediante el decodificador Mimi.
- Soporte de 20 voces predefinidas (Ahana, Vaidehi, Malini, Charvi, Jahnavi, Anirban, Nakul, Vasant, Siddhant, Satvik, Abhay, Nivedita, Ishwari, Ritvik, Vrinda, Sreekar, Kayal, Shaunak, Akshat, Tanushree), seleccionables al inicio del prompt con la sintaxis `{Nombre}:`.
- Reproducibilidad mediante semilla (`-s <seed>`), que produce el mismo audio en cada ejecucion.
- Ejecucion nativa en C++ (ggml) en CPU, Vulkan y CUDA.
- No se menciona soporte de tool calling, function calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Generacion de audiolibros y contenido narrado en lenguas indias: el modelo cubre 12 idiomas y 20 voces, lo que permite producir narraciones en hindi, tamil o bengali sin infraestructura Python, ejecutando el binario `llama-tts` directamente.
- Sistemas de anuncios y avisos automatizados en administraciones publicas de India: la cobertura de idiomas regionales (asames, oriya, malayalam) permite generar mensajes de servicio en la lengua del usuario con una latencia controlada por el hardware.
- Integracion en aplicaciones de accesibilidad: conversion de texto a voz en tiempo real en equipos de sobremesa con GPU AMD mediante Vulkan, sin necesidad de CUDA ni de stack PyTorch.
- Prototipado rapido en portatiles y mini-PC con Strix Halo: la cuantizacion Q4_0 ROCmFP4-FAST (1,3 GB) junto con el mmproj Q8_0 (0,8 GB) permite desplegar el sistema completo en un equipo de consumo.
- Generacion de voces para doblaje y localizacion de contenido: las 20 voces permiten asignar timbres distintos a personajes o narradores en un mismo proyecto multilingue.
- Investigacion en TTS de bajo nivel: el repositorio incluye comparativas de fidelidad por cuantizacion (teacher forcing) que sirven para estudiar el impacto de la cuantizacion en modelos de audio.
- Despliegue en entornos sin Python: pipelines de C++ o sistemas embebidos que necesiten sintesis de voz y no puedan incorporar PyTorch.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), ya que se trata de un modelo TTS. Se reportan en cambio metricas de fidelidad frente a la referencia en PyTorch y de velocidad.

| Backbone / mmproj | Coseno logits backbone | Coseno logits depth | Coseno audio | Coincidencias top |
|---|---|---|---|---|
| F32 / F32 | 0,9999998 | 0,9999999 | 0,9999999 | 55 / 55 |
| BF16 / BF16 | 0,999997 | 0,99999 | 0,9999995 | 55 / 55 |
| Q8_0 / Q8_0 | 0,9997 | 0,9995 | 0,99999 | 54 / 55 |
| Q4_K_M / Q8_0 | 0,986 | 0,994 | 0,99999 | 50 / 55 |

Validacion cualitativa: Whisper transcribe palabra por palabra la salida libre de todas las cuantizaciones en ingles; en hindi se verifico con tres semillas. En las variantes ROCmFPX (mmproj Q8_0, semilla 1, CPU), Whisper small transcribio correctamente dos frases en ingles con los archivos BF16, 6 bits y 4 bits de Strix; con el archivo de 8 bits se confundieron 2 de 37 palabras.

Rendimiento: en una NVIDIA GB10 (CUDA, Q4_K_M) se alcanzan aproximadamente 40 fotogramas por segundo, 3,2 veces mas rapido que tiempo real (el modelo genera 12,5 fotogramas por segundo de audio). No se proporcionan cifras de latencia ni throughput para Vulkan en Strix Halo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB con Q8_0 (1,9 GB backbone + 0,8 GB mmproj Q8_0); aproximadamente 2,1 GB con Q6_K; aproximadamente 2,1 GB con Q4_0 ROCmFP4-FAST (1,3 GB + 0,8 GB); aproximadamente 5,1 GB en BF16 (3,6 GB + 1,5 GB).
- GPU recomendadas: NVIDIA GB10 (verificado en la model card con CUDA); GPUs AMD Strix Halo mediante Vulkan; cualquier GPU compatible con Vulkan o CUDA soportada por llama.cpp.
- Cabe en GPU de consumo: si, con las cuantizaciones de 4, 6 y 8 bits. El modelo completo en BF16 ocupa unos 5,1 GB y tambien cabe en GPUs de consumo con 8 GB o mas.
- Opciones de despliegue: binario `llama-tts` del fork ROCmFPX (compilado con `-DGGML_VULKAN=ON` para Vulkan), sobre llama.cpp. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: en GB10 con CUDA y Q4_K_M, unos 40 fotogramas por segundo (3,2x tiempo real). No hay datos publicados para Vulkan en Strix Halo; la model card solicita a la comunidad que comparta sus mediciones.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables de TTS multilingue indio (por ejemplo, modelos de la familia IndicTTS o similares) que permitan una comparacion cuantitativa fiable. La comparacion se limita a aspectos estructurales.

| Modelo | Parametros | Idiomas | Formato | Licencia |
|---|---|---|---|---|
| Maya2-Native-GGUF | 1.812 M | 12 (11 indios + ingles) | GGUF | Apache 2.0 |
| Maya2-Native (original) | 1.812 M | 12 (11 indios + ingles) | PyTorch (safetensors) | Apache 2.0 |
| Alternativas TTS multilingue indio | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es TTS: no realiza generacion de texto, razonamiento, codigo ni matematicas. No debe evaluarse con benchmarks de LLM.
- La fidelidad de las cuantizaciones ROCmFPX (Q8_0, Q6_K, Q4_0 Strix) no se ha validado con la tabla de teacher forcing; solo se comprobo cualitativamente con Whisper. La model card lo indica explicitamente.
- En la variante Q8_0 ROCmFPX se observaron errores de transcripcion (2 de 37 palabras en una prueba), atribuidos al muestreo estocastico: archivos distintos producen muestras distintas aunque se use la misma semilla.
- Las cuantizaciones ROCmFPX requieren el fork especifico de llama.cpp; no son compatibles con llama.cpp estandar.
- La licencia Apache 2.0 cubre el modelo, pero el decodificador Mimi de Kyutai esta bajo CC-BY 4.0, lo que impone obligaciones de atribucion adicionales en uso comercial.
- No se dispone de informacion sobre sesgos, tasas de alucinacion (en TTS, errores de pronunciacion o prosodia) ni cobertura de variantes dialectales dentro de cada idioma.
- No se especifica la longitud de contexto del backbone, lo que limita la planificacion de entradas de texto largas.
- El rendimiento en Vulkan sobre Strix Halo no esta cuantificado en la model card; las cifras de velocidad solo estan verificadas en NVIDIA GB10 con CUDA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Maya2-Native-GGUF
- Modelo base: https://huggingface.co/maya-research/maya2-native
- Decodificador de audio Mimi: https://huggingface.co/kyutai/mimi
- Runtime ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- llama.cpp: https://github.com/ggml-org/llama.cpp
