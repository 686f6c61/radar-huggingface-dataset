# ks12G55/whisper-small-svara-stock-onnx

## Resumen

`ks12G55/whisper-small-svara-stock-onnx` es una exportación a ONNX con cuantización dinámica de 8 bits del modelo `openai/whisper-small`, publicada por el usuario ks12G55. No se ha modificado el modelo original: se ha convertido con la librería `optimum` y se han cuantizado los pesos de las operaciones MatMul/Gemm mediante `quantize_dynamic` de ONNX Runtime con tipo QUInt8. El repositorio solo incluye los ficheros `*_quantized.onnx`, pensados para cargarse en `transformers.js` con `dtype: 'q8'`.

El propósito declarado es servir como modelo de referencia ("stock") en la página de comparación en navegador del proyecto svara-tune. Su relevancia radica en que permite ejecutar reconocimiento automático de voz (ASR) de Whisper small íntegramente en el navegador o en entornos con recursos limitados, sin necesidad de GPU ni de infraestructura de servidor, gracias al formato ONNX cuantizado y a la integración con transformers.js.

Al tratarse de una exportación derivada de `openai/whisper-small`, hereda la arquitectura encoder-decoder transformer de Whisper, su ventana de contexto de audio de 30 segundos y su licencia Apache 2.0. El tamaño total del repositorio es de aproximadamente 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | no disponible (modelo base: openai/whisper-small, ~244M según el modelo original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | Cuantización dinámica de 8 bits (QUInt8) de pesos MatMul/Gemm; carga con `dtype: 'q8'` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX cuantizado (`*_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo es una exportación sin modificaciones de `openai/whisper-small`, un modelo de reconocimiento automático de voz basado en una arquitectura transformer encoder-decoder. El encoder procesa espectrogramas log-Mel de audio y el decoder genera transcripciones token a token. Whisper fue entrenado por OpenAI con datos de audio supervisados a gran escala y multilingües, aunque los detalles concretos de composición del dataset no se especifican en la información disponible.

La única transformación aplicada en este repositorio es la exportación a ONNX mediante `optimum` y la cuantización dinámica de 8 bits de los pesos de las operaciones MatMul y Gemm con `quantize_dynamic` de ONNX Runtime (tipo QUInt8). No se indica que se haya realizado ningún ajuste fino, RLHF, DPO ni entrenamiento adicional; el autor lo describe explícitamente como "unmodified openai/whisper-small". Solo se distribuyen los ficheros `*_quantized.onnx`.

## Capacidades

- Reconocimiento automático de voz (transcripción de audio a texto) mediante el pipeline `automatic-speech-recognition`.
- Ejecución en navegador o en entornos JavaScript/TypeScript a través de `transformers.js` con `dtype: 'q8'`.
- Inferencia sobre CPU sin dependencia de GPU, gracias al formato ONNX cuantizado.
- Procesamiento de audio en ventanas de 30 segundos, propias de la arquitectura Whisper.
- Capacidades multilingües: no disponibles en la información proporcionada (heredadas del modelo base, pero sin detalle en esta ficha).
- Soporte de tool calling, agentes, visión, audio generativo o modo de razonamiento extendido: no disponible (no son capacidades de un modelo ASR).

## Casos de uso

- Transcripción en el navegador: integrar el modelo en una aplicación web con `transformers.js` para transcribir audio del micrófono o de ficheros subidos por el usuario sin enviar datos a un servidor, útil por privacidad y por evitar costes de backend.
- Comparación de modelos ASR: el autor lo emplea como referencia "stock" en la página de comparación de svara-tune, permitiendo contrastar el rendimiento de variantes ajustadas frente al Whisper small original cuantizado.
- Subtitulado de vídeo o audio en cliente: generar transcripciones o subtítulos en aplicaciones de edición ligera que se ejecutan localmente en el navegador.
- Prototipado de asistentes de voz offline: construir demos de dictado o búsqueda por voz que funcionen sin conexión y sin GPU, aprovechando el tamaño reducido del ONNX cuantizado.
- Aplicaciones de accesibilidad: transcripción de voz a texto en tiempo casi real en dispositivos de gama baja o navegadores, donde no es viable desplegar un modelo completo en servidor.
- Pipelines de evaluación y benchmarking: usar el modelo cuantizado como línea base reproducible en pruebas de latencia y precisión de despliegues ONNX en JavaScript.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un modelo ONNX cuantizado de 8 bits derivado de Whisper small (~244M parámetros), el peso de los ficheros ronda los 0,4 GB, por lo que la inferencia en CPU es viable.
- GPU recomendadas: no disponible; el modelo está orientado a ejecución en CPU y en navegador mediante transformers.js.
- ¿Cabe en GPU de consumo? Sí, por tamaño (inferior a 1 GB en cuantización de 8 bits), aunque el caso de uso declarado es CPU/navegador.
- Opciones de despliegue: `transformers.js` con `dtype: 'q8'`; ONNX Runtime (incluido ONNX Runtime Web); cualquier runtime compatible con ONNX cuantizado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ks12G55/whisper-small-svara-stock-onnx | ~244M (base) | no disponible (ventana de audio de 30 s) | ONNX cuantizado q8 | apache-2.0 | Hugging Face |
| openai/whisper-small | ~244M | ventana de audio de 30 s | safetensors/PyTorch | apache-2.0 | Hugging Face |
| openai/whisper-base | ~74M | ventana de audio de 30 s | safetensors/PyTorch | apache-2.0 | Hugging Face |
| openai/whisper-medium | ~769M | ventana de audio de 30 s | safetensors/PyTorch | apache-2.0 | Hugging Face |

La diferencia principal frente a `openai/whisper-small` es el formato: este repositorio ofrece únicamente ONNX cuantizado de 8 bits para ejecución en JavaScript/navegador, mientras que el original se distribuye en formato PyTorch/safetensors para servidor o GPU.

## Limitaciones y advertencias

- Es una exportación cuantizada de 8 bits: la cuantización dinámica puede introducir una ligera pérdida de precisión en la transcripción frente al modelo original en punto flotante.
- Solo se incluyen ficheros `*_quantized.onnx`; no hay pesos sin cuantizar en el repositorio, lo que limita su uso a runtimes compatibles con ONNX cuantizado (por ejemplo, `transformers.js` con `dtype: 'q8'`).
- No se especifican los idiomas soportados en esta ficha; las capacidades multilingües dependen del modelo base y no están documentadas aquí.
- Riesgo de alucinación propio de los modelos Whisper en audio con ruido, silencios largos o idiomas poco representados.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y sin garantías; conviene revisar los términos completos de la licencia.
- Modelo de uso experimental/comparativo (descargas y likes a 0 en el momento de la consulta); no hay evidencia de validación en producción.
- El repositorio no incluye información sobre el proceso de cuantización más allá de la descripción del autor; no se han publicado métricas de calidad tras la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/ks12G55/whisper-small-svara-stock-onnx
- Modelo base: https://huggingface.co/openai/whisper-small
- Proyecto svara-tune: https://github.com/kumarswamyg2005/svara-tune
