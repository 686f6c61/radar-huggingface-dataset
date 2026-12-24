# Dikaa16/transcut-aligner

## Resumen

`Dikaa16/transcut-aligner` es una conversión a ONNX de `facebook/wav2vec2-base-960h`, un modelo de reconocimiento automático del habla (ASR) basado en la arquitectura wav2vec2 de Facebook (Meta). El modelo original está preentrenado de forma auto-supervisada sobre audio sin etiquetar y ajustado posteriormente con el corpus LibriSpeech de 960 horas de audio en inglés transcrito. El repositorio publicado por el usuario Dikaa16 no aporta información adicional sobre el propósito específico del sufijo "transcut-aligner", por lo que debe interpretarse como una redistribución del modelo base en formato ONNX.

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR de 95 millones de parámetros en entornos donde no hay acceso a PyTorch o donde se requiere despliegue ligero mediante ONNX Runtime, con una huella en disco de aproximadamente 0,1 GB. El modelo está orientado a transcripción de voz en inglés y no incorpora capacidades de generación de texto, razonamiento ni visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder con extractor convolucional de características) |
| Parametros totales | ~95 millones (heredados de wav2vec2-base-960h) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana típica de ~10 s por segmento en wav2vec2) |
| Tipos de cuantizacion | ONNX con menor precisión en algunas capas (según model card); no se detallan los tipos exactos |
| Idiomas soportados | inglés (derivado de LibriSpeech 960h); no se declaran otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura wav2vec2-base: un extractor convolucional de características que procesa la forma de onda de audio en bruto y un encoder transformer de 12 capas con 768 dimensiones ocultas. El preentrenamiento original de Facebook se realizó de forma auto-supervisada sobre audio sin etiquetar (con objetivos de enmascaramiento contrastivo), y el ajuste fino se llevó a cabo sobre LibriSpeech 960h, un corpus de lectura en inglés con transcripciones alineadas.

La única modificación documentada en este repositorio es la conversión a formato ONNX con reducción de precisión en algunas capas, lo que reduce el tamaño y facilita la inferencia en CPU o entornos sin PyTorch. No se documentan cambios en los datos de entrenamiento, en el proceso de ajuste ni en la tokenización. No hay información sobre RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés: transcripción de audio a texto.
- Extracción de representaciones de audio (features) para tareas posteriores si se usa como encoder.
- Inferencia mediante ONNX Runtime, sin dependencia obligatoria de PyTorch.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta generación de texto libre, visión, audio generativo ni modo "thinking".
- Capacidad multilingüe: no disponible; el modelo está entrenado para inglés.

## Casos de uso

- Transcripción de reuniones en inglés: el modelo puede convertir grabaciones de audio en texto para actas o búsqueda posterior, aprovechando su entrenamiento en LibriSpeech para voz leída y su despliegue ligero en ONNX.
- Subtitulado automático de vídeos en inglés: integración en pipelines de procesado de medios donde se requiera transcripción rápida sin GPU dedicada, usando ONNX Runtime en CPU.
- Análisis de llamadas de atención al cliente: transcripción de grabaciones para extraer palabras clave o alimentar sistemas de análisis de sentimiento, con la ventaja de un modelo de 95 M de parámetros fácil de desplegar.
- Prototipado de asistentes de voz: uso como componente ASR en aplicaciones de voz a texto en tiempo casi real sobre hardware modesto, gracias al formato ONNX.
- Indexación de archivos de audio: conversión masiva de archivos de audio en inglés a texto para construir índices de búsqueda o archivos documentales.
- Evaluación de pipelines ASR: uso como línea base reproducible en entornos ONNX para comparar con modelos más grandes o cuantizados, dado su tamaño reducido y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER (word error rate) ni comparaciones con otros modelos. El modelo original `facebook/wav2vec2-base-960h` reporta un WER de aproximadamente 3,4 % en el conjunto de test de LibriSpeech (clean) y 8,5 % (other) según su documentación original, pero estos datos no aparecen en la información proporcionada para este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~95 M de parámetros en ONNX, la inferencia puede ejecutarse en CPU; en GPU, el consumo es inferior a 1 GB en precisión reducida.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier tarjeta con al menos 2 GB de VRAM es suficiente (por ejemplo, GTX 1050, RTX 3050, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (principal), con posibilidad de integración en servidores ligeros; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Dikaa16/transcut-aligner | ~95 M | audio en inglés, ventana típica ~10 s | no disponible | Apache-2.0 | ONNX |
| facebook/wav2vec2-base-960h | ~95 M | audio en inglés, ventana típica ~10 s | WER ~3,4 % (clean) / ~8,5 % (other) en LibriSpeech según documentación original | Apache-2.0 | PyTorch / safetensors |
| openai/whisper-small | ~244 M | audio multilingüe, ventana 30 s | WER variable; multilingüe | MIT | PyTorch / safetensors |
| facebook/wav2vec2-large-960h | ~317 M | audio en inglés | WER inferior al base en LibriSpeech | Apache-2.0 | PyTorch / safetensors |

La comparativa se basa en modelos de la misma categoría (ASR). Los datos de rendimiento de `transcut-aligner` no están publicados; los de `wav2vec2-base-960h` corresponden a la documentación original del modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado con LibriSpeech (lectura en inglés), el rendimiento puede degradarse con acentos no nativos, ruido de fondo, habla espontánea o audio telefónico.
- Riesgo de alucinación: en ASR, el modelo puede producir transcripciones incorrectas o inventar palabras en segmentos con ruido o silencio; no hay mecanismo de confianza documentado.
- Limitaciones de contexto o idioma: solo inglés; no se declaran otros idiomas. La ventana de audio está limitada por la arquitectura wav2vec2 (segmentos de ~10 s), por lo que audios largos requieren segmentación previa.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de copyright y la licencia; el modelo original es © Facebook, Inc. y sus afiliados.
- Caveats para producción: la model card no documenta el proceso de conversión a ONNX ni la precisión exacta de las capas reducidas, lo que dificulta reproducir el rendimiento; no hay métricas de calidad publicadas para esta conversión concreta. El nombre "transcut-aligner" no está explicado, por lo que no debe asumirse funcionalidad de alineación o corte sin verificación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Dikaa16/transcut-aligner
- Modelo original: https://huggingface.co/facebook/wav2vec2-base-960h
- Paper wav2vec2 (referencia del modelo base): https://arxiv.org/abs/2006.11477
