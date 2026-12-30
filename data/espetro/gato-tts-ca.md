# espetro/gato-tts-ca

## Resumen

gato-tts-ca es un modelo de síntesis de voz (text-to-speech) para catalán con acento central, desarrollado por el usuario espetro mediante ajuste fino del modelo Kitten TTS 2 Pico, que originalmente está orientado al español. El modelo está pensado para ejecutarse en dispositivo (on-device) y en CPU, con un tamaño de repositorio de apenas 5,1 MB en formato ONNX, lo que lo convierte en una alternativa muy ligera frente a voces como Piper.

Es un checkpoint temprano y experimental: el propio autor lo describe como una referencia sobre la que mejorar, no como un producto terminado. Ofrece dos voces (`female` y `male`) a 24 kHz, sin dependencias para el preprocesado de grafemas a fonemas (g2p) y con un pipeline de inferencia sencillo basado en onnxruntime y numpy. Su relevancia radica en demostrar que es posible obtener voces catalanas funcionales con un coste de almacenamiento mínimo y ejecución en CPU, aunque con limitaciones conocidas en la normalización de texto y en la naturalidad percibida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: KittenML/kitten-tts-2-pico; inferencia en ONNX) |
| Parámetros totales | no disponible (el checkpoint ocupa 5,1 MB en 8 bits y almacenamiento compactado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo TTS; procesa por frases o secuencias de fonemas) |
| Tipos de cuantización | 8 bits, con el resto de los pesos empaquetados de forma compacta |
| Idiomas soportados | catalán (ca), acento central |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

No se proporciona detalle de la arquitectura interna del modelo base KittenML/kitten-tts-2-pico en la información disponible. El modelo es un ajuste fino del mismo durante 9.000 pasos sobre 23,6 horas de Common Voice 16.1 en catalán (19.524 clips, 18 hablantes, licencia CC0), mezcladas con voz sintética en español procedente del modelo base.

El texto se convierte en fonemas mediante reglas escritas a mano por el autor, sin dependencias externas; `model.onnx` recibe directamente números de fonemas, no texto. Durante el entrenamiento se produjo un desenfoque en las partes responsables de generar el sonido, por lo que el autor promedió los pesos con el modelo original en una proporción del 60% Kitten y 40% propios. Las dos voces se obtienen promediando dos voces en español de Kitten, y su ritmo y melodía reflejan la media de los voluntarios catalanes del dataset. El almacenamiento utiliza pesos en 8 bits con el resto compactado.

## Capacidades

- Generación de voz en catalán con acento central, en dos voces (`female` y `male`) a 24 kHz.
- Ejecución en CPU y en dispositivo mediante onnxruntime.
- Conversión de texto a fonemas mediante reglas propias de grafemas a fonemas, sin dependencias.
- No dispone de soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).
- No se documentan capacidades multimodales adicionales como visión o audio de entrada.

## Casos de uso

- Lectura de notificaciones y mensajes en aplicaciones móviles o escritorio en catalán: la inferencia se ejecuta en CPU y el modelo ocupa 5,1 MB, por lo que puede empaquetarse dentro de la propia aplicación offline.
- Síntesis de voz para sistemas de accesibilidad (lectura de pantalla): el pequeño tamaño de disco y el soporte de dos voces permiten integrarlo en lectores de pantalla o asistentes sin requisitos de GPU.
- Generación de avisos para paradas de transporte o megafonía local: el modelo puede sintetizar frases fijas en tiempo casi real en CPU, aunque los números deberían escribirse con palabras.
- Prototipos de asistentes conversacionales en catalán: al ser un checkpoint ligero, permite iterar rápidamente en pipelines de voz y evaluar la calidad antes de migrar a un modelo mayor.
- Pruebas de datos y validación de corpus: puede usarse para generar o leer frases de prueba en catalán en entornos de evaluación de sistemas de reconocimiento de voz.
- Dispositivos embebidos y microcontroladores con recursos limitados: al requerir solo onnxruntime y numpy y correr en CPU, encaja en entornos con pocos recursos donde no hay GPU.

## Benchmarks y rendimiento

El autor evalúa la inteligibilidad con un reconocedor de voz (Whisper large-v3-turbo) sobre 100 frases catalanas del conjunto de test de Common Voice, midiendo la tasa de error de palabras (WER). Menor es mejor.

| 100 frases en catalán | WER |
|---|---|
| Grabaciones humanas | 17,3% |
| Este modelo, `female` | 20,8% |
| Este modelo, `male` | 20,3% |
| Piper `ca_ES-upc_ona-medium` (63 MB) | 18,6% |

En las 41 frases sin coincidencias de cuatro palabras seguidas con el entrenamiento: humanos 11,1%, `female` 12,8%, `male` 10,9% y Piper 9,2%. El autor indica que no hay valoraciones subjetivas de naturalidad y que la evaluación mide inteligibilidad, no la calidad percibida. No se han publicado otros benchmarks (MMLU, HumanEval, etc.), que no aplican a un modelo TTS.

## Requisitos de hardware

- Inferencia en CPU únicamente, sin requisitos de GPU documentados.
- VRAM estimada: no aplica; el checkpoint en 8 bits y compactado ocupa 5,1 MB.
- GPU recomendadas: ninguna requerida; no se documenta soporte acelerado.
- Cabe en cualquier hardware: desde microcontroladores o Raspberry Pi hasta portátiles, al ejecutarse con onnxruntime y numpy.
- Opciones de despliegue: onnxruntime (Python 3.13, con `numpy` y `onnxruntime`); no se documentan adaptaciones a vLLM, llama.cpp ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | WER (frases similares) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gato-tts-ca `female` | 5,1 MB | no disponible | 20,8% | Apache-2.0 | ONNX, Hugging Face |
| gato-tts-ca `male` | 5,1 MB | no disponible | 20,3% | Apache-2.0 | ONNX, Hugging Face |
| Piper `ca_ES-upc_ona-medium` | 63 MB | no disponible | 18,6% | no disponible | disponible para Piper |

No se dispone de más datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Los dígitos se omiten en la síntesis: es necesario escribir los números con palabras.
- No se expanden abreviaturas como `Sr.` o `c/`.
- Los nombres y palabras extranjeras se pronuncian como si fueran catalanas, lo que puede degradar la inteligibilidad.
- Los artículos personales se unen al nombre siguiente (por ejemplo, `na Gina` puede sonar como una sola palabra).
- Solo se entrenó el acento central del catalán; no cubre otras variantes.
- Es un checkpoint temprano: la primera versión sonaba más robótica pero ligeramente más clara (18,2% de WER en la voz `female`).
- Las grabaciones de entrenamiento provienen de micrófonos domésticos de voluntarios, por lo que puede arrastrar ruido de sala.
- Los autores del modelo base no especifican los datos con los que se entrenó, por lo que esa parte no puede verificarse.
- Licencia Apache-2.0; se recomienda revisar `NOTICE` para las fuentes.
- No hay valoración subjetiva de naturalidad y no se recomienda usarlo en producción sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espetro/gato-tts-ca
- Modelo base: https://huggingface.co/KittenML/kitten-tts-2-pico
- Dataset: https://huggingface.co/datasets/xaviviro/common_voice_16_1_ca_up_5
- Muestras de audio: https://huggingface.co/espetro/gato-tts-ca/resolve/main/samples/female-1.wav y https://huggingface.co/espetro/gato-tts-ca/resolve/main/samples/male-1.wav (también `female-2.wav`, `male-2.wav`, `female-3.wav` y `male-3.wav`)
- No se proporcionan papers ni blogs adicionales en la información disponible.
