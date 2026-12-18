# ArifiLabs/LavaSR-v2-GGUF

## Resumen

LavaSR v2 GGUF es la version cuantizada en formato GGUF del modelo LavaSR de Yatharth Sharma (YatharthS/LavaSR), un restaurador neuronal de ancho de banda para voz a 48 kHz de apenas 14,07 millones de parametros. Lo publica ArifiLabs como parte de su ecosistema llama-voice.cpp, un runtime nativo en C++20 sobre ggml pensado para inferencia de audio sin dependencias de Python. El modelo resuelve un problema concreto: reconstruir las frecuencias altas (por encima de 8,5 kHz) de audio de voz que ha sido degradado o generado a 24 kHz, devolviendolo a 48 kHz con calidad percibida superior.

La relevancia de esta ficha radica en su perfil de despliegue: con el fichero Q8_0 (14,95 MiB) alcanza 310,9x tiempo real sobre Vulkan y 153,8x sobre CPU pura con 0 MiB de VRAM, lo que lo convierte en una pieza viable para pipelines de voz en tiempo real en hardware muy modesto. Frente a alternativas de mayor fidelidad como AP-BWE-GGUF u Overtone-GGUF, LavaSR v2 prioriza latencia sub-10 ms y huella minima, orientandose a smart-home, voice-chat y post-procesado rapido de TTS.

El modelo se distribuye bajo licencia Apache-2.0 y hereda la arquitectura del modelo base YatharthS/LavaSR, del que no se detallan en la informacion disponible los detalles internos de entrenamiento ni los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de restauracion de ancho de banda (audio-to-audio); arquitectura interna no disponible |
| Parametros totales | 14.071.378 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | F16 y Q8_0 (GGUF) |
| Idiomas soportados | no disponible (procesa audio, no texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama-voice.cpp / ggml) |

## Arquitectura y entrenamiento

LavaSR v2 es un modelo de super-resolucion de audio y extension de ancho de banda que opera sobre senal de voz: toma audio de entrada (tipicamente 24 kHz) y reconstruye el contenido espectral hasta 48 kHz. La model card no especifica la arquitectura interna (tipo de capas, atencion, convoluciones o modulo de generacion), por lo que este dato figura como no disponible. El modelo base es YatharthS/LavaSR, y esta publicacion es una conversion cuantizada a GGUF realizada por ArifiLabs.

El proceso de conversion y runtime se documenta en el repositorio ArifiLabs/llama-voice.cpp, con los ficheros tools/convert_lavasr_to_gguf.py y src/models/speech_restorer.cpp. La cuantizacion Q8_0 reduce el peso a 14,95 MiB y la F16 a 27,13 MiB, con una correlacion reportada de 0,99985 para la F16 respecto al original. No se dispone de informacion sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Restauracion de ancho de banda de voz: convierte audio de 24 kHz a 48 kHz reconstruyendo las frecuencias altas.
- Preservacion de timbre del hablante mediante el parametro --tts-restore-cutoff-hz, con valor recomendado de 8,5 kHz para mantener el timbre de voces clonadas.
- Procesamiento de audio-to-audio en tiempo real con latencia inferior a 10 ms en el fichero Q8_0.
- Inferencia nativa en C++20 sobre ggml, sin dependencias de Python.
- Ejecucion en CPU pura (0 MiB de VRAM) o acelerada por Vulkan.
- Integracion en pipelines de TTS como etapa de post-procesado.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes, al ser un modelo exclusivamente de audio.

## Casos de uso

- Post-procesado de TTS en produccion: insertar LavaSR v2 como etapa final tras un sintetizador de voz a 24 kHz para entregar audio a 48 kHz con mayor riqueza espectral, aprovechando su latencia sub-10 ms y su ejecucion en CPU sin GPU.
- Voice-chat en tiempo real: aplicar la restauracion dentro de un pipeline de conversacion por voz donde el presupuesto de latencia es critico; los 310,9x tiempo real en Vulkan y 153,8x en CPU permiten procesar cada turno sin cuello de botella.
- Smart-home y asistentes embebidos: desplegar el fichero Q8_0 (14,95 MiB) en dispositivos con recursos limitados o sin GPU dedicada, ya que el modelo cabe en memoria y corre en CPU pura.
- Restauracion de grabaciones degradadas: recuperar contenido de alta frecuencia en audio de voz que ha sido transmitido o almacenado a menor tasa de muestreo, mejorando la inteligibilidad percibida.
- Clonacion de voz y preservacion de identidad: usar el cutoff de 8,5 kHz para reconstruir el espectro sin alterar el timbre del hablante clonado, un requisito habitual en aplicaciones de sintesis personalizada.
- Pipeline de atencion al cliente automatizada: combinar un ASR, un LLM de dialogo y un TTS de 24 kHz, y cerrar la cadena con LavaSR v2 para elevar la calidad del audio entregado al usuario sin anadir infraestructura GPU.
- Procesado por lotes de bajo coste: en escenarios offline donde el rendimiento prima sobre la fidelidad maxima, el modelo permite procesar grandes volumenes de audio en CPU a mas de 150x tiempo real.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Velocidad en Vulkan (Q8_0) | 310,9x tiempo real |
| Velocidad en CPU pura (Q8_0) | 153,8x tiempo real |
| VRAM en CPU pura | 0 MiB |
| Latencia (Q8_0) | inferior a 10 ms |
| Correlacion F16 vs original | 0,99985 |
| DNSMOS OVRL entrada ruidosa (+5 dB, ventilador de cocina) | 1,08 |
| DNSMOS OVRL tras DPDFNet-8 48 kHz Natural Mode v3 | 3,28 |
| DNSMOS OVRL tras DPDFNet-8 + LavaSR v2 | 3,29 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al tratarse de un modelo de audio. Las metricas anteriores son las reportadas por el autor en la model card.

## Requisitos de hardware

- VRAM estimada: 0 MiB en ejecucion sobre CPU pura; en Vulkan, el modelo Q8_0 ocupa 14,95 MiB de pesos, por lo que la VRAM necesaria es minima (no se especifica cifra exacta).
- GPU recomendadas: cualquier GPU con soporte Vulkan; no se enumeran modelos concretos en la informacion disponible.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU, dado el tamano de 14,95 MiB (Q8_0) o 27,13 MiB (F16).
- Opciones de despliegue: llama-voice-cli (runtime nativo C++20 de ArifiLabs/llama-voice.cpp) con backend Vulkan o CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: inferior a 10 ms por clip en Q8_0; 310,9x tiempo real en Vulkan y 153,8x en CPU pura.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LavaSR v2 GGUF (este) | 14,07 M | Restauracion 48 kHz en tiempo real | 310,9x RT Vulkan / 153,8x CPU | Apache-2.0 | GGUF en Hugging Face |
| AP-BWE-GGUF | no disponible | Restauracion de mayor fidelidad, offline | no disponible | no disponible | GGUF en Hugging Face (coleccion ArifiLabs) |
| Overtone-GGUF | no disponible | Restauracion de mayor fidelidad, offline | no disponible | no disponible | GGUF en Hugging Face (coleccion ArifiLabs) |

La model card indica que LavaSR v2 debe elegirse para escenarios de baja latencia en vivo (smart-home, voice-chat) y que AP-BWE-GGUF u Overtone-GGUF son preferibles para mastering offline donde la fidelidad maxima pesa mas que la velocidad sub-10 ms. No se dispone de datos de parametros, licencia ni rendimiento de esos modelos hermanos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en voz; no se documenta su comportamiento sobre musica u otras senales de audio.
- No se dispone de informacion sobre sesgos del modelo ni sobre el dataset de entrenamiento, por lo que no se pueden evaluar sesgos conocidos.
- Riesgo de artefactos o alucinacion espectral en la reconstruccion de frecuencias altas, especialmente en audio muy degradado; la model card no cuantifica este riesgo.
- El cutoff de 8,5 kHz es un compromiso para preservar el timbre en voces clonadas; valores distintos pueden alterar la identidad vocal.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base YatharthS/LavaSR, tambien Apache-2.0.
- La model card recomienda no usar este modelo para mastering de alta fidelidad; para ese caso propone AP-BWE-GGUF u Overtone-GGUF.
- La cuantizacion Q8_0 introduce una perdida minima frente a F16 (correlacion 0,99985 en F16 respecto al original); no se reporta la correlacion de Q8_0.
- El modelo depende del runtime llama-voice.cpp para su despliegue; no se documenta compatibilidad con otros motores GGUF genericos.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/LavaSR-v2-GGUF
- Modelo base: https://huggingface.co/YatharthS/LavaSR
- Runtime nativo C++20: https://github.com/ArifiLabs/llama-voice.cpp
- Coleccion completa de Voice GGUFs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product Hub: https://arifilabs.com/llama-voice-cpp/
