# Hiep3215/HiepVoice-ZV-Duplex

## Resumen

HiepVoice-ZV Duplex es un agente de voz full-duplex en vietnamita desarrollado por el usuario Hiep3215, publicado en Hugging Face con el identificador Hiep3215/HiepVoice-ZV-Duplex. El sistema encadena un codificador Zipformer de 30 millones de parámetros en streaming, un proyector de audio adaptativo, un núcleo Qwen3-1.7B con adaptadores LoRA, cabezales predictivos de turno y VAP, y un sintetizador VieNeu-TTS v3 Turbo con salida a 48 kHz mediante MOSS Audio Tokenizer Nano. El total ronda los 2.000 millones de parámetros y el objetivo es procesar audio de entrada y generar respuestas habladas de forma continua y simultánea, con detección de interrupciones del usuario.

El modelo resuelve el problema de construir un agente conversacional de voz de baja latencia y bajo consumo de VRAM: procesa fragmentos de audio de 320 ms en 34,92–43,70 ms (P50) y emite el primer fragmento de audio de salida en 31,31–38,05 ms en caliente, con un RTF de 0,167. El sistema completo en BF16 consume 3,967 GB en reposo y 4,741 GB en pico, lo que permite ejecutarlo en GPU de consumo y, mediante cuantizaciones GGUF Q4_K_M (1,1 GB) y Q8_0 (1,8 GB), en equipos de gama baja.

Es relevante ahora porque combina decodificación en streaming con gestión predictiva del turno de palabra en siete estados (LISTEN, HOLD, PREPARE, SPEAK, BACKCHANNEL, YIELD, RESUME), lo que habilita agentes de voz con barge-in instantáneo, una capacidad poco frecuente en modelos abiertos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Zipformer 30M Streaming (encoder) + proyector de audio adaptativo (CausalConv1d k=5, s=2, RMSNorm, SwiGLU 512→2048) + Qwen3-1.7B con LoRA + cabezales de turno/VAP + VieNeu-TTS v3 Turbo (LoRA) + MOSS Audio Tokenizer Nano |
| Parametros totales | ~2B (según la model card; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, GGUF Q4_K_M (1,1 GB), GGUF Q8_0 (1,8 GB) |
| Idiomas soportados | Vietnamita (vi), inglés (en) |
| Licencia | Other (Qwen3-1.7B, VieNeu-TTS-v3-Turbo y MOSS-Audio-Tokenizer-Nano bajo Apache 2.0; Zipformer-30M-RNNT-Streaming-6000h bajo CC-BY-NC-ND-4.0, no comercial y sin redistribución de derivados) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El pipeline recibe PCM de micrófono a 16 kHz en fragmentos de 320 ms. El codificador Zipformer 30M Streaming, ejecutado en CPU con ONNX, produce estados ocultos de forma [B, T, 512] en 11–17 ms por fragmento y alimenta un decodificador RNNT auxiliar para registro y monitorización. El proyector de audio adaptativo aplica CausalConv1d con kernel 5 y stride 2, RMSNorm y SwiGLU para proyectar de 512 a 2048 dimensiones, e incluye un cabezal CTC auxiliar con vocabulario BPE de 2.000 tokens. Una fusión multi-flujo con compuertas combina información semántica, acústica (F0 y energía) y de estado de IA antes de entrar en el núcleo Qwen3-1.7B con LoRA, que usa atención causal GQA de 28 capas con caché KV incremental en BF16.

El núcleo alimenta tres cabezales: diálogo/ASR para respuestas y comprensión del habla, turno predictivo y VAP con cinco horizontes (100 a 1600 ms) y siete acciones de turno, y un puente de voz neuronal que proyecta de 2048 a 768 dimensiones hacia VieNeu-TTS v3 Turbo. El sintetizador consta de un backbone semántico de 12 capas y un decodificador acústico de 2 capas, con voz predefinida Ngọc Lan y soporte de clonación de voz, y emite audio a 48 kHz a través de MOSS Audio Tokenizer Nano. El entrenamiento se organizó en etapas progresivas (S1 a S5): S1 entrenó solo el proyector con 2.500 muestras de VIVOS; S2 añadió LoRA r=16 y después r=32 con 14.900 muestras (VIVOS + FLEURS); S2 Mega llegó a 24.200 muestras con ViMD, VieNeu-140h y Vietnamese-SFT-Corpus-V2; S2 Ultra v2 escaló a 45.000 muestras por época durante dos épocas con el cabezal CTC BPE y Spoken QA; S2 Ultra v3 añadió 1.500 pares de chat hablado. S5 v5 entrenó los cabezales de turno y VAP, y la etapa B2 desarrolló el puente neuronal con BridgeV3 (2.500 muestras) y BridgeV4 (10.000 muestras de VieNeu-140h con CTC IPA). La model card no detalla el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de voz en vietnamita conversacional y dialectal (norte, centro y sur), con WER de 4,20% en viet_bud500 y 10,70% en ViMD.
- Comprensión y respuesta hablada directa desde audio, sin pasar por transcripción textual intermedia, con mezcla de ASR, Spoken QA y pares de diálogo natural.
- Diálogo full-duplex en streaming con procesamiento incremental mediante CausalConv1d y caché KV.
- Gestión predictiva del turno de palabra en siete estados con precisión de acción del 94,16% y macro F1 del 78,97%.
- Interrupción instantánea del usuario (barge-in) con cancelación de generation_id en un fragmento.
- Síntesis de voz a 48 kHz con voz predefinida y clonación de voz mediante VieNeu-TTS v3 Turbo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y uso de agentes: no disponible como capacidad declarada; el sistema está orientado a agentes de voz conversacionales.
- Capacidades multilingües limitadas a vietnamita e inglés.

## Casos de uso

- Atención al cliente telefónica automatizada: el modelo mantiene conversaciones de voz full-duplex en vietnamita, detecta cuándo el usuario quiere hablar y responde en menos de 50 ms por fragmento, lo que permite integrarlo en centralitas VoIP con latencia aceptable para conversación natural.
- Agentes de voz para reservas y gestión de citas: los cabezales de turno predicen el final de la intervención del usuario con cinco horizontes temporales (100–1600 ms), de modo que el agente puede preparar la respuesta antes de que el usuario termine de hablar.
- Asistentes de accesibilidad para personas con discapacidad visual: la entrada y salida son exclusivamente de audio, con reconocimiento de dialectos norte, centro y sur, lo que cubre usuarios de distintas regiones de Vietnam.
- Sistemas de barge-in en kioscos interactivos: la cancelación del generation_id en un fragmento permite que el usuario interrumpa al agente en cualquier momento sin esperar a que termine la frase, algo necesario en entornos con ruido y público general.
- Transcripción y respuesta en tiempo real para podcasts o retransmisiones: el decodificador RNNT auxiliar y el cabezal CTC BPE permiten monitorizar y registrar el audio mientras el núcleo genera respuestas o resúmenes hablados.
- Despliegue en equipos de gama baja: las cuantizaciones GGUF Q4_K_M (1,1 GB) y Q8_0 (1,8 GB) permiten ejecutar el agente en PC sin GPU dedicada o con GPU de consumo, útil para prototipos y pruebas de campo.
- Clonación de voz para agentes de marca: VieNeu-TTS v3 Turbo admite clonación de voz, lo que permite dar al agente una voz corporativa específica manteniendo la salida a 48 kHz.

## Benchmarks y rendimiento

Evaluaciones realizadas en NVIDIA RTX 5080 (16 GB), bfloat16, decodificación greedy determinista (do_sample=False), WER/CER con jiwer y normalización NFC.

Progresión audio a LLM (proyector adaptativo + Qwen3-1.7B LoRA):

| Etapa | Escala y mejora | VIVOS test (200) WER / CER | FLEURS vi_vn (200) WER / CER | ViMD held-out (200) WER / CER | Bud500 held-out (200) WER / CER | VRAM pico entrenamiento |
|---|---|---|---|---|---|---|
| S1 | 2,5k VIVOS (solo proyector) | 43,78% / 27,69% | — | — | — | 4,37 GB |
| S2 | 2,5k VIVOS (proyector + LoRA r=16) | 27,04% / 14,00% | — | — | — | 4,28 GB |
| S2 Full | 14,9k (VIVOS + FLEURS, r=32) | 15,66% / 7,82% | 21,46% / 17,09% | — | — | 6,48 GB |
| S2 Mega | 24,2k (+ ViMD + VieNeu-140h + SFT-V2) | 14,07% / 7,07% | 16,03% / 11,84% | 13,72% / 11,06% | — | 7,44 GB |
| S2 Ultra v2 | 45,0k/ép × 2 (+ 2k BPE CTC + Spoken QA) | 13,45% | 16,45% | 10,70% | 4,74% | 7,47 GB |
| S2 Ultra v3 | + 1,5k Spoken Chat (SFT-V2 audio) | 15,61% (100) | — | — | 4,20% (100) | 6,60 GB |

Componentes de TTS, puente neuronal, turno y ejecución:

| Componente / etapa | Métrica (antes → después) | Latencia / velocidad | VRAM pico |
|---|---|---|---|
| VieNeu LoRA (target="all", 2,5k) | audio_loss: 5,209 → 4,9953; text_loss: 0,2015 → 0,0098; acc_cb0: 20,77% → 30,16% | 31,31–37,89 ms primer fragmento (en caliente), RTF = 0,167 | 1,17–2,28 GB |
| B2 BridgeV3 (backbone semántico de 12 capas) | b2_audio_loss: 6,0591 → 5,1154; b2_acc_cb0: 6,88% → 25,82% (2,5k muestras) | — | 4,29 GB |
| B2 BridgeV4 (10k VieNeu-140h + CTC IPA) | b2_audio_loss: 5,1058; b2_acc_cb0: 24,75% (época 1 sobre VIVOS fuera de dominio) | — | 4,23 GB |
| Turno y VAP (S5 v5) | Macro F1: 1,62% → 78,97%; Accuracy: 94,16%; VAP BCE: 0,2312 | — | — |

## Requisitos de hardware

- VRAM en BF16: 3,967 GB en reposo y 4,741 GB en pico para el sistema completo co-residente.
- VRAM con cuantización GGUF: Q4_K_M ocupa 1,1 GB y Q8_0 ocupa 1,8 GB, según los tamaños de exportación indicados en la model card.
- GPU de referencia: las evaluaciones se ejecutaron en una NVIDIA RTX 5080 de 16 GB.
- Cabe en GPU de consumo: sí, en BF16 en tarjetas con al menos 5 GB de VRAM y en cuantización GGUF en equipos de gama baja.
- El codificador Zipformer 30M Streaming se ejecuta en CPU mediante ONNX con 11–17 ms por fragmento, lo que reduce la carga de GPU.
- Opciones de despliegue: la librería declarada es transformers; la model card menciona exportaciones GGUF para equipos de gama baja, pero no detalla motores concretos como vLLM, llama.cpp u Ollama.
- Latencia: 34,92–43,70 ms (P50) por fragmento de 320 ms en el núcleo, 31,31–38,05 ms para el primer fragmento de audio en caliente y RTF de 0,167 en la síntesis.
- Throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de voz full-duplex o agentes de voz de tamaño comparable.

## Limitaciones y advertencias

- Licencia mixta: el componente Zipformer-30M-RNNT-Streaming-6000h está bajo CC-BY-NC-ND-4.0, lo que prohíbe el uso comercial y la redistribución de derivados; el resto de componentes son Apache 2.0, pero la combinación hereda la restricción no comercial del codificador.
- Cobertura lingüística limitada a vietnamita e inglés, con el entrenamiento centrado en vietnamita conversacional y dialectal.
- Longitud de contexto no especificada en la model card, lo que impide planificar conversaciones de larga duración sin pruebas empíricas.
- Riesgo de alucinación en respuestas habladas: la model card no documenta tasas de alucinación ni mecanismos de mitigación.
- El recuento de parámetros del repositorio no está verificado; el tamaño de ~2B procede de la model card y no debe usarse para inferir VRAM sin comprobación.
- El puente neuronal B2 se describe como I+D y su métrica de precisión (acc_cb0 en torno al 25%) es baja en comparación con el resto del pipeline, por lo que su uso en producción requiere validación adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción por terceros.
- La model card no detalla sesgos conocidos, composición completa del dataset ni procedimientos de evaluación de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hiep3215/HiepVoice-ZV-Duplex
- Código fuente de entrenamiento, adaptadores y runtime duplex: la model card indica que debe publicarse en un repositorio Git del autor; no se proporciona URL.
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
