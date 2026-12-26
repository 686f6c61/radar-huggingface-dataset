# kdlong/v2c2-sravani-noise

## Resumen

v2c2-sravani-noise es un fine-tune de reconocimiento automático del habla (ASR) en NeMo, derivado del checkpoint público `athaze/SraVaani_nemoTDT` (variante SraVaani-1.0). Lo desarrolla el usuario de Hugging Face kdlong y está orientado específicamente a robustez frente a ruido y condiciones de telefonía, con un enfoque de streaming que emplea una ventana de atención local y 480 ms de lookahead (`att_context_size [[70,6]]`). El modelo cubre hindi e inglés y se distribuye bajo licencia MIT.

El modelo base es un híbrido TDT-CTC FastConformer con 448.750.999 parámetros y un vocabulario BPE de 5000 piezas. El fine-tune desbloquea el encoder completo (448,8 M parámetros entrenables) y se entrena exclusivamente sobre datos aumentados con ruido DEMAND a 10 dB SNR y condiciones de telefonía G.711 a 5 dB SNR, lo que lo hace relevante para escenarios de audio degradado donde los checkpoints genéricos pierden precisión.

La mejora reportada es sustancial en el conjunto de validación: el WER pasa del 53,101 % al 29,563 % en el conjunto `val_aug` completo, una reducción relativa del 44,3 %. Es un modelo pequeño y reciente (publicado el 25 de diciembre de 2026), con 0 descargas y 0 likes en el momento de la consulta, y su procedencia tiene un caveat importante que se detalla más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrido TDT-CTC FastConformer (NeMo `EncDecHybridRNNTCTCBPEModel`), 17 capas, `d_model` 1024 |
| Parametros totales | 448.750.999 (448,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Atención local con `att_context_size [[70,6]]`, equivalente a 480 ms de lookahead; estilo `chunked_limited` |
| Tipos de cuantizacion | No disponible (el artefacto distribuido es un `.nemo` en precisión de entrenamiento bf16-mixed) |
| Idiomas soportados | Hindi (hi) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | `.nemo` (NeMo, 1.796.198.400 bytes); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `SraVaani_nemoTDT.nemo`, un FastConformer híbrido con cabezas TDT (Transducer) y CTC, 17 capas de encoder, dimensión de modelo 1024 y tokenizador BPE de 5000 piezas. La configuración de streaming fija `att_context_size [[70,6]]` (480 ms de lookahead), `att_context_style: chunked_limited` y `conv_context_size: null`, manteniendo `causal_downsampling: false` para conservar la forma de salida `pre_encode.out` de 4096 del modelo base. Se empleó NeMo 2.7.3 parcheado para soportar multi-lookahead, `LocalAttRelPositionalEncoding` y la compatibilidad de `torch.jit.script` con `numpy.row_stack`.

El fine-tune se ejecutó sobre 656 filas (2,099 h) de entrenamiento y 128 filas (0,394 h) de validación, generadas a partir de 250 clips de FLEURS-Hindi y 78 clips verticales propios, cada uno renderizado en dos variantes aumentadas: 328 ejemplos `noisy_10db` (ruido DEMAND a 16 kHz y 10 dB SNR) y 328 ejemplos `telephony_5db` (5 dB SNR, G.711 a 8 kHz, limitación de banda, 2 % de pérdida de paquetes y 20 ms de jitter). Se excluyeron deliberadamente las filas genéricas limpias y todo MAGICDATA (research-only), y el split de test de FLEURS (418 filas, 1,342 h) quedó reservado solo para evaluación. El entrenamiento empleó AdamW con lr 2e-5, betas [0.9, 0.98], weight_decay 1e-3, schedule coseno con warmup de 2 pasos, `max_steps` 80, grad clip 1.0 y precisión bf16-mixed; 4 épocas con batch 2 y acumulación 16 (batch efectivo 32), 84 pasos de optimizador y un pico de memoria de GPU de ~21,7 GiB en una única NVIDIA L4 de 24 GB durante 596,4 s. La decodificación de validación fue TDT greedy.

## Capacidades

- Reconocimiento automático del habla en streaming con 480 ms de lookahead, apto para pipelines de baja latencia.
- Transcripción de audio degradado: ruido ambiental (DEMAND a 10 dB SNR) y audio telefónico (G.711 8 kHz, band-limiting, pérdida de paquetes, jitter).
- Decodificación dual: cabezas TDT (transducer) y CTC disponibles en el mismo checkpoint híbrido.
- Cobertura multilingüe limitada a hindi e inglés; el modelo base SraVaani se entrenó además sobre 31k+ h de Vaani y ~30k h supervisadas en 65 lenguas, aunque este fine-tune solo se ajustó con datos hindi.
- Salida en texto con ortografía mixta devanagari/latina para números y entidades en inglés.
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o audio generativo: es un modelo puramente ASR.

## Casos de uso

- Atención al cliente telefónica: el modelo está fine-tuneado explícitamente sobre audio G.711 a 8 kHz con 5 dB SNR, pérdida de paquetes y jitter, por lo que es adecuado para transcribir llamadas reales de centralita con calidad degradada donde un ASR genérico falla.
- Transcripción de audio de campo o entornos ruidosos: el ajuste con ruido DEMAND a 10 dB SNR permite procesar grabaciones de exteriores, fábricas o vehículos sin un paso previo de denoising agresivo.
- Subtitulado y transcripción en tiempo casi real: con 480 ms de lookahead y estilo `chunked_limited`, el modelo puede alimentar pipelines de streaming con latencia subsegundo en hindi e inglés.
- Agentes de voz y asistentes conversacionales: la salida TDT greedy de baja latencia encaja en bucles de STT → NLU → TTS donde el presupuesto de latencia total es ajustado.
- Análisis de contact center y cumplimiento: transcripción por lotes de grabaciones telefónicas para búsqueda, clasificación y auditoría, con la ventaja de que el checkpoint es MIT y no restringe el uso comercial.
- Evaluación comparativa de robustez acústica: útil como línea base reproducible para medir el impacto de aumentos de ruido/telefonía en ASR índico antes de escalar a modelos mayores.
- Investigación en ASR de bajo coste: el entrenamiento completo cabe en una sola L4 de 24 GB en menos de 10 minutos (596,4 s), lo que permite reproducir o extender la receta con presupuesto reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo es de ASR y la model card solo reporta WER sobre su propio conjunto de validación.

Curva de validación reportada (NeMo `val_wer` sobre 128 filas de `val_aug`):

| Epoca | train_loss | val_wer (TDT) | val_wer_ctc |
|---:|---:|---:|---:|
| 0 | 162,62 | 0,45172 | 0,47950 |
| 1 | 132,75 | 0,38591 | 0,39153 |
| 2 | 127,12 | 0,36111 | 0,36640 |
| 3 | 117,74 | 0,35284 | 0,36508 |

Comparativa antes/después con el mismo harness (WER normalizado propio, 128 filas de `val_aug`, TDT greedy):

| Slice | Base stream480 | v2c2 fine-tuned | Delta |
|---|---:|---:|---:|
| Todo `val_aug` (con dígitos, 128 filas) | 53,101 % | 29,563 % | −23,54 pp (−44,3 % rel) |
| Subconjunto FLEURS-aug (120 filas) | 44,544 % | 24,851 % | −19,69 pp (−44,2 % rel) |
| FLEURS-aug sin dígitos | 44,599 % | 24,906 % | −19,69 pp |
| Subconjunto vertical-aug (8 filas) | 194,444 % | 107,407 % | −87,04 pp |

## Requisitos de hardware

- VRAM estimada: el entrenamiento completo (encoder descongelado, bf16-mixed, batch efectivo 32) alcanzó ~21,7 GiB en una NVIDIA L4 de 24 GB. Para inferencia en bf16 el checkpoint de 448,8 M parámetros ocupa del orden de 1 GB en pesos más overhead de NeMo y activaciones; no se han publicado mediciones de VRAM de inferencia.
- GPU recomendadas: NVIDIA L4 (24 GB) para entrenamiento e inferencia; cualquier GPU con soporte bf16 (A100, H100, L40S) es apta. En consumer GPU, el requisito de memoria es bajo para inferencia, aunque no hay datos medidos publicados.
- Cabe en GPU de consumo: no disponible (no se han medido requisitos concretos en tarjetas consumer).
- Opciones de despliegue: NeMo (`EncDecHybridRNNTCTCBPEModel.restore_from`) es la vía documentada; el formato `.nemo` no es directamente compatible con llama.cpp, Ollama o TGI, y no se mencionan conversiones a GGUF. Para vLLM no se indica soporte en la información disponible.
- Latencia y throughput: no disponibles. El único parámetro temporal publicado es el lookahead de atención de 480 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / lookahead | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kdlong/v2c2-sravani-noise | 448,8 M | 480 ms lookahead (`att_context_size [[70,6]]`) | MIT | Público en HF, 0 descargas | Fine-tune solo sobre ruido/telefonía |
| athaze/SraVaani_nemoTDT (base) | 448,750,999 | No disponible en la información | No disponible | Público en HF | WER base en `val_aug`: 53,101 % |
| ARTPARK-IISc/SraVaani-1.0-live | 475 M | Cache-aware `rel_pos` graph (oficial) | No disponible | Gated (`auto`), acceso no concedido | 16.384 SPM, TDT; no es idéntico al usado aquí |

La información disponible solo permite comparar con el checkpoint base y con la referencia gated oficial de SraVaani-1.0-live; no se aportan datos de otros modelos ASR comparables.

## Limitaciones y advertencias

- Caveat de procedencia: el checkpoint oficial `ARTPARK-IISc/SraVaani-1.0-live` está gated y no se pudo descargar (403 sin permiso `user.gated-repos-requests.write`; la carpeta de Google Drive requiere inicio de sesión). Este modelo se entrenó sobre el checkpoint público `athaze/SraVaani_nemoTDT`, que no es idéntico al 1.0-live oficial (475 M, 16.384 SPM, cache-aware); la receta debe repetirse sobre el `.nemo` oficial cuando se acepte el acceso.
- El WER vertical es >100 % en bruto porque las referencias contienen identificadores numéricos, teléfonos y correos en dígitos y script latino, mientras el modelo con vocabulario BPE de 5000 piezas transcribe números e inglés como mezcla devanagari/latina. Ese número solo sirve como señal relativa antes/después; faltan métricas de entidad exacta sobre un conjunto vertical mayor.
- El conjunto de validación es muy pequeño (128 filas, 0,394 h) y el vertical solo tiene 8 filas, por lo que las cifras tienen alta varianza y no están confirmadas en un test independiente amplio.
- El modelo cubre únicamente hindi e inglés; el resto de lenguas del base SraVaani no está ajustado por este fine-tune.
- Riesgo de alucinación típico de ASR (inserciones y sustituciones en tramos degradados); el propio aumento de telefonía introduce pérdida de paquetes y jitter que pueden fragmentar la salida.
- Licencia MIT en el artefacto, pero el modelo base y los datos subyacentes tienen términos propios (FLEURS CC-BY-4.0, ruido DEMAND según términos upstream, audio TTS vertical Apache-2.0); MAGICDATA se excluyó por ser research-only. Conviene revisar la cadena de licencias antes de uso comercial.
- Requiere parches de NeMo 2.7.3 y compatibilidad con torch/numpy (`numpy.row_stack`, `torch.jit.script`) según la documentación del autor; el modelo se publicó el 25 de diciembre de 2026 con 0 descargas y 0 likes.
- La configuración conserva `causal_downsampling: false` para no romper la forma `pre_encode.out` de 4096, lo que limita el grado de causalidad real del pipeline de streaming.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kdlong/v2c2-sravani-noise
- Modelo base: https://huggingface.co/athaze/SraVaani_nemoTDT
- Checkpoint oficial gated: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0-live
- Dataset y metadatos de la ejecución: repositorio `kdlong/vertical-voice-data`, ruta `training_ready/runs/v2c2/`
- Ficheros adjuntos en el repo del modelo: `v2c2_sravani_noise.nemo` (SHA-256 `7ac2f15e8ec4e9098a84afc98cd6d294e201d6c0fef58d4c56935f96fad4f2cd`), `v2c2_stream_config.yaml`, `eval_metrics.json`
- Paper, blog o demo: no disponibles en la información proporcionada.
