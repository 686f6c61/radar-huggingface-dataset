# anujs/role-gen-qwen3-0.6b-offer

## Resumen

role-gen-qwen3-0.6b-offer es un ajuste fino completo del modelo Qwen/Qwen3-0.6B (revision c1899de) desarrollado por el usuario anujs como baseline de investigacion. Su tarea es la extraccion de un unico campo descrito en lenguaje natural a partir de una carta de oferta laboral, devolviendo el valor junto con una cita textual o la palabra `null` cuando el campo no aparece. Forma parte de un estudio comparativo frente a un verificador cross-encoder de 142M parametros (role-verifier-offer-small), con el objetivo de medir si el ajuste fino por si solo confiere a un modelo pequeno la selectividad del diseno cross-encoder.

El modelo tiene 596 millones de parametros, se distribuye en formato safetensors con licencia Apache 2.0 y solo soporta ingles. Se entreno sobre 12.480 ejemplos derivados de 960 cartas de oferta sinteticas (generador G1, 13 campos), con descripciones de campo disjuntas de las siete usadas en evaluacion. No es un modelo de proposito general: es una pieza de investigacion para estudiar abstención y extraccion selectiva en documentos cortos.

Su relevancia actual es metodologica: los resultados publicados muestran que en el estilo de entrenamiento supera al verificador en todas las metricas (F1 de 0,972 frente a 0,905), pero en cartas de estilo distinto la recall cae a 0,179 frente a 0,388 del verificador, con abstención real (no fallo de parseo). Es, por tanto, un ejemplo documentado de sobreajuste al estilo y de la diferencia entre calibracion en distribucion y generalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino completo |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,4 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo del transformer decoder-only Qwen3-0.6B. La entrada sigue una plantilla fija con el documento, una descripcion del campo en lenguaje natural y la etiqueta `Answer:`. La salida es una sola linea con el formato `valor ||| cita corta` o `null`. La puntuacion de confianza se obtiene como 1 menos la probabilidad del token `null` en la primera posicion de respuesta. El pipeline de referencia localiza el span del valor en la carta usando la cita (funcion `llm_baseline.locate()` en nlu-regex).

El entrenamiento uso 12.480 ejemplos, uno por par (carta, campo), extraidos de 960 cartas sinteticas generadas por G1 con 13 campos. Cada ejemplo emplea una descripcion de campo aleatoria de entrenamiento, disjunta de las siete descripciones de evaluacion. La perdida se calcula solo sobre los tokens de respuesta. Configuracion: 1 epoca, learning rate 2e-5 con decaimiento lineal y 50 pasos de warm-up, batch 4 con acumulacion de gradiente 2, semilla 0, pesos fp32 con autocast bf16. El entrenamiento se ejecuto en un Apple M5 Pro (MPS) durante 6.340 segundos. El codigo esta en `next_v2/experiment/gen_baseline.py` del repositorio nlu-regex. No se documenta RLHF ni DPO.

## Capacidades

- Extraccion de un campo descrito en lenguaje natural a partir de una carta de oferta, con devolucion del valor y una cita textual de soporte.
- Abstención explicita: devuelve `null` cuando el campo no esta presente, con puntuacion de confianza basada en la probabilidad del token `null`.
- Generacion de texto condicionada por plantilla estricta (documento, campo, respuesta), con salida de una sola linea parseable.
- Puntuacion calibrable mediante umbral sobre la probabilidad del primer token de respuesta.
- Capacidad multilingue: limitada a ingles.
- No documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- No documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Baseline de investigacion en extraccion de informacion: sirve como referencia generativa para comparar con verificadores cross-encoder en tareas de extraccion selectiva con abstención, usando las mismas cartas y descripciones de campo.
- Estudio de calibracion y abstención: permite analizar como la probabilidad del token `null` se correlaciona con la presencia real del campo, y por que un umbral calibrado en distribucion (0,999) degrada el rendimiento fuera de ella.
- Evaluacion de robustez al estilo: util para medir la caida de recall (de 0,963 a 0,179) al cambiar el estilo de redaccion de las cartas, como caso documentado de sobreajuste.
- Prototipado de pipelines de extraccion en documentos cortos: con cartas de oferta del mismo estilo sintetico que el entrenamiento, el modelo devuelve valor y cita localizable, lo que facilita el parseo y la verificacion posterior.
- Generacion de datos etiquetados para entrenar verificadores: sus salidas con cita pueden usarse como fuente de pares (documento, span) en el estilo de entrenamiento, siempre con revision humana.
- Analisis de errores de localizacion: la model card reporta 319 de 8.736 respuestas de calibracion no localizables en la carta, lo que permite estudiar fallos de cita y su impacto en la metrica final.
- Docencia y reproduccion experimental: el codigo, el dataset (anujs/role-contrast-offer-letters) y el informe permiten reproducir el experimento completo en hardware de consumo.

## Benchmarks y rendimiento

Resultados medidos localmente por el autor. Intervalos de confianza del 95 % por bootstrap sobre familias de cartas o documentos.

Test sintetico (generador G2, distinto del de entrenamiento; recall sobre las siete descripciones de evaluacion):

| Sistema | Recall | Peor de 7 descripciones | Falsos positivos en campos ausentes | F1 | Pares de intercambio correctos |
|---|---|---|---|---|---|
| Este modelo, tal cual | 0,963 [0,95; 0,97] | 0,948 | 0,013 [0,00; 0,03] | 0,972 [0,96; 0,98] | 751/896 |
| Este modelo, umbral calibrado 0,999 | 0,894 | 0,858 | 0,002 | 0,940 | 546/896 |
| Verificador de 142M (candidatos tipados, t=0,97) | 0,862 | 0,781 | 0,080 | 0,905 | 563/896 |
| qwen3.5:9b, extraccion de carta completa, sin ajuste fino | 0,960 | 0,937 | 0,185 | 0,953 | 817/896 |

Cartas de desarrollo (estilo de redaccion distinto, descripcion d1):

| Sistema | Recall | Falsos positivos en campos ausentes | F1 |
|---|---|---|---|
| Este modelo, tal cual | 0,179 [0,11; 0,25] | 0,003 | 0,225 |
| Este modelo, umbral calibrado 0,999 | 0,079 | 0,000 | 0,147 |
| Verificador de 142M | 0,388 | 0,010 | 0,451 |
| qwen3.5:9b, extraccion de carta completa | 0,600 | 0,027 | 0,575 |

La baja recall en desarrollo corresponde a abstención real: responde `null` en 63 de 70 consultas de empleador y 37 de 80 consultas de agencia, con puntuaciones del primer token en torno a 0,001. No es un fallo de parseo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en bf16 (596M parametros) mas overhead de activaciones y cache KV; el repo ocupa 2,4 GB en safetensors.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para bf16; A100, H100, RTX 4090, RTX 3090, RTX 4060 Ti y similares son sobradamente suficientes. Tambien cabe en CPU y en Apple Silicon (MPS), que es donde se entreno.
- Cabe en GPU de consumo: si, en practicamente todas las GPU discretas modernas y en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoTokenizer` y `AutoModelForCausalLM`), vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF (no publicados). El ejemplo oficial usa `dtype=torch.bfloat16` y generacion determinista (`do_sample=False`, `max_new_tokens=48`).
- Latencia y throughput: no disponibles de forma agregada. El autor reporta 6.340 s de entrenamiento en un Apple M5 Pro con MPS; no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Recall (sintetico / dev) | F1 (sintetico / dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| role-gen-qwen3-0.6b-offer | 596M | no disponible | Generativo ajustado, extraccion + abstención | 0,963 / 0,179 | 0,972 / 0,225 | Apache 2.0 | Hugging Face (anujs) |
| role-verifier-offer-small | 142M | no disponible | Cross-encoder verificador con candidatos tipados | 0,862 / 0,388 | 0,905 / 0,451 | no disponible | Hugging Face (anujs) |
| qwen3.5:9b (sin ajuste fino) | 9B (aproximado) | no disponible | Extraccion de carta completa, zero-shot | 0,960 / 0,600 | 0,953 / 0,575 | no disponible | Modelo base de terceros |

El modelo gana en distribucion pero pierde fuera de ella frente a ambos alternativas. El verificador de 142M es mas selectivo en estilo nuevo y el modelo de 9B generaliza mejor a costa de mas falsos positivos en campos ausentes.

## Limitaciones y advertencias

- Un solo experimento: una semilla, un tamano (0,6B) y solo cartas de oferta. No se probo en CUAD ni FCC, cuyos documentos son entre 10 y 30 veces mas largos que las cartas de entrenamiento.
- Entrenamiento exclusivamente con datos sinteticos: en un estilo de redaccion nuevo el modelo responde mayoritariamente `null`, por lo que debe tratarse como baseline en distribucion, no como extractor desplegable.
- Sobreajuste al estilo: la recall cae de 0,963 a 0,179 al cambiar el estilo de las cartas, con F1 de 0,225.
- Calibracion enganosa: el conjunto de calibracion esta en el estilo de entrenamiento y es casi perfecto, por lo que la regla de umbral elige 0,999 y perjudica en ambos conjuntos. Se recomienda usar las respuestas tal cual.
- Respuestas no localizables: en calibracion, 319 de 8.736 respuestas no pudieron localizarse en la carta y cuentan como erroneas cuando se aceptan.
- Solo ingles: no hay soporte documentado de otros idiomas.
- Riesgo de alucinacion de citas: la cita de soporte puede no corresponder a un span real del documento, lo que rompe el parseo aguas abajo.
- Sesgos: no documentados por el autor; al entrenarse con cartas sinteticas, puede heredar sesgos del generador G1 en nombres, empresas y roles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B tiene sus propios terminos que deben verificarse; el autor no documenta restricciones adicionales.
- No apto para produccion sin validacion en el dominio objetivo y sin un conjunto de calibracion representativo del estilo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anujs/role-gen-qwen3-0.6b-offer
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Verificador comparado: https://huggingface.co/anujs/role-verifier-offer-small
- Dataset de entrenamiento: https://huggingface.co/datasets/anujs/role-contrast-offer-letters
- Repositorio de codigo: https://github.com/asadani/nlu-regex
- Informe completo (seccion "Fine-tuned generative baseline"): https://github.com/asadani/nlu-regex/blob/master/next_v2/experiment/REPORT.md
- Benchmark: https://github.com/asadani/role-contrast-bench
