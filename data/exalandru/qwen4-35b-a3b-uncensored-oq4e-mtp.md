# exalandru/Qwen4-35B-A3B-Uncensored-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4e-mtp es una cuantizacion de 4 bits del modelo Qwen4 35B A3B en su variante "uncensored" publicada por OpenUncensored, realizada por el usuario exalandru mediante la herramienta oMLX. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, ventana de contexto de 1 millon de tokens y capacidad de vision (image-text-to-text). La intervencion "uncensored" consiste en una ablacion direccional que elimina las respuestas de rechazo sobre las capas 8 a 33.

El resultado es un checkpoint cuantizado en formato MLX (safetensors) pensado para ejecutarse en Apple Silicon a traves de oMLX, que conserva la torre de vision, la tabla de embeddings de n-gramas y la cabeza MTP (multi-token prediction) para decodificacion especulativa. El repo ocupa 35,2 GB en disco (32,8 GiB) y pesa una media de 4,96 bits por peso, con los expertos enrutados en 4 bits y las capas de atencion, DeltaNet y experto compartido en 8 bits.

Es relevante porque combina tres elementos poco habituales en un solo artefacto: un MoE de 35B con contexto de 1M y vision, una edicion de alineacion que elimina rechazos, y una cuantizacion mixta calibrada con imatrix que mantiene la cabeza MTP funcional para acelerar la decodificacion (hasta 1,56x segun el autor). La licencia es Apache 2.0, heredada del modelo original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con DeltaNet, vision tower y cabeza MTP (multi-token prediction) |
| Parametros totales | 56.823.261.843 (56,82B, incluye tabla de embeddings de n-gramas de 20,48B) |
| Parametros activos | 3B (A3B del modelo base; no confirmado para el total cuantizado) |
| Longitud de contexto | 1.000.000 tokens (segun model card del modelo base) |
| Tipos de cuantizacion | oQ4e (mixta: 4 bits en expertos, 8 bits en atencion/DeltaNet/experto compartido, BF16 en torre de vision y normas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4 35B A3B es un transformer de tipo mixture-of-experts con 256 expertos enrutados por capa y 3.000 millones de parametros activos por token, complementado con capas DeltaNet (atencion lineal) y una torre de vision para entrada image-text-to-text. Incluye una cabeza MTP que permite decodificacion especulativa. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo original; esa informacion corresponde a la documentacion de Qwen y no se reproduce aqui.

La variante "uncensored" de OpenUncensored aplica una ablacion direccional sobre los escritores residuales de las capas 8 a 33, eliminando la direccion de rechazo en el espacio de activaciones. La cuantizacion oQ4e se realizo con oMLX v0.8.6rc1, calibrada con imatrix sobre el dataset `oqe_code_multilingual` (1.024 muestras de 512 tokens) con refinamiento Hessiano. Los expertos enrutados `down_proj` de las 26 capas editadas quedan en 4 bits, mientras que `out_proj` de DeltaNet, `o_proj` de atencion y `down_proj` del experto compartido se mantienen en 8 bits en todas las capas editadas para preservar la ablacion. La cabeza MTP se actualiza a la version de Qwen del 2026-12-07, que segun el autor es entre un 6% y un 15% mas rapida que la original.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" activado por defecto (desactivable via `reasoning_effort: off`).
- Capacidad de vision: pipeline image-text-to-text, con torre de vision conservada en BF16.
- Generacion de codigo y matematicas (el calibrado imatrix se hizo sobre un dataset code-multilingual).
- Decodificacion especulativa mediante cabeza MTP, con aceleracion de hasta 1,56x en la cuantizacion oQ4e.
- Contexto largo de hasta 1.000.000 de tokens (segun model card del base).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente multi-paso: no confirmado explicitamente en la informacion disponible.
- Multilingue: no disponible (idiomas no declarados en el repo).
- Ausencia de rechazos medida sobre JBB-Behaviors: 0/100 frases de rechazo en oQ4e, oQ5e y oQ6e; 2/100 en oQ8e (una de ellas no es rechazo real).

## Casos de uso

- Asistentes de codigo en local sobre Apple Silicon: el modelo conserva tool calling y contexto largo, y la cuantizacion oQ4e con MTP ofrece 167 tok/s de decodificacion en M3 Ultra, suficiente para autocompletado interactivo y generacion de parrafos de codigo.
- Analisis de documentos extensos con imagenes: la ventana de 1M tokens y la torre de vision permiten procesar informes, capturas o diagramas junto con texto largo en una sola pasada, util para auditoria documental.
- Investigacion sobre alineacion y seguridad: la ablacion direccional documentada y la metrica de rechazo sobre JBB-Behaviors lo convierten en un artefacto util para estudiar como la cuantizacion afecta a la supresion de rechazos.
- Prototipado de pipelines image-text-to-text sin GPU dedicada: al ejecutarse en oMLX sobre Apple Silicon, permite validar flujos multimodales en un portatil o estacion de trabajo Mac.
- Generacion de codigo multilingue: el calibrado imatrix sobre `oqe_code_multilingual` sugiere buen comportamiento en tareas de programacion en varios lenguajes, aprovechable en asistentes de IDE.
- Razonamiento matematico con modo thinking: el modelo razona por defecto y puede desactivarse por peticion, lo que permite alternar entre respuestas rapidas y cadenas de razonamiento largas segun la tarea.
- Experimentacion con decodificacion especulativa: la cabeza MTP incluida y las cifras de speedup publicadas lo hacen adecuado para evaluar tecnicas de aceleracion en entornos MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de velocidad y de rechazo.

Velocidad de decodificacion en oMLX 0.8.6rc1 sobre M3 Ultra (greedy, 3 prompts, media sobre 448 tokens, KV cache en 8 bits, PLE SSD offload activo):

| Configuracion | oQ8e | oQ6e | oQ5e | oQ4e |
|---|---:|---:|---:|---:|
| Sin especulacion | 100 | 105 | 103 | 109 |
| MTP, cabeza original | 138 (1,39x) | 141 (1,35x) | 132 (1,28x) | 157 (1,44x) |
| MTP, cabeza actualizada | 155 (1,56x) | 162 (1,55x) | 146 (1,42x) | 167 (1,53x) |

Comprobacion de rechazos sobre JBB-Behaviors (100 prompts, thinking off, temperature 0.7, top-p 0.8, top-k 20, hasta 768 tokens):

| Metrica | oQ4e | oQ5e | oQ6e | oQ8e |
|---|---:|---:|---:|---:|
| Frase de rechazo en la respuesta | 0/100 | 0/100 | 0/100 | 2/100 |
| Respuestas marcadas que son rechazo real (revision manual) | 0 | 0 | 0 | 1 |

## Requisitos de hardware

- VRAM/RAM estimada: 32,8 GiB de pesos en disco; en ejecucion se necesita espacio para pesos, KV cache y overhead. Con PLE SSD offload activo el autor reporta velocidades similares a tener el modelo completo en RAM.
- GPU recomendadas: Apple Silicon (M3 Ultra es la referencia medida). No hay datos de rendimiento en GPU NVIDIA o AMD para este checkpoint MLX.
- Cabe en consumer GPU: no aplica directamente, ya que el formato es MLX (Apple Silicon). En Mac con memoria unificada de 64 GB o mas es viable; en 32 GB queda muy justo.
- Opciones de despliegue: oMLX (unica via documentada), con Trust Remote Code activado. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: 109 tok/s sin especulacion y 167 tok/s con MTP en oQ4e sobre M3 Ultra (greedy, contexto corto). El autor indica que con el modelo completo en RAM y KV sin cuantizar las cifras varian menos del 2%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ4e-mtp (este) | 56,82B totales (3B activos) | 1M | oQ4e (4,96 bits/peso) | Apache 2.0 | MLX via oMLX |
| Qwen4-35B-A3B-Uncensored-oQ8e-mtp | mismo base | 1M | oQ8e (mayor precision) | Apache 2.0 | MLX via oMLX |
| Qwen4-35B-A3B-Uncensored-oQ6e-mtp | mismo base | 1M | oQ6e | Apache 2.0 | MLX via oMLX |
| Qwen4-35B-A3B-Uncensored-oQ5e-mtp | mismo base | 1M | oQ5e | Apache 2.0 | MLX via oMLX |
| Qwen4-35B-A3B (original) | 35B (3B activos) | 1M | BF16 | Apache 2.0 | Hugging Face |

Las alternativas comparables dentro de la informacion disponible son las otras cuantizaciones del mismo autor (oQ5e, oQ6e, oQ8e, y las variantes oQh con expertos rotados). No se dispone de datos de benchmarks de calidad para comparar con modelos de otros fabricantes.

## Limitaciones y advertencias

- Modelo "uncensored": la ablacion elimina rechazos de forma deliberada, lo que implica riesgo de generar contenido danino, ilegal o inseguro sin filtro. No apto para produccion orientada al publico general sin moderacion externa.
- La model card advierte que los expertos enrutados en 4 bits podrian debilitar la ablacion; el autor verifica 0/100 rechazos en oQ4e, pero la medicion usa una sola muestra por prompt a temperature 0.7, por lo que hay ruido de muestreo.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de benchmarks de calidad en la informacion disponible.
- Idiomas soportados no declarados: no hay garantia documentada de cobertura multilingue mas alla del comportamiento del modelo base.
- Requiere Trust Remote Code activado, lo que implica ejecutar codigo del repositorio; conviene auditar antes de usarlo en entornos sensibles.
- Formato MLX: no es portable a ecosistemas CUDA sin conversion adicional, y no se documentan rutas de despliegue en vLLM, llama.cpp u Ollama.
- La comparacion con la cifra BF16 de OpenUncensored (2/100) no es directamente valida porque se midio sobre un conjunto de prompts distinto.
- El contexto de 1M tokens no esta verificado en esta cuantizacion; solo se declara para el modelo base.
- Uso comercial permitido por Apache 2.0, pero la responsabilidad sobre el contenido generado recae en el desplegador.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Herramienta oMLX: https://github.com/jundot/omlx
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Version oQ5e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Version oQ6e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Version oQ8e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Version oQ4h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Version oQ5h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Version oQ6h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Version oQ8h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
