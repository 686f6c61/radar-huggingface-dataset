# drmhse/nano-edge-tts-swahili-3M

## Resumen

nano-edge-tts-swahili-3M es un modelo de síntesis de voz (text-to-speech) para suajili keniano desarrollado por el usuario drmhse. Con solo 2,67 millones de parámetros, está diseñado para ejecutarse en entornos de borde (edge computing) sin necesidad de GPU: corre en un único hilo de CPU aproximadamente 190 veces más rápido que el tiempo real. Se distribuye como grafos ONNX (sin requerir PyTorch) y también como pesos PyTorch, con un tamaño de descarga de 18 MB en formato ONNX y 13 MB en PyTorch.

El modelo resuelve el problema de la síntesis de voz de calidad en suajili para contextos con recursos limitados, como dispositivos móviles, navegadores web o sistemas embebidos. Ofrece dos voces diseñadas (Rafiki, masculina, y Furaha, femenina), salida mono a 24 kHz y un frontend de normalización de texto específico para suajili que convierte números, monedas, horas (incluido el sistema horario suajili), títulos, acrónimos y palabras inglesas a texto pronunciable.

Es relevante ahora porque la alternativa abierta más usada para suajili, facebook/mms-tts-swh, tiene licencia CC-BY-NC-4.0 (no comercial), pesa 145 MB y requiere 2,24 GB de memoria pico, mientras que este modelo es Apache-2.0, pesa 18 MB y usa 0,40 GB de memoria pico, con mejor inteligibilidad medida en FLEURS y Common Voice.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de texto + vocoder armónico-más-ruido (harmonic-plus-noise) que opera a tasa de trama; destilado de Kokoro-82M |
| Parámetros totales | 2,67 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se distribuye en ONNX y safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Suajili (sw), acento keniano |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (18 MB) y safetensors/PyTorch (13 MB) |

## Arquitectura y entrenamiento

El modelo es un sistema TTS de dos componentes: un codificador de texto y un vocoder de tipo armónico-más-ruido que sintetiza a tasa de trama en lugar de a tasa de audio, lo que explica su bajo coste computacional. Se entrena mediante destilación de Kokoro-82M: el codificador de texto aprende suajili de Kokoro sobre texto de FLEURS y Common Voice, mientras que el vocoder aprende una voz keniana a partir de grabaciones de KenSpeech. Posteriormente, la pronunciación y la prosodia de final de frase se refinan contra habla nativa keniana. Las voces Rafiki y Furaha son voces diseñadas, distintas de cualquier hablante grabado.

Los grafos ONNX no contienen muestreo aleatorio; el script `onnx_tts.py` suministra el ruido y muestra la secuencia completa de llamadas, lo que permite portar el modelo a cualquier runtime ONNX (móvil, web, C++). La versión PyTorch añade procesamiento por lotes, streaming e inferencia en GPU.

## Capacidades

- Síntesis de voz en suajili keniano con dos voces: Rafiki (masculina) y Furaha (femenina).
- Salida de audio mono a 24 kHz.
- Normalización de texto específica para suajili: números, dinero, porcentajes, unidades, horas en sistema horario suajili, títulos, abreviaturas, acrónimos y palabras inglesas.
- Inferencia en CPU sin GPU: aproximadamente 190 veces más rápido que el tiempo real en un hilo de CPU.
- Streaming en la versión PyTorch (primer audio en 15 ms).
- Procesamiento por lotes en la versión PyTorch.
- Portabilidad a cualquier runtime ONNX (móvil, web, C++).
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo TTS).

## Casos de uso

- Lectura de noticias y boletines en suajili: el modelo puede sintetizar párrafos largos con normalización automática de cifras, horas y acrónimos, adecuado para aplicaciones de acceso a información en zonas con baja alfabetización o conectividad limitada.
- Asistentes de voz en dispositivos móviles de gama baja: al ejecutarse en un solo hilo de CPU con 0,40 GB de memoria pico, cabe en teléfonos y dispositivos embebidos sin GPU, permitiendo interfaces de voz offline.
- Accesibilidad para personas con discapacidad visual: la velocidad de 190× tiempo real y la latencia de 27 ms por frase de 6 segundos permiten lectura de pantalla fluida en suajili.
- Sistemas de anuncios públicos y transporte: síntesis de avisos con horas en formato suajili (por ejemplo, "saa nane mchana") y nombres de lugares, integrable en altavoces de bajo consumo.
- Educación y aprendizaje de idiomas: generación de audio de referencia con dos voces para materiales de suajili, con pronunciación de palabras inglesas adaptada al habla keniana.
- Integración web mediante ONNX Runtime Web: el tamaño de 18 MB y la ausencia de dependencia de PyTorch permiten desplegar TTS en el navegador para aplicaciones de lectura o accesibilidad.
- Atención al cliente automatizada por voz en suajili: la versión PyTorch con streaming (primer audio en 15 ms) permite respuestas de voz de baja latencia en sistemas IVR.

## Benchmarks y rendimiento

Datos publicados por el autor, comparando con facebook/mms-tts-swh:

| Métrica | nano-edge-tts-swahili-3M | facebook/mms-tts-swh |
|---|---|---|
| Licencia | Apache-2.0 (uso comercial) | CC-BY-NC-4.0 (no comercial) |
| Descarga | 18 MB | 145 MB |
| Memoria pico | 0,40 GB | 2,24 GB |
| Tiempo de carga | 0,3 s | 5,7 s |
| Latencia, frase de 6 s | 27 ms (ONNX); primer audio en 15 ms en streaming (PyTorch) | 627 ms |
| Velocidad, 1 hilo de CPU | 190× tiempo real | 8× tiempo real |
| Voces | 2 (masculina, femenina) | 1 |
| Inteligibilidad FLEURS (WER / CER) | Rafiki 8,9 % / 1,6 % · Furaha 11,9 % / 2,2 % | 15,7 % / 3,3 % |
| Inteligibilidad Common Voice (WER / CER) | Rafiki 15,3 % / 2,8 % · Furaha 25,3 % / 5,0 % | 17,8 % / 3,5 % |
| Naturalidad UTMOS | Rafiki 3,73 · Furaha 4,22 | 2,59 |
| Normalización de texto | Números, dinero, horas, unidades, acrónimos, palabras inglesas | Ninguna |

Metodología: cada sistema leyó las 406 frases de test de FLEURS en suajili sin dígitos y 500 frases aleatorias de Common Voice 17 sin dígitos; MMS-1b-all las transcribió. Las grabaciones humanas obtienen 13,5 % / 3,1 % (FLEURS) y 22,6 % / 7,0 % (Common Voice) en la misma medida. Velocidad, latencia y memoria medidas en un hilo de CPU de un portátil Apple Silicon, con ONNX Runtime para este modelo y transformers para MMS-TTS.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; memoria pico de 0,40 GB en CPU.
- GPU recomendadas: no necesarias; la versión PyTorch admite `load(device="cuda")` pero no se documentan requisitos de VRAM para GPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU (móvil, web, embebido).
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web y C++), PyTorch, y cualquier runtime compatible con ONNX.
- Latencia y throughput: 27 ms por frase de 6 s en ONNX con un hilo de CPU; primer audio en 15 ms en streaming con PyTorch; 190× tiempo real en un hilo de CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | Tamaño | Voces | WER FLEURS | Memoria pico |
|---|---|---|---|---|---|---|
| nano-edge-tts-swahili-3M | 2,67 M | Apache-2.0 | 18 MB (ONNX) | 2 | 8,9 % (Rafiki) / 11,9 % (Furaha) | 0,40 GB |
| facebook/mms-tts-swh | No disponible | CC-BY-NC-4.0 | 145 MB | 1 | 15,7 % | 2,24 GB |

No se dispone de datos de otros modelos TTS en suajili en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en suajili keniano; no soporta otros idiomas.
- La model card menciona limitaciones con frases muy cortas, pero el texto está truncado en la información disponible.
- Riesgo de alucinación no aplica en el sentido habitual, pero la pronunciación de palabras inglesas o términos fuera del dominio de entrenamiento puede degradarse.
- La naturalidad medida (UTMOS 3,73 para Rafiki y 4,22 para Furaha) es inferior a la de voces humanas, aunque superior a MMS-TTS.
- La inteligibilidad en Common Voice es notablemente peor para Furaha (25,3 % WER) que para Rafiki (15,3 % WER), lo que puede limitar su uso en dominios ruidosos.
- No se documentan sesgos demográficos específicos; las voces son diseñadas y no corresponden a hablantes reales.
- Licencia Apache-2.0 permite uso comercial, pero no se documentan restricciones adicionales sobre el dataset de entrenamiento (FLEURS, Common Voice, KenSpeech) que el usuario deba verificar.
- No se documentan variantes cuantizadas ni requisitos de contexto, por lo que la integración en pipelines existentes requiere adaptar el frontend de normalización incluido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drmhse/nano-edge-tts-swahili-3M
- Kokoro-82M (modelo base para destilación): https://huggingface.co/hexgrad/Kokoro-82M
- facebook/mms-tts-swh (comparativa): https://huggingface.co/facebook/mms-tts-swh
- Dataset KenSpeech: https://huggingface.co/datasets/rlox/KenSpeech
- Dataset google/fleurs: no disponible como enlace directo en la información proporcionada
- Muestras de audio: https://huggingface.co/drmhse/nano-edge-tts-swahili-3M/resolve/main/samples/rafiki_habari.wav (y archivos equivalentes para furaha y otras frases)
