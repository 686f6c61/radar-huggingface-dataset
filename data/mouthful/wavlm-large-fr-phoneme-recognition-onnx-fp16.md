# mouthful/wavlm-large-fr-phoneme-recognition-onnx-fp16

## Resumen

`mouthful/wavlm-large-fr-phoneme-recognition-onnx-fp16` es una exportación a ONNX con pesos en precisión media (fp16) del reconocedor de fonemas en francés `imenba6/wavlm-large-fr-phoneme-recognition`, a su vez construido sobre el backbone `microsoft/wavlm-large`. El modelo realiza reconocimiento fonético (phone recognition) sobre audio de voz en francés a 16 kHz y devuelve una secuencia de logits por frame con una resolución temporal de 20 ms, lo que permite decodificar la transcripción fonética mediante CTC.

La relevancia de esta variante concreta es de despliegue: al estar exportada a ONNX con pesos fp16, reduce el tamaño del repositorio a 0,6 GB y permite ejecución en dispositivos con recursos limitados, en particular móviles, que es el caso de uso declarado por el autor (el juego de pronunciación Mouthful). No introduce cambios en el modelo original más allá de la conversión de formato y la cuantización a fp16.

La ficha se basa únicamente en la información disponible en la model card y en los metadatos de Hugging Face; muchos datos técnicos del entrenamiento original no están publicados en esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM-large (transformer encoder sobre representaciones de audio, con modelado enmascarado de habla) |
| Parametros totales | no disponible (el backbone WavLM-large ronda los 317 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: waveform a 16 kHz; salida: un frame cada 20 ms) |
| Tipos de cuantizacion | fp16 (pesos en media precision, exportacion ONNX) |
| Idiomas soportados | fr (frances) |
| Licencia | cc-by-sa-3.0 |
| Formato de pesos | ONNX (`model_fp16.onnx`), acompanado de `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo es un reconocedor fonético basado en WavLM-large de Microsoft, un encoder transformer preentrenado con objetivos de modelado enmascarado sobre audio de habla (speech denoising y predicción de unidades). Sobre ese backbone, el modelo base `imenba6/wavlm-large-fr-phoneme-recognition` añade una cabeza de clasificación fonética entrenada para francés, con decodificación CTC: la salida son logits por frame y el vocabulario incluye los tokens especiales `<s>` y `</s>`, con `pad_token_id` como blank de CTC.

Esta variante concreta no modifica la arquitectura ni el entrenamiento del modelo base: únicamente exporta los pesos a ONNX con precisión fp16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni detalles del proceso de ajuste del modelo base en la información proporcionada.

## Capacidades

- Reconocimiento fonético de audio de voz en francés a 16 kHz.
- Entrada: tensor `input_values` float32 de forma (1, samples), normalizado a media cero y varianza unitaria.
- Salida: tensor `logits` float32 de forma (1, frames, vocab), con un frame cada 20 ms.
- Decodificación CTC con blank configurable (`pad_token_id`).
- Ejecución en ONNX Runtime, orientada a dispositivos móviles por el uso de fp16.
- No se documentan capacidades de generación de texto, visión, tool calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de reconocimiento fonético.

## Casos de uso

- Juegos y aplicaciones de pronunciación: el caso de uso declarado por el autor (Mouthful). El modelo convierte la pronunciación del usuario en una secuencia de fonemas que se compara con la transcripción esperada para puntuar la pronunciación, con latencia baja gracias a ONNX fp16 en móvil.
- Evaluación de acento y pronunciación en apps de aprendizaje de francés: la salida por frames a 20 ms permite alinear fonemas en el tiempo y señalar qué segmentos se desvían del objetivo.
- Subtitulado fonético y transcripción forzada (forced alignment): al disponer de logits por frame, puede combinarse con un lexicon y un modelo de lenguaje fonético para alinear texto y audio.
- Sistemas de búsqueda por pronunciación: indexar audio en francés por su representación fonética para recuperar coincidencias homófonas o近似.
- Detección de errores de pronunciación en logopedia: comparar la secuencia de fonemas producida con la esperada para identificar sustituciones u omisiones concretas.
- Pipelines de análisis de habla en servidor o edge: integración en servicios de ONNX Runtime para procesar lotes de audio francés sin depender de frameworks de deep learning pesados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 0,6 GB en fp16, por lo que la huella de pesos es de aproximadamente 0,6 GB; el pico de memoria durante la inferencia depende de la longitud del audio de entrada.
- GPU recomendadas: no se especifican; al ser un modelo pequeño en fp16, cabe en GPUs consumer (por ejemplo, RTX 3060 en adelante) y en aceleradores de móvil compatibles con ONNX Runtime.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño de 0,6 GB.
- Opciones de despliegue: ONNX Runtime (CPU, GPU y móvil), con soporte de ejecución en Android/iOS mediante los bindings de ONNX Runtime.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mouthful/wavlm-large-fr-phoneme-recognition-onnx-fp16 | no disponible (backbone WavLM-large) | audio 16 kHz, frames de 20 ms | Reconocimiento fonetico frances | cc-by-sa-3.0 | Hugging Face, ONNX fp16 |
| imenba6/wavlm-large-fr-phoneme-recognition | no disponible (mismo backbone) | audio 16 kHz | Reconocimiento fonetico frances | MIT (base) | Hugging Face |
| microsoft/wavlm-large | ~317 M (no confirmado) | audio 16 kHz | Backbone de habla (representaciones) | CC BY-SA 3.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta francés; no hay capacidades multilingües documentadas.
- Es un modelo discriminativo de fonemas, no un modelo generativo: no produce texto ni respuestas.
- La licencia CC BY-SA 3.0 impone atribución y compartir igual: cualquier obra derivada debe distribuirse bajo la misma licencia, lo que condiciona el uso comercial y la integración en productos propietarios.
- La licencia del modelo base (`imenba6/...`) es MIT, pero la del backbone WavLM-large es CC BY-SA 3.0, que es la que se hereda.
- No hay información sobre sesgos, tasas de error ni robustez ante ruido o acentos; deben evaluarse antes de usar en producción.
- Al ser una exportación fp16, puede haber diferencias numéricas menores frente al modelo original en fp32.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mouthful/wavlm-large-fr-phoneme-recognition-onnx-fp16
- Modelo base: https://huggingface.co/imenba6/wavlm-large-fr-phoneme-recognition
- Backbone WavLM-large: https://huggingface.co/microsoft/wavlm-large
- Licencia del backbone (UniSpeech): https://github.com/microsoft/UniSpeech/blob/main/LICENSE
