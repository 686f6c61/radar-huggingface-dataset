# AlbyteECO/OmniEco-ctc-300M-ForceAligner

## Resumen

OmniEco-ctc-300M-ForceAligner es un modelo experimental de alineamiento forzado (forced alignment) multilingüe basado en CTC, desarrollado por AlbyteECO en colaboración con Gemini Helium. Se trata de un fine-tuning de Cis-Labs/omniasr-ctc-300m-forced-aligner, que a su vez deriva de facebook/omniASR-CTC-300M (Meta, licencia Apache-2.0). El modelo resuelve la tarea de alinear transcripciones de texto con audio, asignando marcas temporales a nivel de token o palabra en 45 idiomas objetivo.

El modelo emplea arquitectura Wav2Vec2ForCTC con 24 capas Transformer y 7 capas CNN convolucionales, con 325.997.245 parámetros totales, un frame stride de 20 ms y un vocabulario de 10.301 tokens. Entre las mejoras declaradas sobre el modelo base destacan la eliminación de tokens OOV en tailandés (inclusión de 3 vocales y 9 símbolos de puntuación expresiva, ampliando el vocabulario de 10.288 a 10.301) y la reducción de la tasa de error de caracteres (CER) en un 16,2 % en 45 idiomas holdout (0,1099 a 0,0921).

Su relevancia actual radica en la disponibilidad de artefactos ONNX FP16 (622,3 MB) e INT8 (312,6 MB) que facilitan el despliegue en producción, junto con un wrapper de emisión por subcolumnas que reduce el tensor de salida almacenado de 7.073,1 MB a 13,0 MB. La model card de 2026-12-31 publica además una auditoría con bugs corregidos y advertencias sobre métricas pendientes de re-verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2ForCTC (24 capas Transformer, 7 capas CNN convolucionales) |
| Parametros totales | 325.997.245 (325.983.920 según model card; 4.210.176 en encoder CNN) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (frame stride de 20 ms por frame; duración máxima no especificada) |
| Tipos de cuantizacion | FP32 (PyTorch), ONNX FP16, ONNX INT8 |
| Idiomas soportados | 45 idiomas objetivo: id, jv, ms, su, en, es, pt, fr, de, it, nl, pl, ru, uk, sv, nb, da, fi, ro, cs, el, zh, yue, ja, ko, vi, th, tl, ceb, hi, bn, ur, pa, mr, te, ta, gu, ar, tr, fa, he, sw, ha, yo, af, uz |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP16 e INT8) |

## Arquitectura y entrenamiento

El modelo es un Wav2Vec2ForCTC con 24 capas Transformer y 7 capas convolucionales CNN, con frame stride de 20 ms por frame a 16 kHz mono (conv_stride: [5,2,2,2,2,2,2]). El vocabulario tiene 10.301 tokens con pad/blank = 0, eos = 2, unk = 3 y separador de palabra = 4, con do_lower_case desactivado. El encoder CNN (4.210.176 parámetros) se descongeló durante la etapa 3 del entrenamiento.

El dataset de entrenamiento suma 46,76 GB de FLAC, filtrado con control de calidad estricto: solo se conservaron clips clasificados como Diamond (90-100, OOV=0) y Gold (75-89), descartándose 227.076 clips Silver y Bronze. Las fuentes incluyen google/fleurs (45 idiomas), OpenSLR SLR44 (sundanés), OpenSLR SLR35 y SLR36 (javanés y sundanés), facebook/multilingual_librispeech (7 idiomas europeos) y facebook/omnilingual-asr-corpus (22 idiomas o dialectos regionales), con un total de 380.412 clips retenidos. El particionado se realizó con SHA-256 agrupado por frase para garantizar cero fuga entre particiones. La aumentación consistió en 70 % audio limpio y 30 % ruido gaussiano en tiempo real (SNR 10-20 dB) más gain jitter (0,85×-1,15×).

El pipeline de entrenamiento se ejecutó en 2× Tesla T4 con DDP. Se realizó un barrido de LR (5e-6, 1e-5, 2e-5) con LR diferencial (0,2× CNN / 1,0× Body / 3,0× Head), resultando ganador lr_base = 2e-5 (pre_eval_loss: 0,4704 → 0,4618). La stage 3 empleó un DynamicDurationBatchSampler.

## Capacidades

- Alineamiento forzado (forced alignment) multilingüe: asigna marcas temporales a tokens o palabras sobre audio y su transcripción en 45 idiomas.
- Reconocimiento automático de habla (ASR) basado en CTC con decodificación greedy (pipeline: automatic-speech-recognition).
- Soporte declarado de 1.600+ idiomas nativos heredados del modelo base facebook/omniASR-CTC-300M, preservados durante el fine-tuning.
- Cobertura robusta en ruido: entrenado con aumentación de ruido gaussiano y evaluado de 30 dB a 5 dB SNR.
- Inferencia sobre ONNX en FP16 e INT8, además de PyTorch en FP32.
- Emisión por subcolumnas mediante el wrapper omnieco_align_wrapper.py, que reduce el tensor de salida almacenado (no el pico de RAM).
- No dispone de tool calling, capacidades de agente, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Subtitulado automático (subtitles/forced alignment): dado un audio y su transcripción exacta, el modelo genera marcas temporales por palabra o token que permiten construir archivos SRT o VTT sincronizados. La cobertura de 45 idiomas y el frame stride de 20 ms lo hacen adecuado para pipelines de localización de vídeo.
- Análisis de pronunciación en enseñanza de idiomas: al alinear la transcripción esperada con el audio del estudiante, se obtienen duraciones y posiciones por fonema o palabra para detectar desviaciones; los 380k clips filtrados por calidad (Diamond + Gold) aportan diversidad en 45 idiomas.
- Indexación y búsqueda de audio en archivos: la alineación temporal por palabra permite construir índices de búsqueda que dirigen al punto exacto del audio donde se pronuncia un término; los modelos ONNX INT8 (312,6 MB) reducen el coste de despliegue masivo.
- Transcripción con marcas temporales en entornos ruidosos: el modelo está entrenado con 30 % de audio con ruido gaussiano (SNR 10-20 dB) y evalúa en 7 condiciones de ruido (30 dB a 5 dB SNR), por lo que es aplicable a grabaciones de campo, entrevistas o llamadas con calidad degradada.
- Procesamiento de corpus lingüísticos (javanés, sundanés, tailandés, CJK): el modelo declara cobertura reforzada en indonesio, javanés, sundanés, malayo, CJK y tailandés, incluyendo la eliminación de tokens OOV en tailandés (vocales ิ, ุ, ๊ y 9 signos de puntuación expresiva), lo cual lo hace idóneo para proyectos de documentación lingüística.
- Integración en pipelines de transcripción y diarización: el wrapper de emisión por subcolumnas reduce el tensor de salida almacenado (7.073,1 MB → 13,0 MB en 1 hora de audio FP32), facilitando el procesamiento por lotes de ficheros largos en entornos con memoria limitada.
- Extracción de timestamps para datasets de entrenamiento ASR: la alineación por token sobre transcripciones ya verificadas sirve para generar corpus etiquetados temporalmente que alimenten modelos posteriores.

## Benchmarks y rendimiento

| Metrica | Base (Cis-Labs) | OmniEco-ctc-300M | Delta |
|---|---|---|---|
| CER medio, 45 idiomas holdout (clean, ONNX FP32/FP16) | 0,1099 | 0,0921 | -16,2 % |
| CER medio, suite core de 12 idiomas (ONNX FP32/FP16) | 0,1224 | 0,0882 | -27,9 % |
| CER relativo vs Base en 7 condiciones SNR (30 dB a 5 dB) | referencia | -7,1 % a -23,6 % | mejora |
| Deriva de fronteras ONNX FP16 vs FP32 | — | 0,00 ms | — |
| Deriva de fronteras ONNX INT8 vs FP32 | — | 2,68 ms | — |
| Tamaño ONNX FP16 | — | 622,3 MB (-50 %) | — |
| Tamaño ONNX INT8 | — | 312,6 MB (-74,9 %) | — |
| Velocidad ONNX FP16 vs Base PyTorch (CPU) | 1,00× | 1,20× | +20 % |
| CER ONNX INT8 vs Base | referencia | -27,2 % | mejora |

Advertencia de la model card (auditoría 2026-12-31): los números de CER generados por bench_phase4.py deben re-ejecutarse antes de citarlos, porque se ha corregido un bug de doble colapso en la decodificación CTC (se ha añadido group_tokens=False). Además, mean_noisy_drift_ms subió de 2,94 ms a 4,11 ms en la ejecución reportada. No se han publicado benchmarks estándar como MMLU, HumanEval o GSM8K (no aplicables a un modelo de ASR).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo tiene 325,99 M de parámetros. En FP32 ocupa aproximadamente 1,3 GB de pesos; en ONNX FP16, 622,3 MB; en ONNX INT8, 312,6 MB (tamaños de artefacto publicados).
- GPU recomendadas: no especificadas. El entrenamiento se realizó en 2× Tesla T4 con DDP. No hay requisitos publicados para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no disponible de forma explícita; por tamaño de pesos (≤ 1,3 GB en FP32, 312,6 MB en INT8) es previsible que quepa en GPU de consumo con suficiente VRAM libre, pero no hay datos publicados.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (artefactos FP16 e INT8 publicados), endpoint compatible con el Hub (tag endpoints_compatible). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ONNX FP16 es 1,20× más rápido que la base en PyTorch sobre CPU; no se publican cifras absolutas de latencia ni throughput.
- Pico de RAM: la reducción del 99,82 % (7.073,1 MB → 13,0 MB) corresponde solo al tensor de salida almacenado, no al pico de RAM durante extract_subset_emissions, que sigue aceptando logits completos [T, V].

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / stride | CER / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniEco-ctc-300M-ForceAligner | 325,99 M | no disponible; stride 20 ms | CER core 12 idiomas 0,0882; 45 idiomas 0,0921 | Apache-2.0 | Hugging Face (descargas: 217) |
| Cis-Labs/omniasr-ctc-300m-forced-aligner (base) | no disponible | no disponible | CER core 0,1224; 45 idiomas 0,1099 | Apache-2.0 (heredada) | Hugging Face |
| facebook/omniASR-CTC-300M (raíz) | no disponible | no disponible | no disponible en la información | Apache-2.0 | Meta / Hugging Face |
| otros alineadores CTC (p. ej. MMS, wav2vec2) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Resultados de CER pendientes de re-verificación: la auditoría del 2026-12-31 indica que bench_phase4.py realizaba un doble colapso CTC y que los números de CER deben re-ejecutarse antes de citarse.
- Deriva de fronteras en cuantización: ONNX INT8 presenta una deriva de 2,68 ms frente a FP32, que puede acumularse en aplicaciones que exijan precisión de milisegundo.
- Regresión de deriva con ruido: mean_noisy_drift_ms pasó de 2,94 ms a 4,11 ms en la ejecución reportada; la model card recomienda re-evaluar multi-clip en id, jv, vi, ja y ko y sobre conjuntos con etiquetado humano antes de llevar el modelo a producción.
- Afirmación de memoria matizada: la reducción del 99,82 % se refiere al tensor de salida almacenado, no al pico de RAM durante el procesamiento de logits completos [T, V].
- Modelo experimental: la model card lo describe como experimental; no hay garantías de comportamiento estable entre versiones.
- Cobertura lingüística: aunque se declaran 1.600+ idiomas nativos preservados del modelo base, el fine-tuning solo ha sido evaluado en 45 idiomas objetivo; el rendimiento fuera de ese conjunto no está documentado.
- Sesgos: no se publica análisis de sesgos por idioma, género o acento.
- Licencia: Apache-2.0 permite uso comercial, pero las atribuciones de los datasets (CC-BY-4.0 y CC-BY-SA-4.0) deben respetarse; la model card remite a LICENSE y NOTICE.
- No apto para tareas de razonamiento, generación de texto, tool calling ni visión.
- La revisión de la model card finaliza en la sección del pipeline de entrenamiento, por lo que datos posteriores (evaluaciones adicionales, limitaciones detalladas) no están disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlbyteECO/OmniEco-ctc-300M-ForceAligner
- Modelo base: https://huggingface.co/Cis-Labs/omniasr-ctc-300m-forced-aligner
- Modelo raíz (Meta): facebook/omniASR-CTC-300M (referenciado en la model card, sin URL directa proporcionada)
- Datasets citados: google/fleurs, openslr/openslr (SLR35, SLR36, SLR44), facebook/multilingual_librispeech, facebook/omnilingual-asr-corpus
- Repositorio de sondeo de LR: albyte/omnieco-s3-lr-sweep (v5)
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
