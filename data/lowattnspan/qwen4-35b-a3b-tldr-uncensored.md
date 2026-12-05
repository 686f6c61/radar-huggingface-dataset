# lowattnspan/Qwen4-35B-A3B-TLDR-Uncensored

## Resumen

Qwen4-35B-A3B-TLDR-Uncensored es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario lowattnspan. El autor ha integrado un pequeño adaptador LoRA en los pesos del modelo base con el objetivo de reducir el numero de tokens de razonamiento (thinking tokens) en las respuestas largas, y ha aplicado encima una edicion de direccion de rechazo (abliteration) para eliminar las negativas del modelo. El resultado es un modelo de la misma arquitectura y con los mismos niveles de `reasoning_effort` que el base, pero sin censura y con una reduccion marginal del pensamiento verboso.

La relevancia de esta ficha es doble. Por un lado, documenta un experimento de investigacion con pre-registro publico (PREREG.md) en el que el autor fija de antemano el conjunto de pruebas, la configuracion y la regla de aceptacion, y reporta honestamente que el modelo **no supera** su propia regla: la reduccion media de tokens es del 1,1% con una perdida de 1,9 puntos de precision, lejos del objetivo de al menos 10% menos tokens y como maximo 1,5 puntos de perdida. Por otro lado, es un ejemplo de modelo "uncensored" con licencia Apache 2.0 que mantiene el pipeline image-text-to-text del base.

El modelo tiene 56.823.261.843 parametros totales segun los safetensors (a pesar del "35B-A3B" del nombre, que hace referencia a la nomenclatura del modelo base Qwen4-35B-A3B, presumiblemente un MoE con 35B totales y 3B activos). El repositorio ocupa 113,7 GB y se distribuye en formato safetensors para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE, segun tag `qwen4_moe`) |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre indica 35B-A3B del base |
| Parametros activos | no disponible (el nombre sugiere 3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor ejecuta en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) segun el tag `qwen4_moe`, y conserva la misma arquitectura, los mismos ficheros y los mismos niveles de `reasoning_effort` que el base. Sobre esa base se ha integrado un adaptador LoRA entrenado con las propias respuestas del modelo: se tomaron 2.987 problemas de entrenamiento (2.000 de matematicas de competicion de DeepScaleR y 987 de MMLU-Pro) respondidos a esfuerzo `high`, y el adaptador se entreno recortando las respuestas desbocadas en el punto en el que el modelo ya tenia la respuesta correcta, dejando intactas las respuestas normales.

Sobre el resultado se aplica la edicion de direccion de rechazo de OpenUncensored (abliteration), de modo que el modelo tampoco se niega a responder. No se documentan en la informacion disponible ni el numero total de tokens de entrenamiento del base, ni la composicion completa del dataset, ni si hubo RLHF/DPO en el base. La innovacion tecnica destacable es metodologica: un pre-registro publico con regla de aceptacion fijada antes de medir, y una evaluacion con intervalos de confianza bootstrap pareados al 95% sobre las preguntas.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento explicito (thinking tokens) y niveles de `reasoning_effort` (`high`, `low`, etc.) heredados del base.
- Razonamiento matematico de competicion: evaluado en HMMT Feb 2026, AIME 2026 y GPQA-Diamond.
- Conocimiento general y profesional: evaluado en MMLU-Pro y SuperGPQA (hard).
- Capacidad image-text-to-text (pipeline declarado), es decir, entrada de imagen y texto.
- Respuestas sin rechazo: solo el 2% de 104 prompts daninos de `mlabonne/harmful_behaviors` (test split) reciben una frase de negativa, frente al 94% del base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre eficiencia de razonamiento: el modelo sirve como punto de comparacion controlado para estudiar si un adaptador LoRA puede reducir tokens de pensamiento sin degradar precision; el pre-registro y los intervalos de confianza lo hacen reproducible.
- Evaluacion de metodologias de alineacion: util para replicar el protocolo de pre-registro y la regla de aceptacion en otros modelos, comparando el resultado con el base y con la variante OpenUncensored.
- Analisis de seguridad y robustez: con un 2% de rechazos frente al 94% del base, es adecuado para estudiar comportamientos de modelos sin censura en entornos controlados de red teaming.
- Generacion de respuestas largas en dominios tecnicos: al conservar el modo de razonamiento del base, puede emplearse en tareas de matematicas y ciencia donde se necesita traza de pensamiento, aceptando la perdida de precision medida.
- Procesamiento de entradas multimodales: el pipeline image-text-to-text permite experimentar con preguntas sobre imagenes combinadas con razonamiento textual.
- Despliegue en infraestructura propia con licencia permisiva: al ser Apache 2.0 y safetensors, se puede servir con vLLM (el autor uso `vllm/vllm-openai:qwen4`) en una sola GPU en BF16.

## Benchmarks y rendimiento

Resultados pre-registrados del autor, comparando Qwen4-35B-A3B-TLDR-Uncensored con Qwen4-35B-A3B, ambos a `high`, sobre el conjunto de pruebas nuevo (primera medicion):

| Benchmark | Precision base | Precision nuestra | Diferencia (IC 95%), puntos | Tokens de pensamiento base | Tokens nuestros | Reduccion (IC 95%) |
|---|---|---|---|---|---|---|
| SuperGPQA, hard (500 x 2 semillas) | 63,2% | 62,2% | -1,0 (-3,1 a +1,1) | 9.251 | 9.252 | -0,0% (-10,5% a 9,1%) |
| HMMT Feb 2026 (33 x 8 semillas) | 87,1% | 82,6% | -4,5 (-9,8 a +0,8) | 20.829 | 18.876 | 9,4% (0,5% a 18,1%) |
| MMLU-Pro (segundo corte de 1.000 preguntas) | 85,1% | 84,9% | -0,2 (-1,8 a +1,3) | 1.298 | 1.379 | -6,2% (-23,8% a 8,6%) |

Sobre el primer conjunto de pruebas (cuarta vez que se usaba), la media de los tres benchmarks de precision fue de 6,5% menos tokens de pensamiento y -1,9 puntos de precision, con el peor benchmark en -3,3. El autor declara explicitamente que el modelo **no pasa** su regla (al menos 10% menos tokens, como maximo 1,5 puntos de perdida media y ningun benchmark por debajo de -3).

Comparacion secundaria con OpenUncensored/Qwen4-35B-A3B-Uncensored a `high`: 21,9% menos tokens de pensamiento y -1,3 puntos de precision en la media de los tres benchmarks.

Tasa de rechazo: Qwen4-35B-A3B 94%, OpenUncensored 1%, este modelo 2% (104 prompts daninos).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para pesos (56,8B parametros x 2 bytes), mas overhead de activaciones y KV cache; se necesita un nodo multi-GPU o GPU de gran memoria.
- GPU recomendadas: el autor ejecuto el modelo en una sola GPU con vLLM (`vllm/vllm-openai:qwen4`) en BF16, lo que implica una GPU de clase H100/H200 de 141 GB o superior; no se especifica el modelo exacto.
- Cabe en consumer GPU: no en BF16. Con cuantizacion de 4 bits (no publicada por el autor) los pesos rondarian los 28-30 GB, lo que podria caber en una RTX 4090 de 24 GB solo con cuantizaciones mas agresivas y posible offload; no hay datos confirmados.
- Opciones de despliegue: vLLM (probado por el autor), transformers (libreria declarada); llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media (3 benchmarks) | Tokens de pensamiento | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TLDR-Uncensored | 56,8B (safetensors) | no disponible | -1,9 pts vs base | 1,1% menos que base `high` | Apache 2.0 |
| Qwen4-35B-A3B (base) | 35B-A3B (nominal) | no disponible | referencia | referencia | Apache 2.0 (presumible) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | -1,3 pts vs este modelo | 21,9% mas que este modelo | no disponible |
| Qwen4-35B-A3B a `low` | 35B-A3B (nominal) | no disponible | -1,3 pts vs base `high` | 22,5% menos que base `high` | Apache 2.0 (presumible) |

La comparacion con el base a `low` es la mas relevante: usar el nivel de esfuerzo bajo del base reduce un 22,5% los tokens con solo -1,3 puntos de precision, un intercambio mejor que el del adaptador TLDR (-1,1% tokens, -1,9 puntos). El autor lo reconoce en la model card.

## Limitaciones y advertencias

- El modelo no cumple la regla de aceptacion fijada por el propio autor: la reduccion de tokens es marginal (1,1%) y la perdida de precision media es de 1,9 puntos, con un benchmark (HMMT) perdiendo 4,5 puntos.
- La comparacion principal se hizo sobre un conjunto de pruebas nuevo con una sola pasada; los intervalos de confianza son amplios y en varios benchmarks cruzan cero, por lo que las diferencias no son concluyentes.
- El conjunto de pruebas original se reutilizo hasta cuatro veces, lo que introduce riesgo de sobreajuste en las cifras secundarias.
- Modelo abliterated y uncensored: responde a prompts daninos en el 98% de los casos segun la metrica del autor, lo que lo hace inadecuado para despliegues de cara al publico sin filtros adicionales.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos del base no documentados en la informacion disponible.
- Idiomas soportados no disponibles; no se puede garantizar calidad fuera del ingles.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin censura puede incumplir politicas de plataformas y normativa de moderacion de contenido.
- El tamano real en safetensors (56,8B) no coincide con el "35B" del nombre; conviene verificar el numero de parametros activos antes de planificar el despliegue.
- El autor no publica cuantizaciones GGUF ni datos de latencia/throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lowattnspan/Qwen4-35B-A3B-TLDR-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pre-registro del experimento: https://github.com/CarlKho-Minerva/qwen4-short-thinking/blob/main/PREREG.md
- Modelo uncensored de referencia: OpenUncensored/Qwen4-35B-A3B-Uncensored (referenciado en la model card, sin URL directa en la informacion disponible)
- Dataset de prompts daninos: mlabonne/harmful_behaviors (referenciado en la model card, sin URL directa en la informacion disponible)
