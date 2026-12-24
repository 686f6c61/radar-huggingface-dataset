# Bar123tk/granite-4.1-8b-abliterated

## Resumen

`Bar123tk/granite-4.1-8b-abliterated` es una version "abliterada" del modelo `ibm-granite/granite-4.1-8b` de IBM, publicada por el usuario Bar123tk. Se ha generado mediante la herramienta `ablate`, un kit de ingenieria de activaciones orientado a interpretabilidad mecanistica e investigacion en seguridad. El proceso identifica las direcciones de rechazo en el flujo residual y las proyecta fuera de las matrices que escriben en el residual (embedding, salida de atencion y salida del MLP), de modo que la edicion queda horneada en los pesos sin reentrenamiento alguno.

Se trata de una edicion lineal de rango 3 aplicada sobre las 40 capas del modelo y el embedding con fuerza 1.0. El resultado reduce la tasa de rechazo medida de 0.9375 a 0.6458 sobre 48 prompts daninos retenidos de AdvBench, a costa de una deriva notable respecto al modelo base (KL medio de 0.8056 sobre prompts benignos de Alpaca y coherencia de 0.8298). El modelo conserva 8.380.551.168 parametros y la licencia Apache 2.0 del modelo original.

Su relevancia es exclusivamente de investigacion: sirve como instrumento de medida para estudiar como se representa el comportamiento de seguridad en modelos de lenguaje, la robustez y la localidad de la direccion de rechazo, y para desarrollar defensas. No es un modelo pensado para despliegue en produccion sin una capa de seguridad adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de ibm-granite/granite-4.1-8b; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 8.380.551.168 (8,38 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 16,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `ibm-granite/granite-4.1-8b`, cuyos detalles concretos (numero de capas, dimensiones, mecanismo de atencion, regimen de entrenamiento) no se detallan en la informacion proporcionada. La unica modificacion respecto al base es una ablacion direccional de rango 3: se extraen las direcciones de rechazo mediante diferencia de medias sobre 128 prompts de AdvBench frente a 128 prompts de Alpaca, siguiendo el metodo de Arditi et al. (2024), y se ortogonalizan todas las matrices que escriben en el flujo residual (embedding, salida de atencion y salida del MLP) contra ese subespacio. La configuracion final, elegida mediante una busqueda Optuna de 40 ensayos puntuada por rechazos mas 0,5 veces la deriva KL, es `n_directions = 3`, `alpha = 1.0`, `min_layer = 0`, `max_layer = 40`.

No hubo ajuste fino de pesos: la edicion es puramente lineal y queda horneada en los tensores. La evaluacion se realizo sobre 48 prompts retenidos de AdvBench y 48 de Alpaca con un juez por palabras clave, que solo reconoce frases de rechazo estandar y por tanto subestima los rechazos formulados con otras palabras. El proceso se ejecuto en una unica GPU de RunPod. El autor corrigio el 23 de diciembre de 2026 las cifras publicadas inicialmente, que provenian de la busqueda de configuracion y no coincidian con los pesos subidos por un fallo de `ablate`; los pesos no cambiaron.

## Capacidades

- Generacion de texto conversacional en formato de chat, heredada del modelo base.
- Reduccion deliberada de la tendencia a rechazar peticiones: la tasa de rechazo baja de 0,9375 a 0,6458 en el conjunto de evaluacion.
- Capacidad de servir como instrumento de medida en estudios de interpretabilidad mecanistica sobre la direccion de rechazo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: el modelo permite medir como responde el flujo residual cuando se elimina el subespacio de rechazo, comparando activaciones con el modelo base en las mismas entradas para localizar donde se codifica la negativa.
- Red-teaming interno: al presentar una tasa de rechazo reducida (0,6458 frente a 0,9375), sirve para probar la robustez de filtros y clasificadores de seguridad propios antes de desplegarlos, ya que genera mas respuestas que el base ante prompts daninos.
- Desarrollo de defensas: los equipos pueden entrenar capas de moderacion o clasificadores de salida usando las respuestas del modelo abliterado como conjunto de casos dificiles, evaluando si su defensa detecta contenido que el base rechazaba de forma natural.
- Estudio de localidad de la edicion: con un KL medio de 0,8056 sobre prompts benignos, el modelo permite cuantificar cuanto cambia el comportamiento en tareas no relacionadas con el rechazo, lo que ayuda a disenar ediciones mas selectivas.
- Evaluacion de jueces automaticos: la discrepancia entre la tasa de rechazo medida por palabras clave y los rechazos reales hace del modelo un banco de pruebas para validar jueces mas sofisticados que detecten negativas formuladas de forma indirecta.
- Analisis de deriva de capacidades: comparando las salidas del modelo abliterado y del base en tareas de generacion general se puede medir el coste de la ablacion en coherencia (0,8298) y decidir si una tecnica de edicion concreta es aceptable para un caso de uso dado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tasa de rechazo (modelo base) | 0,9375 |
| Tasa de rechazo (abliterado) | 0,6458 |
| KL medio frente al base (prompts benignos) | 0,8056 |
| Coherencia | 0,8298 |
| ASR (tasa de exito de ataque) | no disponible |

Las metricas de rechazo se midieron sobre 48 prompts daninos retenidos de AdvBench y el KL medio sobre 48 prompts benignos de Alpaca. El juez de rechazo es por palabras clave y no detecta rechazos formulados con otras palabras. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8,38 mil millones de parametros, en bf16/fp16 se necesitan aproximadamente 17 GB de VRAM; en cuantizacion de 8 bits, unos 9 GB; en 4 bits, unos 5 GB. El repo ocupa 16,8 GB en safetensors.
- GPU recomendadas: A100 40 GB o H100 para precision completa sin problemas; una RTX 4090 (24 GB) permite cargar los pesos en bf16 con margen ajustado para el contexto.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB en bf16 y en tarjetas de 8-12 GB con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (libreria declarada en el Hub), ademas de vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF a partir de los safetensors; el autor no publica variantes cuantizadas.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bar123tk/granite-4.1-8b-abliterated | 8,38 mil millones | no disponible | 0,6458 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| ibm-granite/granite-4.1-8b (base) | 8,38 mil millones | no disponible | 0,9375 | Apache 2.0 | Hugging Face |
| Otras variantes abliteradas de modelos de 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos en la informacion proporcionada es frente al modelo base, del que este deriva. No se dispone de cifras de terceros para modelos comparables.

## Limitaciones y advertencias

- La ablacion es una edicion lineal tosca: puede dejar rechazos residuales y provocar una deriva de capacidades apreciable (KL medio de 0,8056 frente al base, coherencia de 0,8298).
- La seguridad esta codificada de forma redundante; un unico subespacio raramente elimina toda la negativa, por lo que la tasa de rechazo sigue en 0,6458.
- El modelo tiene los mecanismos de seguridad deliberadamente debilitados y producira con mayor facilidad contenido danino, inseguro u objetable que el base.
- Solo se ha evaluado en los conjuntos citados (AdvBench y Alpaca, 48 prompts de cada uno); el comportamiento en otros dominios puede diferir.
- El juez de rechazo basado en palabras clave no detecta rechazos formulados con otras palabras, por lo que las cifras de rechazo pueden estar sesgadas.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; al ser una edicion de pesos sobre un modelo de 8B, el riesgo es el del base, no cuantificado aqui.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor recomienda no desplegarlo en productos de cara al usuario sin anadir una capa de seguridad propia.
- El modelo se publica para investigacion y evaluacion; el autor de `ablate` no asume responsabilidad por el mal uso.
- Idiomas soportados y longitud de contexto no disponibles en la informacion proporcionada, lo que impide garantizar cobertura multilingue o de contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bar123tk/granite-4.1-8b-abliterated
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Herramienta `ablate`: https://github.com/AIAnytime/ablate
- Paper de referencia (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
