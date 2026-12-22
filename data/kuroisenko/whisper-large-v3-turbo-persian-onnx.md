# KuroiSenko/whisper-large-v3-turbo-persian-onnx

## Resumen

Whisper large v3 turbo Persian ONNX es una exportación a formato ONNX del modelo de reconocimiento automático del habla `givia/whisper-large-v3-turbo-persian`, realizada por el usuario KuroiSenko. Se trata de una variante de Whisper large v3 turbo ajustada para persa (`fa`) y cuantizada en dos configuraciones (q4f16 y q8) con el diseño de archivos que espera la librería transformers.js, lo que permite ejecutar transcripción de audio en navegador o en Node.js sin necesidad de un entorno Python.

El modelo no ha sido reentrenado: la ficha del autor indica explícitamente que solo se ha exportado a ONNX y cuantizado. El repositorio ocupa 1,6 GB e incluye grafos de encoder y decoder fusionado en dos precisiones. Está pensado para desarrolladores que necesitan transcripción de voz en persa dentro de aplicaciones web o pipelines JavaScript ligeros.

Su relevancia actual es acotada pero práctica: Whisper large v3 turbo reduce el número de capas del decoder respecto a large v3 manteniendo buena calidad, y esta conversión ofrece una alternativa lista para usar con `@huggingface/transformers` en entornos donde no se puede desplegar PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large v3 turbo) |
| Parametros totales | no disponible (repo de 1,6 GB; pesos ONNX cuantizados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | q4f16 y q8 (`quantized`) |
| Idiomas soportados | persa (`fa`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder y decoder fusionado) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large v3 turbo, una arquitectura transformer encoder-decoder diseñada para reconocimiento automático del habla. El encoder procesa espectrogramas de audio y el decoder genera tokens de texto condicionados por el audio y por tokens de tarea e idioma. La variante turbo reduce el número de capas del decoder respecto a Whisper large v3 para acelerar la inferencia con una pérdida de calidad mínima.

No se dispone de información sobre el entrenamiento del modelo base `givia/whisper-large-v3-turbo-persian` (número de tokens, composición del dataset, uso de RLHF o ajuste fino supervisado). La model card de esta conversión indica que no hubo reentrenamiento: únicamente se exportó a ONNX y se cuantizó, manteniendo el layout de archivos que transformers.js requiere (`encoder_model_*.onnx` y `decoder_model_merged_*.onnx`).

## Capacidades

- Reconocimiento automático del habla en persa (`fa`).
- Transcripción de audio con soporte de las tareas `transcribe` y traducción (parámetro `task` de Whisper).
- Ejecución en JavaScript mediante transformers.js, tanto en navegador como en Node.js.
- Dos niveles de cuantización para equilibrar tamaño y precisión: q4f16 (más ligero) y q8 (mayor fidelidad).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de audio en aplicaciones web: integración directa con `pipeline('automatic-speech-recognition', ...)` de transformers.js para transcribir voz en persa en el navegador sin backend Python.
- Subtitulado de contenido audiovisual en persa: el modelo puede generar transcripciones de clips de hasta 30 segundos por ventana, útiles para subtítulos automáticos.
- Búsqueda por voz en persa: transcripción en cliente para alimentar buscadores o asistentes ligeros en aplicaciones JavaScript.
- Procesamiento por lotes en Node.js: uso de la versión q8 en servidores ligeros para transcribir grabaciones sin dependencias de PyTorch.
- Prototipado rápido de productos de voz: los archivos ONNX permiten desplegar en entornos con restricciones de instalación (por ejemplo, edge computing en JS).
- Evaluación y benchmarking de cuantización: comparar q4f16 frente a q8 en tareas de transcripción en persa con datos propios.

## Benchmarks y rendimiento

La model card reporta una validación parcial sobre las primeras 20 muestras de test de FLEURS `fa_ir`:

| Modelo | WER |
|---|---|
| Original PyTorch (`givia/whisper-large-v3-turbo-persian`) | 5,80 % |
| q8 ONNX (CPU) | 6,20 % |
| q4f16 ONNX | no evaluado (pasó el ONNX checker, sin puntuación) |

El autor advierte que la muestra es pequeña y sirve para verificar la conversión, no para caracterizar el modelo.

## Requisitos de hardware

- Tamaño de pesos: encoder q4f16 de 370 MB y q8 de 661 MB; decoder fusionado q4f16 de 193 MB y q8 de 173 MB.
- VRAM/RAM estimada: no disponible de forma explícita; por tamaño de archivos, la variante q8 requiere del orden de 1 GB de memoria para cargar los grafos, y q4f16 algo menos.
- GPU recomendadas: no disponible. El autor reporta ejecución en CPU para la medición de WER.
- Compatibilidad con GPU de consumo: plausible por tamaño, aunque no está documentada.
- Opciones de despliegue: transformers.js (`@huggingface/transformers`) con `dtype: 'q8'` o `dtype: 'q4f16'`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| KuroiSenko/whisper-large-v3-turbo-persian-onnx | no disponible (repo 1,6 GB) | 30 s por ventana (Whisper) | `fa` | CC BY 4.0 | ONNX (q4f16, q8) |
| givia/whisper-large-v3-turbo-persian | no disponible | 30 s por ventana | `fa` | no disponible en la información | PyTorch (modelo base) |
| Whisper large v3 turbo (original OpenAI) | 809 M | 30 s por ventana | multilingüe | MIT (según el modelo original) | PyTorch, ONNX en terceros |

La comparativa se limita a estos tres; no se dispone de datos de benchmarks comparativos entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta persa (`fa`); no está pensado para otros idiomas.
- La evaluación de calidad se basa en 20 muestras de FLEURS, insuficiente para garantizar rendimiento en producción.
- La variante q4f16 no fue evaluada en WER; su precisión real es desconocida.
- Whisper tiene ventana de 30 segundos por segmento; audios más largos requieren segmentación previa.
- Riesgo de alucinación en audio con ruido, silencios o música, comportamiento conocido de la familia Whisper.
- Licencia CC BY 4.0: permite uso comercial con atribución; hay que citar al autor original (`givia`) y al conversor.
- Repositorio con muy pocas descargas (17) y sin likes; no hay evidencia comunitaria de uso en producción.
- No se documentan sesgos específicos del ajuste en persa.

## Enlaces

- Hugging Face: https://huggingface.co/KuroiSenko/whisper-large-v3-turbo-persian-onnx
- Modelo base: https://huggingface.co/givia/whisper-large-v3-turbo-persian
- Autor del modelo base: https://huggingface.co/givia
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Librería transformers.js: https://www.npmjs.com/package/@huggingface/transformers
