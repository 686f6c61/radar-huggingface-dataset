# myboker/Concertina-2.27B

## Resumen

Concertina-2.27B es un modelo de lenguaje derivado de Qwen3-4B mediante una tecnica de compresion de arquitectura denominada Concertina, desarrollada por Ziyang Zhang y colaboradores (paper arXiv:2611.18113, "Folding Language Models into Themselves"). La idea central es el plegado de capas: cada pareja de capas adyacentes del transformer original se fusiona en un unico bloque compartido que se ejecuta dos veces, de modo que se reduce el numero de bloques unicos de 36 a 18 manteniendo una profundidad efectiva de 36. El resultado es un modelo de 2.273.787.896 parametros (el 57% del original) con el mismo KV cache que el profesor.

Tras el plegado, el modelo se destila desde Qwen3-4B sobre 22.000 millones de tokens para recuperar capacidad. Es relevante ahora porque demuestra que es posible reducir casi a la mitad los parametros de un modelo de 4B manteniendo una profundidad efectiva completa, con perdidas moderadas en benchmarks de conocimiento y ganancias relativas frente a alternativas de tamano similar como Qwen3-1.7B. Esto lo convierte en un caso de estudio interesante para quienes investigan compresion de modelos, destilacion y arquitecturas con pesos compartidos.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors y requiere `trust_remote_code=True` porque la arquitectura plegada se define en ficheros del propio repositorio. Esta pensado para generacion de texto y conversacion, y su interes practico esta en el ahorro de memoria (4,5 GB en bf16 frente a 8,0 GB del profesor) con una calidad intermedia entre Qwen3-1.7B y Qwen3-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con plegado de capas (18 bloques unicos ejecutados 2 veces, profundidad efectiva 36), derivada de Qwen3-4B |
| Parametros totales | 2.273.787.896 (2,27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B, pero no se confirma) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |
| Modelo base | Qwen/Qwen3-4B |
| Tamano del repositorio | 4,6 GB |
| Tokens de destilacion | 22.000 millones |
| Requiere trust_remote_code | Si |

## Arquitectura y entrenamiento

Concertina aplica un esquema de pesos compartidos con correcciones por paso. Cada pareja de capas adyacentes de Qwen3-4B se pliega en un bloque compartido: cada mapa lineal del bloque parte del peso de la primera capa de su pareja. En el segundo paso del bucle se anade una correccion de rango 64 inicializada a partir de la SVD truncada de la diferencia entre las dos capas originales. Una compuerta por token escala esa correccion de forma independiente para cada token, y cada paso del bucle conserva los pesos RMSNorm de la capa a la que reemplaza. El resultado son 18 bloques unicos ejecutados dos veces, con profundidad efectiva de 36 y el mismo KV cache que el modelo original (cada paso del bucle mantiene la ranura de cache de la capa que sustituye, lo que permite generacion con cache activada).

El entrenamiento combina el plegado inicial con una fase de destilacion desde Qwen3-4B sobre 22.000 millones de tokens (frente a los 36 billones de tokens de preentrenamiento del profesor). No se documentan en la informacion disponible detalles sobre RLHF, DPO ni la composicion exacta del dataset de destilacion. La innovacion tecnica principal es el propio esquema de plegado con correcciones de bajo rango y compuerta por token, que permite recuperar parte de la informacion perdida al compartir pesos entre capas.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy y muestreo, compatible con el pipeline `text-generation` de transformers.
- Razonamiento y conocimiento general: los benchmarks base-7, MMLU y BBH muestran capacidad de resolucion de tareas de conocimiento y razonamiento multietapa, aunque con perdida respecto al profesor.
- Matematicas y razonamiento cuantitativo: GSM8K 0,788 y MATH 0,498, con rendimiento cercano al profesor en GSM8K.
- Razonamiento cientifico de nivel avanzado: GPQA 0,308, superior a Qwen3-1.7B (0,293) pero por debajo de Qwen3-4B (0,379).
- Generacion con KV cache activada, lo que permite inferencia eficiente en conversaciones multi-turno.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en compresion de modelos: sirve como referencia reproducible para estudiar plegado de capas, pesos compartidos y destilacion, ya que el codigo esta en github.com/myboker/concertina y el paper detalla el metodo.
- Despliegue en entornos con VRAM limitada: con 4,5 GB en bf16 frente a los 8,0 GB de Qwen3-4B, permite ejecutar un modelo de profundidad efectiva 36 en GPUs donde el profesor no cabria junto con el resto del pipeline.
- Generacion de texto conversacional en produccion: el soporte de KV cache y su tamano reducido lo hacen adecuado para servicios de chat con requisitos moderados de memoria, aceptando la perdida de calidad frente a Qwen3-4B.
- Razonamiento matematico de nivel escolar y competicion basica: con GSM8K 0,788 y MATH 0,498 puede emplearse en tutoria automatica o resolucion de problemas paso a paso donde no se requiera el maximo rendimiento.
- Evaluacion comparativa de tecnicas de destilacion: util como baseline para medir cuanto rendimiento se recupera con 22.000 millones de tokens de destilacion frente a modelos entrenados desde cero del mismo tamano.
- Prototipado rapido en investigacion academica: al ser Apache 2.0 y requerir solo transformers con `trust_remote_code=True`, se integra facilmente en experimentos de laboratorio sin coste de licencia.
- Fine-tuning sobre tareas especificas: su menor numero de parametros reduce el coste de ajuste fino respecto al profesor, aunque no se documentan resultados de fine-tuning en la informacion disponible.

## Benchmarks y rendimiento

Resultados de la Tabla 1 del paper (arXiv:2611.18113). base-7 es la media de ARC-Easy, ARC-Challenge, HellaSwag, PIQA, OpenBookQA, WinoGrande y LAMBADA.

| Modelo | Parametros | Tokens | base-7 | MMLU | Redux | Pro | GPQA | BBH | GSM8K | MATH |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-4B (profesor) | 4,02B | 36T | 0,630 | 0,671 | 0,720 | 0,404 | 0,379 | 0,505 | 0,879 | 0,566 |
| Qwen3-1.7B | 1,72B | 36T | 0,562 | 0,557 | 0,591 | 0,297 | 0,293 | 0,363 | 0,710 | 0,460 |
| Concertina-2.27B | 2,27B | 22B | 0,580 | 0,556 | 0,587 | 0,301 | 0,308 | 0,400 | 0,788 | 0,498 |

Concertina-2.27B supera a Qwen3-1.7B en base-7, GPQA, BBH, GSM8K y MATH, y queda por debajo en MMLU, Redux y Pro. Frente al profesor pierde en todos los benchmarks, con la mayor brecha en MMLU (0,556 frente a 0,671) y la menor en GSM8K (0,788 frente a 0,879).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,5 GB solo para pesos, mas el KV cache y activaciones; en la practica conviene reservar 6-8 GB.
- VRAM estimada en cuantizaciones de 8 bits o 4 bits: no disponible, ya que no se publican versiones GGUF ni AWQ/GPTQ en la informacion proporcionada.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16, como RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090; en datacenter, A100, H100 o L40S para mayor throughput.
- Cabe en GPU de consumo: si, en bf16 en tarjetas de 8 GB o mas, y con mas holgura en 12-16 GB.
- Opciones de despliegue: transformers (probado con 4.57 y 5.6) con `trust_remote_code=True`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | MATH | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Concertina-2.27B | 2,27B | no disponible | 0,556 | 0,788 | 0,498 | Apache 2.0 | Hugging Face, transformers con trust_remote_code |
| Qwen3-1.7B | 1,72B | no disponible | 0,557 | 0,710 | 0,460 | Apache 2.0 | Hugging Face |
| Qwen3-4B | 4,02B | no disponible | 0,671 | 0,879 | 0,566 | Apache 2.0 | Hugging Face |

Frente a Qwen3-1.7B, Concertina ofrece mas parametros (2,27B frente a 1,72B) y mejores resultados en base-7, GPQA, BBH, GSM8K y MATH, con MMLU practicamente empatado. Frente a Qwen3-4B queda por debajo en todos los benchmarks, pero ocupa un 57% de los parametros y 4,5 GB frente a 8,0 GB en bf16. La comparativa de contexto no puede completarse porque no se documenta la longitud de contexto de ninguno de los tres modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad respecto al profesor en todos los benchmarks evaluados, especialmente en MMLU (0,556 frente a 0,671) y Redux (0,587 frente a 0,720).
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de factualidad ni de calibracion en la informacion disponible.
- Sesgos conocidos: no documentados; al derivar de Qwen3-4B, hereda los sesgos del profesor, pero no se detallan.
- Idiomas soportados: no disponible, por lo que no puede confirmarse el rendimiento multilingue.
- Longitud de contexto: no disponible; aunque se hereda de Qwen3-4B, no se confirma en la model card.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio y anade superficie de riesgo en entornos de produccion.
- No se documentan versiones cuantizadas (GGUF, AWQ, GPTQ) ni soporte en vLLM, llama.cpp u Ollama, lo que limita las opciones de despliegue optimizado.
- El uso comercial esta permitido por la licencia Apache 2.0, pero conviene verificar la licencia de Qwen3-4B y las condiciones del paper para atribucion.
- Modelo con pocas descargas (159) y pocos likes (3) en el momento de la consulta, lo que sugiere poca validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/myboker/Concertina-2.27B
- Paper: https://arxiv.org/abs/2611.18113
- Codigo: https://github.com/myboker/concertina
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
