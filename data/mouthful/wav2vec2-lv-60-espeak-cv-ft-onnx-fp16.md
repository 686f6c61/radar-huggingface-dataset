# mouthful/wav2vec2-lv-60-espeak-cv-ft-onnx-fp16

## Resumen

`mouthful/wav2vec2-lv-60-espeak-cv-ft-onnx-fp16` es una exportación a ONNX con pesos en media precisión (fp16) del modelo `facebook/wav2vec2-lv-60-espeak-cv-ft`, un reconocedor de fonemas basado en wav2vec2 2.0 entrenado por Meta con el objetivo CTC sobre corpus multilingües (Common Voice y BABEL) y ajustado con el vocabulario de fonemas eSpeak. El autor de la exportación es el usuario `mouthful`, que lo publica para el juego de pronunciación Mouthful en dispositivos móviles.

El modelo resuelve el problema de la transcripción fonética automática: recibe una forma de onda de audio y devuelve, para cada fotograma de 20 ms, una distribución sobre un vocabulario de fonemas. Es relevante porque permite evaluar la pronunciación de un hablante comparando su transcripción fonética con la esperada, sin necesidad de un reconocedor de voz completo con léxico ni de un modelo de lenguaje.

El repositorio ocupa 0,6 GB e incluye los ficheros `model_fp16.onnx`, `vocab.json` y `config.json`. No se han publicado datos de evaluación propios en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 2.0 (transformer convolucional + encoder transformer con enmascarado de características) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio a 16 kHz, salida de un fotograma cada 20 ms |
| Tipos de cuantizacion | fp16 (media precisión) |
| Idiomas soportados | no disponible (modelo de fonemas multilingüe; el vocabulario usa símbolos eSpeak) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`model_fp16.onnx`) |

## Arquitectura y entrenamiento

El modelo base `facebook/wav2vec2-lv-60-espeak-cv-ft` es un wav2vec2 2.0 con cabecera CTC. La red extrae representaciones latentes de la señal de audio mediante un extractor convolucional y un encoder transformer, y se entrena con pérdida CTC para predecir una secuencia de fonemas. El ajuste fino se realizó con el vocabulario de fonemas de eSpeak sobre datos multilingües de Common Voice y BABEL, lo que le permite transcribir fonéticamente habla de varios idiomas con un único conjunto de etiquetas.

La exportación a ONNX conserva la arquitectura y los pesos del modelo original, únicamente convertidos a fp16. La entrada es `input_values`, un tensor float32 de forma (1, muestras) a 16 kHz normalizado a media cero y varianza unitaria. La salida es `logits`, de forma (1, fotogramas, vocabulario), con un fotograma cada 20 ms. El fichero `vocab.json` contiene los identificadores de los tokens y `config.json` define `pad_token_id` como el token en blanco de CTC. No se ha documentado ningún cambio adicional respecto al modelo base.

## Capacidades

- Reconocimiento fonético automático (phone recognition) sobre audio de 16 kHz.
- Salida por fotogramas con CTC, adecuada para alineamiento temporal de fonemas.
- Funciona con un vocabulario de símbolos eSpeak compartido entre idiomas, sin necesidad de léxico ni modelo de lenguaje.
- No es un modelo de generación de texto ni de reconocimiento de palabras: no produce transcripciones ortográficas.
- No dispone de tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento.
- Ejecutable en entornos ONNX Runtime, incluidos dispositivos móviles.

## Casos de uso

- Evaluación de pronunciación en aplicaciones de aprendizaje de idiomas: el modelo transcribe la señal del alumno a fonemas y se compara con la secuencia esperada para calcular una puntuación de error fonético.
- Juegos de pronunciación en móvil, como el propio juego Mouthful para el que se exportó: la inferencia ONNX en fp16 reduce el tamaño y el coste de cómputo en el dispositivo.
- Análisis acústico y estudios de fonética: obtención de transcripciones fonéticas con marca temporal cada 20 ms para corpus de investigación.
- Detección de problemas de articulación en logopedia: comparación de la producción fonética del paciente con la referencia para localizar sustituciones u omisiones.
- Preprocesado para pipelines de voz: extracción de características fonéticas como entrada de sistemas de diálogo o de clasificación de acento.
- Indexación fonética de audio: búsqueda por similitud de pronunciación en archivos de voz sin depender de transcripción ortográfica.
- Prototipado rápido en entornos sin GPU: al ser ONNX fp16, puede ejecutarse con ONNX Runtime en CPU o en dispositivos de baja potencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de la exportación no incluye métricas de error fonético (PER) ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,6 GB; con pesos fp16 la inferencia cabe holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime, desde RTX 3060 en adelante; el modelo es lo bastante pequeño para ejecutarse en CPU con latencia aceptable.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1 GB de memoria libre, y también en CPU.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, CoreML, NNAPI), integración en aplicaciones móviles mediante los backends de ONNX Runtime.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| mouthful/wav2vec2-lv-60-espeak-cv-ft-onnx-fp16 | no disponible | audio 16 kHz, salida cada 20 ms | Reconocimiento fonético | apache-2.0 | ONNX fp16 |
| facebook/wav2vec2-lv-60-espeak-cv-ft | no disponible | audio 16 kHz, salida cada 20 ms | Reconocimiento fonético | apache-2.0 | PyTorch / safetensors |
| wav2vec2-base (versión original) | ~95 M | audio 16 kHz | Representaciones de voz | apache-2.0 | PyTorch / safetensors |

La diferencia principal frente al modelo base de Meta es el formato: la exportación ONNX fp16 reduce el tamaño y facilita el despliegue en móvil, sin cambios en la arquitectura ni en los pesos más allá de la precisión. Frente a un wav2vec2-base genérico, este modelo está ajustado específicamente para salida de fonemas con vocabulario eSpeak.

## Limitaciones y advertencias

- Es un modelo de fonemas, no de palabras: no genera transcripciones ortográficas y requiere un paso posterior para convertirlas en texto.
- El vocabulario de fonemas eSpeak puede no cubrir con precisión todos los inventarios fonéticos de todos los idiomas.
- Riesgo de errores en audio con ruido, acentos marcados o habla solapada; no se han publicado métricas de error fonético para esta exportación.
- La cuantización a fp16 puede introducir pequeñas diferencias numéricas respecto al modelo en fp32; no se ha documentado su impacto.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los corpus de entrenamiento originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se especifican los idiomas soportados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mouthful/wav2vec2-lv-60-espeak-cv-ft-onnx-fp16
- Modelo base: https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft
