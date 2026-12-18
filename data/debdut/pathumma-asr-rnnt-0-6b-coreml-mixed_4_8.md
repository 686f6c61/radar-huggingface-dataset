# debdut/pathumma-asr-rnnt-0.6b-coreml-mixed_4_8

## Resumen

Pathumma ASR RNNT 0.6B (CoreML ANE Mixed 4/8) es una conversion del modelo de reconocimiento automatico del habla `nectec/Pathumma-asr-rnnt-0.6b` al formato CoreML, compilado especificamente para ejecutarse en la Apple Neural Engine (ANE) de los chips de Apple. El autor de la conversion es el usuario de Hugging Face `debdut`, mientras que el modelo original pertenece a NECTEC (National Electronics and Computer Technology Center de Tailandia).

Se trata de un modelo FastConformer con cabecera RNNT (Recurrent Neural Network Transducer) de aproximadamente 0,6 mil millones de parametros, orientado a transcripcion de voz en tailandes e ingles, con soporte de code-switching entre ambos idiomas. La relevancia de esta version concreta radica en su empaquetado para inferencia local en dispositivos Apple: el encoder se distribuye como `encoder.mlmodelc` con cuantizacion mixta 4/8 bits para la ANE, y el decoder y el joint se mantienen en FP16 mediante `decoder_joint.safetensors`.

El repositorio ocupa 0,4 GB (358,5 MB en disco segun la model card) y esta pensado para ejecucion on-device, no para servidores con GPU. La informacion publicada sobre el modelo es muy limitada: no se indica licencia, pipeline ni idiomas en los metadatos de Hugging Face, aunque la model card si detalla los idiomas soportados y algunas metricas de benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + RNNT (encoder Conformer + decoder LSTM + joint) |
| Parametros totales | 0,6B (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixed 4/8 bits en el encoder (ANE); FP16 en decoder y joint |
| Idiomas soportados | Tailandes (`th`) e ingles (`en`, con code-switching) |
| Licencia | no disponible |
| Formato de pesos | CoreML (`encoder.mlmodelc`) + safetensors (`decoder_joint.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es FastConformer-RNNT, una variante del modelo Conformer (transformer con convoluciones) optimizada para ASR, combinada con una cabecera RNNT que emplea un decoder LSTM y una red joint para la prediccion de tokens. El modelo original fue desarrollado por NECTEC y esta especializado en tailandes e ingles con capacidad de alternar entre ambos idiomas dentro de una misma locucion (code-switching).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens de audio utilizados, ni si se aplicaron tecnicas de aumento de datos o ajuste fino especifico. La conversion a CoreML mantiene el encoder en un formato compilado para la Apple Neural Engine con cuantizacion mixta de 4 y 8 bits, mientras que el decoder y el joint se conservan en FP16 en safetensors. Esta combinacion busca minimizar el uso de memoria y aprovechar la aceleracion hardware de la ANE en dispositivos Apple.

## Capacidades

- Reconocimiento automatico del habla (ASR) en tailandes e ingles.
- Soporte de code-switching entre tailandes e ingles dentro de una misma frase.
- Transcripcion on-device en dispositivos Apple con Apple Neural Engine.
- Inferencia acelerada por hardware mediante CoreML con `ComputeUnit.ALL`.
- No se documentan capacidades de traduccion, diarizacion, puntuacion, tool calling, agentes ni vision.

## Casos de uso

- Transcripcion de voz en tiempo real en aplicaciones iOS y macOS: el modelo se integra mediante CoreML y se ejecuta en la ANE, lo que permite transcribir audio en local sin enviar datos a la nube. Es adecuado por su tamano reducido (358,5 MB en disco) y su RTFx de 28,7.
- Aplicaciones de dictado para usuarios tailandeses: el soporte de tailandes e ingles con code-switching permite dictar frases mixtas, habituales en contextos profesionales y academicos en Tailandia.
- Procesamiento de audio offline en dispositivos con recursos limitados: al no requerir GPU ni conexion a red, encaja en escenarios de privacidad estricta, como grabaciones medicas o legales.
- Subtitulado local de contenido audiovisual: la velocidad de inferencia (RTFx 28,7) permite procesar audio mas rapido que en tiempo real en un iPhone o Mac moderno.
- Integracion en pipelines de accesibilidad: transcripcion de voz a texto para personas con discapacidad auditiva en aplicaciones nativas de Apple.
- Prototipado de asistentes de voz bilingues tailandes-ingles: el modelo puede servir como bloque ASR dentro de una aplicacion mayor de comprension de voz, aunque su WER en tailandes es elevado y habria que evaluarlo antes de produccion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano en disco | 358,5 MB |
| Memoria pico | no disponible |
| Tiempo de carga | 4,87 s |
| RTFx | 28,7 |
| WER global | 16,39 % |
| CER global | 4,63 % |
| WER en ingles | 5,77 % |
| CER en ingles | 3,28 % |
| WER en tailandes | 77,78 % |
| CER en tailandes | 5,93 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. El WER en tailandes (77,78 %) es llamativamente alto en comparacion con el CER (5,93 %), lo que sugiere problemas de segmentacion de palabras o de normalizacion en la evaluacion de ese idioma, aunque la model card no lo explica.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para la Apple Neural Engine y memoria unificada de Apple Silicon.
- GPU recomendadas: no aplica para GPU NVIDIA; requiere un dispositivo Apple con Neural Engine (iPhone, iPad o Mac con chip Apple Silicon).
- Cabe en consumer GPU: no es el formato objetivo; el modelo CoreML no esta pensado para GPUs de escritorio.
- Opciones de despliegue: CoreML mediante `coremltools.models.CompiledMLModel` con `compute_units=ct.ComputeUnit.ALL`; carga de `decoder_joint.safetensors` en paralelo.
- Latencia y throughput estimados: RTFx de 28,7 y tiempo de carga de 4,87 s segun la model card; no se detalla el hardware exacto de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Pathumma ASR RNNT 0.6B CoreML (este) | 0,6B | Tailandes, ingles | CoreML + safetensors | no disponible | WER global 16,39 %, RTFx 28,7 |
| nectec/Pathumma-asr-rnnt-0.6b (upstream) | 0,6B | Tailandes, ingles | safetensors (PyTorch) | no disponible | no disponible en la informacion |
| Whisper (OpenAI) | 0,039B a 1,55B | Multilingue (incluye tailandes e ingles) | safetensors, GGUF, CoreML | MIT (segun versiones) | no disponible en la informacion |

No se dispone de datos suficientes para comparar el rendimiento del modelo con alternativas como Whisper o modelos ASR especificos para tailandes. La comparativa se limita a parametros, idiomas y formato.

## Limitaciones y advertencias

- El WER en tailandes es muy alto (77,78 %), por lo que la calidad en ese idioma no es fiable para produccion sin evaluacion adicional.
- No se especifica licencia; no se puede asumir uso comercial libre sin consultar al autor del modelo original (NECTEC) y al autor de la conversion.
- La informacion sobre el entrenamiento (datos, tokens, ajuste) no esta disponible, lo que impide evaluar sesgos y cobertura.
- El modelo esta atado al ecosistema CoreML y Apple Neural Engine; no es portable a otros entornos sin reconversion.
- No se documentan capacidades de puntuacion, diarizacion ni normalizacion de texto, lo que puede afectar a su uso en pipelines de transcripcion completos.
- La model card menciona un endpoint local (`HF_ENDPOINT=http://127.0.0.1:8080`) para descarga, lo que sugiere que la publicacion puede estar pensada para un entorno de pruebas interno y no para distribucion general.
- Riesgo de alucinacion en audio ruidoso o con acentos no representados en el conjunto de entrenamiento; no se aportan datos al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/pathumma-asr-rnnt-0.6b-coreml-mixed_4_8
- Modelo upstream: https://huggingface.co/nectec/Pathumma-asr-rnnt-0.6b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
