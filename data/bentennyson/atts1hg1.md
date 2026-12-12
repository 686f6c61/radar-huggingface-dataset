# BenTennyson/ATTS1HG1

## Resumen

ATTS1HG1 es una implementación nativa en C++ del modelo de síntesis de voz Coqui XTTS-v2, construida sobre la biblioteca llama.cpp y distribuida con pesos convertidos a formato GGUF. La desarrolla el usuario BenTennyson (repositorio de código en GitHub bajo el alias abbn), y resuelve el problema de desplegar un TTS multilingüe de calidad en hardware de consumo sin la pesada cadena de dependencias Python que arrastra el modelo original. La relevancia actual está en la inferencia on-device: consigue latencias inferiores a 0,5 s en una RTX 3090 y alrededor de 1 s en CPU, con un vocoder HiFiGAN optimizado para Vulkan.

El modelo base es XTTS-v2 de Coqui, un sistema de text-to-speech con clonación de voz zero-shot y 58 hablantes predefinidos. Esta versión conserva la arquitectura original (un transformer tipo GPT-2 para el mapeo texto-a-latente más un vocoder HiFiGAN) pero separa ambos componentes en dos ficheros GGUF independientes, lo que permite ejecutar el vocoder en Vulkan y el modelo de lenguaje en CUDA según convenga. El conjunto suma 389.800.962 parámetros y el repositorio ocupa 2,4 GB.

La ficha describe una conversión de pesos, no un modelo entrenado desde cero: no hay datos de entrenamiento propios, sino la cuantización y el reempaquetado del XTTS-v2 original. Cubre 17 idiomas (incluidos español, catalán no, pero sí portugués, árabe, chino, japonés, coreano e hindi) y se distribuye bajo la Coqui Public Model License, con las restricciones que ello implica para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: transformer tipo GPT-2 (texto a latente) + vocoder HiFiGAN, separados en dos GGUF |
| Parámetros totales | 389.800.962 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (el repositorio incluye pesos convertidos; no se detallan los niveles de cuantización concretos) |
| Idiomas soportados | 17: en, es, fr, de, it, pt, pl, tr, ru, nl, cs, ar, zh, ja, hu, ko, hi |
| Licencia | coqui-public-model-license (Coqui Public Model License, CPML) |
| Formato de pesos | GGUF, empaquetados en .zip junto con los binarios del cliente C++ |

## Arquitectura y entrenamiento

ATTS1HG1 no entrena un modelo nuevo: convierte y reempaqueta los pesos de coqui/XTTS-v2. La arquitectura subyacente es la de XTTS-v2, que combina un modelo autorregresivo tipo GPT-2 que transforma la secuencia de texto (tokenizada y con embeddings de hablante) en latentes acústicos, y un vocoder HiFiGAN que convierte esos latentes en waveform de audio. La innovación de esta implementación es la separación de ambos componentes en ficheros GGUF independientes, de modo que el vocoder puede ejecutarse con backend Vulkan (óptimo para las convoluciones pequeñas de HiFiGAN) mientras el GPT-2 se ejecuta en CUDA, lo que según el autor produce hasta 3 veces más velocidad de generación en tarjetas RTX.

El preprocesado de texto es parte destacable del proyecto: incluye un detector de idioma propio basado en rangos Unicode, diccionario de palabras comunes y n-gramas de sufijos, con puntuación de confianza y lógica de fallback para el modo automático. Incorpora tokenización nativa japonesa mediante MeCab, romanización automática de chino (pinyin), japonés (romaji) y coreano (romanización revisada), y conversión de números a palabras (Num2Words) en los 17 idiomas. No se documentan en la información disponible los detalles del dataset de entrenamiento original de XTTS-v2 (número de tokens, composición, fases de RLHF/DPO), por lo que no se pueden aportar aquí.

## Capacidades

- Síntesis de voz multilingüe en 17 idiomas con un único modelo y detección automática del idioma de entrada.
- Clonación de voz zero-shot y uso de 58 hablantes predefinidos, heredados de XTTS-v2.
- Tokenización y prosodia específicas para japonés (MeCab), con romanización para chino, japonés y coreano.
- Conversión de números a palabras en todos los idiomas soportados para una lectura natural de cifras.
- Inferencia on-device sin dependencias de Python, mediante binario C++ y backend GGML/Vulkan.
- Ejecución híbrida: vocoder en Vulkan y modelo de lenguaje en CUDA o CPU según el hardware disponible.
- Modo automático de selección de idioma con puntuación de confianza y fallback.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo exclusivamente de text-to-speech.

## Casos de uso

- **Locución y doblaje automatizado de vídeo**: el modelo genera audio en 17 idiomas con voces predefinidas, lo que permite producir pistas de voz para contenido multilingüe sin estudio de grabación, aprovechando la latencia subsegundo en GPU.
- **Lectura de documentos y accesibilidad**: integración en lectores de pantalla o aplicaciones de accesibilidad que necesitan sintetizar texto largo en local, sin enviar contenido sensible a servicios en la nube, gracias al binario C++ sin dependencias.
- **Asistentes de voz embebidos**: despliegue en equipos con iGPU Intel (latencia de ~1,4 s) o CPU ( ~1,0 s) para asistentes de escritorio o quiosco que requieren funcionamiento offline.
- **Generación de audiolibros y pódcast**: producción por lotes de narración con distintas voces y idiomas, usando el modo automático de detección de idioma para contenido mixto.
- **Prototipado de interfaces conversacionales**: evaluación rápida de voces y prosodia en aplicaciones de atención al cliente o IVR antes de contratar un servicio de TTS comercial, con la ventaja de ejecución local y sin coste por petición.
- **Localización de aplicaciones y videojuegos**: generación de diálogos en español, francés, alemán, japonés y otros idiomas para pruebas de localización, con la conversión Num2Words para cifras y fechas.
- **Investigación en clonación de voz**: experimentación con las capacidades zero-shot de XTTS-v2 en un entorno C++ ligero, útil para estudiar latencia y calidad sin montar el stack Python completo.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los benchmarks de latencia del cliente C++ con el texto "Bonjour le monde":

| Dispositivo | Backend | Latencia total | Nota |
|---|---|---|---|
| NVIDIA RTX 3090 | Vulkan | ~0,47 s | Recomendado por el autor |
| Intel iGPU | Vulkan | ~1,40 s | Adecuado para portátiles |
| CPU (Ryzen/Intel) | CPU (AVX2) | ~1,02 s | Alternativa sólida |
| NVIDIA RTX 3090 | CUDA | ~1,45 s | Más lento en HiFiGAN por sobrecarga de kernels |

No se han publicado resultados de benchmarks de calidad (MOS, WER, similitud de hablante) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita; con 389,8 M de parámetros y pesos GGUF, la huella es modesta y cabe holgadamente en GPUs de 8 GB o menos, aunque el repositorio no detalla el tamaño por fichero.
- **GPU recomendadas**: RTX 3090 como referencia de rendimiento (~0,47 s con Vulkan); cualquier GPU con soporte Vulkan (NVIDIA, AMD, Intel iGPU) puede ejecutar el vocoder.
- **Consumer GPU**: sí, cabe en tarjetas de gama media y en iGPU Intel; el autor cita expresamente las iGPU para portátiles.
- **Opciones de despliegue**: binario C++ nativo con backend GGML/Vulkan y cliente GUI precompilado; no se mencionan vLLM, TGI ni Ollama (no aplican a TTS). El ecosistema llama.cpp es la vía de integración.
- **Latencia y throughput**: ~0,47 s en RTX 3090 con Vulkan, ~1,02 s en CPU con AVX2 y ~1,40 s en iGPU Intel para una frase corta; no se publica throughput para textos largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| ATTS1HG1 | 389,8 M | 17 | CPML | GGUF, C++/Vulkan | Conversión de XTTS-v2 optimizada para on-device |
| coqui/XTTS-v2 | ~470 M (no confirmado en la información) | 17 | CPML | PyTorch, safetensors | Modelo base original, requiere stack Python |
| Otros TTS multilingües (p. ej. modelos tipo VITS o Bark) | no disponible | variable | variable | variable | No se dispone de datos comparativos en la información proporcionada |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada; el único punto de referencia documentado es el propio XTTS-v2 del que deriva.

## Limitaciones y advertencias

- **Licencia restrictiva**: la Coqui Public Model License (CPML) impone condiciones específicas para uso comercial; es imprescindible revisar el texto en coqui.ai/cpml antes de desplegar en producción.
- **Riesgo de uso indebido de la voz**: al heredar la clonación zero-shot de XTTS-v2, existe riesgo de suplantación de identidad y deepfakes; se recomienda consentimiento explícito y marcas de agua o detección en producción.
- **Sesgos del corpus original**: no se documentan en la información disponible los sesgos de género, acento o idioma del dataset de entrenamiento de XTTS-v2.
- **Calidad variable por idioma**: los 17 idiomas no tienen por qué rendir igual; el propio autor solo publica muestras de ejemplo y no métricas de calidad por idioma.
- **Contexto y longitud de entrada**: no se especifica la longitud máxima de texto por petición; para textos largos habrá que trocear y gestionar la prosodia entre fragmentos.
- **Madurez del proyecto**: el repositorio tiene cero descargas y cero likes en el momento de la consulta, y la fecha de creación es reciente; conviene validar estabilidad del binario antes de adoptarlo.
- **Dependencia de Vulkan**: el rendimiento óptimo requiere drivers Vulkan funcionales; en entornos sin GPU Vulkan se degrada al backend CPU.
- **Sin benchmarks de calidad**: no hay datos publicados de MOS, WER ni similitud de hablante, por lo que la calidad subjetiva debe evaluarse con muestras propias.

## Enlaces

- Hugging Face: https://huggingface.co/BenTennyson/ATTS1HG1
- Modelo base: https://huggingface.co/coqui/XTTS-v2
- Código fuente y GUI: https://github.com/abbndz/ATTS1HG1
- Licencia CPML: https://coqui.ai/cpml
