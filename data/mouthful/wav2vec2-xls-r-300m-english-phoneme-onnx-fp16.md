# mouthful/wav2vec2-xls-r-300m-english-phoneme-onnx-fp16

## Resumen

El modelo `mouthful/wav2vec2-xls-r-300m-english-phoneme-onnx-fp16` es una exportación a ONNX con pesos en media precisión (fp16) de un reconocedor de fonemas del inglés basado en wav2vec2 XLS-R de 300 millones de parámetros. Lo publica el usuario mouthful como artefacto de despliegue para el juego de pronunciación Mouthful en dispositivos móviles. El modelo original sobre el que se basa es `mouthful/wav2vec2-xls-r-300m-english-phoneme`, un CTC phone recogniser afinado sobre el checkpoint multilingüe wav2vec2-xls-r-300m de Facebook.

La relevancia de esta variante es puramente de despliegue: convierte un modelo de reconocimiento fonético en un artefacto ONNX autocontenido con pesos fp16, pensado para inferencia eficiente en móvil sin depender del stack de PyTorch. El modelo recibe una forma de onda de audio a 16 kHz normalizada y devuelve logits CTC con una trama cada 20 ms, lo que permite alinear fonemas con el audio para evaluar la pronunciación del usuario.

No se trata de un modelo generativo ni conversacional: es un clasificador acústico de fonemas. Su utilidad está acotada a tareas de reconocimiento fonético, evaluación de pronunciación y transcripción a nivel de fonema en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder), exportado a ONNX |
| Parámetros totales | 300M (heredados del checkpoint base wav2vec2-xls-r-300m) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio no especificada en la model card) |
| Tipos de cuantización | fp16 (pesos en media precisión) |
| Idiomas soportados | inglés (fonemas del inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_fp16.onnx`) + `vocab.json` + `config.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es wav2vec2 XLS-R de 300M parámetros, un modelo auto-supervisado preentrenado sobre audio multilingüe y afinado aquí para reconocimiento de fonemas del inglés con una cabeza CTC. La exportación a ONNX conserva la estructura del encoder y expone dos tensores: `input_values` (forma de onda float32 de forma (1, samples) a 16 kHz, normalizada a media cero y varianza unitaria) y `logits` (float32 de forma (1, frames, vocab), con una trama cada 20 ms). El `pad_token_id` del `config.json` corresponde al token blank de CTC.

No se dispone de información sobre el dataset de afinado, el número de tokens de audio, ni si se aplicaron técnicas de aumento de datos o regularización. La model card solo indica que los pesos se exportaron en fp16 y que el veredicto de aprobado/suspendido del juego coincidió con el del modelo a precisión completa en todos los clips de prueba, lo que sugiere que la pérdida de precisión de fp16 no degrada la decisión final en ese caso de uso concreto.

## Capacidades

- Reconocimiento de fonemas del inglés a partir de audio a 16 kHz.
- Salida CTC con alineamiento temporal a resolución de 20 ms por trama.
- Inferencia en formato ONNX con pesos fp16, orientada a despliegue en móvil.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No soporta visión, audio-a-texto libre ni traducción.
- Capacidad multilingüe: limitada al inglés (el checkpoint base XLS-R es multilingüe, pero el afinado es específico de fonemas ingleses).
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Evaluación de pronunciación en aplicaciones móviles: el modelo recibe la grabación del usuario, produce logits CTC y permite comparar la secuencia de fonemas esperada con la detectada para emitir un veredicto de aprobado/suspendido, como hace el juego Mouthful.
- Juegos educativos de fonética: integración en apps de aprendizaje de inglés para señalar qué fonemas ha pronunciado mal el alumno mediante el alineamiento a 20 ms.
- Preprocesado para pipelines de síntesis de voz: extraer secuencias de fonemas de grabaciones para alimentar modelos TTS o de conversión voz-voz.
- Transcripción fonética de corpus: generar transcripciones a nivel de fonema de grabaciones en inglés para investigación lingüística o análisis de acento.
- Detección de errores de pronunciación en herramientas de logopedia: comparar la salida del modelo con la transcripción de referencia para identificar sustituciones y omisiones de fonemas.
- Despliegue en dispositivos con recursos limitados: al estar en ONNX fp16, puede ejecutarse con ONNX Runtime en móvil o en CPU sin GPU dedicada, reduciendo el tamaño del artefacto frente a la versión en precisión completa.
- Filtrado y segmentación de audio en pipelines de datos: usar las tramas CTC para localizar segmentos con actividad fonética antes de pasarlos a otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona una comprobación cualitativa: los veredictos de aprobado/suspendido del juego fueron idénticos a los del modelo a precisión completa en todos los clips de prueba.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 0,6 GB, por lo que la inferencia en fp16 requiere aproximadamente 0,6-1 GB de memoria, dependiendo del runtime y del tamaño de la ventana de audio.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU con ONNX Runtime. En GPU, cualquier tarjeta con al menos 2 GB de VRAM es suficiente (por ejemplo, GTX 1650, RTX 3050 o superiores).
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en iGPU y dispositivos móviles.
- Opciones de despliegue: ONNX Runtime (CPU, GPU o móvil), así como cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La resolución de salida es de una trama cada 20 ms, lo que condiciona la granularidad del alineamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mouthful/wav2vec2-xls-r-300m-english-phoneme-onnx-fp16 | 300M | no disponible | ONNX fp16 | Apache 2.0 | Hugging Face |
| mouthful/wav2vec2-xls-r-300m-english-phoneme | 300M | no disponible | PyTorch (safetensors presumiblemente) | Apache 2.0 | Hugging Face |
| facebook/wav2vec2-xls-r-300m | 300M | no disponible | PyTorch | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia wav2vec2 XLS-R porque no se dispone de información sobre otros reconocedores fonéticos comparables en la documentación proporcionada. La diferencia principal entre las tres variantes es el formato de pesos y el propósito: la versión ONNX fp16 está optimizada para despliegue ligero, mientras que las otras dos son checkpoints de entrenamiento o referencia.

## Limitaciones y advertencias

- El modelo solo reconoce fonemas del inglés; no es multilingüe pese a que el checkpoint base XLS-R sí lo sea.
- No es un modelo generativo: no puede producir texto libre, responder preguntas ni mantener conversaciones.
- Riesgo de alucinación en el sentido de fonemas espurios: como todo CTC, puede emitir secuencias de fonemas incorrectas en audio ruidoso o con acentos no representados en el entrenamiento.
- La cuantización a fp16 puede degradar ligeramente la calibración de los logits, aunque la model card afirma que los veredictos del juego no cambiaron.
- No se documentan sesgos demográficos, de acento o de género; al estar afinado solo para inglés, el rendimiento en otras variedades dialectales es desconocido.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base original y del checkpoint XLS-R de Facebook.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria adicional.
- No se especifica la ventana máxima de audio soportada; audios muy largos pueden requerir segmentación manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mouthful/wav2vec2-xls-r-300m-english-phoneme-onnx-fp16
- Modelo base: https://huggingface.co/mouthful/wav2vec2-xls-r-300m-english-phoneme
- Checkpoint original wav2vec2 XLS-R 300M de Facebook: https://huggingface.co/facebook/wav2vec2-xls-r-300m
