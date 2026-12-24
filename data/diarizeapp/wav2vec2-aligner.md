# diarizeapp/wav2vec2-aligner

## Resumen

`diarizeapp/wav2vec2-aligner` es una exportación verificada a ONNX Runtime del modelo `facebook/wav2vec2-base-960h` de Meta, especializada en alineamiento forzado (forced alignment) mediante CTC. El modelo está pensado para su uso dentro de la herramienta `diarize`, un sistema de diarización de hablantes, y permite obtener las marcas temporales exactas de inicio y fin de cada palabra a partir de un audio y su transcripción. Lo publica el usuario `diarizeapp` bajo licencia Apache 2.0.

Arquitectura de referencia: wav2vec2-base, transformer auto-supervisado sobre audio con cabeza CTC, con un vocabulario reducido de 32 tokens (blank en el índice 0, separador de palabra en el índice 4). El bundle distribuye un único fichero ONNX cuantizado a INT8 de 123,2 MB, con métricas de paridad verificadas frente a la referencia FP32: similitud coseno de logits de 0,99226 y coincidencia de argmax del 100 %. La ventaja práctica está en el coste de inferencia: en ARM64 CPU, p50 de 828,3 ms frente a 1319,7 ms en FP32 sobre una sonda de 5 segundos.

Es relevante porque las exportaciones listas para producción de modelos de audio con paridad verificada escasean: la mayoría de implementaciones obligan a montar PyTorch, fijar versiones de CUDA y replicar el decodificador CTC. Este bundle expone un contrato de runtime explícito (`metadata.json`) y un vocabulario mínimo, lo que simplifica la integración en aplicaciones de subtitulado, diarización o transcripción rápida.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec2-base con cabeza CTC (transformer convolucional + transformer, forced alignment) |
| Parámetros totales | no disponible en la información proporcionada (referencia `wav2vec2-base-960h`, ~95 M típicamente) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio de longitud variable; sonda de 5 s reportada) |
| Tipos de cuantización | INT8 (MatMul-only) sobre ONNX Runtime; referencia FP32 disponible para paridad |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`wav2vec2_aligner_int8.onnx`, 123,2 MB) + `vocab.json` + `metadata.json` |
| Vocabulario | 32 tokens (`blank_id=0`, `word_sep_id=4`) |
| Tamaño del repo | 1,5 GB |
| SHA-256 del ONNX | `0cdae4429fd4db045e715d74a8eeb0010303bf93072d1988239ad4a8d3afedb9` |

## Arquitectura y entrenamiento

El modelo es una exportación a ONNX Runtime del checkpoint `facebook/wav2vec2-base-960h`. La arquitectura base de wav2vec2 combina un extractor de características convolucional sobre la forma de onda brutas con un transformer de codificación de contexto, seguido de una cabeza CTC para decodificación de caracteres. Para el alineamiento forzado, se utiliza la matriz de emisiones CTC y un algoritmo de programación dinámica (típicamente Viterbi restringido o forward-backward) para asignar cada token de la transcripción a un intervalo temporal del audio.

El bundle distribuye un modelo cuantizado INT8 con cuantización aplicada solo en las MatMuls, lo que preserva las capas convolucionales y de normalización en mayor precisión y minimiza la deriva numérica. Las métricas de paridad publicadas deben interpretarse como el resultado de esa exportación: similitud coseno de 0,99226 frente a la referencia FP32 de PyTorch y un 100 % de coincidencia en el argmax, lo que indica que la secuencia de tokens decodificada por CTC no cambia. El vocabulario compacto de 32 tokens responde al mapa de caracteres de `wav2vec2-base-960h` (letras del alfabeto inglés, apóstrofos y separadores).

No hay información disponible sobre RLHF, DPO ni datos de entrenamiento propios: este repositorio no reentrena el modelo, únicamente lo exporta y verifica.

## Capacidades

- Alineamiento forzado de transcripciones a audio: dado un par (audio, texto), devuelve marcas temporales por token y por palabra.
- Extracción de emisiones CTC reutilizables para otros fines de decodificación.
- Ejecución en ONNX Runtime sobre CPU sin dependencias de PyTorch.
- Optimizado explícitamente para ARM64 CPU en la versión publicada (p50 de 828,3 ms para 5 s de audio).
- Vocabulario y tasas de emisión disponibles en `vocab.json` y `metadata.json` para construir el decodificador.
- No tiene soporte de tool calling, agentes, multilingüismo declarado ni otras capacidades que no sean la descodificación y el alineamiento de audio.
- No se ha documentado un modo de razonamiento ni capacidades de visión.

## Casos de uso

- Diarización con marcas temporales por palabra: combinado con un modelo de separación de hablantes, este export permite asignar cada palabra de la transcripción a su hablante, resolviendo el clásico problema de fronteras entre intervenciones.
- Subtitulado automático: a partir de una transcripción generada por un ASR, el alineador produce los tiempos de entrada y salida de cada subtítulo; la cuantización INT8 reduce el coste de CPU en servidores sin GPU.
- Etiquetado de datos de audio para ASR: anotar corpus con alineación léxica es una tarea habitual para preparar datasets de entrenamiento; el bundle evita instalar PyTorch en el pipeline.
- Búsqueda por palabra en grabaciones: con las marcas temporales por palabra se puede implementar un índice de citas temporales para reuniones, entrevistas o podcasts.
- Inferencia en dispositivos ARM64: los benchmarks publicados sobre ARM64 CPU (828,3 ms p50 para 5 s) lo hacen viable para despliegues en Raspberry Pi, Macs con Apple Silicon o servidores ARM en edge.
- Integración en herramientas de análisis de conversaciones: aligmentar audio y transcripción permite construir curvas de velocidad de habla, duración de pausas y solapamientos entre hablantes.
- Anomalías de pronunciación o calidad ASR: comparar las emisiones CTC reales con la transcripción forzada revela segmentos con alta incertidumbre, que suelen corresponder a errores de transcripción o a audio degradado.

## Benchmarks y rendimiento

| Build | Coseno de logits vs PyTorch FP32 | Coincidencia argmax | p50 CPU ARM64 | Tamaño |
|---|---:|---:|---:|---:|
| FP32 reference | 1,0 | 100,00 % | 1319,7 ms | no disponible |
| INT8 MatMul-only (`wav2vec2_aligner_int8.onnx`) | 0,99226 | 100,00 % | 828,3 ms | 123,2 MB |

La única comparativa publicada es frente a la referencia FP32 del mismo modelo. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER, tiempo de alineamiento) en la información disponible.

## Requisitos de hardware

- El bundle es un ONNX de 123,2 MB cuantizado a INT8; en memoria de trabajo el modelo cabe en menos de 1 GB de RAM para audios cortos (sonda de 5 s).
- Ejecuta sobre CPU ARM64 según los benchmarks propios; el resto de plataformas no tiene datos publicados.
- No necesita GPU; no hay datos de latencia o throughput en CUDA o ROCm.
- Cabía en cualquier consumer GPU con librería ONNX Runtime, pero el caso de uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime (nativo), con wrappers habituales como `onnxruntime` en Python; no hay build de llama.cpp, Ollama ni TGI para este formato.
- Latencia publicada: 828,3 ms p50 para 5 s de audio en ARM64 CPU con INT8; 1319,7 ms en FP32.
- Un audio mucho más largo escala linealmente con la duración: usar troceado en ventanas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Formato | Licencia | Comentario |
|---|---|---|---|---|
| diarizeapp/wav2vec2-aligner | wav2vec2-base + CTC, INT8 | ONNX | Apache 2.0 | Exportación específica para alineamiento, 123,2 MB |
| facebook/wav2vec2-base-960h | wav2vec2-base + CTC, FP32 | PyTorch (safetensors) | Apache 2.0 | Referencia original; este bundle es su derivado |
| torchaudio forced alignment (`torchaudio.functional.forced_align`) | wav2vec2-base + CTC | PyTorch | BSD 2-clause (torchaudio) | Implementación de referencia sin empaquetado ONNX |
| faster-whisper / whisper.cpp | Encoder-decoder transformer | CTranslate2 / ggml | MIT | Orientados a transcripción, no a alineamiento forzado de transcripciones dadas |

## Limitaciones y advertencias

- Es un derivado directo de `wav2vec2-base-960h`, entrenado sobre inglés de dominio público (LibriSpeech 960h); no se han documentado capacidades multilingües. Los acentos no ingleses pueden degradar la alineación.
- Al ser verificado con solo una sonda de 5 s, no hay garantías publicadas de conservación (deriva) en audios largos: el uso recomendado es con fragmentos cortos y supervisión en producción.
- El vocabulario es minúsculo y proviene del modelo base; si tu transcripción contiene caracteres fuera de ese vocabulario (por ejemplo tildes de idiomas romances), el alineamiento fallará.
- No se ha publicado una evaluación de sesgo ni una caracterización de la precisión temporal (error medio de fronteras). No hay que asumir exactitud milimétrica.
- La cuantización INT8 puede alterar logits en casos límite; conviene monitorizar la concordancia argmax en producción o validarla contra FP32 en un conjunto de prueba propio.
- No hay datos de rendimiento en GPU ni de estabilidad numérica con respecto a los distintos backends de ONNX Runtime.
- Se distribuye bajo Apache 2.0 con las obligaciones habituales de aviso de copyright y copia de licencia. Al derivar de `facebook/wav2vec2-base-960h`, conviene comprobar también los términos del modelo original antes de un uso comercial.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni una comunidad que valide la exportación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diarizeapp/wav2vec2-aligner
- Modelo base referenciado: https://huggingface.co/facebook/wav2vec2-base-960h
