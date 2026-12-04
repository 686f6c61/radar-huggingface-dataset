# freakyskittle/Ergo-Uncensored-EXL3-2.9bpw

## Resumen

Ergo-Uncensored-EXL3-2.9bpw es una cuantizacion en formato EXL3 (exllamav3) del modelo Ergo-Uncensored, una variante "abliterated" del modelo Amazon Ergo. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 1,1 billones de parametros totales y 55 mil millones de parametros activos, desarrollado originalmente por Amazon. La variante Uncensored elimina la direccion de rechazo mediante una edicion de rango 2 en las matrices de atencion `wo` de las capas 14 a 52.

El trabajo de cuantizacion lo firma el usuario freakyskittle, que parte del pack EXL3 de 3,08 bpw de HawkBearPig (Ergo original) y aplica en una sola pasada de streaming dos modificaciones: el parche de "uncensoring" sobre 39 matrices `wo` y un recorte selectivo de 24 tensores de expertos enrutados para bajar de 3,08 a 2,9 bits por peso. El resultado ocupa 409 GB frente a los 626 GB de la version MXFP4 o los 2,2 TB en BF16.

La relevancia de esta ficha es doble. Por un lado, documenta una tecnica de cuantizacion extrema sobre un MoE de escala frontera. Por otro, advierte de un problema critico: la subida esta incompleta. Solo estan presentes `top.safetensors` y las capas `layer-000` a `layer-022`; faltan `layer-023` a `layer-063`, por lo que el pack no puede ejecutarse. Ademas, ningun runtime publicado carga este formato: exllamav3 no soporta la arquitectura Ergo, y vLLM, SGLang y transformers no leen EXL3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), arquitectura Ergo de Amazon |
| Parametros totales | 1,1 billones (1.1T) |
| Parametros activos | 55 mil millones (55B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,894 bits por peso (trellis), 2,900 incluyendo escalas; codebook `mul1` |
| Idiomas soportados | ingles (en) |
| Licencia | amazon-ergo-open-weight-license (otra, ver LICENSE.md) |
| Formato de pesos | EXL3 (safetensors por capas, carga mediante exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 1,1 billones de parametros totales y 55 mil millones activos por token, correspondiente a la arquitectura Ergo de Amazon. La variante Uncensored introduce una edicion de rango 2 sobre las matrices `attention.wo` de las capas 14 a 52, de la forma `W' = W − 4QQᵀW`, que elimina la direccion de rechazo del modelo. Los expertos enrutados son identicos byte a byte a los del Ergo original.

La cuantizacion se realizo en una unica pasada de streaming partiendo del pack EXL3 de 3,08 bpw de HawkBearPig. Primero se cuantizaron las 39 matrices `wo` editadas desde el BF16 de Ergo-Uncensored a 5 bits con codebook `mul1`, usando hessianos calculados sobre el propio flujo del pack con las nuevas `wo` ya instaladas. Despues se aplico una asignacion voraz (`tools/recipe29.json`) que rebajo un bit a 24 tensores de expertos enrutados en las capas que los pesos de sensibilidad del pack base marcan como menos importantes: `expert_up` de 3 a 2 bits en las capas 9-12 y 15-27, `expert_up` de 4 a 3 bits en las capas 35 y 57, y `expert_down` de 4 a 3 bits en las capas 19, 22, 23, 31 y 34. Estos tensores se recuantizaron desde el BF16 de Amazon-FMR/Ergo-bf16, con calibracion de 64 filas por 2.048 tokens (8 filas en formato chat mas la mezcla estandar de exllamav3) usando exllamav3 1.6.8. El resto de tensores (expertos no tocados, expertos compartidos, `wqkv`, capas densas y cabeza) son identicos byte a byte al pack de 3,08 bpw.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento y respuesta a instrucciones en formato chat.
- Generacion de codigo (el autor incluye una prueba con una funcion de Fibonacci iterativa en Python).
- Comportamiento "uncensored": el modelo no rechaza peticiones por contenido sensible, incluyendo peticiones de doble uso como la explicacion del ganzuado de cerraduras que aparece en la model card.
- Modo "thinking" desactivable mediante configuracion de generacion (la prueba de generacion se hizo con thinking off).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision o audio: no disponible.

## Casos de uso

- Investigacion sobre cuantizacion extrema: el pack sirve como referencia para estudiar el coste de bajar de 3,08 a 2,9 bits por peso en un MoE de 1,1T, con metricas de error de pesos por tensor y KL de 0,097 nats/token frente al pack de 3,08 con solo el parche de uncensoring.
- Desarrollo de runtimes: el autor lo describe explicitamente como un checkpoint para desarrolladores de runtimes, ya que exllamav3 no tiene arquitectura Ergo y vLLM, SGLang y transformers no leen EXL3. Sirve para implementar y validar cargadores de este layout.
- Inferencia offline por streaming: `tools/stream.py` permite ejecutar el modelo capa por capa en una unica GPU de 24 GB leyendo el pack desde disco, lo que habilita pruebas en hardware de gama consumer.
- Estudio de tecnicas de abliteration: la edicion de rango 2 sobre `attention.wo` y su impacto (0,436 nats/token de desplazamiento frente al stock) son un caso de estudio para quienes investigan la eliminacion de direcciones de rechazo.
- Analisis de asignacion de bits por capa: el recipe de 24 recortes selectivos documenta una heuristica de sensibilidad por experto y capa que puede reutilizarse en otras cuantizaciones MoE.
- Evaluacion comparativa de packs: las metricas de perplejidad (5,725 frente a 5,754) y acuerdo top-1 (91,5 %) permiten comparar estrategias de cuantizacion sobre el mismo modelo base.

## Benchmarks y rendimiento

| Metrica | 3,08 bpw + parche | Este pack (2,9 bpw) |
|---|---:|---:|
| Perplejidad (51.175 tokens, 32 filas x 2.048) | 5,754 | 5,725 |
| KL(3,08+parche ‖ 2,9), nats/token | — | 0,097 |
| Acuerdo top-1 | — | 91,5 % |
| Tamano del pack | 435,1 GB | 409,3 GB |
| Bits por peso (trellis) | 3,081 | 2,894 |
| Bits por peso incl. escalas | 3,087 | 2,900 |

Error relativo RMS de pesos frente a BF16 en los tensores modificados:

| Tensores | Anchura | Este pack | Un bit mas (pack base) |
|---|---|---:|---:|
| `expert_up`, 17 capas | 2 bits | 33,5 – 36,0 % | 16,0 – 18,5 % |
| `expert_up`, capas 35 y 57 | 3 bits | 16,2 – 17,2 % | 7,8 – 7,9 % |
| `expert_down`, 5 capas | 3 bits | 17,1 – 17,8 % | 7,6 – 8,6 % |
| `attention.wo` (uncensored), 39 capas | 5 bits | 4,0 – 4,9 % (media 4,2 %) | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia completa: no disponible; el pack completo ocupa 409 GB, por lo que no cabe en una sola GPU consumer.
- Inferencia por streaming: `tools/stream.py` ejecuta el modelo capa por capa en una unica GPU de 24 GB (probado en una RTX 3090 Ti leyendo el pack desde disco).
- GPU recomendadas: no disponible en la informacion proporcionada; el unico hardware mencionado es la RTX 3090 Ti del autor para streaming.
- Cabe en GPU consumer: solo mediante streaming capa por capa en GPUs de 24 GB o superiores.
- Opciones de despliegue: exllamav3 (sin soporte de arquitectura Ergo segun el autor), `tools/stream.py` para inferencia offline por streaming. vLLM, SGLang y transformers no leen EXL3.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / bits | Tamano | Licencia | Estado |
|---|---|---|---|---|---|
| Este pack (Ergo-Uncensored EXL3 2.9 bpw) | 1,1T totales / 55B activos | EXL3, 2,894 bpw | 409,3 GB | amazon-ergo-open-weight-license | Subida incompleta |
| Ergo-Uncensored EXL3 3.25 bpw (freakyskittle) | 1,1T / 55B | EXL3, 3,25 bpw | 459 GB | amazon-ergo-open-weight-license | no disponible |
| Ergo-EXL3 3.08 bpw (HawkBearPig, Ergo stock) | 1,1T / 55B | EXL3, 3,081 bpw | 435,1 GB | amazon-ergo-open-weight-license | no disponible |
| Ergo MXFP4 | 1,1T / 55B | MXFP4 | 626 GB | amazon-ergo-open-weight-license | no disponible |
| Ergo BF16 (Amazon-FMR/Ergo-bf16) | 1,1T / 55B | BF16 | 2,2 TB | amazon-ergo-open-weight-license | no disponible |

## Limitaciones y advertencias

- Subida incompleta: solo estan presentes `top.safetensors` y `layer-000` a `layer-022`; faltan `layer-023` a `layer-063`. El pack no puede ejecutarse y el autor pide explicitamente no descargarlo todavia.
- Sin runtime compatible: exllamav3 no implementa la arquitectura Ergo y vLLM, SGLang y transformers no leen EXL3. Solo es utilizable mediante el script de streaming del autor o implementando un cargador propio.
- Error de pesos elevado en los tensores recortados: hasta un 36 % de error RMS relativo en `expert_up` a 2 bits, el doble que a 3 bits. Aunque el impacto end-to-end medido es bajo (KL de 0,097 nats/token), la degradacion por capa es notable.
- Modelo "uncensored" y "abliterated": no rechaza peticiones de contenido sensible o de doble uso, lo que implica riesgos de seguridad y de cumplimiento en despliegues de produccion.
- Solo ingles declarado; sin soporte multilingue documentado.
- Licencia `amazon-ergo-open-weight-license`: es una licencia "other" con terminos propios en LICENSE.md; es imprescindible revisarla antes de cualquier uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada, pero inherentes a un modelo de este tipo.
- Perplejidad ligeramente inferior a la del pack de 3,08: el autor advierte que esta dentro del ajuste de calibracion y no debe interpretarse como una mejora real.
- Longitud de contexto no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face del pack: https://huggingface.co/freakyskittle/Ergo-Uncensored-EXL3-2.9bpw
- Modelo base: https://huggingface.co/OpenUncensored/Ergo-Uncensored
- Pack de referencia 3,25 bpw: https://huggingface.co/freakyskittle/Ergo-Uncensored-EXL3-3.25bpw
- Pack base 3,08 bpw: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.08bpw
- Ergo BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- exllamav3: https://github.com/turboderp-org/exllamav3
