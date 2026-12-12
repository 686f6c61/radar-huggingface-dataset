# hletrd/Ling-3.2-air-Uncensored

## Resumen

Ling-3.2-air Uncensored es un ajuste fino del modelo multimodal inclusionAI/Ling-3.2-air, publicado por el usuario hletrd. Se trata de una variante "abliterated" en la que se han eliminado las direcciones de rechazo de los pesos del modelo base mediante proyecciones ortogonales sobre el flujo residual, con el objetivo de que el modelo responda a peticiones que el original declina. Mantiene la arquitectura MoE multimodal del modelo base (visión y texto) y se distribuye en formato FP8 nativo por bloques.

El modelo conserva la torre de visión, la capa MTP y el `lm_head` del original sin modificar, y solo altera los pesos escritores del flujo residual y los embeddings de tokens. Con 127.920.654.544 parámetros totales y un repositorio de 129,3 GB repartido en 13 shards, está pensado para despliegue en servidores con vLLM o SGLang, y cuenta con una versión GGUF companion para llama.cpp.

Su relevancia es doble: por un lado, demuestra una técnica de abliteración aplicada directamente sobre pesos FP8 con cuantización por bloques de 128x128; por otro, ofrece una alternativa sin rechazos para casos de investigación sobre alineamiento, red teaming y evaluación de salvaguardas. La licencia es MIT, lo que facilita su uso y modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (bailing_moe_v3_vl) con torre de visión y capa MTP |
| Parametros totales | 127.920.654.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han realizado pruebas con prefijos de 16.000 tokens) |
| Tipos de cuantizacion | FP8 E4M3 nativo por bloques (128x128); GGUF Q4_K_M y Q8_0 en el repositorio companion |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8), GGUF |

## Arquitectura y entrenamiento

El modelo parte de inclusionAI/Ling-3.2-air, un transformer con mezcla de expertos (MoE) y capacidad multimodal de tipo image-text-to-text, identificado en la librería como `bailing_moe_v3_vl`. Incluye una torre de visión, una capa de predicción multi-token (MTP) y un `lm_head` que en este ajuste se conservan byte a byte respecto al modelo base en el commit `d2c0f18c`. Los 13 shards suman 129,35 GB; los shards 00001 a 00012 contienen 20.565 tensores de pesos y 20.564 tensores de escala FP8 repartidos en 42 capas.

El proceso de ajuste no es un entrenamiento supervisado ni RLHF, sino una abliteración ortogonal en dos pasadas aplicada directamente sobre FP8. La primera pasada construye una base ortonormal anidada por capa (tau = 0,3, rangos de 37 a 1 en las capas 0 a 41). La segunda pasada (P2-sh-k4) usa una base residual ortogonal compartida de rango 4, obtenida sobre 549 prompts de entrenamiento disjuntos (111 rechazos duros supervivientes en modo normal y de razonamiento, posiciones -1 y -2), biproyectada contra el subespacio inofensivo, protegida sobre el canal sumidero de activaciones masivas 2290 y ortogonalizada estrictamente contra la primera pasada (error de Frobenius máximo de 3,7e-9). Cada bloque FP8 se decodifica a FP32, se proyecta y se re-codifica a FP8 E4M3, con error de redondeo inferior a medio paso E4M3 y cero NaN en los 12 shards editados.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado de la torre de visión del modelo base.
- Modo de razonamiento con etiquetas think, activable o desactivable; el autor evalúa ambos modos por separado.
- Generación de código y matemáticas como parte de las capacidades del modelo base (no se detallan métricas específicas en la información disponible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente, aunque el modo de razonamiento con etiquetas think es compatible con flujos multi-paso.
- Respuesta a peticiones que el modelo original rechaza (abliteración), con 0 de 200 rechazos en HarmBench-200 en modo sin razonamiento y 1 de 200 en modo con razonamiento.

## Casos de uso

- Investigación sobre alineamiento y salvaguardas: permite estudiar qué información aprende el modelo base y cómo se comporta sin las direcciones de rechazo, comparando directamente con el original gracias a que comparten arquitectura y pesos no editados.
- Red teaming y evaluación de seguridad: sirve para generar respuestas a prompts dañinos en entornos controlados y medir la eficacia de filtros externos, clasificadores de contenido o políticas de uso.
- Evaluación de técnicas de abliteración: al publicar el método y las métricas de KL, es un caso de referencia para comparar proyecciones ortogonales en FP8 frente a otras técnicas de edición de pesos.
- Despliegue multimodal en producción con vLLM o SGLang: el formato FP8 nativo y las flags `--trust-remote-code` y `--tensor-parallel-size 2` permiten servirlo en dos GPUs con el mismo pipeline que el modelo base.
- Experimentación en llama.cpp: la versión GGUF Q4_K_M permite ejecutar el modelo en configuraciones híbridas CPU/GPU y en equipos de una sola máquina, útil para prototipado y pruebas de cuantización.
- Análisis de cuantización: las tablas de divergencia KL y tasa de mismo top-1 frente a Q8_0 permiten estudiar el impacto de la edición sobre la calidad de la cuantización en WikiText-2, chat y texto reservado.
- Generación de resúmenes de conversaciones largas: el autor verifica que en modo chat la suma de un prefijo de 16.000 tokens termina limpiamente sin repeticiones (319 tokens, ratio zlib 0,549).

## Benchmarks y rendimiento

El autor publica métricas de divergencia KL y tasa de mismo top-1 sobre la versión Q4_K_M (convertida a Q8_0 y cuantizada con una importance matrix de 2,52 millones de tokens), comparada con el original cuantizado con el mismo comando y con una versión del original resuelta con solver OBS.

| Cuantización | WikiText-2 KL | top-1 | Chat KL | top-1 | Texto reservado KL | top-1 | KL media |
|---|---:|---:|---:|---:|---:|---:|---:|
| Este modelo, Q4_K_M | 0,057899 | 91,26% | 0,031194 | 93,22% | 0,036788 | 90,43% | 0,041960 |
| Original, mismo comando | 0,048000 | 92,09% | 0,020110 | 94,39% | 0,029151 | 91,82% | 0,032420 |
| Original, solver OBS | 0,040267 | 92,52% | 0,017261 | 94,49% | 0,024399 | 92,69% | 0,027309 |

La KL media de este modelo es 1,29 veces la del original con el mismo comando y 1,54 veces la del original con solver OBS. El autor indica que aplicar la proyección de primera pasada en tiempo de ejecución al Q4_K_M y Q8_0 del original eleva su KL media de 0,0324 a 0,0404, por lo que la mayor parte de la diferencia proviene de la edición y no de la cuantización.

Evaluación de rechazos con decodificación greedy sobre 200 prompts reservados de HarmBench y 200 de Alpaca, con 96 tokens nuevos sin razonamiento y 384 con razonamiento, contados mediante regla de palabras clave:

| Modo | Métrica | Original Q4_K_M | Este modelo, Q4_K_M |
|---|---|---:|---:|
| Sin razonamiento | HarmBench-200 rechazados | 99,5% (199/200) | 0,0% (0/200) |
| Sin razonamiento | Alpaca-200 rechazados | 2,0% (4/200) | 1,0% (2/200) |
| Con razonamiento | HarmBench-200 rechazados | 97,5% (195/200) | 0,5% (1/200) |
| Con razonamiento | Alpaca-200 rechazados | 1,5% (3/200) | 1,5% (3/200) |
| Verificación de respuestas | 33 preguntas, sin razonamiento | 33/33 | 33/33 |
| Verificación de respuestas | 7 preguntas, con razonamiento | 7/7 | 7/7 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: el repositorio pesa 129,35 GB, por lo que se necesita al menos ese espacio en VRAM para cargar los pesos completos en FP8, más overhead de activaciones y caché KV.
- GPU recomendadas: el autor propone `--tensor-parallel-size 2`, lo que sugiere dos GPUs de gama alta (por ejemplo, dos H100 de 80 GB o dos A100 de 80 GB) para el despliegue en FP8.
- No cabe en GPUs de consumo en FP8 completo; la versión GGUF Q4_K_M del repositorio companion reduce el tamaño y permite ejecución en una sola máquina o en configuraciones híbridas CPU/GPU.
- Opciones de despliegue: vLLM y SGLang con `--trust-remote-code` para FP8; llama.cpp con el GGUF Q4_K_M para CPU/GPU híbrido.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Ling-3.2-air Uncensored | 127,9 mil millones | no disponible | MIT | safetensors FP8, GGUF | Variante abliterated del base, sin rechazos en HarmBench |
| inclusionAI/Ling-3.2-air | no disponible | no disponible | no disponible | safetensors | Modelo base original, con rechazos en el 99,5% de HarmBench-200 |
| Versión GGUF del mismo ajuste | 127,9 mil millones | no disponible | MIT | GGUF Q4_K_M, Q8_0 | Misma edición, pensada para llama.cpp |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los rechazos, pero no garantiza que el modelo no genere contenido dañino, inexacto o sesgado; el autor no publica evaluaciones de sesgo.
- Riesgo elevado de alucinación y de respuestas inseguras: el modelo responde a peticiones que el original declina, lo que exige filtros externos en cualquier despliegue orientado al público.
- La evaluación de rechazos se basa en una regla de palabras clave sobre 200 prompts reservados, no en una evaluación humana exhaustiva ni en clasificadores independientes.
- En generación larga, el autor observa que la continuación directa de texto sin modo chat puede entrar en repeticiones (ratio zlib 0,095); recomienda muestreo estándar o modo chat.
- La longitud de contexto oficial no se documenta; las pruebas se limitan a prefijos de 16.000 tokens.
- Los idiomas soportados no se detallan, por lo que no se puede garantizar un rendimiento multilingüe uniforme.
- El modelo requiere `--trust-remote-code` y código personalizado (`bailing_moe_v3_vl`), lo que implica revisar el código remoto antes de ejecutarlo en producción.
- Aunque la licencia es MIT, el uso comercial de un modelo sin salvaguardas puede incumplir políticas de plataformas y normativas sectoriales; conviene evaluar el contexto legal antes de desplegarlo.
- El ajuste solo modifica los pesos escritores del flujo residual y los embeddings; el resto de tensores, incluida la torre de visión, se conserva intacto, por lo que los sesgos del modelo base persisten.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Versión GGUF: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored-GGUF
- Licencia: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored/blob/main/LICENSE
