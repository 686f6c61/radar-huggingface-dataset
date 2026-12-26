# AlbyteECO/OmniEco-ctc-300M-ForceAligner

## Resumen

OmniEco-ctc-300M-ForceAligner es un modelo de alineamiento forzado (forced alignment) multilingüe basado en CTC, desarrollado por AlbyteECO como fine-tuning de Cis-Labs/omniasr-ctc-300m-forced-aligner, a su vez derivado de facebook/omniASR-CTC-300M. Su propósito es alinear transcripciones con audio para obtener marcas temporales a nivel de palabra y fonema, un paso imprescindible en pipelines de TTS, subtitulado, datación de corpus y evaluación de ASR.

El modelo parte de una arquitectura Wav2Vec2ForCTC de 24 capas Transformer y 7 capas convolucionales, con 325.997.245 parámetros y un vocabulario de 10.301 tokens (ampliado desde 10.288 para cubrir huecos en tailandés y puntuación expresiva). Conserva las más de 1.600 lenguas nativas del modelo base y refuerza 45 idiomas objetivo, con especial énfasis en indonesio, javanés, sundanés, malayo, CJK y tailandés.

Su relevancia práctica reside en el empaquetado de despliegue: distribuye artefactos ONNX FP16 (622,3 MB) y ONNX INT8 (312,6 MB), además de un wrapper de emisión por subconjunto de columnas que reduce el uso de RAM de 7.073,1 MB a 13,0 MB en emisiones FP32 de una hora. Según la model card, reduce el CER medio limpio un 16,2 % frente al modelo base en 45 idiomas y mantiene la mejora en todos los niveles de ruido probados (30 dB a 5 dB SNR).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2ForCTC (24 capas Transformer, 7 capas CNN convolucionales) |
| Parametros totales | 325.997.245 (4.210.176 en el encoder CNN) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el modelo opera sobre audio a 16 kHz mono con stride de 20 ms por frame |
| Tipos de cuantizacion | FP32, FP16 (ONNX, 622,3 MB) e INT8 (ONNX, 312,6 MB) |
| Idiomas soportados | 45 idiomas objetivo declarados (id, jv, ms, su, en, es, pt, fr, de, it, nl, pl, ru, uk, sv, nb, da, fi, ro, cs, el, zh, yue, ja, ko, vi, th, tl, ceb, hi, bn, ur, pa, mr, te, ta, gu, ar, tr, fa, he, sw, ha, yo, af, uz) y más de 1.600 lenguas nativas heredadas del base |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (FP16 e INT8) |

Otros datos de la model card: vocabulario de 10.301 tokens (pad/blank = 0, eos = 2, unk = 3, separador de palabra = 4, `do_lower_case = false`), stride de frame de 20 ms con `conv_stride: [5,2,2,2,2,2,2]` a 16 kHz mono, y tamaño del repositorio de 3,6 GB.

## Arquitectura y entrenamiento

El modelo es un Wav2Vec2ForCTC clásico de 24 capas Transformer más un extractor convolucional de 7 capas que produce una emisión cada 20 ms de audio. Se entrenó a partir de Cis-Labs/omniasr-ctc-300m-forced-aligner con una estrategia de ajuste fino diferencial por bloques: factor 0,2 sobre el encoder CNN, 1,0 sobre el cuerpo Transformer y 3,0 sobre la cabeza de clasificación. Según la model card, el barrido de learning rate determinó `lr_base = 2e-5` como óptimo, con el encoder CNN descongelado en la etapa 3.

El ajuste se realizó en dos partes sobre 2× Tesla T4 con DDP: una primera parte sobre 140.525 clips únicos (shards indo, eastasia, indo-jumbo y omni-meta) durante 3,15 horas, con la pérdida de validación bajando de 0,4156 a 0,1986, y una segunda parte sobre 239.887 clips únicos (south-mena, eu-af, indo-jumbo-p2 y mls-eu) durante 8,02 horas, con la pérdida de validación bajando de 0,2593 a 0,1903 en 13 evaluaciones consecutivas. La augmentación consistió en un 70 % de audio limpio y un 30 % con ruido gaussiano generado al vuelo (SNR 10-20 dB) más jitter de ganancia de 0,85× a 1,15×. La configuración de entrenamiento incluye `DynamicDurationBatchSampler` (máximo 50 segundos por batch, 16 ítems por batch), `gradient_as_bucket_view`, `bucket_cap_mb=64`, `fp16_compress_hook`, autocast FP16 y SDPA.

El corpus de entrenamiento totaliza 46,76 GB en FLAC, con 380.412 clips Diamond y Gold retenidos y 227.076 clips Silver y Bronze descartados mediante control de calidad estricto de audio y texto. Las fuentes son google/fleurs (45 idiomas), OpenSLR SLR44 (sundanés), SLR35 (javanés) y SLR36 (sundanés), facebook/multilingual_librispeech (7 idiomas europeos) y facebook/omnilingual-asr-corpus (22 lenguas y dialectos regionales). Según la model card, el particionado se hizo por grupos de frases con SHA-256 determinista, con 0 fugas entre particiones. No se menciona uso de RLHF ni DPO, algo esperable en un modelo de salida CTC.

## Capacidades

- Alineamiento forzado multilingüe: genera marcas temporales a nivel de frame (20 ms) para cada token y palabra dado un audio y su transcripción.
- Reconocimiento de voz CTC: la pipeline declarada en el Hub es `automatic-speech-recognition`, por lo que puede usarse también como ASR puro.
- Cobertura de 45 idiomas objetivo, con refuerzo específico en indonesio, javanés, sundanés, malayo, chino, cantonés, japonés, coreano, tailandés, tagalo y cebuano.
- Herencia de más de 1.600 lenguas del modelo base, aunque sin evaluación específica de las lenguas fuera de los 45 idiomas objetivo.
- Robusta frente a ruido: la model card reporta mejoras de CER del 7,1 % al 23,6 % relativo frente al base en 7 condiciones de SNR entre 30 dB y 5 dB.
- Vocabulario ampliado sin OOV en los 45 idiomas de holdout: se añadieron 3 vocales tailandesas (i, u, tone mark) y 9 signos de puntuación expresiva/diálogo.
- Despliegue optimizado: artefactos ONNX FP16 e INT8 y wrapper de emisión por subconjunto de columnas (`omnieco_align_wrapper.py`) para reducir el consumo de memoria.
- No incluye tool calling, function calling, capacidades de agente, visión ni audio además de la transcripción/alineamiento.
- No se describe modo de razonamiento ni etiquetas think.

## Casos de uso

- Alineamiento de transcripciones para generación de datasets de TTS: dado un corpus de audio y su texto, el modelo devuelve marcas temporales a nivel de palabra y fonema cada 20 ms, necesarias para entrenar modelos TTS con alineación forzada previa.
- Subtitulado y sincronización de guiones: alinear un guion escrito con la pista de audio permite generar subtítulos con tiempos precisos por palabra, útil en doblaje y localización.
- Evaluación de sistemas ASR: el alineamiento forzado contra la transcripción de referencia permite calcular errores con temporización, detectar inserciones y omisiones y medir latencia de reconocimiento por segmento.
- Pipeline de datación de corpus de bajo recurso: con más de 1.600 lenguas heredadas del base y 45 idiomas reforzados, sirve para alinear grabaciones de campo en indonesio, javanés, sundanés, tailandés o lenguas africanas del corpus omnilingual.
- Procesamiento por lotes de horas de audio con memoria limitada: el wrapper de subconjunto de columnas reduce el consumo de RAM de 7.073,1 MB a 13,0 MB en emisiones FP32 de una hora, lo que permite alinear audiolibros o archivos largos en máquinas modestas.
- Despliegue en entornos sin GPU: los artefactos ONNX FP16 e INT8 (622,3 MB y 312,6 MB) permiten ejecutar la inferencia en CPU con ONNX Runtime; la model card reporta 1,20× de aceleración frente al base en PyTorch sobre CPU para la variante FP16.
- Control de calidad de datasets de voz: al alinear y comparar duraciones esperadas con las reales se detectan segmentos mal transcritos, silencios anómalos o desalineaciones en corpus propios antes de entrenar otros modelos.

## Benchmarks y rendimiento

La model card publica resultados parciales en la información disponible. Los datos disponibles se resumen a continuación:

| Metrica | Cis-Labs Base | OmniEco-FA-Part2-v2 |
|---|---|---|
| `vocab_size` | 10.288 | 10.301 |
| `total_oov` (45 idiomas) | 4 (tailandés: 4) | 0 |
| `probe_oov` (tailandés + puntuación) | 3 | 0 |
| CER medio limpio (45 idiomas) | 0,1099 | 0,0921 (-16,2 %) |
| CER medio (suite de 12 idiomas) | 0,1224 | 0,0882 (-27,9 %) |
| Mejora de CER por nivel de ruido (30 dB a 5 dB SNR) | referencia | -7,1 % a -23,6 % relativo |
| ONNX FP16: tamaño y deriva | PyTorch base | 622,3 MB (-50 %), 0,00 ms de deriva vs FP32, 1,20× más rápido en CPU que el base |
| ONNX INT8: tamaño y deriva | PyTorch base | 312,6 MB (-74,9 %), 2,68 ms de deriva vs FP32, -27,2 % CER vs base |
| Wrapper de subconjunto de columnas | 7.073,1 MB de RAM | 13,0 MB (-99,82 %), `max_abs_diff = 1,91e-06` |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que además no aplican a un modelo de alineamiento forzado. Tampoco se publican comparativas con otros modelos de alineamiento como WhisperX o MMS.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: alrededor de 1,3 GB solo para pesos (326 M parámetros × 4 bytes), más activaciones; el modelo es pequeño y cabe holgadamente en GPU de 8 GB.
- VRAM estimada en FP16: alrededor de 0,65 GB de pesos; en INT8, alrededor de 0,33 GB.
- GPU recomendadas para entrenamiento o fine-tuning: la model card indica que el ajuste se hizo en 2× Tesla T4 con DDP y FP16; para inferencia basta una T4, una RTX 3060 de 12 GB o cualquier GPU consumer con más de 4 GB de VRAM.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; la inferencia en CPU también es viable con los artefactos ONNX.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), ONNX Runtime con los artefactos FP16 e INT8, y el wrapper `omnieco_align_wrapper.py` incluido por el autor. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de modelo CTC.
- Latencia y throughput: la model card reporta 1,20× más rápido que el base en CPU con ONNX FP16, y 0,00 ms de deriva de fronteras frente a FP32; no se publican valores absolutos de latencia ni de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / stride | Idiomas | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| OmniEco-ctc-300M-ForceAligner | 326 M | Sin ventana de contexto; emisión cada 20 ms a 16 kHz | 45 objetivo, más de 1.600 heredados | Apache-2.0 | CER medio limpio 0,0921 en 45 idiomas (vs 0,1099 del base) |
| Cis-Labs/omniasr-ctc-300m-forced-aligner | 326 M | Igual | Igual | Apache-2.0 | CER medio limpio 0,1099; 4 OOV en tailandés; referenciado como base |
| facebook/omniASR-CTC-300M | 300 M | Emisión CTC por frame | Más de 1.600 lenguas | Apache-2.0 | No disponible en la información proporcionada |
| WhisperX (alineamiento con wav2vec2) | Depende del modelo de alineamiento | Ventana de audio variable | Principalmente inglés y algunas lenguas europeas | MIT / Apache-2.0 según componente | No disponible en la información proporcionada |

La comparativa con WhisperX o MMS se incluye como referencia de categoría (herramientas de alineamiento forzado), pero no hay datos de rendimiento de esos sistemas en la información disponible.

## Limitaciones y advertencias

- El modelo está diseñado para alineamiento forzado y ASR CTC; no es un modelo generativo y no admite prompts de instrucciones, tool calling ni razonamiento multi-paso.
- La evaluación reportada cubre 45 idiomas de holdout; las más de 1.600 lenguas heredadas del base no tienen evaluación publicada en la model card, por lo que su rendimiento en esas lenguas es incierto.
- La mejora de CER se midió frente al modelo base Cis-Labs, no frente a sistemas de alineamiento de terceros, lo que limita la comparación externa.
- El vocabulario ampliado con 9 signos de puntuación expresiva y 3 vocales tailandesas cambia la salida respecto al base; si se reutilizan pesos o cabezas de modelos derivados del base puede haber incompatibilidad de vocabulario.
- La cuantización INT8 introduce una deriva de fronteras de 2,68 ms frente a FP32 (frente a 0,00 ms de FP16), relevante si las marcas temporales deben ser exactas por debajo de ese margen.
- El wrapper de subconjunto de columnas está pensado para emisiones FP32 guardadas en disco; su ahorro de memoria de 7.073,1 MB a 13,0 MB aplica a ese flujo concreto, no a la inferencia con la cabeza completa.
- Aunque la licencia es Apache-2.0, la model card remite a los ficheros LICENSE y NOTICE para las atribuciones de los datasets (CC-BY-4.0 y CC-BY-SA-4.0), que imponen obligaciones de atribución al distribuir modelos derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-26, por lo que no hay historial de uso ni validación de terceros.
- Riesgo de alucinación relevante en transcripción libre si se usa como ASR sin transcripción de referencia; en alineamiento forzado el riesgo principal es la desalineación en audios con ruido extremo, música o cambio de locutor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlbyteECO/OmniEco-ctc-300M-ForceAligner
- Modelo base (Cis-Labs/omniasr-ctc-300m-forced-aligner): https://huggingface.co/Cis-Labs/omniasr-ctc-300m-forced-aligner
- Modelo original (facebook/omniASR-CTC-300M): https://huggingface.co/facebook/omniASR-CTC-300M
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
- Dataset facebook/multilingual_librispeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
- Dataset facebook/omnilingual-asr-corpus: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
- OpenSLR (SLR35, SLR36, SLR44): https://openslr.org
- Petición de alineamiento forzado en bn (idioma bengalí): https://huggingface.co/AlbyteECO/OmniEco-ctc-300M-ForceAligner/discussions/1
- Espacio de Hugging Face de AlbyteECO: https://huggingface.co/spaces/AlbyteECO
