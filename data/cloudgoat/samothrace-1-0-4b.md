# CloudGoat/Samothrace-1.0-4B

## Resumen

Samothrace-1.0-4B es un checkpoint de investigación publicado por CloudGoat, construido sobre el modelo base Qwen/Qwen3.5-4B. No se trata de un modelo nuevo entrenado desde cero, sino de una pila de modificaciones arquitectónicas aplicadas sobre un decoder de 4.346 millones de parámetros, de los cuales aproximadamente 19,9 millones son parámetros entrenados específicamente para este proyecto. El modelo es solo texto: la torre de visión del Qwen3.5-4B original no está incluida.

La propuesta técnica es inusual: combina mezcla de n-gramas (NGM) con un atajo de retroalimentación que reinyecta estados del módulo MTP en los embeddings de entrada, indexadores QSA de atención dispersa por bloques (empaquetados como parámetros pero con forward denso), puertas de interpolación en los límites de bloque sobre un banco residual (Block AttnRes) y un mecanismo UpLoop que repite las capas 7, 11, 15, 19, 23 y 27 un número configurable de veces (R, por defecto 3) con LoRA sin fusionar. El entrenamiento se limita a unos 3.006.464 tokens en la fase piloto, lo que lo sitúa como un experimento de arquitectura más que como un modelo listo para producción.

Su relevancia actual es doble: por un lado, explora técnicas poco convencionales de reciclado de capas y atención dispersa sobre un modelo denso de 4B; por otro, publica resultados medidos con transparencia, incluyendo dos regresiones explícitas frente al modelo base (MATH-500 e IFEval). La licencia Apache 2.0 y su reducido requisito de VRAM (unos 8,2 GiB en bf16) lo hacen accesible para experimentación en GPU de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder con modificaciones: NGM + Feedback Shortcut, indexadores QSA (forward denso), Block AttnRes y UpLoop con LoRA sin fusionar |
| Parámetros totales | 4.346.237.954 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos base en bf16, parámetros entrenados en fp32) |
| Idiomas soportados | No disponible (el harness de verificación usa textos en inglés y japonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo parte del decoder de texto de Qwen3.5-4B (4.326.350.848 parámetros en bf16, incluyendo el módulo MTP) y le superpone cuatro etapas. Primero, NGM con Feedback Shortcut: mezcla de n-gramas inyectada tras las capas 1 y 14 del decoder, más un adaptador de la fase 1 que realimenta un estado sustituto del MTP hacia los embeddings de entrada, desplazado una posición. Segundo, indexadores QSA entrenados para las capas de atención completa, que se transportan como parámetros pero no se activan en el forward empaquetado (la ruta dispersa no está cableada). Tercero, Block AttnRes: puertas de interpolación en los límites de bloque (w_k, theta_k) sobre el banco residual. Cuarto, UpLoop: las capas 7, 11, 15, 19, 23 y 27 se repiten en su sitio R veces con puertas ocultas a partir de la segunda ronda, más LoRA (r=16, alpha=32) sobre las proyecciones o_proj y MLP de esas capas, aplicada en cada iteración del bucle y deliberadamente sin fusionar.

El desglose de los 19.887.106 parámetros entrenados es: adaptador 13.107.202, QSA 2.621.440, AttnRes 35.840, LoRA 4.030.464 y puertas 92.160. El entrenamiento corresponde a la fase 4 piloto con 3.006.464 tokens, sin pasos ni datos posteriores. El tokenizador es el de Qwen3.5-4B sin cambios. La generación se implementa con un bucle manual de tamaño de lote 1 que replica el tronco cacheado de referencia; no es compatible con vLLM. El valor de R es configurable (1, 2, 3 o 4), con 3 como valor entrenado por defecto; R=4 es una extrapolación con puertas r4 nunca entrenadas.

## Capacidades

- Generación de texto conversacional con plantilla de chat del tokenizador base y modo thinking desactivable mediante enable_thinking.
- Razonamiento aritmético de varios pasos: la verificación del paquete resuelve correctamente el problema de los clips de Natalia con la respuesta final en formato #### 72.
- Razonamiento científico de opción múltiple (GPQA-Diamond) y conocimiento general (MMLU-Pro), medidos por predicción de letra en la última posición.
- Matemáticas de competición (MATH-500) y problemas de primaria (GSM8K) con generación libre.
- Seguimiento de instrucciones verificables (IFEval strict), aunque con rendimiento inferior al modelo base.
- Recuperación de información en contexto largo: NIAH superado en profundidades 0,25, 0,5 y 0,75 con R=2 y R=3.
- Profundidad de cómputo adaptable en inferencia mediante el parámetro R, sin reentrenar.
- Capacidades multilingües: no documentadas formalmente; el harness de perplejidad incluye textos en inglés y japonés.
- No soporta visión, audio, tool calling ni function calling según la información disponible.

## Casos de uso

- Investigación en arquitecturas de reciclado de capas: el modelo permite estudiar el efecto de UpLoop variando R (1 a 4) sin tocar código, comparando curvas de rendimiento en GSM8K (0,790 con R=1, 0,830 con R=2, 0,815 con R=3, 0,780 con R=4).
- Estudio de atención dispersa por bloques: los indexadores QSA se cargan como parámetros, lo que permite a un investigador cablear la ruta dispersa y medir la tasa de captura (0,8435 con R=3) frente al forward denso.
- Reproducción de experimentos de bajo coste: con 8,21 GiB de pico durante la generación, cabe en una GPU de 12 GB, lo que facilita replicar la verificación de perplejidad (6,7074 de media sobre seis textos fijos) en hardware de consumo.
- Evaluación de técnicas de realimentación de estados MTP: el Feedback Shortcut y el módulo MTP incluido permiten analizar cómo afecta la reinyección de estados al prefill en tareas de razonamiento.
- Docencia y divulgación sobre arquitecturas híbridas: sirve como ejemplo ejecutable de cómo combinar NGM, puertas residuales y LoRA sin fusionar en un transformer estándar.
- Pruebas de robustez y calibración: útil para medir la degradación en instrucciones (IFEval 0,6765 frente a 0,8078 del base) y en matemáticas (MATH-500 0,585 frente a 0,625) y estudiar qué etapas causan la regresión.
- Prototipado de asistentes conversacionales de texto en entornos controlados donde la licencia Apache 2.0 y el tamaño reducido son prioritarios, aceptando las limitaciones de un checkpoint de investigación.

## Benchmarks y rendimiento

Resultados medidos por el harness del proyecto con thinking desactivado. GPQA y MMLU-Pro son predicción de letra por logit; GSM8K y MATH-500 son generación libre. "Base" es Qwen3.5-4B estándar con el mismo harness.

| Benchmark | Samothrace-1.0-4B | Base Qwen3.5-4B |
|---|---:|---:|
| GPQA-Diamond (198) | 0,3939 | 0,3535 |
| MMLU-Pro (400) | 0,4250 | no disponible |
| GSM8K (200) | 0,815 | 0,46 |
| MATH-500 (200) | 0,585 | 0,625 |
| IFEval strict (541) | 0,6765 | 0,8078 |

Salud de QSA (evaluación de referencia, forward denso):

| R | Tasa de captura | NIAH |
|---|---:|---|
| 3 | 0,8435 | PASS en profundidades 0,25 / 0,5 / 0,75 |
| 2 | 0,8467 | PASS en profundidades 0,25 / 0,5 / 0,75 |

Barrido de R en GSM8K (200): R=1 0,790; R=2 0,830; R=3 0,815; R=4 0,780.

## Requisitos de hardware

- VRAM en bf16: 8,13 GiB asignados tras la carga, 8,21 GiB de pico durante la generación y 8,44 GiB reservados; 10,06 GiB de uso total del dispositivo incluyendo el escritorio.
- Cabe en GPU de consumo de 12 GB (por ejemplo, RTX 3060 de 12 GB, RTX 4070, RTX 5070). No se documentan requisitos para cuantizaciones de 8 o 4 bits.
- GPU profesionales recomendadas: no especificadas; por tamaño, cualquier A100, H100, L40S o RTX 4090 es sobradamente suficiente.
- Despliegue: transformers >= 5.17.0 con trust_remote_code=True y, opcionalmente, accelerate para device_map. El bucle generate() es manual y de tamaño de lote 1; no es compatible con vLLM. No se mencionan soportes de llama.cpp, Ollama ni TGI.
- Rendimiento medido: 15,0 tok/s en la máquina de empaquetado durante una generación de prueba codiciosa. No se publican cifras de throughput por lote ni de latencia con caché.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | MATH-500 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Samothrace-1.0-4B | 4,35B (19,9M entrenados) | no disponible | 0,815 | 0,585 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4,33B (decoder de texto) | no disponible | 0,46 | 0,625 | no disponible en la información | Hugging Face |
| Alternativas de 4B comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base es la única documentada: Samothrace mejora GPQA-Diamond y GSM8K, pero empeora MATH-500 e IFEval. No se han publicado comparaciones con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de investigación, no un lanzamiento final: solo se completó la fase 4 piloto con unos 3 millones de tokens; los datos y pasos posteriores no se ejecutaron.
- Regresión en matemáticas: MATH-500 baja de 0,625 a 0,585, atribuida principalmente al entrenamiento de la fase 4.
- Regresión en seguimiento de instrucciones: IFEval strict cae de 0,8078 a 0,6765, lo que desaconseja su uso en producción para tareas de instrucción estricta.
- R=4 es una extrapolación: las puertas r4 nunca se entrenaron, por lo que su comportamiento no está validado.
- La ruta dispersa de QSA no está cableada: el forward empaquetado es denso y los indexadores solo se transportan como parámetros.
- La LoRA no debe fusionarse con los pesos base: hacerlo cambiaría la semántica del UpLoop.
- Requiere transformers >= 5.17.0 y trust_remote_code=True, lo que implica ejecutar código del autor.
- No es compatible con vLLM; el bucle de generación es manual y de tamaño de lote 1, lo que limita el despliegue en producción.
- Modelo solo texto: no incluye la torre de visión del Qwen3.5-4B original.
- Idiomas soportados no documentados; el harness de verificación solo cubre inglés y japonés.
- Riesgo de alucinación y sesgos no evaluados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el estado de investigación y las regresiones medidas desaconsejan su uso en entornos productivos sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/CloudGoat/Samothrace-1.0-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
