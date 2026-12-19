# mlboydaisuke/Kartoffel-TinyVoca-v0.4-LiteRT

## Resumen

Kartoffel-TinyVoca v0.4 LiteRT es la conversión a formato LiteRT (TFLite) del modelo de síntesis de voz (text-to-speech) en alemán Kartoffel-TinyVoca v0.4, desarrollado originalmente por SebastianBodza y convertido por mlboydaisuke. El modelo genera audio mono a 24 kHz a partir de texto en alemán y soporta 73 voces distintas. Esta versión está empaquetada como cinco archivos TFLite (text, prosody, acoustic, flow y vocoder) diseñados para ejecutarse en CPU, con variantes en fp16 (63,1 MB) y fp32 (125,6 MB).

La relevancia de esta conversión radica en que permite ejecutar un TTS neuronal en dispositivos sin GPU, incluyendo móviles Android (verificado en un Pixel 11 Pro) y CPUs x86-64 con Linux, con una huella de memoria de aproximadamente 0,56 GB y una latencia de síntesis de 1,82 segundos para una frase corta. El modelo base tiene 73 voces y está entrenado exclusivamente en alemán.

La ficha se centra en la versión LiteRT, aunque se indican datos del modelo base cuando están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS en cinco etapas (text, prosody, acoustic, flow, vocoder); arquitectura interna del modelo base no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | fp16 (pesos almacenados en float16, cálculo en float32 en CPU) y fp32 |
| Idiomas soportados | Alemán (de) |
| Licencia | CC BY 4.0 |
| Formato de pesos | TFLite / LiteRT (cinco archivos por carpeta: text, prosody, acoustic, flow, vocoder) |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Voces | 73 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La versión LiteRT divide el modelo en cinco componentes ejecutados secuencialmente por el script `kartoffel_tts.py`: `text`, `prosody`, `acoustic`, `flow` y `vocoder`. Los dos pasos de flow están integrados dentro de `flow.tflite`. La conversión se realizó desde la revisión `951ac56` del modelo original SebastianBodza/Kartoffel-TinyVoca-v0.4. En la carpeta `fp16/`, los pesos se almacenan como float16 cuando no se pierde precisión y se calculan en float32 sobre CPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base está entrenado para alemán y produce audio mono a 24 kHz con 73 voces seleccionables. La conversión a LiteRT está optimizada para ejecución en CPU; el autor advierte explícitamente que el uso de GPU (con la parte `flow` en GPU y precisión float16) produce formas de onda que no coinciden con las de CPU (similitud coseno entre -0,27 y 0,35).

## Capacidades

- Síntesis de voz (text-to-speech) en alemán con salida de audio mono a 24 kHz.
- Selección entre 73 voces predefinidas (por ejemplo `f01` femenina clara, `f29` narradora, `m10` masculina grave, `m22` masculina informal, `s01` presentadora de noticias).
- Control de la semilla de ruido inicial (`--seed`) para variar la generación.
- Ejecución en CPU en Linux x86-64 y en dispositivos móviles Android (verificado en Pixel 11 Pro con LiteRT 2.4.1 y 4 hilos).
- Conversión de texto alemán a fonemas mediante código y datos externos del repositorio original (no incluidos en este repositorio; descarga adicional de unos 33 MB en la primera ejecución).
- No soporta otros idiomas distintos del alemán.
- No se mencionan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Lectura de notificaciones y mensajes en aplicaciones Android: el modelo se ejecuta en CPU con LiteRT y un consumo de memoria de aproximadamente 0,56 GB, lo que permite integrarlo en apps móviles para leer texto en alemán sin depender de la nube.
- Asistentes de voz embebidos en dispositivos: las 73 voces permiten elegir un timbre adecuado (por ejemplo `s01` para avisos informativos o `m10` para respuestas de asistente) y generar audio local con baja latencia.
- Audiolibros y narración de contenido en alemán: la voz `f29` (narradora) y la salida a 24 kHz son adecuadas para narrar textos largos por fragmentos, con control de semilla para mantener consistencia.
- Accesibilidad en aplicaciones: lectura en voz alta de textos para usuarios con discapacidad visual, ejecutándose localmente en el dispositivo sin enviar datos a servidores externos.
- Prototipado de interfaces de voz en Linux: el script `kartoffel_tts.py` permite generar archivos WAV desde línea de comandos para pruebas de UX o generación de audios de demostración.
- Sistemas de megafonía o avisos en entornos industriales o comerciales en alemán: síntesis local en CPU x86-64 sin necesidad de GPU, con voces configurables según el tipo de aviso.
- Generación de audio para pruebas automatizadas de sistemas de reconocimiento de voz: el modelo permite crear corpus sintéticos en alemán con distintas voces y semillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de un modelo TTS. Sí se proporcionan métricas de fidelidad de la conversión frente al modelo original en PyTorch:

| Pesos | Longitud predicha de cada fonema y pausa | Similitud coseno mínima de la forma de onda |
|---|---|---|
| `fp16` | Idéntica en las 12 pruebas | 0,999994 |
| `fp32` | Idéntica en las 12 pruebas | 0,999994 |

Las pruebas se realizaron con 12 textos en 8 voces, desde "Ja." hasta 31 segundos de habla, incluyendo números, fechas y palabras compuestas largas, con el mismo ruido aleatorio. En Pixel 11 Pro (CPU, LiteRT 2.4.1, 4 hilos) se ejecutaron las seis frases de ejemplo del modelo original a partir de fonemas precalculados, con longitudes idénticas a LiteRT fp32 en Linux y similitud coseno de al menos 0,9999999.

Rendimiento observado en Linux x86-64: la frase "Guten Morgen, wie geht es dir?" con la voz `f01` produjo 1,82 segundos de audio y consumió hasta 0,56 GB de memoria.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse en CPU (el autor desaconseja GPU por discrepancias en las formas de onda).
- Memoria RAM: hasta 0,56 GB observados en Linux x86-64 durante la síntesis.
- GPU recomendadas: ninguna; se recomienda CPU. El uso de GPU con `flow` en GPU y float16 produjo similitud coseno de -0,27 a 0,35 frente a CPU, por lo que no es fiable.
- Dispositivos verificados: Linux x86-64 y Pixel 11 Pro (Android, LiteRT 2.4.1, 4 hilos).
- Cabe en cualquier dispositivo con al menos ~0,6 GB de RAM libre, incluidos móviles de gama media.
- Opciones de despliegue: LiteRT (`ai-edge-litert==2.4.1`), con Python 3.12, numpy 2.5.5, soundfile 0.14.0 y huggingface_hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS en TFLite).
- Latencia y throughput: 1,82 segundos de audio generados para una frase corta en Linux x86-64; no se proporcionan cifras de throughput para textos largos.
- Descarga: 189 MB en total (repositorio de 0,2 GB) más unos 33 MB adicionales de la primera ejecución para el conversor de texto a fonemas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo base SebastianBodza/Kartoffel-TinyVoca-v0.4 es la alternativa directa en PyTorch, con la misma arquitectura y 73 voces, pero sin el empaquetado LiteRT para CPU y móvil. Otros modelos TTS en alemán no aparecen en la información disponible.

| Modelo | Formato | Idiomas | Voces | Licencia | Ejecución en CPU/móvil |
|---|---|---|---|---|---|
| Kartoffel-TinyVoca v0.4 LiteRT (este) | TFLite/LiteRT | Alemán | 73 | CC BY 4.0 | Sí (verificado en Linux y Pixel 11 Pro) |
| SebastianBodza/Kartoffel-TinyVoca-v0.4 | PyTorch (original) | Alemán | 73 | CC BY 4.0 | No especificado |
| Otros modelos TTS en alemán | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta alemán; el modelo fue entrenado en alemán y no funciona correctamente en otros idiomas.
- No usar en GPU: la ejecución con `flow` en GPU y float16 produce formas de onda divergentes (similitud coseno de -0,27 a 0,35 frente a CPU).
- La conversión de texto a fonemas es código Python del repositorio original y no está incluida en este repositorio; una app que sintetice texto arbitrario debe implementar ese paso y la lógica intermedia de `kartoffel_tts.py`.
- La primera ejecución descarga unos 33 MB adicionales desde el repositorio original para el conversor de texto a fonemas.
- Licencia CC BY 4.0: permite uso comercial con atribución; el crédito del modelo corresponde a SebastianBodza (Kartoffel-TinyVoca v0.4) y los cambios de la conversión a mlboydaisuke.
- No se dispone de información sobre sesgos, riesgo de alucinación (no aplica en el sentido habitual de modelos de lenguaje, pero sí posibles artefactos de audio) ni evaluación subjetiva de calidad (MOS) en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente y poco validada por la comunidad.
- No se proporcionan métricas de calidad perceptual del audio generado más allá de la fidelidad frente al modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Kartoffel-TinyVoca-v0.4-LiteRT
- Modelo base: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.4
- Revisión del modelo base usada en la conversión: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.4/tree/951ac56bb006e0b549ef8c0e214736c2d6c1a023
- Carpeta fp16: https://huggingface.co/mlboydaisuke/Kartoffel-TinyVoca-v0.4-LiteRT/tree/main/fp16
- Carpeta fp32: https://huggingface.co/mlboydaisuke/Kartoffel-TinyVoca-v0.4-LiteRT/tree/main/fp32
- LiteRT (Google AI Edge): https://github.com/google-ai-edge/LiteRT
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
