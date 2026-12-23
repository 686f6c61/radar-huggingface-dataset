# DuoNeural/DeepSeek-R1-Distill-Llama-8B-GTAP-v3-IQ2_XXS-GGUF

## Resumen

DeepSeek-R1-Distill-Llama-8B-GTAP-v3-IQ2_XXS-GGUF es una cuantizacion experimental del modelo DeepSeek-R1-Distill-Llama-8B, publicada por DuoNeural (Jesse Caldwell, Archon y Aura). Se trata de un checkpoint GGUF de aproximadamente 2,06 bits por peso (2,23 GiB) que comprime un modelo de razonamiento de 8.000 millones de parametros hasta un tamano apto para hardware de borde y movil.

La propuesta tecnica del autor es el marco G-TAP v3 (Generalized Thouless-Anderson-Palmer), que modela los pesos neuronales como vidrios de espin en campos de cavidad de activacion y aplica una proyeccion contractiva en el semiespacio de Lyapunov para amortiguar el ruido de retroaccion durante las cadenas de razonamiento largas. El objetivo es preservar las cuencas de atraccion del razonamiento (las etiquetas think del modelo base) tras una cuantizacion extremadamente agresiva, un escenario donde la cuantizacion post-entrenamiento convencional suele derivar en bucles repetitivos y pruebas fallidas.

Es relevante porque demuestra que un modelo de test-time compute de 8B puede reducirse a ~2,2 GiB con perdida medible pero acotada (perplejidad 5,4062 en holdout de 131k tokens, 56% en GSM8K con CoT nativo), habilitando inferencia de razonamiento en dispositivos con recursos muy limitados. El autor la marca explicitamente como version experimental pendiente de verificacion empirica independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama), 32 capas, GQA 32:8, SwiGLU FFN, RoPE 128k |
| Parametros totales | 8.030.261.312 (8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128k en el modelo base; el ejemplo de uso recomienda 8192 |
| Tipos de cuantizacion | GGUF IQ2_XXS (~2,06 bpw, 2,23 GiB); cuantizacion con imatrix y metodo G-TAP v3 |
| Idiomas soportados | No disponible |
| Licencia | other (heredada del modelo base; requiere consultar terminos de DeepSeek) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base, DeepSeek-R1-Distill-Llama-8B, es un transformer decoder-only de 32 capas con atencion de consulta agrupada (GQA) 32:8, FFN SwiGLU y embeddings rotatorios RoPE con soporte hasta 128k tokens. Se obtuvo por destilacion de trazas de razonamiento de DeepSeek-R1 sobre Llama, incorporando un modo de test-time compute que genera cientos de tokens intermedios dentro de las etiquetas think antes de emitir la respuesta final.

Sobre ese modelo, DuoNeural aplica una cuantizacion post-entrenamiento a ~2,06 bits por peso mediante su framework G-TAP v3. El metodo representa los pesos como un sistema de vidrios de espin en campos de cavidad de activacion, resta el termino de reaccion de Onsager y proyecta las actualizaciones de parametros en el semiespacio contractivo de Lyapunov (parte real de los autovalores de la matriz de estabilidad menor o igual a -delta). Segun el autor, esto reduce el ruido de discretizacion acumulado a lo largo de las cadenas de razonamiento y evita la derivacion de pruebas y los bucles infinitos tipicos de las cuantizaciones sub-2.5 bits. La cuantizacion emplea una matriz de importancia (imatrix) y el formato IQ2_XXS de llama.cpp. No se documentan datos de entrenamiento adicionales ni procesos de RLHF o DPO en esta publicacion.

## Capacidades

- Generacion de texto con modo de razonamiento extendido (etiquetas think), con una traza media de 345,8 tokens y una tasa de cierre de la etiqueta think del 88,0%.
- Razonamiento matematico de competicion y aritmetica escolar (GSM8K con CoT nativo: 14/25, 56,0%).
- Generacion de codigo Python, aunque con rendimiento muy bajo tras la cuantizacion (ejecucion AST correcta: 1/10, 10,0%).
- Razonamiento multi-paso y test-time compute, heredado del modelo base destilado de R1.
- Conversacion multi-turno (tag conversational en el Hub).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Capacidades multilingues: no disponible (la model card no las documenta).
- Tool calling / function calling: no disponible (no se menciona en la informacion proporcionada).
- Vision y audio: no disponibles (modelo solo de texto).

## Casos de uso

- Razonamiento matematico en dispositivos de borde: el modelo cabe en ~2,2 GiB y puede ejecutar cadenas de razonamiento CoT en moviles o Raspberry Pi con llama.cpp, util para tutoria de aritmetica escolar o resolucion de problemas paso a paso sin conexion.
- Prototipado de agentes de razonamiento en portatiles sin GPU dedicada: con IQ2_XXS y 8k de contexto, permite experimentar con pipelines de multi-step reasoning en CPU o GPUs de gama baja antes de escalar a modelos mayores.
- Evaluacion de tecnicas de cuantizacion extrema: es un artefacto de investigacion que sirve para comparar G-TAP v3 frente a cuantizaciones PTQ estandar en modelos con modo de razonamiento, midiendo perplejidad, tasa de cierre de etiquetas think y precision en GSM8K.
- Servicio de chat ligero con llama-server: el ejemplo del autor (`-c 8192 -ngl 99 -fa on`) permite levantar un endpoint HTTP en una RTX 4080 Super con 206,8 t/s de decodificacion, adecuado para demos internas o entornos de pruebas.
- Generacion asistida de explicaciones matematicas en entornos educativos offline: el modelo produce trazas de razonamiento visibles (etiquetas think) que pueden mostrarse como explicacion paso a paso, con la advertencia de su baja fiabilidad en problemas complejos.
- Investigacion sobre dinamica de atractores en redes neuronales cuantizadas: el checkpoint permite reproducir los experimentos de mecanica estadistica del autor (perplejidad en holdout de 131k tokens, pruebas GSM8K) y validar o refutar sus afirmaciones teoricas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Perplejidad en holdout continuo (131k tokens) | 5,4062 | Metrica del autor |
| GSM8K con CoT nativo | 14/25 (56,0%) | Muestra pequena |
| Matematica olimpiada | 2/10 (20,0%) | Muestra pequena |
| Ejecucion AST de codigo Python | 1/10 (10,0%) | Muestra pequena |
| Traza de pensamiento media | 345,8 tokens | Tasa de cierre de etiqueta think: 88,0% |
| Throughput de decodificacion | 206,8 t/s | RTX 4080 Super 32GB VRAM |

No se han publicado resultados de benchmarks comparativos con el modelo base sin cuantizar ni con otras cuantizaciones en la informacion disponible. Las muestras de evaluacion (25 y 10 problemas) son demasiado pequenas para extraer conclusiones estadisticamente solidas.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,2-2,5 GiB para los pesos en IQ2_XXS; con contexto de 8192 tokens y cache KV en FP16, anadir aproximadamente 1-2 GiB adicionales segun el batch.
- GPU recomendadas: cualquier GPU con 4-6 GiB de VRAM es suficiente; el autor valido en una NVIDIA GeForce RTX 4080 Super (32GB) con `-ngl 99 -fa on`.
- Cabe en GPU de consumo: si, en RTX 3050 6GB, RTX 4060, RTX 3060 y superiores; tambien en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). No se menciona soporte de vLLM ni TGI para este formato.
- Latencia y throughput estimados: 206,8 t/s de decodificacion en RTX 4080 Super segun el autor; en CPU el rendimiento sera sustancialmente menor y no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DuoNeural DeepSeek-R1-Distill-Llama-8B-GTAP-v3-IQ2_XXS | 8B | 128k (base) | IQ2_XXS (~2,06 bpw) | 56,0% (14/25) | other | Hugging Face (115 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | 8B | 128k | BF16/FP16 original | No disponible en esta ficha | MIT (segun modelo base) | Hugging Face |
| Cuantizaciones GGUF IQ2_XXS estandar de Llama-8B | 8B | 128k | IQ2_XXS (~2,06 bpw) | No disponible en esta ficha | Segun modelo base | Hugging Face (bartowski, etc.) |

La comparativa detallada con cuantizaciones alternativas no esta disponible en la informacion proporcionada; el autor no publica comparaciones frente a otros metodos de cuantizacion.

## Limitaciones y advertencias

- Version experimental: el propio autor indica que el checkpoint esta pendiente de verificacion y validacion empirica independiente; no debe usarse en produccion sin evaluacion propia.
- Rendimiento degradado: 56% en GSM8K, 20% en matematica de olimpiada y 10% en ejecucion de codigo Python indican una perdida sustancial de capacidad frente al modelo base, con muestras muy pequenas.
- Tasa de cierre de la etiqueta think del 88,0%: un 12% de las trazas no cierran el bloque de razonamiento, lo que puede provocar respuestas truncadas o bucles.
- Riesgo de alucinacion elevado por la cuantizacion sub-2.1 bits y por el modo de razonamiento extendido del modelo base.
- Licencia "other" heredada del modelo base: es necesario revisar los terminos de DeepSeek-R1-Distill-Llama-8B antes de cualquier uso comercial.
- Idiomas soportados no documentados; no hay garantia de comportamiento multilingue.
- Requiere el formato de prompt nativo de DeepSeek-R1 (`<｜begin of sentence｜><｜User｜>...<｜Assistant｜>
