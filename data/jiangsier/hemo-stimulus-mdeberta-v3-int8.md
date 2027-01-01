# jiangsier/hemo-stimulus-mdeberta-v3-int8

## Resumen

`hemo-stimulus-mdeberta-v3-int8` es un codificador de estímulos emocionales homeostáticos bilingüe (chino e inglés) desarrollado por el usuario `jiangsier` como parte del proyecto de código abierto `freechat-homeostatic-emotion`. Partiendo de `microsoft/mdeberta-v3-base` con una LoRA fusionada y una cabeza de clasificación propia, el modelo transforma un turno de conversación del usuario —junto con el turno previo del asistente y el tiempo transcurrido— en seis impulsos hormonales artificiales, seis probabilidades de activación por dimensión y cinco probabilidades de señal interpersonal (cordialidad, disculpa, fricción, desinterés y sarcasmo).

Su relevancia práctica está en la eficiencia de despliegue: se distribuye como un único artefacto ONNX con cuantización dinámica per-channel `QInt8` de 322,8 MB, ejecutable íntegramente en CPU con `onnxruntime` y sin dependencia de PyTorch en inferencia. El autor reporta una latencia mediana de 9,04 ms (p95 de 18,71 ms) con 4 hilos en CPU Apple Silicon y una ventana máxima de 192 tokens.

Está pensado para sistemas de compañía conversacional y agentes afectivos que necesitan modular su respuesta según el estado emocional del interlocutor sin enviar datos a servicios en la nube. Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, publicado el 1 de enero de 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder `microsoft/mdeberta-v3-base` con LoRA fusionada (r=16, alpha=32) y cabeza v2 Zero-Inflated Hurdle de tres salidas |
| Parametros totales | no disponible (el paquete ONNX ocupa 322,8 MB; 338,4 MB con tokenizer y metadatos) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 192 tokens |
| Tipos de cuantizacion | ONNX dynamic per-channel `QInt8`; cabezas de salida y embeddings de posición relativa en FP32 |
| Idiomas soportados | Chino (`zh`), inglés (`en`) y diálogo con cambio de código `zh-en` |
| Licencia | Apache-2.0 (según la model card, para investigación no comercial y proyecto de código abierto) |
| Formato de pesos | ONNX (`model_int8.onnx`), librería `onnxruntime` |

## Arquitectura y entrenamiento

La arquitectura parte de `mdeberta-v3-base` y añade tres cabezas coordinadas sobre la representación del encoder con mean-pooling y normalización L2, concatenada con `log1p(hours_since_last_turn)`. La cabeza de compuerta (`gate_prob`, 6 dimensiones) estima la probabilidad de activación de cada dimensión hormonal; la cabeza de magnitud condicional (`reg_out`, 6 dimensiones) predice la intensidad condicional `E[delta_i | active]` con pérdida SmoothL1 ponderada por celdas activas (peso 1,0 en activas y 0,10 en celdas a cero); y la cabeza de señales (`cue_prob`, 5 dimensiones) es un clasificador multi-etiqueta con umbral calibrado en validación. El diseño responde a la distribución bimodal y fuertemente inflada en ceros de los turnos reales: entre el 52 % y el 82 % de las dimensiones hormonales son exactamente 0,0 en intercambios rutinarios, mientras que los turnos emocionalmente activos presentan amplitudes de 0,33 a 0,65. Una regresión única ingenua reduciría esas amplitudes hacia cero.

El entrenamiento se basa en destilación profesor-alumno desde un modelo de decisión calibrado de «System-1» sobre un conjunto de 19 999 turnos reales disjuntos de holdout (17 999 de entrenamiento y 2000 de validación). Las fuentes son exclusivamente corpus de diálogo humano real, sin diálogo sintético generado por LLM: `ESConv`, `EmpatheticDialogues`, `BAAI/RealTalk`, `BAAI/EmotionTalk`, `CPED` y `BAAI/CS-Dialogue`. No se redistribuyen datasets originales de terceros en el repositorio.

## Capacidades

- Regresión multi-dimensional de estímulo emocional: seis impulsos hormonales en el rango [-1, 1] (`dopamine_delta`, `cortisol_delta`, `oxytocin_delta`, `arousal_delta`, `attachment_gap_delta` y `self_worth_delta`).
- Distinción entre cambio emocional genuino y charla neutra mediante seis probabilidades de compuerta calibradas por dimensión.
- Clasificación multi-etiqueta de cinco señales interpersonales: `warm_positive_cue`, `apology_repair_cue`, `harsh_friction_cue`, `casual_brush_off` y `sarcasm_or_passive_aggression`.
- Conciencia temporal: incorpora el tiempo transcurrido desde el turno anterior mediante `log1p(hours_since_last_turn)`.
- Procesamiento bilingüe chino-inglés, incluido diálogo con cambio de código `zh-en`.
- Inferencia en CPU pura con `onnxruntime`, sin PyTorch en tiempo de ejecución.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento agente más allá de la codificación de un turno.

## Casos de uso

- Sistemas de compañía conversacional: el modelo traduce cada turno del usuario en deltas hormonales que alimentan una máquina de estados afectiva, de modo que el asistente puede modular tono y longitud de respuesta. La ventana de 192 tokens cubre turno actual, turno previo del asistente y tiempo transcurrido, que es exactamente el contexto que necesita la señal homeostática.
- Moderación emocional en tiempo real: con 9,04 ms de mediana en CPU, la señal `harsh_friction_cue` y `sarcasm_or_passive_aggression` puede usarse como disparador de reglas de escalado en un chat, sin añadir latencia perceptible por el usuario ni coste de GPU.
- Detección de reparación en atención al cliente: la señal `apology_repair_cue` y los deltas de cortisol permiten detectar si una disculpa calmó la conversación o si el cliente sigue en fricción, útil en enrutado a agentes humanos.
- Investigación en computación afectiva reproducible: al distribuirse como un único ONNX INT8 de 322,8 MB con umbrales calibrados en `meta.json`, sirve como línea base determinista y barata para experimentos sobre emoción en diálogo, reproducible en portátiles.
- Despliegue en entornos sin GPU: el modelo cabe en un contenedor de CPU en producción; junto con las métricas de p50/p95, el dimensionado de recursos es directo a partir de hilos asignados.
- Procesamiento por lotes de diálogos históricos en chino e inglés: la inferencia puramente CPU y el tamaño reducido permiten anotar miles de turnos de registros de conversación para análisis retrospectivo de dinámica emocional.
- Generación de señales para agentes multi-paso: los seis impulsos pueden actuar como estado persistente que otros módulos (un planificador, un selector de persona) consumen para decidir la siguiente acción.

## Benchmarks y rendimiento

El autor publica resultados sobre un conjunto de test bilingüe estrictamente no visto de 200 muestras, con todos los candidatos evaluados como bundles INT8 ONNX finales:

| Candidato | Tamano | CPU p50 / p95 | MAE global ↓ | MAE activo ↓ | Pearson medio ↑ | Cue F1 ↑ | Silencio neutro RealTalk ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `mDeBERTa-v3-base v2 (INT8 ONNX)` (esta versión) | 322,8 MB | 9,04 / 18,71 ms | 0,0924 | 0,1670 | 0,6645 | 0,6475 | 75,0 % |
| `mmBERT-small v2 (INT8 ONNX)` | 135,5 MB | 5,21 / 11,27 ms | 0,0830 | 0,1637 | 0,6604 | 0,6471 | 66,7 % |
| `e5-small v2 (INT8 ONNX)` | 113,0 MB | 2,77 / 6,01 ms | 0,0877 | 0,1650 | 0,6675 | 0,6797 | 66,7 % |

Evaluación ciega con tres jueces LLM independientes (`qwen4-max`, `deepseek-v4.1-flash`, `kimi-k3.1-pro`) sobre 100 muestras, con orden A/B aleatorizado y criterio de mayoría:

| Modelo (bundle INT8 ONNX) | Tasa de puntuación ajustada ↑ | Victorias : Derotas : Empates | Tasa de victoria o empate ↑ |
|---|---:|---:|---:|
| `mDeBERTa-v3-base v2 (INT8 ONNX)` (esta versión) | 47,5 % | 31 : 36 : 33 | 64,0 % |
| `mmBERT-small v2 (INT8 ONNX)` | 41,5 % | 24 : 41 : 35 | 59,0 % |
| `e5-small v2 (INT8 ONNX)` | 40,0 % | 25 : 45 : 30 | 55,0 % |

Tasa de puntuación ajustada de este modelo por corpus frente al profesor en la nube: `baai_cs_dialogue` (zh-en) 55,0 % (80 % victoria o empate), `esconv` 52,3 % (68 %), `baai_realtalk_cn` 50,0 % (91 %), `cped` 47,2 % (56 %), `empathetic_dialogues` 45,5 % (55 %) y `baai_emotiontalk` 38,2 % (53 %).

## Requisitos de hardware

- Inferencia exclusivamente en CPU: el paquete ONNX INT8 de 322,8 MB cabe en RAM convencional; no se requieren GPU ni VRAM dedicada.
- Latencia reportada por el autor: 9,04 ms de mediana y 18,71 ms en p95 con 4 hilos en CPU Apple Silicon.
- GPU: no disponible; el autor no publica mediciones con GPU ni versiones FP16/FP32 del artefacto.
- No procede hablar de GPU de consumo como RTX 4090 o A100 para este artefacto: está cuantizado y empaquetado específicamente para CPU, y su ejecución en GPU no está documentada.
- Opciones de despliegue: `onnxruntime` (librería declarada) con el tokenizer de `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un clasificador encoder-only.
- El repositorio ocupa 0,4 GB en total, coherente con el bundle de 338,4 MB más archivos auxiliares.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MAE global ↓ | Pearson medio ↑ | Cue F1 ↑ | Licencia | Tamano del bundle |
|---|---|---:|---:|---:|---:|---|---:|
| `hemo-stimulus-mdeberta-v3-int8` | no disponible (base mdeberta-v3-base, ~278 M) | 192 tokens | 0,0924 | 0,6645 | 0,6475 | Apache-2.0 | 322,8 MB |
| `mmBERT-small v2 (INT8 ONNX)` | no disponible | no disponible | 0,0830 | 0,6604 | 0,6471 | no disponible | 135,5 MB |
| `e5-small v2 (INT8 ONNX)` | no disponible | no disponible | 0,0877 | 0,6675 | 0,6797 | no disponible | 113,0 MB |

Frente a `microsoft/mdeberta-v3-base` (modelo base declarado), este release añade LoRA, cabezas específicas de emoción homeostática y cuantización a INT8 a cambio de recortar la ventana a 192 tokens. La ventaja de esta versión sobre las alternativas pequeñas de la misma tarea es el silencio neutro (75,0 % frente a 66,7 %) y la tasa de victoria o empate frente al profesor (64,0 %), a costa de un tamaño y una latencia entre dos y tres veces mayores. No se dispone de datos comparativos con otros clasificadores emocionales públicos fuera de la evaluación del propio autor.

## Limitaciones y advertencias

- Ventana de contexto muy corta (192 tokens): no admite conversaciones largas ni historial extenso; solo el turno actual, el previo del asistente y el tiempo transcurrido.
- Sesgos: entrenado únicamente con seis corpus reales en chino e inglés; su comportamiento fuera de esos dominios (otros idiomas, voz transcrita, jerga profesional) no está evaluado.
- Riesgo de alucinación: no aplica como generador de texto, pero sí existe riesgo de falsos positivos o negativos en las probabilidades de compuerta y de señal; el artículo reporta un peor resultado en `baai_emotiontalk` (38,2 % de tasa ajustada), lo que sugiere degradación en emoción hablada.
- Umbrales calibrados en validación (`gate_thresholds` y `cue_threshold` en `meta.json`): usarlos fuera de distribución sin recalibrar puede desactivar en exceso las dimensiones activas o disparar señales en conversación neutra.
- Ambigüedad de licencia: el campo es Apache-2.0, pero la model card añade el matiz «non-commercial research / open-source project»; conviene verificar con el autor antes de un uso comercial en producción.
- Calidad de la cuantización per-channel INT8: el autor conserva cabezas y embeddings de posición relativa en FP32, pero no publica una comparación frente al modelo FP32 equivalente, por lo que la pérdida por cuantización no está cuantificada.
- Es un modelo de nicho sin tracción verificada: cero descargas y cero likes en el momento de la consulta, y parte dependiente de repositorios externos del proyecto `freechat-homeostatic-emotion`.
- El resultado de la evaluación con jueces LLM depende de la selección de esos tres jueces concretos; no es una evaluación humana independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jiangsier/hemo-stimulus-mdeberta-v3-int8
- Proyecto `freechat-homeostatic-emotion`: https://github.com/freechat-fun/freechat-homeostatic-emotion
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- No se han encontrado otros enlaces (paper, blog o demo) en la información disponible.
