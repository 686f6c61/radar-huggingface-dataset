# mikestealth/ZAC-1

## Resumen

ZAC-1 (Zyphra Audio Codec 1) es un códec neuronal de voz a 44,1 kHz desarrollado por Zyphra. Forma parte del sistema ZONOS3-Mini y convierte audio en una representación discreta compacta (15 Hz, 10 codebooks de 4096 entradas) que puede reconstruirse a forma de onda mediante un decodificador iSTFT causal multi-resolución. El codebook 0 es semántico (destilado de un profesor Wav2Vec2-BERT 2.0 congelado) y los codebooks 1-9 forman una RVQ acústica residual.

El modelo resuelve el problema de la compresión de voz manteniendo calidad suficiente para entrenar modelos TTS. Según el autor, un modelo TTS entrenado con ZAC-1 reduce 10 veces la tasa de error de palabras (WER) frente a uno entrenado con DAC con restricciones de datos similares, con mejor similitud acústica. Frente a S1-DAC y MOSS v2 obtiene resultados comparables con mejor compresión.

El repositorio (8,9 GB) empaqueta los pesos del códec de ZONOS3-Mini en formato safetensors y GGUF, con encoder, decoder y profesor semántico separados, y soporte para Transformers, `torch.hub` y CLI en C++/ggml.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Códec neuronal: encoder acústico + rama semántica + cuantizador RVQ (10 codebooks) + decoder iSTFT causal multi-resolución |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio por tramas de 15 Hz; 2940 muestras por trama a 44,1 kHz) |
| Tipos de cuantización | fp32 (encoder, cuantizadores, teacher GGUF), bf16 (teacher safetensors), f16 (decoder GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

ZAC-1 es un códec de audio neuronal con dos ramas de codificación: una acústica y una semántica. La rama semántica destila el codebook 0 a partir de un profesor Wav2Vec2-BERT 2.0 congelado (primeras 16 capas de `facebook/w2v-bert-2.0`, licencia MIT). Los codebooks 1-9 son una cuantización vectorial residual (RVQ) acústica. La salida son tramas de 15 Hz con 10 códigos de 4096 entradas cada uno, lo que da una tasa de bits muy baja respecto a códecs de audio convencionales.

El decodificador es un iSTFT causal multi-resolución que sintetiza la forma de onda a 44,1 kHz (2940 muestras por trama). Se ofrecen dos variantes: `keep2_plain` (estados podados: `decoder.0` conserva 2 de 32 capas y las etapas 2/4/6/8 conservan 2 de 12, unas 3 veces más rápida) y `full_mr` (tamaño completo). Los pesos corresponden al paso 600.000 del códec y al paso 50.000 de las cabezas del decoder del entrenamiento de ZONOS3-Mini. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Codificación y decodificación de voz a 44,1 kHz con representación discreta de 15 Hz.
- Compresión de audio con 10 codebooks de 4096 entradas y codebook semántico destilado.
- Decodificación causal apta para streaming (según la model card, el repositorio GitHub incluye uso en streaming).
- Decodificación rápida con variante podada (`keep2_plain`) y decodificación de alta calidad (`full_mr`).
- Integración con Transformers (`AutoModel`, `AutoFeatureExtractor`), `torch.hub` y CLI C++/ggml (`zac-cli`, `zac-encoder-cli`).
- No es un modelo generativo de texto: no tiene tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Entrenamiento de modelos TTS: usar ZAC-1 como representación objetivo para entrenar modelos de síntesis de voz; según el autor, reduce 10 veces el WER frente a DAC con datos similares.
- Compresión y almacenamiento de voz: codificar grabaciones a 15 Hz con 10 códigos para reducir el tamaño de archivos manteniendo calidad reconstruida a 44,1 kHz.
- Streaming de audio en tiempo real: el decoder causal y la variante GGUF `zac-cli` permiten decodificar tramas a medida que llegan, adecuado para pipelines de baja latencia.
- Integración en pipelines de Transformers: usar `encode`/`decode` con `AutoModel` para tokenizar audio y reconstruirlo en flujos de procesamiento de datos de voz.
- Despliegue en CPU o entornos sin GPU con GGUF: el encoder y el decoder en GGUF permiten ejecutar la codificación y decodificación mediante `zac-cli`/`zac-encoder-cli` sin CUDA.
- Investigación en códecs neuronales: comparar representaciones semánticas (codebook 0) y acústicas (1-9) en estudios de compresión y síntesis.
- Destilación y evaluación con el profesor semántico: usar `zac-1-ssl-teacher-f32.gguf` para reproducir la rama semántica en entornos ggml.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica cualitativamente una reducción de 10 veces en WER frente a DAC en entrenamiento TTS con datos similares y resultados comparables a S1-DAC y MOSS v2 con mejor compresión.

## Requisitos de hardware

- VRAM estimada: encoder safetensors 4,81 GB (CUDA obligatorio); decoder `keep2_plain` 0,58 GB; decoder `full_mr` 4,07 GB. En GGUF: encoder f32 4,03 GB, decoder `keep2_plain` f16 0,45 GB, decoder `full_mr` f16 2,20 GB, teacher f32 1,55 GB.
- GPU recomendadas: no disponible de forma explícita; el encoder requiere CUDA según la model card.
- Cabe en GPU de consumo: el decoder `keep2_plain` (0,58 GB en safetensors, 0,45 GB en GGUF) cabe en cualquier GPU con 2-4 GB de VRAM; el encoder completo (4,8 GB) requiere al menos 8 GB de VRAM.
- Opciones de despliegue: Transformers (instalación desde source), `torch.hub`, CLI C++/ggml (`zac-cli`, `zac-encoder-cli`).
- Latencia y throughput: no disponible; la variante `keep2_plain` se describe como aproximadamente 3 veces más rápida que `full_mr`.

## Comparativa con modelos similares

| Modelo | Tipo | Codebooks / tasa | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZAC-1 | Códec neuronal 44,1 kHz | 10 × 4096, 15 Hz | Apache-2.0 | Hugging Face, GGUF, CLI |
| DAC | Códec neuronal | no disponible en la información | no disponible | no disponible |
| S1-DAC | Códec neuronal | no disponible en la información | no disponible | no disponible |
| MOSS v2 | Códec neuronal | no disponible en la información | no disponible | no disponible |

La model card afirma que ZAC-1 supera a DAC en WER (10×) para entrenamiento TTS y es comparable a S1-DAC y MOSS v2 con mejor compresión, pero no se proporcionan cifras detalladas de parámetros ni de contexto para estos modelos.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos del modelo; al ser un códec de voz, puede heredar sesgos del dataset de entrenamiento (no detallado).
- Riesgo de artefactos de reconstrucción en audio fuera de la distribución de entrenamiento; no se documentan métricas de calidad objetivas.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- El encoder en safetensors requiere CUDA; no hay versión CPU documentada para el encoder en PyTorch (sí en GGUF).
- La licencia Apache-2.0 permite uso comercial, pero el profesor semántico contiene las primeras 16 capas de `facebook/w2v-bert-2.0` (MIT), cuyos términos deben respetarse.
- Los pesos son los del códec de ZONOS3-Mini (paso 600.000 del códec, 50.000 de las cabezas del decoder); no se documenta el proceso de entrenamiento completo ni el dataset.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/mikestealth/ZAC-1
- Repositorio GitHub: https://github.com/Zyphra/ZAC-1
- Blog ZONOS3-Mini: https://www.zyphra.com/our-work/zonos3-mini
- Detalles de entrenamiento y arquitectura: https://www.zyphra.com/our-work/zonos3-mini#training-and-architecture-details
- Modelo ZONOS3-Mini: https://huggingface.co/Zyphra/ZONOS3-Mini
- Profesor semántico Wav2Vec2-BERT 2.0: https://huggingface.co/facebook/w2v-bert-2.0
- Documentación Transformers (ZAC): https://huggingface.co/docs/transformers/main/en/model_doc/zac
