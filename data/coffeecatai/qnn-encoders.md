# coffeecatai/qnn-encoders

## Resumen

`qnn-encoders` es una colección de encoders de audio para reconocimiento automático del habla (ASR) compilados como *context binaries* para la NPU Hexagon de Qualcomm, mediante Qualcomm AI Engine Direct 2.50 con el backend QNN HTP. No es un modelo entrenado por el autor, sino un conjunto de conversiones y optimizaciones de los encoders de audio de cinco familias de modelos ASR de terceros: Qwen3-ASR 0.6B y 1.7B, Whisper small, Whisper large-v3-turbo, Cohere Transcribe Arabic y Cohere Transcribe 2.0 nano. El repositorio lo publica el usuario `coffeecatai` y ocupa 37,8 GB.

El problema que resuelve es la ejecución eficiente de la parte de codificación acústica de estos modelos en dispositivos móviles con SoC Snapdragon, sin depender de la GPU o la CPU. Cada binario cubre una arquitectura Hexagon concreta (v69, v73, v75, v79, v81) y una precisión (fp16 o w8a16), con una ventana fija de 30 segundos (35 segundos en Cohere Transcribe 2.0 nano). La salida del encoder es un tensor de características que se pasa al decodificador del modelo original, que no se incluye.

La relevancia actual reside en que permite desplegar ASR de calidad en el propio dispositivo con aceleración NPU, con pérdidas de precisión medidas y acotadas frente a los encoders originales en PyTorch. Las licencias son por modelo (Apache 2.0, MIT y otras), por lo que el uso comercial depende del componente concreto que se utilice.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoders de audio transformer (una parte del modelo ASR completo), compilados como grafos QNN HTP |
| Parámetros totales | No disponible (depende del encoder de origen: Qwen3-ASR 0.6B/1.7B, Whisper small, Whisper large-v3-turbo, Cohere Transcribe Arabic, Cohere Transcribe 2.0 nano) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana fija de 30 s de audio (35 s en Cohere Transcribe 2.0 nano) |
| Tipos de cuantización | fp16 y w8a16 (pesos de 8 bits, activaciones de 16 bits, calibrado) según binario |
| Idiomas soportados | No disponible como lista; las evaluaciones cubren en, de, ar, hi y 14 idiomas en Cohere Transcribe 2.0 nano |
| Licencia | Por modelo: Apache 2.0 (Qwen3-ASR, Cohere Transcribe Arabic, Cohere Transcribe 2.0 nano), MIT (Whisper small y large-v3-turbo); licencia global `other` con ficheros LICENSE y NOTICE por directorio |
| Formato de pesos | Binarios QNN (`.bin`), comprimidos con zstd (`.zst`) los ficheros de más de 1 MB |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: contiene los encoders de audio de modelos ASR existentes, convertidos y compilados con Qualcomm AI Engine Direct 2.50 para el backend QNN HTP. Cada binario contiene un único grafo con ventana fija y todas las entradas y salidas con dimensión de batch 1. Los tensores de entrada son log-mel de 30 s (128×3000 o 80×3000 según el modelo) y, en algunos casos, una longitud válida en int32. Las salidas varían: 390×1024 para Qwen3-ASR 0.6B, 390×2048 para Qwen3-ASR 1.7B, 1500×768 para Whisper small, 1500×1280 para Whisper large-v3-turbo, 375×1024 para Cohere Transcribe Arabic (en tres grafos encadenados) y 438×1024 para Cohere Transcribe 2.0 nano (que incluye la proyección encoder-decoder).

La innovación técnica está en la conversión y cuantización: variantes fp16 para HTP que computa fp16 (series 8) y variantes w8a16 calibradas para las que no. La precisión se valida comparando la similitud coseno de la salida con el encoder original en fp32 y midiendo el WER/CER resultante en FLEURS con el mismo pipeline. Whisper large-v3-turbo no tiene variantes para v69 y v73 porque el binario necesita más memoria NPU de la que esas generaciones permiten en un grafo. No se dispone de información sobre datos de entrenamiento ni sobre RLHF/DPO, ya que el autor no entrena los modelos base.

## Capacidades

- Codificación acústica de audio para ASR: transforma log-mel de 30 s (35 s en Cohere Transcribe 2.0 nano) en características para el decodificador del modelo original.
- Compatibilidad con cinco familias de ASR: Qwen3-ASR 0.6B, Qwen3-ASR 1.7B, Whisper small, Whisper large-v3-turbo, Cohere Transcribe Arabic y Cohere Transcribe 2.0 nano.
- Aceleración en NPU Hexagon de Qualcomm en cinco arquitecturas: v69 (Snapdragon 8 Gen 1), v73 (8 Gen 2, 7 Gen 4), v75 (8 Gen 3), v79 (8 Elite) y v81 (8 Elite Gen 5).
- Ejecución con ventana fija y batch 1, adecuada para inferencia en dispositivo.
- Soporte de máscaras y longitudes válidas en los modelos que lo requieren (Qwen3-ASR y Cohere Transcribe).
- No incluye decodificador, tokenizer ni lógica de ASR completa: el usuario debe aportar el resto del pipeline.
- No dispone de tool calling, capacidades de agente ni multimodalidad más allá del audio de entrada.

## Casos de uso

- Transcripción en dispositivo en móviles Snapdragon: integrar el binario correspondiente a la arquitectura del SoC (por ejemplo, v75 para 8 Gen 3) y ejecutar el encoder en la NPU, dejando el decodificador en CPU o GPU para reducir consumo y latencia.
- Aplicaciones de dictado y notas de voz sin conexión: usar Whisper small o Qwen3-ASR 0.6B con ventana de 30 s para transcribir audio local sin enviar datos a la nube.
- Subtitulado y transcripción de reuniones en tiempo casi real: emplear Whisper large-v3-turbo en dispositivos v75 o superiores, donde el encoder cabe en la NPU y la precisión medida se mantiene prácticamente idéntica a fp32.
- ASR en árabe para mercados específicos: desplegar Cohere Transcribe Arabic en tres grafos encadenados con cuantización w8a16, con un WER medido de 4,20 % en FLEURS Arabic frente a 4,02 % del encoder sin convertir.
- Transcripción multilingüe en dispositivos de gama alta: Cohere Transcribe 2.0 nano, con ventana de 35 s y proyección encoder-decoder incluida, evaluado en 14 idiomas con similitud coseno de 0,998 a 0,999.
- Investigación en eficiencia de ASR en el borde: comparar variantes fp16 y w8a16 sobre el mismo encoder para medir el impacto de la cuantización en WER y en consumo de memoria NPU.
- Integración en pipelines de aplicaciones Android o Linux embebido: cargar el binario QNN desde el runtime de Qualcomm AI Engine Direct y alimentar el decodificador con las características de salida.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de la conversión, no benchmarks estándar de ASR del modelo completo.

| Modelo y variante | Métrica | Resultado |
|---|---|---|
| Qwen3-ASR 0.6B fp16 | Similitud coseno vs. encoder fp32 | 0,9994 media; 0,9885 mínimo |
| Qwen3-ASR 0.6B fp16 | WER/CER en FLEURS (en, de, ar, hi; 240 clips) | Entre -0,37 y +0,39 puntos respecto al encoder sin convertir |
| Qwen3-ASR 0.6B w8a16 | WER/CER en FLEURS | Entre -0,46 y +0,92 puntos |
| Qwen3-ASR 1.7B fp16 | WER/CER en FLEURS (en, de, ar, hi; 240 clips) | Entre -0,27 y +0,33 puntos; 58/60 clips en inglés idénticos |
| Whisper small fp16 | WER en FLEURS (en, de; 120 clips) | Entre +0,07 y +0,38 puntos |
| Whisper small w8a16 | WER en FLEURS | Entre +0,30 y +0,36 puntos |
| Whisper large-v3-turbo fp16 | WER en FLEURS (en, de; 120 clips) | Entre -0,14 y +0,00 puntos; 58/60 y 57/60 clips idénticos |
| Cohere Transcribe Arabic w8a16 | WER en FLEURS Arabic (60 clips) | 4,20 % frente a 4,02 % del encoder sin convertir |
| Cohere Transcribe 2.0 nano fp16 | Similitud coseno vs. encoder fp32 | 0,998 (v69, v73, v75) y 0,999 (v79, v81) media, 33 clips en 14 idiomas |
| Cohere Transcribe 2.0 nano v75 fp16 | WER en FLEURS (150 en_us + 150 de_de) | 4,20 % / 3,75 %, igual que fp32; 296/300 transcripciones idénticas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni métricas de latencia o throughput en la información disponible.

## Requisitos de hardware

- NPU Hexagon de Qualcomm: obligatoria; los binarios son específicos por arquitectura (v69, v73, v75, v79, v81) y no funcionan en otras.
- SoC compatibles: Snapdragon 8 Gen 1 (v69), 8 Gen 2 y 7 Gen 4 (v73), 8 Gen 3 (v75), 8 Elite (v79), 8 Elite Gen 5 (v81).
- Memoria NPU: Whisper large-v3-turbo requiere más memoria de la que ofrecen v69 y v73 en un solo grafo, por lo que no tiene variante para esas arquitecturas.
- No cabe en GPU de consumo convencional: el destino es la NPU del SoC, no una RTX o A100; el uso en escritorio requeriría emulación o el runtime QNN sobre hardware Qualcomm compatible.
- Despliegue: runtime de Qualcomm AI Engine Direct 2.50 con backend QNN HTP; los ficheros `.zst` deben descomprimirse antes de su uso.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qnn-encoders (este repo) | Encoders de 0,6B a large-v3-turbo | Ventana fija de 30 s (35 s en Cohere 2.0 nano) | Por modelo (Apache 2.0, MIT, other) | Hugging Face, binarios QNN |
| Qwen3-ASR 0.6B / 1.7B (original) | 0,6B / 1,7B | No disponible | Apache 2.0 | Hugging Face |
| Whisper large-v3-turbo (original) | No disponible | Ventana de 30 s | MIT | Hugging Face y GitHub de OpenAI |
| Cohere Transcribe 2.0 nano (original) | No disponible | Ventana de 35 s | Apache 2.0 | Hugging Face |

La comparación directa es limitada: este repositorio no es un modelo alternativo, sino una versión compilada para NPU de los encoders de los modelos de la columna izquierda. La ventaja es la ejecución acelerada en dispositivo; la desventaja, la dependencia de hardware Qualcomm y la ausencia de decodificador.

## Limitaciones y advertencias

- Solo contiene el encoder: no incluye decodificador, tokenizer ni pipeline ASR completo, por lo que no puede usarse de forma autónoma para transcribir.
- Dependencia estricta de hardware: cada binario solo funciona en la arquitectura Hexagon indicada; no hay variantes para otras NPU ni GPU.
- Ventana fija de 30 s (35 s en Cohere Transcribe 2.0 nano) y batch 1: no admite audio más largo sin segmentación externa ni procesamiento por lotes.
- Whisper large-v3-turbo no está disponible para v69 ni v73 por límite de memoria NPU.
- La cuantización w8a16 introduce degradación medida (hasta +0,92 puntos de WER/CER en Qwen3-ASR 0.6B y +0,36 en Whisper small), aceptable pero no nula.
- Las evaluaciones se limitan a FLEURS y a un subconjunto de idiomas (en, de, ar, hi y 14 idiomas en Cohere 2.0 nano); el comportamiento en otros idiomas y dominios no está documentado.
- Licencias heterogéneas por modelo: es necesario revisar el LICENSE y NOTICE de cada directorio antes de un uso comercial.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; hereda las limitaciones de los modelos base.
- Los ficheros de más de 1 MB están comprimidos con zstd y deben descomprimirse antes de su uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/coffeecatai/qnn-encoders
- Árbol de ficheros y licencias: https://huggingface.co/coffeecatai/qnn-encoders/tree/main
- Qwen3-ASR 0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Qwen3-ASR 1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Whisper (OpenAI): https://github.com/openai/whisper
- Cohere Transcribe Arabic: https://huggingface.co/CohereLabs/cohere-transcribe-arabic-07-2026
- Cohere Transcribe 2.0 nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
