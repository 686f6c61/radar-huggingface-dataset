# keinan21/next-laya

## Resumen

Next-Laya (checkpoint "arm 2") es un modelo de investigacion de 143,72 millones de parametros orientado a toma de decisiones, desarrollado por el usuario keinan21 como un proyecto independiente que explora una variante mas ligera del estilo de Laya. Combina un encoder `RikkaBotan/NexteraBERTv2-base` (128,75 M de parametros, hidden 768, 20 capas, vocabulario de 50.368 tokens) con una cabeza de decision Laya de 2 capas (14,97 M de parametros), y se entrena sobre el corpus en ingles de `jgeuter/DecisionBank`.

El modelo resuelve tareas de seleccion entre opciones mediante clasificacion con objetivos suaves (soft cross-entropy) sobre representaciones de secuencia en formato Laya. Su relevancia radica en que reduce el coste computacional frente al donante Laya (~321,9 M) manteniendo la misma arquitectura de cabeza de decision, con un entrenamiento completo sobre 213.777 filas del pool de entrenamiento en ingles de DecisionBank (2 epocas, longitud maxima 512).

Se publica como checkpoint de investigacion para transparencia, sin declaracion de estado del arte y con la licencia en estado no resuelto (corpus DecisionBank de licencias mixtas, con fuentes no comerciales y de licencia desconocida). En el momento de la ficha tiene 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder NexteraBERTv2-base (hidden 768, 20 capas) + cabeza de decision Laya de 2 capas; layout secuencial de opciones |
| Parametros totales | 143.719.641 (143,72 M): 128.750.294 encoder + 14.969.347 cabeza |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | MAX_LEN=512 para la secuencia; HEAD_MAX_LEN=256 para la cabeza de decision |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (entrenado exclusivamente con el filtro en ingles de DecisionBank); no disponible lista formal por idioma |
| Licencia | decisionbank-mixed-research-only (license: other; enlace: https://huggingface.co/datasets/jgeuter/DecisionBank) |
| Formato de pesos | Safetensors (`model.safetensors`, 287.471.824 bytes) con codigo remoto y tokenizer propia (vocabulario 50.368) |

## Arquitectura y entrenamiento

El modelo parte de un encoder `RikkaBotan/NexteraBERTv2-base` fijado en el commit `4c7e93dfc8480cfd9e1d91e8070866242ea0da9c`, al que se acopla una cabeza de decision Laya de 2 capas con slot para estado y opciones en disposicion secuencial. Se trata de un fine-tune completo (encoder y cabeza) con objetivo de soft cross-entropy frente a los targets de DecisionBank. Los hiperparametros registrados son: 213.777 filas de entrenamiento, 2 epocas, semilla `20261224`, AdamW con weight decay 0.01, schedule cosenoidal con LR minimo 1e-6, gradient clipping 1.0, autocast fp16, batch efectivo 64 (micro 8 por GPU, 2 GPUs, acumulacion 4), learning rate 2,5e-5 para el encoder y 1e-4 para la cabeza, ejecutado en 2x T4 con DDP.

Los datos provienen de `jgeuter/DecisionBank` en el commit `fbeee67758966fe78bfb008b28fc771924c0bc71`, subconjunto `DecisionBank-260k`. El filtro en ingles (`language == "en"` o `language is None` con `family != "j11_multilingual"`) deja 250.797 filas, divididas a nivel de familia en train 213.777 / dev 15.621 / test 21.399 (83 familias no vistas en train). La unica diferencia frente a la arm 1 fue ampliar el set de entrenamiento de 24.000 a 213.777 filas; modelo, optimizador, LR, semilla, longitudes, batch y evaluacion se mantuvieron identicos. El paquete `rl_agent_config.json` incluye valores de temperatura ajustados sobre el split de dev (`temperature` por tipo de pregunta y `temperature_by_options`) como salidas calibradas secundarias, no validadas para dominios nuevos.

## Capacidades

- Seleccion entre opciones y toma de decisiones estructurada mediante probabilidades sobre las opciones renderizadas en el formato de secuencia de Laya.
- Clasificacion con objetivos suaves (distribuciones de probabilidad sobre opciones) procedente de DecisionBank.
- Representaciones contextuales de encoder para secuencias de hasta 512 tokens (BERT bidireccional).
- Codificacion de contexto de estado restrictivo (HEAD_MAX_LEN=256) con la cabeza de decision.
- Salida calibrable mediante temperature scaling ajustado en dev (por tipo de pregunta y por numero de opciones).
- No dispone de generacion de texto autoregresiva, tool calling, razonamiento multi-paso ni capacidades de vision o audio segun la informacion disponible.

## Casos de uso

- Evaluacion academicia de arquitecturas de decision: permite comparar un encoder mas pequeno (128,75 M) con la misma cabeza Laya frente al donante de ~321,9 M en el benchmark DecisionBank, usando el protocolo de familia no vista.
- Investigacion sobre calibracion: el checkpoint expone temperaturas por tipo de pregunta y por numero de opciones, lo que facilita estudiar ECE y Brier en un split de dev etiquetado de 15.621 filas.
- Politica de seleccion en entornos controlados: dadas multiples opciones etiquetadas y un estado, el modelo devuelve distribucion de probabilidad util para un sistema de puntuacion o ranking.
- Baseline para experimentos de transferencia a dominios de decision: sirve como punto de partida reproducible (semilla y configuracion documentadas) para comparar fine-tunes con datos propios.
- Analisis de escalado de datos: la comparacion arm 1 (24.000 filas) frente a arm 2 (213.777 filas) con todo lo demas identico permite aislar el efecto del volumen de datos en entrenamiento.
- Docencia y replicacion: el repo adjunto contiene codigo de carga (`load_laya_checkpoint`), configuracion completa y documentacion de protocolo de evaluacion, lo que permite reproducir el pipeline en GPU modesta (T4).
- Agente de decision controlado por reglas: integrado en un pipeline que renderiza candidatos a formato Laya y aplica un umbral sobre la probabilidad calibrada para desencadenar acciones en entornos de simulacion, solo en investigacion.

## Benchmarks y rendimiento

La model card incluye resultados parciales del split de dev en DecisionBank (familia no vista). Los valores completos de arm 2 estan truncados en la informacion disponible, por lo que solo se reproducen los datos completos publicados.

| Split | Etapa | n | Loss | Accuracy | ECE | Brier |
|---|---|---:|---:|---:|---:|---:|
| dev | before (cabeza aleatoria, diagnostico) | 15.621 | 1,1040 | 0,3625 | 0,0261 | 0,5145 |
| dev | arm 2 raw | 15.621 | no disponible (truncado) | no disponible (truncado) | no disponible (truncado) | no disponible (truncado) |

No se han publicado en la informacion disponible resultados completos de arm 2 en dev ni test, ni comparaciones cuantitativas frente al donante Laya. El autor declara explicitamente que no se sostiene ninguna afirmacion de estado del arte o superioridad universal frente a Laya.

## Requisitos de hardware

- El checkpoint de entrenamiento se ejecuto en 2x NVIDIA T4 con DDP, micro batch 8 y autocast fp16, lo que indica que la inferencia cabe con holgura en GPU consumer.
- VRAM estimada para inferencia en fp32: en torno a 600 MB de pesos (143,72 M x 4 bytes) mas activaciones para secuencias de 512 tokens; en fp16 aproximadamente 290 MB de pesos. No hay medidas publicadas de pico de memoria.
- GPU recomendadas: T4 (referencia del proyecto), RTX 3090, RTX 4090 o superiores; tambien CPU para lotes pequenos, ya que el tamano es reducido.
- Opciones de despliegue: no compatible con `AutoModelForSequenceClassification`; requiere el paquete `laya` (version 0.7.0 en los runs registrados) y `trust_remote_code=True` para el encoder NexteraBERTv2. En T4, el loader de referencia desactiva la ruta FlexAttention/Triton (`HAS_FLEX_ATTENTION=False`, fallback SDPA) y usa `attn_implementation="eager"`.
- No se han publicado medidas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Next-Laya arm 2 | 143,72 M | 512 (seq) / 256 (cabeza) | Toma de decisiones en estilo Laya, entrenado en DecisionBank EN | decisionbank-mixed-research-only | Hugging Face (`keinan21/next-laya`) |
| Laya (donante) | ~321,9 M | no disponible | Toma de decisiones estilo Laya | no disponible | no disponible |
| NexteraBERTv2-base (encoder base) | 128,75 M | no disponible | Encoder de proposito general | no disponible | Hugging Face (`RikkaBotan/NexteraBERTv2-base`) |

No se dispone de datos cuantitativos comparados entre Next-Laya y el donante Laya en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia sin resolver: el corpus DecisionBank mezcla fuentes no comerciales y de licencia desconocida; el autor etiqueta el checkpoint como research-only y no recomienda uso comercial.
- No se ha validado en dominios distintos de DecisionBank; las temperaturas calibradas en dev no deben tratarse como validas fuera de ese dominio.
- Requiere codigo remoto (`trust_remote_code=True`) y el paquete externo `laya`; no es un checkpoint estandar de `transformers`, lo que aumenta la superficie de riesgo en produccion.
- El encoder en T4 necesita desactivar FlexAttention/Triton y usar atencion eager, con posible impacto en rendimiento no medido.
- Solo ingles: el entrenamiento filtro por idioma en ingles; el comportamiento en otros idiomas no esta documentado.
- No hay resultados publicados completos de arm 2 en dev ni test, ni evaluacion comparativa frente a Laya; el autor rechaza explicitamente cualquier afirmacion de estado del arte.
- El checkpoint procede de un proyecto independiente con 0 descargas y 0 likes, sin pipeline declarado en el Hub; la reproducibilidad depende del repo del proyecto y de las versiones de `laya` y del codigo remoto.
- Sesgos conocidos: no se han documentado, aunque el modelo hereda los sesgos del encoder NexteraBERTv2-base y del corpus DecisionBank en ingles.
- Riesgo de alucinacion: al ser un modelo discriminativo de seleccion sobre opciones explicitas, el riesgo principal es de calibracion (sobreconfianza en opciones plausibles) mas que de generacion libre.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/keinan21/next-laya
- Dataset DecisionBank (enlace de licencia indicado por el autor): https://huggingface.co/datasets/jgeuter/DecisionBank
- Encoder base NexteraBERTv2-base: https://huggingface.co/RikkaBotan/NexteraBERTv2-base (commit `4c7e93dfc8480cfd9e1d91e8070866242ea0da9c`)
- Paquete `laya` (instalacion via `pip install laya`, version de referencia 0.7.0): no disponible URL en la informacion proporcionada
