# litert-community/Irodori-TTS-v5-Small-MF

## Resumen

Irodori-TTS-v5-Small-MF es un modelo de síntesis de voz (text-to-speech) para japonés, desarrollado originalmente por Aratako y convertido al formato LiteRT (`.tflite`) por la comunidad litert-community para su ejecución en dispositivo. Se trata de una destilación MeanFlow del modelo Irodori-TTS-v5-Small, lo que le permite generar voz en 4 pasos de muestreo por defecto, con una única llamada al transformer de difusión por paso. El modelo acepta texto con etiquetas, voz de referencia opcional para clonación y una descripción de estilo opcional, y devuelve audio a 48 kHz.

La relevancia de esta versión radica en su orientación a la inferencia on-device: los grafos `.tflite` con pesos en fp16 están pensados para ejecutarse en teléfonos Android (arm64-v8a, API 26 o superior) mediante la API `CompiledModel` de LiteRT 2.4.1, así como en CPU x86-64 con un runner de Python. Esto permite integrar TTS de calidad en aplicaciones móviles sin depender de la nube.

El modelo está publicado con licencia MIT y el repositorio ocupa 2,5 GB. Al ser una destilación MeanFlow, no acepta Voice captions (solo Style captions y voz de referencia), una limitación importante frente a la versión de 40 pasos del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión con destilación MeanFlow (codec decoder + duration predictor) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Texto limitado a 256 tokens; Style caption limitada a 128 tokens (sin truncado) |
| Tipos de cuantizacion | Pesos en fp16 en grafos `.tflite` |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | LiteRT `.tflite` (grafos), `duration_layout.npz`, tokenizer incluido |

## Arquitectura y entrenamiento

El modelo es una destilación MeanFlow del Irodori-TTS-v5-Small original. La arquitectura combina un transformer de difusión que genera representaciones de audio en 4 pasos de muestreo por defecto (una llamada al transformer por paso), un codec decoder que convierte esas representaciones en audio a 48 kHz y un predictor de duración que estima la longitud de la salida (puede omitirse especificando `--seconds`). La destilación MeanFlow reduce el número de pasos necesarios frente al modelo base de 40 pasos, a costa de eliminar la capacidad de condicionar por Voice caption.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en la información proporcionada. La conversión a LiteRT se realizó con pesos en fp16 y se validó tanto en un Galaxy S26 (GPU o CPU para el transformer de difusión, CPU para el resto de grafos) como en CPU Linux x86-64.

## Capacidades

- Generación de voz a partir de texto en japonés, con salida a 48 kHz mono en float32.
- Soporte de etiquetas (tags) en el texto de entrada para control de la síntesis.
- Clonación de voz mediante grabaciones de referencia (`--ref-wav`), con hasta 30 s por archivo y 30 s en total entre clips.
- Control de estilo global mediante Style caption (`--style-caption`), limitada a 128 tokens.
- Control de la duración de salida mediante `--seconds` (0,5 a 60 s), que omite el predictor de duración.
- Muestreo configurable con `--num-steps` (por defecto 4) y semilla de ruido inicial (`--seed`).
- Ejecución on-device en Android mediante la API `CompiledModel` de LiteRT y en CPU mediante el runner de Python.
- No soporta Voice captions (el runner rechaza `--voice-caption` con un error explícito).

## Casos de uso

- Lectura de textos en aplicaciones Android: integración del grafo `.tflite` en una app Kotlin para convertir notificaciones, artículos o mensajes en voz japonesa sin conexión, aprovechando la API `CompiledModel` y el backend CPU/GPU.
- Asistentes de voz embebidos: el modelo puede generar respuestas habladas en japonés en dispositivos móviles, con control de estilo para adaptar el tono de la respuesta al contexto conversacional.
- Clonación de voz para accesibilidad: a partir de grabaciones de referencia de hasta 30 s, se puede generar voz personalizada para usuarios con dificultades del habla, ejecutándose localmente sin enviar datos biométricos a la nube.
- Audiolibros y contenido narrado: con `--seconds` para fijar la duración y `--num-steps 8` para mayor calidad, se pueden generar fragmentos de hasta 60 s por petición, encadenando peticiones para textos largos.
- Prototipado de interfaces de voz en Linux: el runner de Python permite validar pipelines de TTS en CPU x86-64 antes de portar la integración a Android, con un consumo medido de 6,0 GiB de memoria residente.
- Pruebas de doblaje y localización al japonés: la combinación de Style caption y voz de referencia permite generar variantes de una misma locución para evaluar tonos y estilos antes de una producción final.
- Investigación en TTS on-device: el repositorio incluye el código de la app Android y el runner, lo que facilita experimentar con destilación MeanFlow y comparar latencias entre backends GPU y CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MOS, similitud de voz, etc.) en la información disponible. Sí se incluyen mediciones de rendimiento de inferencia en un Galaxy S26 (SM-S942Q) con LiteRT 2.4.1, sobre una petición fija de 128 frames (5,12 s de audio) con 4 pasos:

| Transformer de difusión en | Tiempo total | Carga de grafos | 4 llamadas al transformer (mediana por llamada) | Codec decoder (CPU) | Memoria pico (VmHWM) |
|---|---:|---:|---:|---:|---:|
| GPU (modo `auto`) | 25,4 s | 18,6 s | 0,67 s (166 ms) | 4,6 s | 7,1 GiB |
| CPU, 4 hilos | 13,2 s | 6,1 s | 1,53 s (380 ms) | 4,5 s | 5,8 GiB |

En el runner de Python sobre Linux x86-64 (WSL2, Intel Core Ultra 9 386H), una petición generó 3,88 s de audio a 48 kHz con un pico de 6,0 GiB de memoria residente. La app Android vuelve a cargar y compilar los grafos en cada petición; en la fila GPU, el transformer de difusión consume 16,2 s de la carga, frente a 3,6 s en la fila CPU.

## Requisitos de hardware

- Memoria: el runner de Python alcanzó 6,0 GiB de memoria residente para peticiones de 3,9 a 4,6 s de audio; la app Android, entre 5,8 y 7,1 GiB (VmHWM) para peticiones de 4,2 a 5,1 s. Dispositivos con menos memoria libre pueden cerrar la app.
- Android: teléfonos arm64-v8a con Android 8.0 (API 26) o superior; probado en Galaxy S26 (SM-S942Q).
- CPU x86-64: probado en Linux (WSL2) con Intel Core Ultra 9 386H, Python 3.12, ai-edge-litert 2.4.1, numpy 2.5.5, soundfile 0.14.0 y tokenizers 0.23.3.
- GPU: no se especifican modelos de GPU de escritorio; en Android el transformer de difusión puede ejecutarse en GPU si su salida pasa una comprobación contra la CPU al cargar.
- Despliegue: LiteRT (ai-edge-litert) para Python y la API `CompiledModel` de LiteRT 2.4.1 para Android. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia: en el Galaxy S26, 13,2 s en total con todo en CPU y 25,4 s con el transformer en GPU para una petición de 5,12 s de audio, incluyendo la carga de grafos en cada petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pasos de muestreo | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Irodori-TTS-v5-Small-MF (LiteRT) | no disponible | 256 tokens de texto / 128 de Style | 4 (MeanFlow) | MIT | `.tflite` fp16 | Sin Voice captions; on-device |
| litert-community/Irodori-TTS-v5-Small | no disponible | no disponible | 40 | MIT | `.tflite` | Acepta Voice captions; misma familia |
| Aratako/Irodori-TTS-v5-Small-MF (original) | no disponible | no disponible | 4 (MeanFlow) | MIT | PyTorch | Modelo base en PyTorch |

No se dispone de datos de benchmarks que permitan comparar la calidad de estos modelos entre sí ni con alternativas de otros autores.

## Limitaciones y advertencias

- Solo soporta japonés; no se ha validado para otros idiomas.
- No acepta Voice captions: el modelo se destiló sin ellas y el runner rechaza `--voice-caption`. Para control por voz hay que usar `--ref-wav` o la versión de 40 pasos.
- Límites estrictos de entrada: 256 tokens de texto y 128 tokens de Style caption, contando el token de inicio y el prefijo `Style: `, sin truncado automático; superarlos provoca un error.
- Consumo de memoria elevado para un dispositivo móvil: picos de 5,8 a 7,1 GiB en Android, lo que puede provocar el cierre de la app en teléfonos con poca memoria libre.
- La app Android recarga y recompila los grafos en cada petición, lo que añade entre 6,1 y 18,6 s de latencia inicial según el backend.
- Riesgo de alucinación y artefactos de audio inherente a los modelos generativos de voz; no se han publicado evaluaciones de calidad (MOS) en la información disponible.
- No se documentan sesgos concretos del modelo en la información proporcionada.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y de las grabaciones de referencia usadas para clonación, que pueden tener sus propios derechos.
- El repositorio no incluye información sobre el dataset de entrenamiento, lo que limita la evaluación de riesgos de sesgo y de reproducción de voces no autorizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Irodori-TTS-v5-Small-MF
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Versión de 40 pasos en LiteRT: https://huggingface.co/litert-community/Irodori-TTS-v5-Small
- Repositorio del modelo original: https://github.com/Aratako/Irodori-TTS
- Guía de inferencia y control: https://github.com/Aratako/Irodori-TTS/blob/main/docs/inference.md
- Sección MeanFlow de la guía: https://github.com/Aratako/Irodori-TTS/blob/main/docs/inference.md#meanflow-model
