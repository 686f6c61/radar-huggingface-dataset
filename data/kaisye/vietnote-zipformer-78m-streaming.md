# Kaisye/VietNote-Zipformer-78M-Streaming

## Resumen

VietNote-Zipformer-78M-Streaming es un modelo de reconocimiento automático del habla (ASR) en modo streaming, desarrollado por Kaisye como parte del proyecto VietNote ASR. Se trata de un transductor Zipformer2 causal de 77,7 millones de parámetros, entrenado con la librería icefall y el kit k2, pensado específicamente para transcribir voz en vietnamita con mezcla de inglés (code-switching) en tiempo real y sobre CPU, sin necesidad de GPU.

El modelo aborda un problema concreto y poco cubierto por los modelos abiertos de vietnamita: el cambio de código entre vietnamita e inglés dentro de una misma frase. Según el autor, reconoce aproximadamente el 75,5 % de las palabras en inglés dentro de habla vietnamita, frente al 14-36 % de los modelos abiertos comparados y cerca del 78 % de una API comercial (Soniox). Funciona con trozos de 640 ms (32 tramas) y 128 tramas de contexto izquierdo, lo que permite subtitulado en directo con latencia baja.

Se distribuye en formato ONNX para el runtime sherpa-onnx (Linux, macOS, Windows, Android, iOS y Raspberry Pi), con variantes en fp32 e int8 tanto para streaming como para ficheros completos, además de un checkpoint PyTorch para fine-tuning y un restaurador de puntuación y mayúsculas basado en XLM-RoBERTa. La licencia de los pesos es CC BY-NC-SA 4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 causal (tamaño M), transductor stateless, función de pérdida pruned RNN-T |
| Parametros totales | 77,7 M (78 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tramas de contexto izquierdo; chunks de 640 ms (32 tramas) en streaming |
| Tipos de cuantizacion | fp32 e int8 (cuantización por canal) |
| Idiomas soportados | vietnamita (vi) e inglés (en), con soporte de code-switching |
| Licencia | CC BY-NC-SA 4.0 (no comercial); código en GitHub bajo Apache-2.0 |
| Formato de pesos | ONNX (encoder, decoder, joiner) y PyTorch (`pretrained.pt`) |
| Vocabulario | BPE de 6.144 tokens compartido entre vietnamita e inglés |
| Runtime | sherpa-onnx (Linux, macOS, Windows, Android, iOS, Raspberry Pi) |
| Entrenamiento | icefall, ~1.500 h de audio, 45 épocas, media de 2 checkpoints |
| Tamaño del repo | 2,8 GB |

## Arquitectura y entrenamiento

El modelo es un transductor RNN-T stateless construido sobre Zipformer2 en configuración causal (tamaño M). La naturaleza causal del encoder es lo que permite la inferencia en streaming: el modelo procesa la señal de audio por bloques de 640 ms (32 tramas) con 128 tramas de contexto izquierdo, emitiendo hipótesis parciales de forma incremental. El vocabulario es un SentencePiece BPE de 6.144 tokens compartido entre vietnamita e inglés, lo que facilita la transcripción de palabras en inglés insertadas en frases en vietnamita sin cambiar de modelo ni de tokenizador.

El entrenamiento se realizó con icefall sobre aproximadamente 1.500 horas de audio durante 45 épocas, promediando dos checkpoints finales. La model card indica que se usaron los splits de entrenamiento de FLEURS y VIVOS, además de un conjunto de desarrollo específico de code-switching. No se detalla en la información disponible la composición exacta del dataset ni si hubo etapas de ajuste con RLHF o DPO (en ASR este tipo de ajuste no es habitual; el entrenamiento es supervisado con la pérdida RNN-T). Tampoco se documentan innovaciones adicionales como decodificación especulativa; la decodificación utilizada en los ejemplos es `modified_beam_search` con `max_active_paths=4`.

## Capacidades

- Reconocimiento de voz en streaming con chunks de 640 ms, apto para subtitulado en directo.
- Reconocimiento de habla con code-switching vietnamita-inglés: ~75,5 % de palabras en inglés reconocidas dentro de frases en vietnamita.
- Transcripción de ficheros completos mediante las variantes offline, con ~1 punto de mejora respecto a streaming.
- Salida en minúsculas y números escritos como palabras; el repositorio de GitHub incluye normalización inversa (ITN) para convertir a dígitos.
- Restauración de puntuación y mayúsculas mediante un modelo auxiliar XLM-RoBERTa base (vocabulario podado a 24k tokens, exportado a ONNX).
- Gestión de autocorrecciones en el habla ("ba… à không, cuatro millones" → 4 millones) según la model card.
- Soporte de hotwords y entrada de micrófono a través de los ejemplos del repositorio.
- Ejecución en CPU y en dispositivos de borde (Android, iOS, Raspberry Pi) gracias a sherpa-onnx.
- No es un modelo de lenguaje: no hace tool calling, razonamiento multi-paso ni generación de texto libre.

## Casos de uso

- Subtitulado en directo de reuniones y clases en vietnamita con participantes que intercalan términos en inglés: el modelo procesa bloques de 640 ms con 128 tramas de contexto izquierdo, lo que permite mostrar transcripciones parciales con latencia baja sobre CPU.
- Atención al cliente telefónica en Vietnam: la variante int8 (83 MB) cabe en servidores modestos o incluso en dispositivos, y el code-switching cubre llamadas donde el cliente mezcla vietnamita con términos técnicos o de producto en inglés.
- Transcripción de notas de voz y grabaciones médicas: el modelo obtiene 13,87 % de SyER en el test zero-shot de VietMed, el mejor resultado streaming medido por el autor, lo que lo hace adecuado para dictado clínico en vietnamita.
- Aplicaciones móviles de dictado y accesibilidad: los binarios ONNX int8 de 83 MB se integran con sherpa-onnx en Android e iOS, permitiendo dictado offline sin conexión.
- Procesado por lotes de archivos de audio en servidores sin GPU: las variantes offline fp32 (279 MB) e int8 (88 MB) transcriben ficheros completos con ~1 punto mejor de precisión que streaming, usando solo CPU.
- Fine-tuning para dominios específicos: el checkpoint PyTorch (`pretrained.pt`, 311 MB) y la receta de icefall permiten adaptar el modelo a vocabulario de nicho (legal, financiero, técnico) con datos propios.
- Integración en pipelines de análisis de contenido: combinado con el restaurador de puntuación y el módulo ITN del repositorio, se obtiene texto con dígitos, puntuación y mayúsculas listo para indexación o resumen posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor (SyER, %, todos los sistemas re-ejecutados en la misma máquina y con el mismo normalizador de texto). La estrella indica evaluación zero-shot para este modelo. Los datos provienen del `model-index` y de la tabla de evaluación de la model card.

| Sistema | Tipo | VietMed ⭐ | GigaSpeech2 ⭐ | FLEURS+VIVOS | Code-switching dev | Palabras en inglés |
|---|---|---|---|---|---|---|
| VietNote-Zipformer-78M-Streaming | streaming | 13,87 | 10,65 | 6,88 | 9,62 | 75,5 % |
| hynt Zipformer 30M streaming | streaming | 14,30 | 8,87 | 7,73 | 12,58 | 24,7 % |
| Moonshine streaming tiny vi | streaming | 19,74 | 14,38 | 10,50 | 22,10 | 20,8 % |
| hynt Zipformer 150M | offline | 11,90 | 7,20 | 5,14 | 10,81 | 35,5 % |
| hynt Zipformer 30M | offline | 12,93 | 7,40 | 6,06 | 11,01 | 28,9 % |
| viet-asr (dangvansam) int8 | offline | 17,33 | 14,71 | 15,21 | 16,52 | 5,0 % |
| VietASR Zipformer 70k h | offline | 14,19 | 6,75 | 7,50 | 13,22 | 14,3 % |
| PhoWhisper large | offline | 16,74 | – | 6,03 | 16,31 | 30,8 % |
| Whisper large-v3 | offline | 36,64 | – | 8,08 | 15,21 | 67,8 % |

Nota: el `model-index` declara para FLEURS vi el valor 6,89 %, mientras que la tabla de la model card muestra 6,88 %; la diferencia es de redondeo. El autor indica que los modelos hynt se entrenaron con VietMed_Labeled, Sub-GigaSpeech2-Vi y FLEURS según sus model cards, mientras que VietNote ASR se entrenó con los splits de entrenamiento de FLEURS y VIVOS. El conjunto de desarrollo de code-switching no se describe en detalle en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse sin GPU. La variante int8 de streaming ocupa 83 MB y la fp32 274 MB; la variante offline int8 ocupa 88 MB y la fp32 279 MB.
- Memoria: el requisito de VRAM es no aplicable al ser un modelo de CPU; en RAM, el conjunto de ficheros ONNX más el runtime cabe holgadamente en menos de 1 GB en int8.
- GPU recomendadas: no disponibles ni necesarias; el autor no documenta despliegue en GPU.
- Cabe en hardware de consumo: sí, en cualquier CPU de escritorio, portátil, móvil o Raspberry Pi mediante sherpa-onnx.
- Opciones de despliegue: sherpa-onnx (runtime principal, con bindings para Python, Android, iOS y otros), más el checkpoint PyTorch con icefall para fine-tuning. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR de este tipo).
- Latencia y throughput: el modelo emite resultados cada 640 ms de audio (32 tramas) con 128 tramas de contexto izquierdo; el autor no publica cifras concretas de RTF ni de throughput en la información disponible. La model card remite a BENCHMARK.md para datos de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto / streaming | Code-switching (palabras en inglés) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VietNote-Zipformer-78M-Streaming | 77,7 M | streaming | chunks de 640 ms, 128 tramas de contexto | 75,5 % | CC BY-NC-SA 4.0 | Hugging Face, sherpa-onnx |
| hynt Zipformer 30M streaming | ~30 M | streaming | no disponible | 24,7 % | no disponible | Hugging Face |
| hynt Zipformer 150M | ~150 M | offline | no disponible | 35,5 % | no disponible | Hugging Face |
| Moonshine streaming tiny vi | no disponible | streaming | no disponible | 20,8 % | no disponible | no disponible |
| Whisper large-v3 | no disponible | offline | offline | 67,8 % | MIT (según el proyecto Whisper) | Hugging Face, múltiples runtimes |

Frente a los modelos abiertos de vietnamita comparados, VietNote destaca en code-switching (75,5 % frente a 14-36 % de los modelos abiertos) y en streaming sobre VietMed (13,87 % frente a 14,30 % de hynt 30M streaming). En cambio, los modelos offline más grandes (hynt 150M, VietASR 70k h) obtienen mejores SyER en GigaSpeech2 y FLEURS, a costa de no ser streaming. Whisper large-v3 reconoce más palabras en inglés (67,8 %) pero con un SyER de 36,64 % en VietMed, muy superior al de VietNote.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: uso no comercial. Parte de los datos de entrenamiento son CC BY-NC-SA. Los pesos descargados antes del 25 de noviembre de 2026 estuvieron bajo Apache-2.0; para uso comercial hay que contactar con el autor vía GitHub Issues.
- Riesgo de alucinación y errores de transcripción: como todo ASR, puede insertar o inventar texto en audio ruidoso o con acento no visto; el SyER de 13,87 % en VietMed implica errores frecuentes en ese dominio.
- El modelo no genera texto libre ni razona: es un transductor ASR, no un modelo de lenguaje, y no soporta tool calling ni agentes.
- Limitaciones de idioma: solo vietnamita e inglés; no se documenta rendimiento en otras lenguas.
- Cuantización delicada: la model card advierte de que una exportación int8 por tensor deja de emitir texto a los pocos segundos; hay que usar la cuantización por canal incluida o el script `scripts/quantize_int8.py` del repositorio.
- Salida sin normalizar: el modelo emite minúsculas y números como palabras; para obtener dígitos, puntuación y mayúsculas hay que aplicar los módulos ITN y de puntuación del repositorio.
- Sesgos: no se documentan análisis de sesgo por acento, género o región; la model card menciona resultados por acento en BENCHMARK.md, pero no están en la información disponible.
- Datos de rendimiento declarados por el autor, no verificados de forma independiente (`verified: false` en el `model-index`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kaisye/VietNote-Zipformer-78M-Streaming
- Repositorio GitHub del proyecto (código, ITN, demo, receta de fine-tuning): https://github.com/kaisye/vietnote-asr
- Demo en vivo: https://asr.vietnote.vn
- Guía de fine-tuning: https://github.com/kaisye/vietnote-asr/blob/main/docs/FINETUNE.en.md
- Benchmarks completos: https://github.com/kaisye/vietnote-asr/blob/main/docs/BENCHMARK.en.md
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Framework de entrenamiento icefall: https://github.com/k2-fsa/icefall
- Kit k2: https://github.com/k2-fsa/k2
- Dataset VietMed: https://huggingface.co/datasets/leduckhai/VietMed
- Dataset GigaSpeech2: https://huggingface.co/datasets/speechcolab/gigaspeech2
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
