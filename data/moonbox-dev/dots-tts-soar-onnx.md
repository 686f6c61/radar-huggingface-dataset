# moonbox-dev/dots.tts-soar-ONNX

## Resumen

dots.tts-soar-ONNX es la compilación en formato ONNX del modelo de síntesis de voz dots.tts-soar, desarrollado originalmente por dots-studio y portado a ONNX Runtime por moonbox-dev para su uso en dispositivo (on-device) sobre CPU, CUDA y DirectML. El modelo resuelve el problema de generar voz sintética de alta fidelidad a 48 kHz con capacidad de clonación de voz a partir de un audio de referencia, manteniendo una arquitectura en cascada que combina un modelo de lenguaje, un modelo de difusión (DiT) y un vocoder neuronal.

La relevancia de esta versión radica en que permite ejecutar un sistema TTS con clonación de voz en hardware de consumo sin depender del stack de PyTorch, gracias a la conversión a ONNX Runtime y a la cuantización del modelo de lenguaje a 4 bits. El repositorio ofrece dos precisiones (fp16 e int4) con gráficos separados para cada componente del pipeline: embed, patch_encoder, latent_encoder, dit_step, heads, vocoder, speaker y un LLM en formato ONNX Runtime GenAI.

El tamaño total del repositorio es de 5,8 GB y la licencia es Apache 2.0. La model card reporta métricas objetivas de calidad (WER, CER, similitud de hablante y DNSMOS) comparadas con el modelo original en PyTorch, lo que permite evaluar la degradación introducida por la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS en cascada: LLM + DiT (diffusion transformer) + vocoder, exportado a grafos ONNX independientes |
| Parametros totales | no disponible (tamano del repo 5,8 GB; el grafo mayor es el LLM con 2,65 GB en fp16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 e int4 (LLM en 4 bits, resto de grafos en fp16) |
| Idiomas soportados | no disponible en la model card; los benchmarks cubren ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos .onnx + .onnx.data), tokenizer.json, config.json, latent_stats.npz |

## Arquitectura y entrenamiento

El modelo base dots.tts-soar es un sistema de síntesis de voz en cascada que descompone la generación en varias etapas. Un modelo de lenguaje (exportado aquí como grafo ONNX Runtime GenAI) genera representaciones latentes a partir del texto y del prompt de voz; un modelo de difusión tipo DiT (dit_step.onnx) refina esos latentes; y un vocoder neuronal (vocoder.onnx y vocoder_pre.onnx) convierte los latentes en audio a 48 kHz. Componentes auxiliares incluyen un embed, un patch_encoder, un latent_encoder, un extractor de speaker (speaker.onnx) para la clonación de voz y una cabeza de salida (heads.onnx). La model card no detalla el número de parámetros del modelo original ni la composición del dataset de entrenamiento.

La innovación principal de esta versión es la exportación a ONNX Runtime con soporte para CPU, CUDA y DirectML, junto con la cuantización del LLM a 4 bits que reduce el pico de memoria de 7,6 GB (fp16) a 5,8 GB (int4) con una degradación mínima en las métricas de calidad. El pipeline se distribuye como un script Python (pipeline.py) que gestiona extracción de features, construcción del prompt y bucle de muestreo, mientras que los grafos ONNX contienen el cómputo pesado. No se documenta en la información disponible si hubo RLHF, DPO ni el número de tokens de entrenamiento.

## Capacidades

- Síntesis de voz (text-to-speech) a 48 kHz con salida de alta fidelidad.
- Clonación de voz a partir de un audio de referencia (voice cloning), con extracción de embedding de hablante mediante speaker.onnx.
- Generación multilingüe: los benchmarks reportados cubren inglés (LibriSpeech) y chino (AISHELL-1), aunque la lista oficial de idiomas no está disponible.
- Ejecución en dispositivo (on-device) mediante ONNX Runtime con backends CPU, CUDA y DirectML.
- Dos precisiones disponibles (fp16 e int4) para adaptar el consumo de memoria al hardware.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso, al tratarse de un modelo TTS.
- No se documentan capacidades de visión, audio de entrada distinto al prompt de voz, ni modo de razonamiento explícito.

## Casos de uso

- Clonación de voz para audiolibros y narración: el modelo permite generar narraciones con la voz del autor a partir de una muestra de referencia, manteniendo coherencia de timbre gracias al extractor de speaker y a la similitud reportada de 0,970 en fp16.
- Asistentes de voz en aplicaciones de escritorio: al ejecutarse sobre DirectML o CPU con ONNX Runtime, puede integrarse en aplicaciones Windows sin dependencia de CUDA, generando respuestas habladas a 48 kHz.
- Doblaje y localización de contenido: la combinación de clonación de voz y soporte de inglés y chino permite generar pistas de audio dobladas manteniendo la identidad vocal del hablante original.
- Sistemas de accesibilidad: lectura de texto a voz para personas con discapacidad visual en hardware de consumo, gracias a la versión int4 que reduce el pico de memoria a 5,8 GB.
- Generación de voces para videojuegos y contenido interactivo: el pipeline permite pregenerar o generar en tiempo de ejecución líneas de diálogo con voces personalizadas, con un RTF de 3,7 en int4 sobre CUDA.
- Prototipado de agentes conversacionales: integración en pipelines de ONNX Runtime GenAI para añadir una capa de salida de voz a asistentes basados en LLM, con latencia controlada por el RTF reportado.
- Investigación en síntesis de voz: la disponibilidad de grafos separados por componente facilita experimentar con etapas individuales (vocoder, DiT, LLM) sin reentrenar el sistema completo.

## Benchmarks y rendimiento

La model card reporta métricas sobre un conjunto propio de Moonbox (clonación de voz de frases en inglés y chino a partir de prompts de LibriSpeech y AISHELL-1): tasa de error de una transcripción Whisper contra el texto (WER/CER), similitud de hablante con el prompt y DNSMOS, comparadas con el modelo original en PyTorch (bf16).

| Metrica | fp16 ONNX | int4 ONNX | Original PyTorch (bf16) |
|---|---|---|---|
| WER (ingles) | 0,0 % | 0,0 % | 0,0 % |
| CER (chino) | 1,3 % | 0,65 % | 0,0 % |
| Similitud de hablante (ingles / chino) | 0,970 / 0,941 | 0,972 / 0,945 | 0,965 / 0,931 |
| DNSMOS (ingles / chino) | 3,07 / 2,66 | 3,13 / 2,80 | 2,97 / 2,64 |
| RTF (CUDA, low_memory, carga incluida) | 3,9 | 3,7 | no disponible |
| Pico de memoria | 7,6 GB | 5,8 GB | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no ser un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,6 GB de pico en fp16 y 5,8 GB en int4 (medido sobre CUDA con modo low_memory, carga incluida).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 o 6 GB para int4; se mencionan CUDA y DirectML como backends soportados, además de CPU.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) para fp16; la versión int4 puede ejecutarse en GPUs con 6 GB.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML) y ONNX Runtime GenAI para el componente LLM; el pipeline se ejecuta mediante el script pipeline.py incluido.
- Latencia y throughput: RTF de 3,9 en fp16 y 3,7 en int4 sobre CUDA (incluyendo carga del modelo); no se reportan cifras para CPU ni DirectML.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| dots.tts-soar-ONNX (este) | no disponible | no disponible | ingles y chino en benchmarks | Apache 2.0 | ONNX | Clonación de voz a 48 kHz, on-device |
| dots.tts-soar (original) | no disponible | no disponible | ingles y chino en benchmarks | Apache 2.0 | PyTorch | Modelo base sin cuantizar |
| Alternativas TTS open source (p. ej. XTTS, Bark, Piper) | no disponible en la informacion proporcionada | no disponible | variable | variable | variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantización; el riesgo de sesgo en la voz generada (acento, género, edad) no está evaluado.
- Riesgo de alucinación en el sentido de pronunciación incorrecta o artefactos en el audio; las métricas reportadas (CER de hasta 1,3 %) indican que la transcripción puede diferir del texto de entrada.
- La lista oficial de idiomas soportados no está disponible; los benchmarks solo cubren inglés y chino, por lo que el rendimiento en castellano no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero la clonación de voz plantea riesgos éticos y legales (suplantación de identidad, deepfakes) que el usuario debe gestionar.
- El pipeline depende de un script Python (pipeline.py) que no está cubierto por los grafos ONNX; cambios en el entorno de ejecución pueden requerir ajustes.
- El RTF reportado (3,7-3,9) indica que la generación es más lenta que tiempo real en la configuración medida, lo que limita su uso en aplicaciones de baja latencia sin optimización adicional.
- No se documentan requisitos de contexto ni límites de longitud de texto de entrada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/dots.tts-soar-ONNX
- Modelo base: https://huggingface.co/dots-studio/dots.tts-soar
- Configuracion fp16: https://huggingface.co/moonbox-dev/dots.tts-soar-ONNX/blob/main/fp16/config.json
- Configuracion int4: https://huggingface.co/moonbox-dev/dots.tts-soar-ONNX/blob/main/int4/config.json
- Script del pipeline: https://huggingface.co/moonbox-dev/dots.tts-soar-ONNX/blob/main/fp16/pipeline.py
