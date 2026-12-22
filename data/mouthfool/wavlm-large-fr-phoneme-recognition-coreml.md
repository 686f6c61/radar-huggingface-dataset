# mouthfool/wavlm-large-fr-phoneme-recognition-coreml

## Resumen

`mouthfool/wavlm-large-fr-phoneme-recognition-coreml` es una conversión a Core ML del reconocedor de fonemas del francés `imenba6/wavlm-large-fr-phoneme-recognition`, que a su vez parte de `microsoft/wavlm-large`. El modelo realiza reconocimiento fonémico (phone recognition) sobre audio de 16 kHz en francés y se ha empaquetado como ML Program (`model.mlmodelc`) en precisión fp16 para su ejecución en iPhone dentro del juego de pronunciación Mouthfool.

La relevancia práctica está en que permite ejecutar un modelo tipo WavLM-Large (del orden de cientos de millones de parámetros) íntegramente en dispositivo, sin servidor, con una ventana de audio configurable de 2 a 12 segundos. El repo ocupa unos 0,6 GB y se distribuye bajo CC BY-SA 3.0, la misma licencia que exige el modelo base de Microsoft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM-Large (transformer de codificación de voz con gated relative position bias), salida CTC por fotograma |
| Parametros totales | no disponible (WavLM-Large tiene del orden de 300 M en su versión original; la model card no lo explicita) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica en tokens; ventana de audio de 2, 4, 6, 8 o 12 s (32 000, 64 000, 96 000, 128 000, 192 000 muestras a 16 kHz) |
| Tipos de cuantizacion | fp16 para la mayor parte de la red; layer norms y softmax en float32 |
| Idiomas soportados | francés (fr) |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | Core ML ML Program compilado (`model.mlmodelc`), ~614 MB; incluye `vocab.json` y `config.json` |
| Entrada | tensor `xm` float32 de forma (1, 2, n): canal 0 = onda normalizada (media 0, varianza 1) con padding a ceros; canal 1 = máscara 1/0 |
| Salida | logits de forma (1, n_frames, vocab); un fotograma cada 20 ms |
| Unidad de ejecución recomendada | GPU (`MLComputeUnitsCPUAndGPU`), no Neural Engine |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura WavLM-Large de Microsoft: un encoder transformer que procesa la señal de audio directamente y produce representaciones por fotograma, aquí proyectadas a logits de fonemas con un vocabulario definido en `vocab.json` (incluye los tokens especiales `<s>` y `</s>`, y el `pad_token_id` actúa como blank de CTC). El checkpoint original fue afinado por `imenba6` para reconocimiento fonémico en francés; la model card no detalla el conjunto de datos, el número de pasos ni si hubo entrenamiento con objetivos auxiliares.

La conversión a Core ML introduce adaptaciones técnicas específicas: el sesgo posicional relativo con compuerta se calcula una sola vez para el clip más largo y se recorta a los fotogramas activos, y los fotogramas de padding se enmascaran en la atención. La precisión es mixta (fp16 general, fp32 en layer norms y softmax) porque una conversión totalmente fp16 invertía 1 de 600 veredictos de prueba. En PyTorch float32 el modelo con padding coincide con el original con un error de 6e-4.

## Capacidades

- Reconocimiento fonémico (phone recognition) de audio en francés a 16 kHz, con salida por fotograma cada 20 ms.
- Manejo de clips de duración variable (2, 4, 6, 8 o 12 s) mediante padding con máscara explícita.
- Inferencia en dispositivo en iOS mediante Core ML, con ejecución en GPU.
- Salida en logits, apta para decodificación CTC aguas abajo.
- No incluye generación de texto, tool calling, agentes ni capacidades multimodales más allá del audio.

## Casos de uso

- Corrección de pronunciación en aplicaciones móviles: comparar la secuencia de fonemas reconocida con la esperada para una palabra o frase, como hace el juego Mouthfool en iPhone, sin enviar audio a un servidor.
- Aprendizaje de idiomas offline: evaluar la articulación de estudiantes de francés en tiempo real en el dispositivo, con ventanas de 2 a 4 segundos por intento.
- Aplicaciones de accesibilidad: transcripción fonémica local para sistemas de ayuda a la comunicación que no pueden depender de conectividad.
- Investigación lingüística de campo: recogida y etiquetado fonémico de corpus de francés en dispositivos sin conexión, con clips de hasta 12 s.
- Control por voz restringido a vocabulario: usar los fonemas reconocidos como entrada de comandos en apps donde la privacidad impide usar ASR en la nube.
- Integración en pipelines de evaluación automática de TTS: generar audio sintético y comparar su transcripción fonémica con la referencia para detectar errores de pronunciación.
- Prototipado de sistemas de alineación forzada: la salida por fotograma a 20 ms sirve para alinear fonemas con el eje temporal del audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de fidelidad de la conversión: coincidencia con el original a 6e-4 en PyTorch float32, veredictos pass/fail idénticos al modelo ONNX en 600 clips de prueba en francés (TTS, palabras correctas e incorrectas) y una variación máxima de puntuación de 2,3 puntos.

## Requisitos de hardware

- Tamaño del artefacto: ~614 MB compilado (`model.mlmodelc`), repo de 0,6 GB.
- Ejecución prevista en iPhone mediante Core ML; la model card recomienda GPU (`MLComputeUnitsCPUAndGPU`) y desaconseja el Neural Engine.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo en fp16 y las activaciones de WavLM-Large, es esperable un consumo del orden de 1-2 GB en el dispositivo.
- GPU de escritorio: no se documentan requisitos para A100, H100 ni RTX 4090; el formato Core ML está orientado a Apple.
- Opciones de despliegue: Core ML en iOS/macOS; para servidor habría que recurrir al checkpoint original en PyTorch (`imenba6/wavlm-large-fr-phoneme-recognition`) con frameworks como vLLM no aplicables aquí, o exportaciones a ONNX (la model card menciona un modelo ONNX de referencia).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mouthfool/wavlm-large-fr-phoneme-recognition-coreml | no disponible (WavLM-Large) | audio de 2-12 s | CC BY-SA 3.0 | Core ML (fp16) | Hugging Face, 27 descargas |
| imenba6/wavlm-large-fr-phoneme-recognition | no disponible (WavLM-Large) | no disponible | MIT | PyTorch (presumible) | Hugging Face |
| microsoft/wavlm-large | ~300 M (versión original) | audio variable | CC BY-SA 3.0 | PyTorch | Hugging Face |

## Limitaciones y advertencias

- Solo cubre francés; no hay soporte multilingüe.
- La licencia CC BY-SA 3.0 es copyleft: obliga a compartir derivados bajo la misma licencia y a atribuir, lo que condiciona el uso comercial cerrado.
- El modelo está empaquetado exclusivamente para Core ML; no es directamente usable en servidores Linux ni con llama.cpp, Ollama o vLLM.
- La precisión fp16 introduce pequeñas desviaciones (hasta 2,3 puntos de puntuación en las pruebas reportadas), aunque los veredictos pass/fail coincidieron en 600 clips.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de dominio (ruido, acentos, audio telefónico).
- La decodificación CTC y el mapeo de logits a fonemas corren a cargo del integrador; el repo solo aporta `vocab.json` y `config.json`.
- El modelo base es de Microsoft y su licencia CC BY-SA 3.0 se hereda, aunque el checkpoint intermedio de `imenba6` figure como MIT.

## Enlaces

- Hugging Face: https://huggingface.co/mouthfool/wavlm-large-fr-phoneme-recognition-coreml
- Modelo base (imenba6): https://huggingface.co/imenba6/wavlm-large-fr-phoneme-recognition
- WavLM-Large de Microsoft: https://huggingface.co/microsoft/wavlm-large
- Licencia UniSpeech/WavLM: https://github.com/microsoft/UniSpeech/blob/main/LICENSE
