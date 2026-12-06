# jojonki/Haas-ja-v1.0-jojonki-onnx-quantized

## Resumen

Haas-ja-v1.0-jojonki-onnx-quantized es una adaptacion al hablante de un modelo de reconocimiento automatico del habla (ASR) en japones, derivado de `third-intelligence/Haas-ja-v1.0`. Lo publica el desarrollador jojonki y esta afinado especificamente para su propia voz, en particular para dictado susurrado o de bajo volumen capturado con un microfono Ulanzi AU05 VibeKey. El modelo base es un sistema NeMo de tipo transducer con encoder FastConformer de 24 capas (615,8 millones de parametros), una red de prediccion KDA y una red conjunta TDT.

El resultado se distribuye como conversion a `sherpa-onnx` con cuantizacion mixta: convoluciones puntuales a int8 dinamico, matrices a 4 bits simetricas y decoder/joiner en FP32. El paquete ocupa aproximadamente 459 MB y esta pensado para inferencia en CPU. Su interes practico es demostrar una receta reproducible de adaptacion de hablante con pocos datos (81,6 minutos, 1.048 enunciados) sobre un ASR japones ya existente, sin reentrenar el modelo completo.

Es importante subrayar que no es un modelo de proposito general: la propia model card advierte que las mejoras solo estan garantizadas para el hablante `jojonki` y su microfono. Para uso generico en japones, el autor recomienda el modelo base original o la conversion de `oboroge0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (24 capas) + red de prediccion KDA + red conjunta TDT (transducer NeMo) |
| Parametros totales | 615,8 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ASR offline por enunciado; sin ventana declarada) |
| Tipos de cuantizacion | Conv puntual a int8 dinamico; MatMul a 4 bits simetrica (`MatMulNBits`, block_size=32, accuracy_level=4); decoder y joiner en FP32; convoluciones depthwise en FP32 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.quantized.onnx`, `decoder.onnx`, `joiner.onnx`, `tokens.txt`) para sherpa-onnx |

## Arquitectura y entrenamiento

El modelo base es un transducer NeMo con encoder FastConformer de 24 capas, red de prediccion KDA y red conjunta TDT. El ajuste fino es exclusivamente acustico y parcial: solo se entrenan las 12 capas superiores del encoder (12 a 23), mientras quedan congeladas las 12 inferiores, la red de prediccion KDA, la red conjunta TDT y las 24 estadisticas de BatchNorm (verificadas invariantes). La optimizacion usa AdamW con `lr=1.2e-5`, decaimiento coseno, 8% de warmup, `weight_decay=1e-3`, batch efectivo 16 y 8 epocas.

Los datos suman 81,6 minutos y 1.048 enunciados: 216 enunciados reales de voz susurrada con VibeKey (11,4 min) aumentados con perturbacion de velocidad (0,93x y 1,07x) y ganancia/ruido leve hasta 648 enunciados (34,3 min), mas 400 enunciados limpios de un podcast japones de NLP (47,3 min) para evitar olvido catastrofico. Se aplico una alineacion estricta al vocabulario nativo (sin mayusculas A-Z, sin guiones, sin caracteres fuera de vocabulario) para evitar la inestabilidad del byte-fallback de SentencePiece. Tras el ajuste se aplico interpolacion de pesos WiSE-FT: `0.85 * w_finetuned + 0.15 * w_base` con estadisticas de BatchNorm fijas, lo que elimino regresiones menores de sobreajuste. La exportacion a ONNX sigue el esquema `nemo_transducer` de sherpa-onnx.

## Capacidades

- Reconocimiento automatico del habla en japones, offline, por enunciado.
- Dictado de voz susurrada o de bajo volumen en el microfono Ulanzi AU05 VibeKey para el hablante `jojonki`.
- Transcripcion de terminologia de ingenieria de software, comandos de agentes de IA y vocabulario de ML/NLP.
- Decodificacion greedy TDT en CPU con `sherpa-onnx`.
- Ejecucion multihilo (la evaluacion usa 6 hilos en CPU).
- No soporta tool calling, agentes, vision, audio generativo ni razonamiento multietapa: es un ASR puro.
- Capacidad multilingue limitada al japones.

## Casos de uso

- Dictado personal en japones: el escenario principal, con voz susurrada o baja frente al microfono VibeKey, donde el modelo reduce el CER hablado del 4,37% al 1,29% en el conjunto de hold-out.
- Dictado de comandos para agentes de IA: al estar afinado con vocabulario de comandos de agentes, es adecuado para transcribir instrucciones cortas a asistentes de codigo en japones.
- Transcripcion de terminos ML/NLP: util para dictar nombres de tecnicas, siglas y vocabulario tecnico que el modelo base tiende a deformar.
- Prototipado de interfaces de voz en CPU: sirve como referencia de despliegue ONNX cuantizado en `sherpa-onnx` para aplicaciones de escritorio sin GPU.
- Evaluacion de recetas de adaptacion de hablante: la model card documenta el pipeline completo (aumento de datos, ajuste parcial, WiSE-FT, cuantizacion), lo que lo convierte en un caso de estudio reproducible.
- Pruebas de latencia en hardware modesto: con latencias p50 de 73-107 ms y p95 de 144-167 ms en CPU, sirve para validar requisitos de tiempo real en dictado.

## Benchmarks y rendimiento

Evaluacion en CPU de Mac con sherpa-onnx v2.0.1, 6 hilos, decodificacion greedy TDT, frente al modelo base `oboroge0/Haas-ja-v1.0-onnx-quantized`.

Conjunto de hold-out no visto (30 enunciados, HO01-HO30):

| Modelo | CER estricto | CER lectura | rCER hablado | Exact Match | Perfect Hearing | Latencia p50 / p95 |
|---|---|---|---|---|---|---|
| Base | 6,84% | 3,80% | 4,37% | 12/30 (40,0%) | 15/30 (50,0%) | 109,5 / 140,1 ms |
| Haas-ja-v1.0-jojonki (WiSE-21) | 4,35% | 2,10% | 1,29% | 17/30 (56,7%) | 21/30 (70,0%) | 107,4 / 144,9 ms |

Conjunto de desarrollo (50 enunciados, VK01-VK50):

| Modelo | CER estricto | CER lectura | rCER hablado | Exact Match | Perfect Hearing | Latencia p50 / p95 |
|---|---|---|---|---|---|---|
| Base | 10,01% | 6,94% | 6,05% | 21/50 (42,0%) | 24/50 (48,0%) | 76,5 / 167,1 ms |
| Haas-ja-v1.0-jojonki (WiSE-21) | 8,51% | 6,69% | 1,63% | 32/50 (64,0%) | 40/50 (80,0%) | 73,1 / 166,5 ms |

El intervalo de confianza del 95% por bootstrap pareado para la reduccion de rCER hablado es `[+1,17, +5,54]` puntos, con cero regresiones. La metrica rCER hablado convierte hipotesis y referencia a hiragana con `pykakasi` para separar errores acusticos de diferencias de escritura ASCII/katakana.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para CPU. El paquete ONNX ocupa aproximadamente 459 MB en disco.
- GPU recomendadas: no disponibles ni necesarias para el caso de uso documentado; la evaluacion se hizo en CPU.
- Cabe en cualquier ordenador de consumo: la inferencia se ejecuta en CPU con 6 hilos.
- Despliegue: `sherpa-onnx` (Python u otros bindings), con `OfflineRecognizer.from_transducer`, `model_type="nemo_transducer"` y `provider="cpu"`.
- Latencia: p50 de 73-107 ms y p95 de 144-167 ms por enunciado en CPU, segun el conjunto evaluado.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (rCER hablado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haas-ja-v1.0-jojonki-onnx-quantized | 615,8 M (base) | no disponible | 1,29% hold-out / 1,63% dev | Apache 2.0 | ONNX en sherpa-onnx |
| oboroge0/Haas-ja-v1.0-onnx-quantized | 615,8 M (base) | no disponible | 4,37% hold-out / 6,05% dev | Apache 2.0 | ONNX en sherpa-onnx |
| third-intelligence/Haas-ja-v1.0 | 615,8 M | no disponible | no disponible | Apache 2.0 | pesos originales NeMo |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de otros ASR japoneses en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de hablante unico: solo esta optimizado para la voz de `jojonki` con el microfono Ulanzi AU05 VibeKey; no hay garantia de mejora para otros hablantes o entornos.
- No es un ASR japones de proposito general; para ese uso el autor recomienda el modelo base o la conversion de `oboroge0`.
- Vocabulario restringido: sin mayusculas A-Z ni guiones, lo que provoca diferencias de escritura en terminos como `1e-5` frente a `1eマイナス5`.
- Riesgo de sobreajuste al dominio de entrenamiento (comandos de agentes, vocabulario ML/NLP, podcast de NLP); el rendimiento fuera de ese dominio no esta medido.
- Datos de entrenamiento escasos (81,6 minutos), lo que limita la robustez ante ruido, acentos o canales distintos.
- Riesgo de alucinacion de texto en audio ambiguo, comun en transducers con decodificacion greedy.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantias implicitas; conviene validar el rendimiento en el dominio propio antes de produccion.
- Solo soporta japones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jojonki/Haas-ja-v1.0-jojonki-onnx-quantized
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Conversion ONNX de referencia: https://huggingface.co/oboroge0/Haas-ja-v1.0-onnx-quantized
