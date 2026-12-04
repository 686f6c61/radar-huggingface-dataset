# mercxry/sherpa-onnx-gigaam-multilingual-v2-e2e-int8

## Resumen

GigaAM-Multilingual-v2 en formato sherpa-onnx es una exportación del modelo de reconocimiento automático del habla (ASR) `ai-sage/GigaAM-Multilingual-v2`, publicada por el usuario mercxry. Se trata de un modelo transducer RNN-T de contexto completo (offline) convertido al formato NeMo-transducer que consume la librería sherpa-onnx, con el encoder cuantizado a int8 dinámico y los módulos decoder y joiner en fp32. La exportación emplea la cabeza "e2e", que produce salida formateada con mayúsculas, puntuación y dígitos, a partir de un vocabulario de 4026 tokens BPE más el token blank.

El modelo resuelve el problema de desplegar un ASR multilingüe de calidad en entornos de inferencia ligera sin depender de PyTorch: al estar en ONNX, puede ejecutarse con sherpa-onnx en CPU y GPU con un consumo de memoria reducido (el repositorio completo ocupa 0,8 GB). Cubre 21 idiomas, con especial énfasis en ruso y lenguas de la órbita postsoviética (kazajo, kirguís, uzbeko, bielorruso, tártaro, azerí, etc.), además de inglés, alemán, francés, español, italiano, neerlandés, polaco, portugués y otros.

Es relevante para desarrolladores que necesitan transcripción multilingüe on-premise o embebida, con licencia MIT y sin ataduras a un framework pesado. No es un modelo generativo de propósito general: es un ASR puro de tipo transducer, sin capacidades de texto, visión ni tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer RNN-T (encoder, decoder y joiner), exportado a formato NeMo-transducer de sherpa-onnx |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 s de audio por segmento (límite del modelo upstream de contexto completo) |
| Tipos de cuantizacion | int8 dinámico (QUInt8) en el encoder; decoder y joiner en fp32 |
| Idiomas soportados | ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt (21 idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.onnx`, `joiner.onnx`, `tokens.txt`) |
| Tamano del repositorio | 0,8 GB |
| Entrada de audio | log-mel de 64 bins, sin normalización (metadato `is_giga_am=1`) |
| Vocabulario | 4026 tokens BPE + blank (cabeza e2e) |
| Condicionamiento de idioma | fijo a `auto` dentro del grafo del encoder |
| Librería de inferencia | sherpa-onnx (probado con 2.0.3) |
| Modelo base | ai-sage/GigaAM-Multilingual-v2 (revisión `rnnt`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transducer RNN-T (Recurrent Neural Network Transducer) con tres componentes: un encoder acústico que procesa las features log-mel de 64 bins, un predictor/decoder que modela la secuencia de tokens y un joiner que combina ambos para producir la distribución sobre el vocabulario. La exportación conserva dos cabezas del modelo original: la cabeza "e2e", que genera texto formateado con puntuación, mayúsculas y dígitos, y la cabeza "raw" (publicada en un repositorio hermano) que emite transcripción sin formato. Ambas comparten los pesos del encoder.

El modelo base es GigaAM-Multilingual-v2 de ai-sage, entrenado sobre datos multilingües no especificados en la información disponible. La exportación a ONNX se realiza mediante el script `export-onnx.py` incluido en el repositorio, que requiere torch, torchaudio, `transformers<5`, onnx, onnxruntime, omegaconf, hydra-core y sentencepiece. La cuantización es int8 dinámica sobre los pesos del encoder, lo que reduce el tamaño y acelera la inferencia en CPU a costa de una posible pérdida mínima de precisión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF o DPO, ya que se trata de un modelo ASR y no de un modelo de lenguaje.

La innovación técnica destacable es la integración con sherpa-onnx mediante el metadato `is_giga_am=1`, que indica a la librería que debe aplicar el preprocesado de features específico de GigaAM (log-mel de 64 bins sin normalización) en lugar del pipeline estándar de NeMo. Esto permite que la inferencia ONNX reproduzca fielmente la salida del modelo PyTorch original, según verifica el autor en clips de ruso, inglés, alemán, español, francés e italiano.

## Capacidades

- Reconocimiento automático del habla (ASR) offline de contexto completo, con transcripción de audio de hasta 30 s por segmento.
- Salida formateada con mayúsculas, puntuación y dígitos gracias a la cabeza e2e (4026 tokens BPE + blank).
- Soporte multilingüe de 21 idiomas: ruso, inglés, kazajo, kirguís, uzbeko, bielorruso, francés, español, báskir, georgiano, armenio, rumano, turcomano, azerí, tayiko, alemán, italiano, neerlandés, polaco, portugués y tártaro.
- Condicionamiento de idioma automático (`auto`) fijado en el grafo del encoder, sin necesidad de especificar el idioma en tiempo de inferencia.
- Ejecución en CPU y GPU mediante sherpa-onnx, con encoder int8 para menor huella de memoria.
- Integración con VAD de sherpa-onnx para segmentar audio largo y respetar el límite de 30 s.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio generativo ni generación de texto libre: es un modelo ASR puro.

## Casos de uso

- Transcripción de reuniones y entrevistas multilingües: el modelo puede procesar segmentos de hasta 30 s con salida formateada (puntuación y mayúsculas) y condicionamiento automático de idioma, lo que simplifica pipelines donde los participantes alternan ruso, inglés y español sin etiquetar el idioma por turno.
- Subtitulado de vídeo y audio en producción: al ejecutarse en ONNX con sherpa-onnx, se integra en servicios de transcripción en tiempo casi real sobre CPU, con encoder int8 que reduce el coste por hora de audio procesado.
- Atención al cliente en centros multilingües: transcripción de llamadas en ruso, kazajo, uzbeko o español para generar registros textuales y alimentar sistemas de análisis de sentimiento o búsqueda, sin depender de APIs externas.
- Digitalización de archivos audiovisuales en lenguas de Asia Central: cobertura de kazajo, kirguís, uzbeko, tártaro, báskir y otras lenguas con pocos recursos, útil para organismos públicos y medios de comunicación regionales.
- Despliegue on-premise en entornos con requisitos de privacidad: la licencia MIT y el formato ONNX permiten embeber el modelo en aplicaciones locales (por ejemplo, software de dictado o transcripción médica) sin enviar audio a la nube.
- Investigación en ASR multilingüe: sirve como línea base reproducible en ONNX para comparar con otros transducers y para estudiar el efecto de la cuantización int8 en la precisión por idioma.
- Preprocesado de datasets de voz: transcripción masiva por lotes con sherpa-onnx y VAD para generar etiquetas de audio en 21 idiomas antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente indica que las salidas coinciden con el modelo PyTorch original en clips de prueba de ruso, inglés, alemán, español, francés e italiano, sin aportar métricas de WER ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,8 GB, por lo que la huella en memoria es reducida y apta para CPU.
- GPU recomendadas: no se especifican; al ser un modelo ONNX de pequeño tamaño, cualquier GPU con soporte de onnxruntime (por ejemplo, RTX 3060 en adelante) es suficiente, aunque el autor no publica recomendaciones.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con al menos 2 GB de memoria libre, aunque no hay cifras oficiales.
- Opciones de despliegue: sherpa-onnx (probado con 2.0.3) mediante `OfflineRecognizer.from_transducer` con `model_type="nemo_transducer"`; también puede ejecutarse con onnxruntime directamente. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| sherpa-onnx-gigaam-multilingual-v2-e2e-int8 (este) | RNN-T transducer, encoder int8 | 21 | 30 s | MIT | ONNX (sherpa-onnx) |
| sherpa-onnx-gigaam-multilingual-v2-raw-int8 | RNN-T transducer, encoder int8 | 21 | 30 s | MIT | ONNX (sherpa-onnx) |
| ai-sage/GigaAM-Multilingual-v2 (original) | RNN-T transducer, fp32 | 21 | 30 s | MIT | PyTorch |
| Whisper (variantes multilingües) | Transformer encoder-decoder | ~99 | 30 s | MIT | PyTorch, ONNX, GGML |

La comparación con Whisper es orientativa: no se dispone de datos de benchmarks que permitan comparar WER entre ambos en la información proporcionada. La variante "raw" del mismo modelo comparte encoder y se diferencia solo en la cabeza de salida (sin formato). El modelo original en PyTorch es la referencia de fidelidad, mientras que esta exportación prioriza despliegue ligero.

## Limitaciones y advertencias

- Límite de 30 s por segmento: el modelo upstream restringe la entrada de contexto completo a 30 segundos; es obligatorio segmentar audio más largo, por ejemplo con VAD de sherpa-onnx.
- Solo ASR: no genera texto libre, no razona, no hace tool calling ni procesa imágenes; no debe evaluarse como modelo de lenguaje.
- Cobertura desigual por idioma: aunque declara 21 idiomas, la calidad puede variar notablemente entre ruso (idioma principal del modelo base) y lenguas con menos datos como tayiko, turcomano o armenio; no hay métricas públicas por idioma.
- Riesgo de alucinación en ASR: como todo transducer, puede producir transcripciones plausibles pero incorrectas en audio con ruido, acentos fuertes o solapamiento de hablantes.
- Cuantización int8: la cuantización dinámica del encoder puede degradar ligeramente la precisión frente al modelo fp32 original; el autor no publica la magnitud de esa pérdida.
- Condicionamiento de idioma fijo a `auto`: no es posible forzar un idioma concreto en esta exportación sin regenerar el grafo, lo que puede afectar a audio con cambio de idioma o muy corto.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero conviene conservar el aviso de copyright del modelo base ai-sage.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente del rendimiento.
- Fecha de creación futura en los metadatos (2026-11-28): conviene verificar la integridad y procedencia de los archivos antes de usarlos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mercxry/sherpa-onnx-gigaam-multilingual-v2-e2e-int8
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Variante raw (misma encoder): https://huggingface.co/mercxry/sherpa-onnx-gigaam-multilingual-v2-raw-int8
- Librería sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Script de exportación: `export-onnx.py` incluido en el repositorio
