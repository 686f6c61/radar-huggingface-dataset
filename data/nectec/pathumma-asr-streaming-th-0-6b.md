# nectec/Pathumma-asr-streaming-th-0.6b

## Resumen

Pathumma ASR Streaming 0.6B (TH) es un modelo de reconocimiento automático del habla (ASR) en streaming para tailandés e inglés, desarrollado por NECTEC (Centro Nacional de Electrónica y Tecnología Informática de Tailandia). Se trata de un ajuste fino del modelo `nvidia/nemotron-speech-streaming-en-0.6b`, un FastConformer con decodificador RNNT de aproximadamente 600 millones de parámetros, al que se le ha sustituido el tokenizador original por uno nuevo que cubre texto tailandés y mixto tailandés-inglés.

El modelo resuelve el problema de la transcripción en tiempo real de audio con cambios de código (code-switching) entre tailandés e inglés, ruido de fondo y condiciones de grabación difíciles. Su principal atractivo es la latencia configurable en tiempo de inferencia, desde 80 ms hasta 1,12 s, sin necesidad de reentrenar, lo que lo hace adecuado para asistentes de voz, subtitulado en directo y centros de llamadas.

La relevancia actual radica en que cubre un nicho poco atendido: el ASR en streaming para tailandés con mezcla de inglés, con licencia abierta (NVIDIA Open Model License) y pesos en formato NeMo, lo que facilita su integración en pipelines de producción con NVIDIA NeMo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer Cache-Aware con decodificador RNNT |
| Parámetros totales | ~600M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | configurable en inferencia: 80 ms a 1,12 s (frames de 80 ms) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | tailandés (th), inglés (en), con code-switching th-en |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | NeMo (.nemo), PyTorch |

## Arquitectura y entrenamiento

El modelo emplea un encoder Cache-Aware FastConformer de 24 capas con un decodificador RNNT (Recurrent Neural Network Transducer), heredado del modelo base de NVIDIA. La característica clave es que el encoder mantiene cachés para todas las capas de self-attention y convolución, de modo que cada nuevo fragmento de audio reutiliza el contexto anterior en lugar de recalcular el audio solapado. Esto permite streaming real con latencia configurable mediante el parámetro `att_context_size = [left_context, right_context]`, medido en frames de 80 ms.

El ajuste fino consistió en cuatro pasos: sustitución del tokenizador inglés por un tokenizador SentencePiece (BPE) inicializado con 2.048 tokens que cubre tailandés y texto mixto; adaptación del decodificador RNNT y de la red conjunta al nuevo vocabulario; ajuste fino de todo el modelo sobre habla tailandesa y tailandés-inglés; y verificación de la salida en ambos idiomas. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en streaming con latencia configurable (80 ms a 1,12 s).
- Transcripción de tailandés e inglés, incluyendo code-switching (palabras y frases en inglés dentro de habla tailandesa).
- Robustez frente a ruido de fondo y condiciones de grabación difíciles.
- Cobertura de múltiples dominios: tecnología, noticias, finanzas, ciencia y derecho.
- Decodificación greedy sin modelo de lenguaje externo (aunque se puede añadir uno).
- Inferencia por lotes y en streaming mediante scripts de NVIDIA NeMo.
- No se menciona soporte de tool calling, agentes ni visión en la información disponible.

## Casos de uso

- Asistentes de voz en tailandés: el modelo transcribe en tiempo real con latencia de 80-560 ms, adecuado para interacción conversacional con respuesta rápida.
- Subtitulado en directo de reuniones o eventos: con chunks de 0,56 s se alcanza cerca del 88% de la mejora de precisión respecto a la latencia mínima, equilibrando precisión y retardo.
- Centros de llamadas: transcripción de conversaciones tailandés-inglés con ruido de fondo, útil para análisis posterior y cumplimiento normativo.
- Transcripción de contenido multimedia (noticias, podcasts, vídeos técnicos) en dominios de tecnología, finanzas y ciencia.
- Sistemas de accesibilidad para personas con discapacidad auditiva en entornos tailandeses.
- Análisis de audio de campo (far-field) en entornos con reverberación, aunque con mayor tasa de error (CER ~27,5% en LOTUS Far-field).
- Integración en pipelines de procesamiento de audio con NVIDIA NeMo para aplicaciones de reconocimiento en producción.

## Benchmarks y rendimiento

Los resultados se miden con Character Error Rate (CER), métrica estándar para tailandés (escritura sin espacios). Referencias y predicciones se normalizan eliminando puntuación y espacios y pasando letras latinas a minúsculas. Decodificación greedy sin modelo de lenguaje externo.

| Test set | 0,08 s | 0,16 s | 0,56 s | 1,12 s |
|---|:---:|:---:|:---:|:---:|
| Common Voice TH | 2,33 | 2,24 | 2,11 | 2,06 |
| GigaSpeech 2 | 16,32 | 15,12 | 13,57 | 13,26 |
| LOTUS Far-field (30 s) | 28,77 | 28,44 | 27,77 | 27,5 |

El CER medio cae del 11,58% al 9,67% entre 80 ms y 1,12 s (mejora relativa del 16,5%). Aproximadamente el 88% de esa ganancia ya se alcanza a 0,56 s, con la mitad de latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con ~600M parámetros, en FP16 se estiman alrededor de 1,2-1,5 GB de pesos, más overhead de activaciones y cachés.
- GPU recomendadas: no especificadas; el modelo se ejecuta con NVIDIA NeMo y PyTorch, por lo que se recomienda GPU NVIDIA (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: probablemente sí en RTX 4090 y similares, aunque no se confirma en la información disponible.
- Opciones de despliegue: NVIDIA NeMo (inferencia Python y script de streaming cache-aware), PyTorch.
- Latencia y throughput: latencia configurable de 80 ms a 1,12 s; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/latencia | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pathumma ASR Streaming 0.6B (TH) | ~600M | 80 ms - 1,12 s configurable | th, en (code-switching) | NVIDIA Open Model License | Hugging Face (nectec) |
| nvidia/nemotron-speech-streaming-en-0.6b | ~600M | streaming cache-aware | en | NVIDIA Open Model License | Hugging Face (nvidia) |
| Otros modelos ASR tailandeses | no disponible | no disponible | th | no disponible | no disponible |

El modelo base de NVIDIA es el comparable más directo, del que hereda arquitectura y parámetros, pero solo cubre inglés. No se dispone de datos de otros modelos ASR tailandeses en la información proporcionada.

## Limitaciones y advertencias

- El CER en dominios difíciles como audio de campo lejano (LOTUS Far-field) es elevado (~27,5%), lo que limita su uso en entornos muy ruidosos o reverberantes.
- La latencia menor (80 ms) conlleva mayor tasa de error (CER medio 11,58% frente a 9,67% a 1,12 s).
- No se especifican sesgos conocidos ni datos demográficos del conjunto de entrenamiento.
- Riesgo de alucinación inherente a los modelos ASR, especialmente en audio con ruido o acentos no representados.
- Licencia NVIDIA Open Model License: es necesario revisar sus términos para uso comercial; no es una licencia de código abierto estándar.
- El modelo está optimizado para tailandés e inglés; no se garantiza su rendimiento en otros idiomas.
- Requiere NVIDIA NeMo y PyTorch para su ejecución, lo que añade dependencias técnicas.
- No se dispone de información sobre cuantización ni sobre despliegue en CPU.

## Enlaces

- Hugging Face: https://huggingface.co/nectec/Pathumma-asr-streaming-th-0.6b
- Modelo base: https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b
- NVIDIA NeMo (repositorio): https://github.com/NVIDIA/NeMo
- Script de streaming cache-aware: https://github.com/NVIDIA-NeMo/NeMo/blob/main/examples/asr/asr_cache_aware_streaming/speech_to_text_cache_aware_streaming_infer.py
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
