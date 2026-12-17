# Hiep3215/HiepVoice-ZV-Duplex

## Resumen

HiepVoice-ZV-Duplex es un agente de voz full-duplex en vietnamita desarrollado por el usuario Hiep3215 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un sistema de extremo a extremo que recibe audio PCM de 16 kHz en trozos de 320 ms y produce respuestas habladas a 48 kHz, gestionando el turno de palabra de forma predictiva sin necesidad de un pipeline externo de ASR y TTS.

El modelo integra un codificador de audio en streaming (30 M de parámetros), un proyector adaptativo, un núcleo duplex de 1.7 B con LoRA sobre atención causal GQA de 28 capas, cabezales de predicción de turno y actividad de voz (VAP), y un generador neuronal de habla con códec a 48 kHz. El total ronda los 2 B de parámetros según la model card, con un consumo de VRAM en BF16 de 3.967 GB en reposo y 4.741 GB en pico.

Su relevancia radica en que combina baja latencia (primer audio en 454 ms en el primer turno), barge-in inmediato (cancelación de generación en un chunk ante interrupciones del usuario) y exportaciones GGUF Q4_K_M (1.1 GB) y Q8_0 (1.8 GB) para equipos de gama baja, todo ello con soporte específico para vietnamita conversacional y dialectos regionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: codificador de audio en streaming + proyector causal + núcleo transformer duplex con GQA (28 capas) + cabezales de predicción de turno/VAP + generador neuronal de habla con códec a 48 kHz |
| Parámetros totales | ~2 B (aproximadamente; núcleo duplex de 1.7 B + codificador de audio de 30 M + módulos auxiliares) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, GGUF Q4_K_M (1.1 GB), GGUF Q8_0 (1.8 GB) |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El sistema se organiza en una cadena de módulos: un codificador de audio en streaming de 30 M de parámetros que procesa chunks de 320 ms y produce estados ocultos de dimensión 512 en 11-17 ms por chunk; un proyector adaptativo con CausalConv1d (k=5, s=2), RMSNorm y SwiGLU que proyecta de 512 a 2048, acompañado de un cabezal auxiliar CTC con vocabulario BPE de 2000 tokens; una fusión multi-stream con compuertas sobre estado semántico, acústico (F0/energía) y de estado de IA; el núcleo duplex de 1.7 B con atención causal GQA de 28 capas y caché KV incremental; cabezales de diálogo/ASR, de predicción de turno y VAP con 5 horizontes (100 a 1600 ms) y 7 acciones de turno (LISTEN, HOLD, PREPARE, SPEAK, BACKCHANNEL, YIELD, RESUME); y un puente neuronal de habla (proyección 2048 a 768) que alimenta un generador de habla con códec a 48 kHz.

El entrenamiento se documenta en varias etapas progresivas. El proyector y el núcleo se entrenaron con LoRA sobre corpus de ASR y diálogo en vietnamita: VIVOS, FLEURS vi_vn, ViMD (dialectos norte, centro y sur), Bud500, Spoken QA, Vietnamese-SFT-Corpus-V2 y pares de diálogo natural. La etapa S2 Ultra v2 alcanzó 45.000 épocas por dos pasadas con 2k BPE CTC y Spoken QA; S2 Ultra v3 añadió 1.5k de chat hablado. El generador de habla se afinó con LoRA sobre 2.5k muestras, y el puente neuronal pasó por cinco iteraciones (BridgeV3 a BridgeV6) con destilación de profesor y upsampler ×2. Los cabezales de turno y VAP se entrenaron sobre 4.000 episodios duplex de dos pistas con 500 episodios de test. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Reconocimiento de voz en vietnamita conversacional y dialectos regionales (norte, centro y sur), con WER de 4.20% en Bud500 y 10.70% en ViMD.
- Respuesta hablada directa desde audio, sin transcripción intermedia obligatoria, con generación de voz a 48 kHz.
- Diálogo full-duplex en streaming con procesamiento de chunks de audio de 320 ms.
- Predicción de turno de palabra con 7 estados de acción y 5 horizontes temporales (100 a 1600 ms).
- Barge-in instantáneo: cancela la generación en un chunk cuando el usuario interrumpe.
- Comprensión de habla en inglés (el modelo declara soporte para vi y en, aunque los benchmarks publicados son en vietnamita).
- Cabezal auxiliar CTC con vocabulario BPE de 2000 tokens para alineamiento subword.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Atención al cliente telefónica en vietnamita: el modelo gestiona conversaciones de voz en tiempo real con barge-in, de modo que el usuario puede interrumpir y el sistema reacciona en un chunk de 320 ms, lo que resulta adecuado para líneas de soporte con turnos naturales.
- Agente de voz en dispositivos de gama baja: las exportaciones GGUF Q4_K_M (1.1 GB) y Q8_0 (1.8 GB) permiten desplegar el agente en equipos con menos de 2 GB de VRAM o en CPU, cubriendo escenarios de kiosko o recepción donde no hay GPU dedicada.
- Asistente conversacional para call centers con acento regional: el WER de 10.70% en ViMD (dialectos norte, centro y sur) lo hace apto para usuarios con variantes dialectales que degradan otros ASR genéricos.
- Sistemas de voz para conducción o manos libres: la latencia de primer audio de 454 ms en el primer turno y el RTF de 0.167 del generador permiten respuestas casi inmediatas en entornos donde el usuario no puede mirar una pantalla.
- Transcripción y comprensión de audio de podcast o entrevistas: el modelo alcanza 4.20% de WER en Bud500, un corpus de vietnamita conversacional y de podcast, por lo que sirve para indexar o resumir contenido hablado.
- Integración en pipelines de agentes de voz con cancelación de generación: los cabezales de turno y VAP (94.98% de precisión de acción, 83.43% de macro F1) permiten orquestar diálogos multi-turno donde el sistema decide cuándo escuchar, mantener, preparar o ceder el turno.
- Prototipado de asistentes de voz bilingües vi/en: el modelo declara soporte para ambos idiomas, aunque la documentación de benchmarks se centra en vietnamita.

## Benchmarks y rendimiento

Los resultados publicados se obtuvieron en una NVIDIA RTX 5080 (16 GB) en bfloat16 con decodificación greedy determinista y WER/CER calculados con jiwer sobre texto normalizado NFC.

### Progresión audio a LLM (proyector adaptativo + núcleo duplex 1.7 B con LoRA)

| Etapa | Escala de entrenamiento y mejora clave | VIVOS test (200) WER / CER | FLEURS vi_vn test (200) WER / CER | ViMD held-out (200) WER / CER | Bud500 held-out (200) WER / CER | VRAM pico de entrenamiento |
|:---|:---|---:|---:|---:|---:|---:|
| S1 | 2.5k VIVOS (solo proyector) | 43.78% / 27.69% | — | — | — | 4.37 GB |
| S2 | 2.5k VIVOS (proyector + LoRA r=16) | 27.04% / 14.00% | — | — | — | 4.28 GB |
| S2 Full | 14.9k (VIVOS + FLEURS, r=32) | 15.66% / 7.82% | 21.46% / 17.09% | — | — | 6.48 GB |
| S2 Mega | 24.2k (+ ViMD + multi-speaker + SFT-V2) | 14.07% / 7.07% | 16.03% / 11.84% | 13.72% / 11.06% | — | 7.44 GB |
| S2 Ultra v2 | 45.0k/ép × 2 (+ 2k BPE CTC + Spoken QA) | 13.45% | 16.45% | 10.70% | 4.74% | 7.47 GB |
| S2 Ultra v3 | + 1.5k Spoken Chat (SFT-V2 audio) | 15.61% (100) | — | — | 4.20% (100) | 6.60 GB |

### Generador de habla, puente neuronal, turnos y runtime

| Componente / etapa | Métrica (antes → después) | Latencia / velocidad | VRAM pico |
|:---|:---|---|---:|
| Speech Generator LoRA (2.5k) | audio_loss: 5.209 → 4.9953; text_loss: 0.2015 → 0.0098; acc_cb0: 20.77% → 30.16% | 31.31-37.89 ms primer chunk en caliente; RTF = 0.167 | 1.17-2.28 GB |
| B2 BridgeV3 (vía backbone 12L) | b2_audio_loss: 6.0591 → 5.1154; b2_acc_cb0: 6.88% → 25.82% (2.5k muestras) | — | 4.29 GB |
| B2 BridgeV4 (10k + IPA CTC) | b2_audio_loss: 5.1058; b2_acc_cb0: 24.75% (época 1 sobre VIVOS out-of-domain) | — | 4.23 GB |
| B2 BridgeV5 (upsampler ×2 + destilación, 5k) | b2_audio_loss: 5.981 → 5.1372; b2_acc_cb0: 11.02% → 26.64% | — | 4.39 GB |
| B2 BridgeV6 (escala 12.5k + destilación) | b2_audio_loss: 5.1463 → 5.1376; b2_acc_cb0: 26.52% → 27.03% | — | 4.36 GB |
| Turn & VAP (S5 v6, 4k episodios) | Macro F1: 80.23% → 83.43%; Accuracy: 94.98%; HOLD F1: 0.881; VAP BCE: 0.2223 | 34.92-43.83 ms por chunk de 320 ms | 3.63 GB |
| Streaming full-duplex (BF16 co-residente) | streaming LLM → TTS por cláusulas + S5 v6 + TTS 48 kHz | 454.47 ms primer audio (turno 1) / 657.77 ms (turno 2) | 4.749 GB |

La model card menciona además una sección de comparación frente a modelos similares, pero el contenido de esa comparación no está disponible en la información proporcionada.

## Requisitos de hardware

- VRAM para inferencia en BF16: 3.967 GB en reposo y 4.741 GB en pico para el sistema completo co-residente.
- VRAM con GGUF Q4_K_M: 1.1 GB de pesos; con Q8_0: 1.8 GB de pesos. El consumo total de inferencia con estas cuantizaciones no está detallado en la información disponible.
- GPU recomendadas: los benchmarks se ejecutaron en una NVIDIA RTX 5080 (16 GB). Por el perfil de VRAM, el modelo cabe en GPUs consumer con 6 GB o más en BF16 (por ejemplo RTX 3060, RTX 4060, RTX 4070, RTX 4080, RTX 4090) y en GPUs de datacenter como A100, H100 y L40S.
- Cabe en GPU consumer: sí, con 4.75 GB de VRAM en BF16; con GGUF Q4_K_M/Q8_0 puede ejecutarse en equipos de gama baja según la model card.
- Opciones de despliegue: transformers (librería declarada), GGUF (compatible con llama.cpp y derivados como Ollama, aunque no se documenta explícitamente el soporte en la información disponible), y endpoints compatibles (tag endpoints_compatible). No se menciona vLLM ni TGI.
- Latencia: 34.92-43.83 ms (P50) por chunk de 320 ms en el núcleo duplex; primer chunk de TTS en 31.31-38.05 ms en caliente con RTF = 0.167; primer audio total de 454.47 ms en el turno 1 y 657.77 ms en el turno 2.
- Throughput: no disponible.

## Comparativa con modelos similares

No se han publicado datos de comparación con modelos similares en la información disponible. La model card anuncia una sección de comparación frente a modelos de la misma categoría, pero su contenido no se ha incluido en la información proporcionada. Como referencia de categoría, los agentes de voz full-duplex open source comparables suelen ser sistemas como Moshi (Kyutai) o Qwen2-Audio, pero no se dispone de cifras de comparación directa en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible. Al estar entrenado principalmente con corpus vietnamitas (VIVOS, FLEURS, ViMD, Bud500), el rendimiento en inglés puede ser inferior al de vietnamita, aunque el modelo declara soporte para ambos idiomas.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación. En tareas de ASR y diálogo hablado, el riesgo de transcripciones o respuestas inventadas existe, especialmente con audio ruidoso o fuera de dominio.
- Limitaciones de contexto: la longitud de contexto no está disponible. El sistema está diseñado para streaming por chunks de 320 ms con caché KV incremental, pero no se especifica el máximo de turnos o duración de conversación sostenida.
- Limitaciones de idioma: los benchmarks publicados son exclusivamente en vietnamita; no hay métricas de WER ni de calidad de voz en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios. No se documentan restricciones adicionales.
- Caveats para producción: el modelo tiene 244 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada. Los benchmarks se ejecutaron en una única GPU (RTX 5080) con decodificación greedy; no hay evaluación en otros hardware ni con decodificación muestreada. La sección de comparación con modelos similares está incompleta en la model card. El puente neuronal de habla se marca como I+D (B2 R&D), lo que sugiere que esa parte puede no estar completamente estabilizada. No se documenta soporte de tool calling ni de razonamiento multi-paso, lo que limita su uso en agentes que requieran invocar herramientas externas.

## Enlaces

- Hugging Face: https://huggingface.co/Hiep3215/HiepVoice-ZV-Duplex
