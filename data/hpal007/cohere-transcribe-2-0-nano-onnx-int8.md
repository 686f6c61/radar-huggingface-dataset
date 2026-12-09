# hpal007/cohere-transcribe-2.0-nano-onnx-int8

## Resumen

Cohere Transcribe 2.0 Nano ONNX int8 es una conversión del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano (456 millones de parámetros), desarrollado originalmente por Cohere Labs y exportado a formato ONNX por el usuario hpal007. El objetivo de esta versión no es otro que facilitar el despliegue en producción: todos los pesos de las capas MatMul se han cuantizado dinámicamente a int8 y el grafo se ha reorganizado en el esquema encoder/decoder que espera el reconocedor Cohere de sherpa-onnx, lo que permite ejecutar transcripción de voz en CPU sin dependencias de PyTorch.

La relevancia de esta ficha radica en que empaqueta un modelo ASR multilingüe (14 idiomas, incluido el español) en un artefacto de aproximadamente 1 GB listo para inferencia ligera. El encoder procesa características log-mel de 128 bandas y emite claves y valores de atención cruzada por capa; el decoder autoregresivo genera tokens con decodificación voraz a partir de un prompt fijo de 6 tokens que codifica idioma, puntuación y estilo de transcripción.

Es importante subrayar que esta build no está hecha ni respaldada por Cohere y que la versión publicada de sherpa-onnx (v2.0.3) todavía no la soporta: requiere un parche en el reconocedor Cohere para manejar la atención de grupos (GQA) en la forma de la caché y el prompt de 6 tokens. La licencia Apache-2.0 se hereda del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (model_type = cohere-transcribe-2.0), con atención de grupos (GQA) en la caché del decoder |
| Parametros totales | 456 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; la entrada del encoder es log-mel (1, 128, T) y la salida de atención cruzada es (layers, 1, S, 1024) |
| Tipos de cuantizacion | int8 dinámico sobre pesos MatMul (encoder y decoder); no se documentan otros formatos |
| Idiomas soportados | en, ar, de, el, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx), vocabulario en tokens.txt, archivo tar.bz2 con todo |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-decoder clásico para reconocimiento del habla. El encoder consume características log-mel de 128 bandas y produce, por cada capa del decoder, las claves y valores de atención cruzada con forma (layers, 1, S, 1024). El decoder es autoregresivo y mantiene una caché de autoatención con forma (layers, 1, 4, 1024, 128), lo que revela una configuración de atención de grupos con 4 cabezas KV y dimensión de cabeza 128. La salida de logits tiene 16.384 entradas, correspondientes al vocabulario del modelo.

La inferencia utiliza un prompt fijo de 6 tokens: `▁`, `<|startofcontext|>`, `<|startoftranscript|>`, `<|pnc|>`, `<|clean|>` o `<|verbatim|>`, y el token de idioma (por ejemplo `<|en|>`). La decodificación es voraz hasta el token de fin de texto (id 3). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO en el modelo original; la model card de esta conversión no los detalla. La innovación técnica principal de esta build es la cuantización dinámica int8 de los pesos MatMul y la reorganización del grafo para encajar en la interfaz de sherpa-onnx.

## Capacidades

- Transcripción de voz a texto en 14 idiomas, incluido el español.
- Control de puntuación mediante el token de prompt `<|pnc|>`.
- Selección de estilo de transcripción: `<|clean|>` o `<|verbatim|>`.
- Selección explícita de idioma mediante token de prompt (por ejemplo `<|en|>`).
- Decodificación voraz determinista, adecuada para transcripción por lotes y en tiempo real.
- Inferencia en CPU sin PyTorch, gracias al grafo ONNX y a la cuantización int8.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada más allá de la transcripción ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo procesa audio en streaming y emite texto con una latencia medida de 0,12 s tras el fin del habla en CPU, lo que lo hace apto para actas automáticas y subtitulado diferido.
- Subtitulado de vídeo multilingüe: con 14 idiomas y selección explícita de token de idioma, se puede transcribir contenido en inglés, español, francés, alemán, japonés o chino con un único artefacto de 1 GB.
- Asistentes de voz en dispositivos sin GPU: al ejecutarse con ONNX Runtime en CPU y consumir aproximadamente 1,2 GB de memoria, encaja en portátiles y mini-PC para dictado y comandos por voz.
- Pipeline de atención al cliente con transcripción de llamadas: la decodificación voraz y el prompt de control de puntuación permiten generar transcripciones limpias listas para análisis de sentimiento o indexación.
- Archivado y búsqueda de audio: transcripción por lotes de grabaciones largas en servidores CPU, con la caché de autoatención del decoder para secuencias extensas.
- Investigación en ASR de bajo consumo: sirve como referencia cuantizada para comparar precisión int8 frente a fp32 y para experimentar con el reconocedor Cohere de sherpa-onnx una vez aplicado el parche de soporte 2.0.

## Benchmarks y rendimiento

| Prueba | Condiciones | Resultado |
|---|---|---|
| Tasa de error de palabra (WER) | 60 clips en inglés (12 frases × 5 voces sintéticas, 665 palabras), 4 hilos de CPU en Apple M3 Pro | 2 errores en 650 palabras (números y deletreos contados como iguales) |
| Latencia | Mismo entorno, tras el fin del habla | 0,12 s de media |
| Memoria | Mismo entorno | Aproximadamente 1,2 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores proceden de una prueba propia del autor con voces sintéticas, que resultan más fáciles que el habla real, y no se evaluaron otros idiomas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso CPU; en GPU, el artefacto int8 ocupa aproximadamente 1 GB, por lo que 2 GB de VRAM serían suficientes para el modelo y los buffers.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para ejecución con ONNX Runtime; no se documentan pruebas en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060 y superiores), aunque el diseño está orientado a CPU.
- Opciones de despliegue: sherpa-onnx (requiere soporte 2.0, pendiente en k2-fsa/sherpa-onnx#4418), ONNX Runtime con bucle de decodificación voraz propio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no están orientados a este tipo de modelo ASR.
- Latencia y throughput: 0,12 s de latencia media tras el fin del habla y unos 1,2 GB de memoria en Apple M3 Pro con 4 hilos de CPU; no se dispone de cifras de throughput para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano ONNX int8 (esta ficha) | 456 M | log-mel 128 bandas, T variable | 14 | Apache-2.0 | ONNX int8 |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 456 M | log-mel 128 bandas, T variable | 14 | Apache-2.0 | safetensors / PyTorch |
| Whisper large-v3 (referencia de la categoría) | 1.550 M | log-mel 128 bandas, ventanas de 30 s | ~99 | MIT | safetensors, GGUF, ONNX |
| Whisper small | 244 M | log-mel 80 bandas, ventanas de 30 s | ~99 | MIT | safetensors, GGUF, ONNX |

No se dispone de resultados de benchmarks comparativos publicados en la información proporcionada para establecer una comparación de precisión entre estos modelos. La comparativa se limita a parámetros, idiomas, licencia y formato.

## Limitaciones y advertencias

- La versión publicada de sherpa-onnx (v2.0.3) no carga estos archivos; es necesario aplicar un parche para soportar GQA en la forma de la caché y el prompt de 6 tokens, o bien escribir el bucle de decodificación con ONNX Runtime.
- La evaluación de precisión se hizo solo en inglés y con voces sintéticas, más fáciles que el habla real; no hay datos de WER para español ni para el resto de idiomas.
- Riesgo de alucinación y de errores en números y deletreos, aunque en la prueba del autor se contabilizaron como iguales.
- La decodificación es voraz y determinista; no se documentan opciones de beam search ni de ajuste de temperatura.
- No está hecha ni respaldada por Cohere; el mantenimiento depende del autor de la conversión.
- Licencia Apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- No se documentan sesgos específicos ni limitaciones de contexto más allá de la longitud de audio que el encoder pueda procesar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hpal007/cohere-transcribe-2.0-nano-onnx-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Issue de soporte 2.0 en sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/issues/4418
