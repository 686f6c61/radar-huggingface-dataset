# AZERDSQ/G2-pico-base

## Resumen

G2-pico-base es un modelo de lenguaje causal decoder-only de 20 millones de parametros (19.995.210 exactamente), desarrollado por AZERDSQ como hermano pequeno del G2-nano-base de 60M. Se ha obtenido mediante destilacion de logits (logit distillation) a partir de ese modelo profesor, usando un unico NVIDIA Jetson Orin Nano con 8 GB de memoria unificada como hardware de entrenamiento.

El modelo emplea una arquitectura Transformer estilo Llama con atencion GQA (5 cabezas de consulta y 1 de clave/valor), codificacion posicional RoPE y FFN SwiGLU. Su ventana de contexto es de 2048 tokens y su vocabulario de 16.384 tokens (SentencePiece BPE). Es un checkpoint base para completado de texto, no un modelo conversacional: no incluye ajuste por instrucciones.

Su relevancia radica en que demuestra que es posible destilar un modelo de 60M a 20M con una perdida de rendimiento contenida (37,02% de media en siete tareas frente al 42,13% del profesor) usando hardware de consumo. Es un experimento de capacidad util para investigacion sobre destilacion, modelos diminutos en el borde y despliegue en dispositivos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 19.995.210 (~20M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card no detalla cuantizaciones publicadas) |
| Idiomas soportados | ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 10 |
| Tamano oculto (hidden size) | 320 |
| Atencion | GQA, 5 cabezas de consulta / 1 cabeza KV, head_dim 64 |
| Codificacion posicional | RoPE (theta=10000) |
| FFN | SwiGLU, hidden 1280 |
| Normalizacion | RMSNorm |
| Vocabulario | 16.384 (SentencePiece BPE) |
| Libreria | transformers (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only con arquitectura estilo Llama: 10 capas, tamano oculto de 320, atencion GQA con 5 cabezas de consulta y una sola cabeza de clave/valor (head_dim 64), RoPE con theta 10000, capas feed-forward SwiGLU con hidden de 1280 y normalizacion RMSNorm. El vocabulario tiene 16.384 entradas y comparte tokenizador con el G2-nano.

El entrenamiento se basa en destilacion de logits desde el G2-nano-base de 60M, con objetivo de destilacion sobre todo el vocabulario mediante prediccion causal del siguiente token. Los datos de entrenamiento son texto en ingles. Todo el proceso se ejecuto en un unico NVIDIA Jetson Orin Nano con 8 GB de memoria unificada. No se indica el numero de tokens de entrenamiento ni la composicion del dataset. Tampoco haya constancia de RLHF ni DPO; este checkpoint no tiene ajuste por instrucciones.

## Capacidades

- Generacion de texto y completado de secuencias en ingles (modelo base, no chat).
- Prediccion causal del siguiente token con ventana de 2048 tokens.
- Capacidad de razonamiento, codigo y matematicas: muy limitada por el tamano de 20M; no se han publicado resultados especificos en estas areas.
- Soporte de tool calling / function calling: no disponible en este checkpoint base.
- Soporte de agentes y razonamiento multi-paso: no disponible en este checkpoint base.
- Capacidades multilingues: no; entrenado y evaluado solo en ingles.
- Capacidad de thinking mode: no disponible.
- Vision y audio: no disponible.
- Inferencia por secuencia unica: no soporta inferencia por lotes con padding.

## Casos de uso

- Investigacion sobre destilacion de modelos: sirve como caso de estudio reproducible de destilacion de logits de un modelo de 60M a uno de 20M, util para medir la curva de perdida de capacidad por reduccion de parametros.
- Prototipado de tuberias de generacion en transformers: por su bajo coste de descarga y ejecucion, permite validar integraciones de `AutoModelForCausalLM` con `trust_remote_code=True` antes de pasar a modelos mayores.
- Experimentos academicos de modelos diminutos: valido para estudios sobre escalado, sobreajuste y comportamiento de modelos con capacidades factuales minimas en entornos controlados.
- Completado de texto en el borde: su tamano de 20M permite despliegue en dispositivos con memoria muy reducida (por ejemplo, placas embebidas tipo Jetson), siempre que no se requieran tasas factuales fiables.
- Evaluacion comparativa de decodificacion: util para probar estrategias anti-repeticion como DRY o `repetition_penalty` en un modelo donde los bucles de decodificacion voraz son frecuentes por su baja capacidad.
- Pruebas de cuantizacion y formato: su tamano hace que sea barato de convertir a GGUF y comparar la degradacion de calidad entre cuantizaciones, siempre que el usuario realice el proceso (la model card no publica cuantizaciones listas).
- Generacion de texto de bajo riesgo: tareas de relleno o continuacion de prompts en contextos donde no se toman decisiones criticas ni se requiere verificacion factual.

## Benchmarks y rendimiento

Evaluacion zero-shot con `lm-evaluation-harness` 0.4.11, metrica `acc`, sobre conjuntos de test completos:

| Tarea | G2-pico-base | G2-nano-base (profesor) |
|---|---:|---:|
| LAMBADA (OpenAI) | 10,42% | 24,37% |
| PIQA | 55,77% | 58,60% |
| WinoGrande | 49,80% | 51,46% |
| ARC-Easy | 39,52% | 44,11% |
| ARC-Challenge | 16,21% | 19,11% |
| HellaSwag | 26,60% | 27,36% |
| SciQ | 60,80% | 69,90% |
| mean (7 tareas) | 37,02% | 42,13% |

La model card menciona un checkpoint interno ajustado al benchmark que alcanza 42,20% tras ajuste tarea-especifico sobre particiones de entrenamiento, pero no esta publicado y no constituye una comparacion zero-shot.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 20M de parametros; en fp32 ocupa aproximadamente 80 MB, en bf16/fp16 unos 40 MB y en cuantizacion de 8 bits unos 20 MB, mas la memoria de activaciones correspondiente a 2048 tokens. Es una estimacion basada en el tamano de parametros, no un dato publicado.
- GPU recomendadas: cualquier GPU consumer reciente es suficiente sobradamente; por ejemplo, RTX 4090, RTX 3080, RTX 3060 o incluso GPU integrada con suficiente memoria compartida. No se requieren A100 ni H100.
- Compatibilidad con GPU consumer: si, cabe en practicamente cualquier GPU consumer e incluso solo en CPU, dado su tamano minimo.
- Opciones de despliegue: transformers (`trust_remote_code=True`), Ollama (`ollama run azerdsq/g2-pico-base`), llama.cpp (la model card menciona el uso de flags DRY). vLLM y TGI no estan confirmados en la documentacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota sobre hardware de entrenamiento: fue entrenado en un unico NVIDIA Jetson Orin Nano de 8 GB, lo cual indica que la demanda de recursos es muy baja.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idioma | mean_7 (zero-shot) |
|---|---|---|---|---|---|
| G2-pico-base | 19.995.210 (~20M) | 2048 | Apache 2.0 | ingles | 37,02% |
| G2-nano-base | ~60M | no disponible | no disponible (mismo autor) | ingles | 42,13% |
| G2-pico-instruct | ~20M (variante instruct) | no disponible | no disponible | ingles | no disponible |
| Otros modelos ~20M comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico referente directo publicado por el autor es el G2-nano-base de 60M, con 3 veces mas parametros y 5,11 puntos porcentuales mas de media en las siete tareas. El G2-pico-instruct es la variante con ajuste por instrucciones, pero la model card indica que su capacidad conversacional es muy limitada a 20M. No se dispone de datos comparativos con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Los 20M de parametros limitan gravemente la retencion factual y el modelado del lenguaje: las completaciones pueden ser fluidas pero incorrectas.
- Inferior a su profesor de 60M: 37,02% frente a 42,13% de media.
- Ventana de contexto maxima de 2048 tokens.
- Entrenado solo en ingles; sin capacidades multilingues evidenciadas.
- Solo admite generacion por secuencia unica; no hay inferencia por lotes con padding.
- Tendencia a bucles de repeticion: la decodificacion voraz repite en la mayoria de prompts. Se recomienda DRY o `repetition_penalty`; la model card indica que Ollama no expone DRY y que su Modelfile usa `repeat_penalty 1.1`, que ayuda pero no elimina los bucles.
- No es un modelo conversacional: es un checkpoint base y completa texto en lugar de responder preguntas.
- No debe usarse para decisiones de alto impacto, verificacion factual, consejo medico, asesoramiento legal ni acciones autonomas.
- Licencia Apache 2.0 con pesos abiertos, tokenizador y codigo de inferencia incluidos; los datos de entrenamiento, el codigo de entrenamiento y los checkpoints intermedios no se publican.
- En el Hub figura con 0 descargas y 0 likes a la fecha de creacion de esta ficha, por lo que no hay comunidad ni soporte verificable.

## Enlaces

- Hugging Face: https://huggingface.co/AZERDSQ/G2-pico-base
- Ollama: https://ollama.com/azerdsq/g2-pico-base
- Modelo relacionado: https://huggingface.co/AZERDSQ/G2-nano-base
- Variante instruct (indicada en el texto como G2-pico-instruct): https://huggingface.co/AZERDSQ/G2-pico-instruct
- Organizacion en Hugging Face: https://huggingface.co/AZERDSQ
