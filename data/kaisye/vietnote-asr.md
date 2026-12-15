# Kaisye/vietnote-asr

## Resumen

VietNote-Zipformer-78M-Streaming es un modelo de reconocimiento automático del habla (ASR) en streaming para vietnamita con cambio de código a inglés (code-switching), desarrollado por Kaisye como parte del proyecto VietNote ASR. Se trata de un transductor Zipformer2 causal de 77,7 millones de parámetros entrenado con icefall y k2, pensado para ejecutarse en tiempo real incluso en CPU, sin necesidad de GPU.

El modelo aborda un problema concreto y poco cubierto por los modelos abiertos de vietnamita: reconocer palabras en inglés intercaladas en discurso vietnamita. Según el autor, identifica alrededor del 75,5 % de las palabras en inglés dentro de habla vietnamita, frente al 14-36 % de los modelos abiertos comparados y cerca del 78 % de una API comercial (Soniox). Emite fragmentos de 640 ms (32 frames) con 128 frames de contexto izquierdo, lo que permite subtitulado en directo.

Su relevancia actual radica en que combina streaming real, tamaño reducido (83 MB en int8) y buen rendimiento zero-shot en dominios no vistos, con despliegue sencillo vía sherpa-onnx en Linux, macOS, Windows, Android, iOS y Raspberry Pi. La licencia CC BY-NC-SA 4.0 limita el uso comercial sin contacto previo con el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 causal (tamaño M), transductor stateless con pérdida RNN-T podada |
| Parametros totales | 77,7 M (78 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 frames de contexto izquierdo; chunks de streaming de 640 ms (32 frames) |
| Tipos de cuantizacion | fp32 e int8 (cuantización por canal); int8 por tensor rompe la emisión de texto |
| Idiomas soportados | vietnamita (vi) e inglés (en), con cambio de código |
| Licencia | CC BY-NC-SA 4.0 (pesos); código en GitHub bajo Apache-2.0 |
| Formato de pesos | ONNX (sherpa-onnx) y PyTorch (`pytorch/pretrained.pt` para fine-tuning con icefall) |
| Vocabulario | BPE de 6.144 tokens compartido entre vietnamita e inglés |
| Entrenamiento | icefall, ~1.500 h de audio, 45 épocas, media de 2 checkpoints |
| Tamaño del repo | 2,8 GB |

## Arquitectura y entrenamiento

El modelo es un transductor Zipformer2 causal en configuración tamaño M, con decodificador stateless y pérdida RNN-T podada (pruned RNN-T loss), implementado sobre el ecosistema icefall y k2. El vocabulario es un BPE de 6.144 tokens compartido entre vietnamita e inglés, lo que facilita el reconocimiento de code-switching sin cambiar de modelo ni de tokenizador. La variante streaming procesa chunks de 640 ms (32 frames) con 128 frames de contexto izquierdo, lo que introduce una latencia mínima pero mantiene coherencia en transcripción continua.

El entrenamiento se realizó con icefall sobre aproximadamente 1.500 horas de audio durante 45 épocas, promediando dos checkpoints. El autor indica que el modelo se entrenó con los splits de entrenamiento de FLEURS y VIVOS; no se detalla la composición completa del dataset ni si hubo etapas de RLHF o DPO (en ASR no son habituales). Como innovaciones destacables, el paquete incluye un restaurador de puntuación y mayúsculas basado en XLM-RoBERTa base con vocabulario podado a 24k tokens en ONNX (206 MB en int8), y un módulo de ITN (inverse text normalization) en el repositorio de GitHub que convierte números escritos en palabras a dígitos, gestiona autocorrecciones del hablante y normaliza formatos como fechas o marcadores deportivos.

## Capacidades

- Reconocimiento de voz en streaming en tiempo real con chunks de 640 ms y contexto izquierdo de 128 frames.
- Reconocimiento de code-switching vietnamita-inglés: ~75,5 % de palabras en inglés identificadas dentro de habla vietnamita.
- Transcripción en modo offline para ficheros completos, con ~1 punto de mejora respecto al modo streaming.
- Puntuación y mayúsculas mediante el modelo complementario `punct/` (XLM-RoBERTa base en ONNX).
- Normalización de texto inversa (ITN) con el código del repositorio: dígitos, fechas, formatos monetarios y marcadores.
- Gestión de autocorrecciones del hablante ("ba… à không, bốn triệu" → 4 triệu).
- Soporte de hotwords para sesgar el reconocimiento hacia términos concretos.
- Ejecución en CPU sin GPU, con variantes int8 para dispositivos móviles y Raspberry Pi.
- Decodificación con `modified_beam_search` y `max_active_paths` configurable.
- No incluye capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso: es exclusivamente un modelo ASR.

## Casos de uso

- Subtitulado en directo de reuniones y clases en vietnamita con términos técnicos en inglés: el modelo procesa chunks de 640 ms y reconoce ~75,5 % de palabras en inglés, lo que lo hace adecuado para ponentes que mezclan ambos idiomas.
- Transcripción de atención al cliente en call centers vietnamitas: el modo offline con int8 (88 MB) permite procesar grabaciones completas en servidores CPU sin GPU, con puntuación y mayúsculas añadidas por el modelo complementario.
- Aplicaciones móviles de dictado y notas de voz: la variante `streaming/int8` (83 MB) se ejecuta vía sherpa-onnx en Android e iOS, con latencia compatible con dictado en tiempo real.
- Asistentes de voz en dispositivos embebidos (Raspberry Pi): el runtime sherpa-onnx soporta Raspberry Pi y el modelo int8 cabe en memoria reducida, lo que permite integrar ASR local sin conexión.
- Generación de actas y resúmenes de reuniones técnicas: combinando la transcripción con ITN y el restaurador de puntuación se obtiene texto listo para procesar por un LLM posterior.
- Investigación en ASR code-switching vietnamita-inglés: el modelo sirve como referencia zero-shot en VietMed, GigaSpeech2 y FLEURS, y el checkpoint PyTorch (`pytorch/pretrained.pt`, 311 MB) permite fine-tuning con icefall.
- Sistemas de accesibilidad para personas con discapacidad auditiva en entornos vietnamitas: el streaming en CPU facilita desplegar subtitulado en equipos sin GPU dedicada.

## Benchmarks y rendimiento

Datos declarados por el autor (SyER en %, todos los sistemas re-ejecutados en la misma máquina y con el mismo normalizador de texto; ⭐ indica zero-shot para VietNote):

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

Notas del autor: los modelos hynt se entrenaron con VietMed_Labeled, Sub-GigaSpeech2-Vi y FLEURS según sus model cards; VietNote se entrenó con los splits de entrenamiento de FLEURS y VIVOS. El modelo obtiene el mejor resultado streaming en VietMed zero-shot entre los medidos (13,87 % frente a 14,30 % de hynt 30M streaming, que sí se entrenó con VietMed). El conjunto de desarrollo de code-switching no se especifica en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está pensado para CPU. En memoria, la variante int8 ocupa 83 MB de pesos y la fp32 274 MB.
- GPU recomendadas: no aplica; el runtime sherpa-onnx ejecuta en CPU. Cualquier GPU no es necesaria para el despliegue previsto.
- Cabe en consumer GPU: sí, con enorme margen (83-274 MB de pesos), pero el caso de uso principal es CPU.
- Cabe en dispositivos embebidos: sí; sherpa-onnx soporta Raspberry Pi y la variante int8 está orientada a móviles y CPUs pequeñas.
- Opciones de despliegue: sherpa-onnx (Linux, macOS, Windows, Android, iOS, Raspberry Pi), con API Python (`OnlineRecognizer.from_transducer`) y ejemplos de micrófono, ITN, puntuación y hotwords en el repositorio. El checkpoint PyTorch permite fine-tuning con icefall.
- Latencia y throughput: no se publican cifras concretas de latencia o throughput en la información disponible; el autor indica que la variante fp32 streaming "runs the web demo" y la int8 está pensada para tiempo real en teléfonos y CPUs pequeñas. El chunk de streaming es de 640 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto / streaming | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VietNote-Zipformer-78M-Streaming | 77,7 M | streaming | chunks de 640 ms, 128 frames de contexto | CC BY-NC-SA 4.0 | Hugging Face + GitHub |
| hynt Zipformer 30M streaming | 30 M | streaming | streaming | no disponible en la información | Hugging Face |
| hynt Zipformer 150M | 150 M | offline | offline | no disponible en la información | Hugging Face |
| Moonshine streaming tiny vi | no disponible | streaming | streaming | no disponible en la información | Hugging Face |
| VietASR Zipformer 70k h | no disponible | offline | offline | no disponible en la información | Hugging Face |
| PhoWhisper large | no disponible | offline | offline | no disponible en la información | Hugging Face |
| Whisper large-v3 | no disponible | offline | offline | no disponible en la información | Hugging Face |

En rendimiento zero-shot sobre VietMed, VietNote (13,87 %) supera a hynt 30M streaming (14,30 %) y a Moonshine tiny vi (19,74 %). En code-switching, VietNote (9,62 % SyER, 75,5 % de palabras en inglés) queda por delante de todos los modelos abiertos comparados, incluidos los offline de mayor tamaño como hynt 150M (10,81 % SyER, 35,5 % de palabras en inglés) y Whisper large-v3 (15,21 % SyER, 67,8 % de palabras en inglés). En GigaSpeech2 y FLEURS+VIVOS, los modelos hynt offline obtienen mejores cifras que VietNote, lo que refleja que el punto fuerte del modelo es el streaming con code-switching, no la precisión absoluta offline.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0 en los pesos: uso no comercial únicamente; parte de los datos de entrenamiento también es CC BY-NC-SA. El uso comercial requiere contactar con el autor vía GitHub Issues. Los pesos descargados antes del 25 de noviembre de 2026 estaban bajo Apache-2.0 según la model card.
- La cuantización int8 debe ser por canal; un export int8 por tensor de este modelo deja de emitir texto a los pocos segundos. No recuantizar con ajustes por defecto; usar `scripts/quantize_int8.py` del repositorio.
- El modelo emite texto en minúsculas y números como palabras por defecto; para obtener dígitos, puntuación y mayúsculas hay que añadir el módulo ITN y el restaurador `punct/` del repositorio.
- El reconocimiento de code-switching es aproximado (~75,5 % de palabras en inglés); no es un modelo bilingüe equilibrado y el inglés fuera de contexto vietnamita puede degradarse.
- Riesgo de alucinación y errores en dominios especializados: el modelo es zero-shot en VietMed (13,87 % SyER), con tasas de error superiores a las de modelos offline especializados.
- Sesgos por acento y dominio: el autor publica resultados por acento en BENCHMARK.md, pero la información disponible no detalla la composición de acentos del entrenamiento ni el comportamiento en acentos no cubiertos.
- Sin datos publicados de latencia, throughput ni consumo de memoria en producción más allá del tamaño de los ficheros.
- El conjunto de desarrollo de code-switching usado en la comparativa no está descrito en la información disponible, lo que limita la reproducibilidad externa de esa cifra.
- La librería sherpa-onnx no incluye por sí sola la normalización de texto ni la puntuación; hay que integrar los componentes complementarios del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Kaisye/vietnote-asr
- Repositorio GitHub (código, ITN, demo, receta de fine-tuning): https://github.com/kaisye/vietnote-asr
- Demo en vivo: https://asr.vietnote.vn
- Guía de fine-tuning: https://github.com/kaisye/vietnote-asr/blob/main/docs/FINETUNE.en.md
- Benchmarks completos: https://github.com/kaisye/vietnote-asr/blob/main/docs/BENCHMARK.en.md
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- icefall: https://github.com/k2-fsa/icefall
- Dataset VietMed: https://huggingface.co/datasets/leduckhai/VietMed
- Dataset GigaSpeech2: https://huggingface.co/datasets/speechcolab/gigaspeech2
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
