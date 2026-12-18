# debdut/bn-regional-asr-300m-coreml-q8

## Resumen

`bn-regional-asr-300m-coreml-q8` es una exportación a CoreML del modelo de reconocimiento automático del habla `cykyy/bn-regional-asr-300m`, basado en la familia `omniASR_CTC_300M_v2`. Está diseñado para transcribir bengalí (`bn`, escritura bengalí) cubriendo 12 dialectos regionales, y se ha compilado específicamente para ejecutarse en la Neural Engine (ANE) de los chips Apple mediante cuantización de pesos a int8 con activaciones en FLOAT16 (W8A16).

El modelo emplea una arquitectura Wav2Vec2 con CTC troceada (chunked), dividida en tres submodelos: `pre_encode`, `encoder_ane_0` y `encoder_ane_1`. La ventana de procesamiento en ANE es de 15 segundos de audio (`n_pcm=240000`, `max_enc=749`). El repositorio ocupa 327,4 MB en disco, lo que lo hace adecuado para inferencia local en dispositivos Apple sin depender de la nube.

Su relevancia radica en que permite ASR de bengalí multidiálectal en hardware de consumo Apple con aceleración por ANE, con un RTFx medido de 45,68x y un tiempo de carga de 20,65 segundos. No obstante, la precisión reportada es modesta (WER 42,11 %, CER 10,68 % sobre 8 clips), por lo que su uso en producción requiere validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 CTC troceada (chunked), exportada a CoreML para ANE |
| Parametros totales | 300M (según nombre del modelo y modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 15 s (`n_pcm=240000`, `max_enc=749`) |
| Tipos de cuantizacion | W8A16 (pesos int8 linear-quantized, activaciones FLOAT16) |
| Idiomas soportados | Bengalí (`bn`, escritura bengalí), 12 dialectos regionales |
| Licencia | no disponible |
| Formato de pesos | CoreML (`.mlmodelc` compilado) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Wav2Vec2 con cabeza CTC, exportada a CoreML y troceada en tres componentes para ejecutarse en la Neural Engine: `pre_encode.mlmodelc` (preprocesado de la señal de audio), `encoder_ane_0.mlmodelc` y `encoder_ane_1.mlmodelc` (codificador dividido en dos bloques). La ventana de procesamiento en ANE es de 15 segundos de audio, con `n_pcm=240000` muestras PCM y `max_enc=749` pasos de codificación.

El modelo base es `cykyy/bn-regional-asr-300m`, etiquetado como `omniASR_CTC_300M_v2`, con aproximadamente 300 millones de parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF/DPO o ajuste fino supervisado. La cuantización aplicada en esta exportación es W8A16: pesos cuantizados a int8 de forma lineal y activaciones en FLOAT16, lo que reduce el tamaño en disco a 327,4 MB.

## Capacidades

- Reconocimiento automático del habla (ASR) en bengalí con soporte para 12 dialectos regionales.
- Transcripción con salida CTC (no autoregresiva), lo que permite inferencia rápida y determinista.
- Ejecución local en la Neural Engine (ANE) de chips Apple mediante CoreML.
- Procesamiento de audio en ventanas de hasta 15 segundos (`n_pcm=240000`).
- Inferencia acelerada: RTFx medido de 45,68x sobre el conjunto de evaluación.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción ASR.
- Capacidades multilingües limitadas al bengalí; no se indican otros idiomas.

## Casos de uso

- Transcripción local de audio en bengalí en dispositivos Apple: el modelo se ejecuta íntegramente en la ANE, permitiendo dictado o subtitulado sin conexión y sin enviar audio a servicios externos.
- Aplicaciones de accesibilidad para hablantes de bengalí: conversión de voz a texto en tiempo real en macOS/iOS con latencia reducida gracias al RTFx de 45,68x.
- Procesamiento por lotes de grabaciones cortas (hasta 15 s por ventana): archivado y búsqueda de contenido en audio bengalí en entornos con hardware Apple.
- Investigación en dialectología bengalí: el soporte de 12 dialectos regionales permite estudiar variación lingüística transcribiendo muestras de habla regional.
- Integración en pipelines de subtitulado o indexación de medios: el modelo puede encadenarse con segmentadores de audio para transcribir grabaciones largas troceándolas en ventanas de 15 s.
- Prototipado de asistentes de voz en bengalí: al ser un modelo CTC compacto (327,4 MB), es adecuado para pruebas de concepto en dispositivos de consumo antes de escalar a modelos mayores.
- Evaluación comparativa de cuantización W8A16 en ANE: sirve como referencia para medir el impacto de la cuantización int8 en precisión (WER/CER) frente al modelo base en fp32/fp16.

## Benchmarks y rendimiento

Datos reportados en la model card sobre `eval_data/manifest.json` (8 clips, 101,94 s, idioma `bn`):

| Metrica | Valor |
|---|---|
| Tamano en disco | 327,4 MB |
| Tiempo de carga | 20,65 s |
| RTFx | 45,68x |
| WER global (`bn`) | 42,11 % |
| CER global (`bn`) | 10,68 % |

| Idioma | WER % | CER % |
|---|---:|---:|
| `bn` | 42,11 | 10,68 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Hardware objetivo: chips Apple con Neural Engine (ANE), dado que el modelo está exportado a CoreML con `compute_units=ct.ComputeUnit.ALL`.
- Memoria en disco: 327,4 MB para los tres archivos `.mlmodelc` compilados.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el tamaño de pesos (int8) y activaciones FLOAT16 sugieren un consumo moderado, apto para dispositivos Apple de gama media y alta.
- GPU recomendadas: no aplica GPU dedicada; se ejecuta en ANE. En equipos Apple con chip M1/M2/M3/M4 o equivalentes A-series.
- Cabe en hardware de consumo: sí, en dispositivos Apple con ANE.
- Opciones de despliegue: CoreML (`coremltools`, `CompiledMLModel`); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 45,68x y tiempo de carga de 20,65 s según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bn-regional-asr-300m-coreml-q8` | 300M | 15 s de audio | WER 42,11 %, CER 10,68 % (`bn`) | no disponible | Hugging Face (CoreML) |
| `cykyy/bn-regional-asr-300m` (modelo base) | 300M | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos ASR bengalí | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer comparativas con alternativas concretas.

## Limitaciones y advertencias

- Precisión modesta: WER del 42,11 % sobre 8 clips (101,94 s), lo que indica un margen amplio de error en transcripción; conviene validar con un conjunto más amplio antes de uso en producción.
- Evaluación limitada: los benchmarks proceden de solo 8 clips, por lo que la significancia estadística es baja.
- Ventana de audio restringida a 15 segundos; audios más largos requieren troceado y posiblemente manejo de solapamientos.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es un riesgo relevante para producción.
- Dependencia de hardware Apple con ANE: no es portable a GPUs NVIDIA/AMD ni a CPUs sin CoreML.
- Sesgos dialectales: aunque declara 12 dialectos regionales, no se detalla la distribución ni el rendimiento por dialecto.
- Riesgo de alucinación y errores de transcripción en audio ruidoso o con acentos no representados en el entrenamiento.
- No se documentan mecanismos de puntuación, normalización de texto ni detección de idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debdut/bn-regional-asr-300m-coreml-q8
- Modelo base: https://huggingface.co/cykyy/bn-regional-asr-300m
- Resultado de búsqueda web (no relacionado con el modelo): https://www.afdb.org/en
