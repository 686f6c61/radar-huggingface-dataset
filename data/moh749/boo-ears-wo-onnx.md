# MOH749/boo-ears-wo-onnx

## Resumen

Boo ears (Wolof, ONNX) es un export en formato ONNX del modelo de reconocimiento automático del habla (ASR) en wolof `MOH749/boo-ears-wo-nemo`, a su vez un ajuste fino del modelo base de NVIDIA `nvidia/nemotron-3.5-asr-streaming-0.6b`. Lo publica el usuario MOH749 con el objetivo de ofrecer una variante lista para despliegue en ONNX Runtime, con pesos en FP16 y una organización de ficheros idéntica a la del paquete de referencia `soniqo/Nemotron-3.5-ASR-Streaming-Multilingual-0.6B-ONNX-FP16` (encoder, decoder, joint, config, languages y vocab).

El modelo resuelve transcripción de voz en streaming para wolof (`wo` / `wo-SN`), un idioma con pocos recursos, con una ventana de contexto acotada y procesamiento por bloques de 320 ms (32 tramas mel más 9 tramas de pre-caché, contexto izquierdo 56 y derecho 3, 4 tramas de salida por bloque). Su relevancia radica en que permite integrar ASR de bajo coste en aplicaciones locales o embebidas usando un runtime C++ como ONNX Runtime en lugar de NeMo/PyTorch.

El repositorio pesa 3,4 GB y está orientado exclusivamente a inferencia (no incluye entrenamiento adicional). La licencia es OpenMDW-1.1, heredada del modelo base de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder + RNN-T (decoder y joint), cache-aware con contexto izquierdo y derecho |
| Parametros totales | 0,6 B (heredados del base `nvidia/nemotron-3.5-asr-streaming-0.6b`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en tokens; en audio: bloques de 320 ms, contexto izquierdo 56 tramas, derecho 3, 4 tramas de salida por bloque |
| Tipos de cuantizacion | FP16 (pesos FP16, entradas y salidas FP32) y FP32; INT8 no producido en esta publicacion (aunque la model card menciona un export FP16 e INT8, no se distribuye INT8) |
| Idiomas soportados | Wolof (`wo`, `wo-SN`) |
| Licencia | OpenMDW-1.1 (heredada de NVIDIA `nemotron-3.5-asr-streaming-0.6b`) |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, `joint.onnx` y ficheros `.data` asociados), más `config.json`, `languages.json`, `vocab.json` |

## Arquitectura y entrenamiento

La arquitectura combina un encoder FastConformer (variante de Conformer con submuestreo de atención para reducir coste en secuencias largas) con un head RNN-T formado por decoder y joint. El paquete está diseñado para streaming "cache-aware": el encoder mantiene estado de caché entre bloques (contexto izquierdo 56 tramas, derecho 3), lo que permite procesar audio continuo con bloques fijos de 320 ms (32 tramas mel + 9 de pre-caché) y emitir 4 tramas de salida por bloque. La ranura de prompt de idioma para wolof es la 105 (`language_mask` one-hot en el índice 105); `languages.json` mapea `wo` y `wo-SN` a ese índice.

El modelo publicado es únicamente un export ONNX; no hubo entrenamiento adicional en este repositorio. El modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b` fue entrenado por NVIDIA y el ajuste en wolof se realizó en el repositorio `MOH749/boo-ears-wo-nemo` (fichero `boca2-wol-v1/final/boca2-wol-v1-wo.nemo`). No se detallan en la información disponible los tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Una diferencia respecto al paquete de referencia es que no se replica la reescritura WebGPU en árbol de `Concat` de las salidas de caché.

## Capacidades

- Reconocimiento automático del habla en streaming para wolof (`wo` y `wo-SN`).
- Inferencia de baja latencia por bloques de 320 ms con 4 tramas de salida por bloque, apta para transcripción en tiempo real.
- Compatible con el runtime `onnxruntime` (verificado con ONNX Runtime 1.31.1 y ONNX 1.23.2 en el job de paridad).
- Integración con el frontend mel de NeMo (la paridad reportada se calculó con la extracción mel de NeMo; el frontend C++ de Speech Core no forma parte de elaboración de la prueba).
- No soporta otras modalidades (no es multimodal, no genera texto ni código, no hace tool calling).
- No se reportan capacidades multilingües más allá del wolof; el slot de idioma está fijado a 105.

## Casos de uso

- Transcripción de audio en tiempo real en aplicaciones locales: el modelo procesa bloques de 320 ms con caché interna, lo que permite emitir transcripciones parciales mientras el usuario habla en wolof.
- Subtitulado o transcripción offline en equipos sin GPU: el paquete ONNX se ejecuta sobre ONNX Runtime en CPU; en el job de paridad con 8 hilos se obtuvo un real-time factor de 0,594 en el encoder, lo que indica que puede transcribir más rápido que tiempo real en CPU razonable.
- Integración en pipelines embebidos: al distribuirse en ONNX con ficheros separados de encoder, decoder y joint, puede desplegarse en aplicaciones C++ o móviles mediante el runtime de ONNX y evitar dependencias de PyTorch o NeMo.
- Herramientas de accesibilidad para hablantes de wolof: transcripción de reuniones, clases o consultas médicas en wolof con un modelo de 0,6 B, viable en portátil o servidor modesto.
- Investigación en ASR de bajos recursos: sirve como baseline reproducible en ONNX con métricas de paridad FLEURS `wo_sn`, útil para comparar metodologías de ajuste en lenguas africanas.
- Backend de servicios de dictado o búsqueda por voz en wolof: usando la ventana de streaming fija se puede construir un endpoint de reconocimiento con latencia estable y coste de memoria acotado por la caché del encoder.
- Evaluación de cuantización y portabilidad: al ofrecer FP16 y FP32 con estructura compatible con el paquete de referencia de Soniqo, permite medir el impacto de precisión (WER) en despliegues reales de Wolof ASR.

## Benchmarks y rendimiento

Datos de paridad publicados en la model card, sobre `google/fleurs` `wo_sn` test, primeras 40 muestras de hasta 18 s, RNN-T voraz (greedy), streaming 320 ms, frontend mel de NeMo, en CPU (Python 3.12.12, PyTorch 2.8.0+cu128, NeMo 3.0.0, ONNX 1.23.2, ONNX Runtime 1.31.1):

| Modelo | WER (%) |
|---|---|
| NeMo streaming (FP32) | 57,66 |
| ONNX FP16 (este paquete) | 57,79 |

Además: concordancia de transcripciones NeMo vs ONNX de 38/40 idénticas y 40/40 con diferencia de una palabra como máximo. Real-time factor del encoder en CPU con 8 hilos: 0,594. Criterio de aceptación ("ONNX WER dentro de 1,0 punto de NeMo y concordancia ≥ 90%") superado (PASS).

No se han publicado resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K, etc., no aplican a un modelo ASR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 0,6 B de parámetros; en FP16 el conjunto de pesos ronda 1,2 GB (el repositorio ocupa 3,4 GB por incluir FP16/FP32 y ficheros auxiliares). En FP32 sería aproximadamente el doble.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con ≥ 2 GB de VRAM debería poder cargarlo. En el job de paridad se ejecutó en CPU con 8 hilos, no en GPU.
- Cabe en consumer GPU: sí, por tamaño (0,6 B en FP16) es viable en GPUs de gama media y en CPU.
- Opciones de despliegue: ONNX Runtime (verificado 1.31.1). No se documenta integración con vLLM, llama.cpp, Ollama ni TGI (no son runtimes aplicables a un ASR ONNX).
- Latencia y throughput estimados: real-time factor del encoder 0,594 en CPU con 8 hilos (8 CPUs, según la model card). No hay medidas de latencia en GPU ni throughput en batched.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | WER (FLEURS `wo_sn`, 40 clips) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOH749/boo-ears-wo-onnx (este) | 0,6 B | Streaming 320 ms, cache-aware | 57,79 % (ONNX FP16) | OpenMDW-1.1 | Hugging Face, ONNX Runtime |
| MOH749/boo-ears-wo-nemo | 0,6 B | Streaming 320 ms (NeMo) | 57,66 % (FP32 NeMo) | OpenMDW-1.1 (base NVIDIA) | Hugging Face, NeMo |
| soniqo/Nemotron-3.5-ASR-Streaming-Multilingual-0.6B-ONNX-FP16 | 0,6 B | Streaming multilingüe (paquete de referencia de estructura) | no disponible para wolof en esta fuente | OpenMDW-1.1 (base NVIDIA) | Hugging Face |
| nvidia/nemotron-3.5-asr-streaming-0.6b (base) | 0,6 B | Streaming multilingüe | no disponible específico para `wo_sn` en esta fuente | OpenMDW-1.1 | Hugging Face, NeMo |

## Limitaciones y advertencias

- WER elevado: 57,79 % en FLEURS `wo_sn` con greedy RNN-T y streaming 320 ms; el modelo no es apto para transcripción de precisión alta en wolof sin post-procesado o ajuste adicional.
- Solo idioma wolof: aunque el modelo base es multilingüe, este ajuste fija la ranura de idioma en 105 (`wo` / `wo-SN`); no se garantiza funcionamiento en otros idiomas.
- Paridad evaluada en una muestra pequeña (40 clips de hasta 18 s) y sólo frente a NeMo; no se han validado otras condiciones (audio ruidoso, acentos, habla superpuesta, dominios específicos).
- La paridad se calculó con el frontend mel de NeMo; el frontend C++ de Speech Core no fue parte de la validación, por lo que despliegues con ese frontend pueden presentar diferencias.
- No se ha producido ni evaluado una versión INT8 en este repositorio (la model card menciona que no se generó INT8).
- Licencia OpenMDW-1.1: obliga a conservar la licencia y avisos del modelo base; hay que citar y acreditar a NVIDIA en usos derivados. Revisar los términos completos antes de uso comercial.
- Repositorio de bajo respaldo comunitario (4 descargas, 0 likes en el momento de la consulta): conviene verificar integridad de los ficheros ONNX y reproducir la evaluación de paridad antes de usarlo en producción.
- Riesgo de alucinación en ASR: como todo modelo de voz, puede producir transcripciones plausibles pero incorrectas en segmentos ruidosos o con vocabulario fuera de dominio; no probar un mecanismo de detección de confianza en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MOH749/boo-ears-wo-onnx
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Modelo NeMo del ajuste (referenciado): https://huggingface.co/MOH749/boo-ears-wo-nemo
- Paquete ONNX de referencia (estructura): https://huggingface.co/soniqo/Nemotron-3.5-ASR-Streaming-Multilingual-0.6B-ONNX-FP16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Dataset de evaluación: https://huggingface.co/datasets/google/fleurs
