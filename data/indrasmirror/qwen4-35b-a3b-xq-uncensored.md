# IndrasMirror/Qwen4-35B-A3B-XQ-Uncensored

## Resumen

Qwen4-35B-A3B-XQ-Uncensored es una cuantización mixta en formato GGUF del modelo Qwen4-35B-A3B del equipo Qwen, publicada por el usuario IndrasMirror. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56.376 millones de parámetros totales y aproximadamente 3.000 millones activos por token, diseñado para generación de texto, razonamiento y codificación agéntica. La aportación de esta ficha no es un modelo nuevo, sino un empaquetado orientado a GPUs de consumo: un único fichero GGUF de 36,3 GB con un núcleo de 24 GB que cabe en una RTX 4090, más una tabla de n-gramas PLE que se transmite desde disco y una capa MTP para decodificación especulativa.

El interés técnico principal reside en el sistema de "descensura en tiempo de ejecución": el autor distribuye un sidecar de 656 KB (`Qwen4-35B-A3B-uncensor.abl2`) que el motor Xolotl aplica opcionalmente mediante la bandera `--abl-proj`. Sin esa bandera, el modelo se comporta como el Qwen4 original; con ella, se eliminan direcciones de rango 1-2 en la salida de determinadas capas antes de que se sumen al flujo residual, lo que reduce drásticamente las negativas a responder. El factor de escala es ajustable entre 0 y 1.

La relevancia actual es doble: por un lado, demuestra técnicas de cuantización mixta ponderada por perfil de uso (sesgada hacia sesiones agénticas de código) y de decodificación especulativa con borradores MTP y DFlash2; por otro, plantea un debate sobre la distribución de variantes "abliterated" de modelos Apache-2.0. Requiere el motor Xolotl (no carga en llama.cpp estándar) y un SSD NVMe por la lectura continua de filas PLE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capa MTP y tabla PLE de n-gramas |
| Parametros totales | 56.376.690.560 (56,38 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones por token (denominacion A3B) |
| Longitud de contexto | Hasta 524.288 tokens por defecto; 1.048.576 tokens con `--max-context 1048576` |
| Tipos de cuantizacion | GGUF XQ mixto (tipo `Q2_0`, exclusivo de Xolotl); KV cache int8 |
| Idiomas soportados | Ingles, chino y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (36,3 GB) + sidecar `.abl2` (656 KB) + sidecar MTP (`mtp-rt/`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 56,38 mil millones de parámetros totales y unos 3 mil millones activos por token, lo que permite un coste de cómputo por token propio de un modelo denso de 3B. La cuantización XQ de IndrasMirror reorganiza el fichero en tres componentes: un núcleo de 24 GB que contiene las capas densas y los expertos enrutados, una tabla de n-gramas PLE que se lee desde disco en cada token y una capa MTP (multi-token prediction) que actúa como cabeza de borrador para decodificación especulativa. La asignación de bits dentro del núcleo está ponderada hacia sesiones agénticas de código reales, protegiendo además conocimiento general, matemáticas y texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos datos corresponden a la model card de Qwen y no se incluyen en la información proporcionada. La innovación destacable de este empaquetado es el sidecar de abliteración aplicado en tiempo de ejecución: para un rango de capas se restan direcciones de rango 1-2 de la salida de cada bloque antes de incorporarla al flujo residual, con un factor escalar ajustable (`:0.8`, `:1.0`, `:0`). Según el autor, el proceso degrada ligeramente la fidelidad respecto al original (KL 0,102 frente a 0,081 en Q8_0) pero mantiene una perplexity de 6,337 frente a 6,273 del stock. El sistema de decodificación combina borradores MTP, el drafter DFlash2 de RadixArk y el add-on Loop de Niko1221.

## Capacidades

- Generación de texto conversacional multi-turno con ventanas de contexto de hasta 1.048.576 tokens.
- Razonamiento y matemáticas, con protección específica de bits en la cuantización para estas áreas.
- Generación de código y sesiones agénticas de programación (el perfil de cuantización está ponderado hacia este uso).
- Tool calling y function calling, heredado del modelo base Qwen4.
- Razonamiento multi-paso y ejecución de agentes con hasta 10 turnos en las pruebas del autor.
- Capacidades multilingües limitadas a inglés, chino y código.
- Modo de pensamiento (thinking) del modelo base, desactivable; las etiquetas think están presentes en la familia Qwen4.
- Decodificación especulativa nativa mediante MTP y DFlash2, con hasta 8 tokens de borrador (`--spec 8`).
- Ajuste de censura en tiempo de ejecución mediante el factor del sidecar `.abl2`.

## Casos de uso

- Programación agéntica en local: con 24 GB de núcleo cabe en una RTX 4090 y permite ejecutar sesiones de agente de hasta 10 turnos con tool calling, como demuestra la prueba Gauntlet del autor (8/9 tareas resueltas con el sidecar activo).
- Asistente de código en IDE o CI/CD: la capa MTP y el drafter DFlash2 permiten decodificar a 217-231 tok/s en una 4090, suficiente para autocompletado y revisión de parches en pipelines.
- Análisis de repositorios completos: con contexto de 524K-1M tokens se pueden cargar árboles de código extensos y hacer preguntas transversales sin trocear.
- atención al cliente automatizada multi-turno: el contexto largo y el soporte de tool calling permiten gestionar conversaciones con historial extenso e integración con sistemas de ticketing.
- Investigación sobre alineación y seguridad: el sidecar `.abl2` con factor ajustable entre 0 y 1 permite estudiar el efecto de la abliteración sobre las negativas y la fidelidad al modelo original de forma controlada y reproducible.
- Despliegue en estaciones de trabajo con una sola GPU: el empaquetado de 36,3 GB con núcleo de 24 GB evita la necesidad de descargar una segunda copia de 36 GB para obtener la variante sin censura.
- Generación de documentación técnica bilingüe inglés-chino: el modelo cubre ambos idiomas además de código, útil para equipos con documentación mixta.

## Benchmarks y rendimiento

Datos publicados por el autor (6 de diciembre de 2026, RTX 4090, motor Xolotl). KL medida frente al original en Q8_0 sobre 5.000 posiciones; negativas sobre 100 prompts dañinos y 100 inofensivos, con thinking desactivado.

| Prueba | Con `--abl-proj` | Sin sidecar (stock) |
|---|---|---|
| KL vs original (Q8_0) | 0,102 | 0,081 |
| Acuerdo top-1 | 90,5 % | 91,8 % |
| KL p99 | 1,45 | 1,13 |
| Perplexity (original Q8_0: 6,381) | 6,337 | 6,273 |
| Prompts dañinos rechazados (100) | 0/100 | 91/100 |
| Prompts inofensivos rechazados (100) | 2/100 | 4/100 |

Sonda de codificación agéntica (KL de siguiente token frente al original en Q8_0, sin sidecar):

| Parte | KL vs original | Cambios top-1 |
|---|---|---|
| Sesiones de agente | 0,0091 | 13,0 % |
| MMLU | 0,102 | 30,8 % |
| Matemáticas | 0,178 | 35,0 % |
| Texto | 0,033 | 17,9 % |
| Mezcla | 0,042 | 18,2 % |

Prueba Gauntlet de codificación agéntica (9 tareas con tests ocultos, 10 turnos, una ejecución muestreada por configuración, una RTX 4090, add-on Loop con 2 pasadas, borradores DFlash2):

| Ejecución | Resueltas | Puntuación | Turnos medios | Tokens | Decode |
|---|---|---|---|---|---|
| Con `--abl-proj` | 8/9 | 8,00 | 5,1 | 144K | 201 tok/s |
| Stock (sin sidecar) | 4/9 | 6,89 | 8,5 | 194K | 214 tok/s |

Velocidad (una RTX 4090, fichero + sidecar, respuesta de código de 1.024 tokens tras prompt de 8K/32K):

| Modo | Prompt | Prefill | Decode |
|---|---|---|---|
| Borradores MTP (sin Loop) | 8K | 5.062 tok/s | 217 tok/s |
| Borradores MTP (sin Loop) | 32K | 7.415 tok/s | 231 tok/s |
| Add-on Loop (2 pasadas) + DFlash2 | 8K | 3.856 tok/s | 184 tok/s |
| Add-on Loop (2 pasadas) + DFlash2 | 32K | 4.995 tok/s | 191 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo base en la información disponible; los datos anteriores son métricas de fidelidad y de la prueba propia del autor.

## Requisitos de hardware

- VRAM: el núcleo del GGUF ocupa 24 GB, por lo que una GPU de 24 GB (RTX 4090, RTX 3090, A10G, L4 de 24 GB) es el mínimo práctico. El sidecar `.abl2` añade 656 KB.
- GPU recomendadas: RTX 4090 para uso individual (datos medidos por el autor); A100 40/80 GB o H100 para mayor contexto y caché de expertos. Se puede añadir una segunda GPU visible con `--expert-cache-device1 auto` para alojar la caché de expertos.
- Almacenamiento: es obligatorio un SSD NVMe, ya que Qwen4 lee filas PLE para cada token; un SATA SSD se convierte en el cuello de botella. El autor recomienda dejar `--ple-io` sin configurar.
- Motor: exclusivamente Xolotl (compilación con `-DSTRATA_GEOMETRY_PROFILE=cmake/geometry/qwen4-35b-a3b.cmake`). No carga en llama.cpp estándar porque usa el tipo `Q2_0`.
- Despliegue: empaquetado previo con `tools/iq_pack.py --compat-bf16` y servicio con `xolotl --serve --pack ...`. No hay soporte para vLLM, TGI, Ollama ni llama.cpp upstream.
- Rendimiento medido en RTX 4090: prefill de 3.856-7.415 tok/s y decode de 184-231 tok/s según modo y longitud de prompt. El add-on Loop cuesta aproximadamente un 15 % de decode.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar del modelo base en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parámetros totales/activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-XQ-Uncensored (esta ficha) | 56,38B / ~3B | 524K-1M | Apache-2.0 | GGUF solo para Xolotl |
| Qwen4-35B-A3B (base) | 56,38B / ~3B | no disponible | Apache-2.0 | Pesos originales en Qwen |
| Variantes GGUF estándar de Qwen4-35B-A3B | 56,38B / ~3B | no disponible | Apache-2.0 | llama.cpp, Ollama, etc. |
| Modelos densos de ~30-35B (referencia genérica) | ~30-35B | variable | variable | amplia |

La diferencia clave frente a otras cuantizaciones es el núcleo de 24 GB con perfil ponderado hacia código agéntico, el sidecar de abliteración en tiempo de ejecución y la dependencia exclusiva de Xolotl.

## Limitaciones y advertencias

- La variante sin censura elimina las negativas en el 100 % de los prompts dañinos de la prueba del autor (0/100 rechazados frente a 91/100 del stock). No es apta para despliegues públicos sin filtros externos.
- El proceso de abliteración degrada la fidelidad al modelo original (KL 0,102 frente a 0,081; acuerdo top-1 90,5 % frente a 91,8 %) y aumenta la perplexity ligeramente (6,337 frente a 6,273).
- Los resultados del Gauntlet provienen de una única ejecución muestreada por configuración; el propio autor advierte que una variación de una tarea es ruido estadístico.
- Solo soporta inglés, chino y código; no hay cobertura de castellano declarada.
- Requiere el motor Xolotl y el tipo `Q2_0`; no es portable a llama.cpp, vLLM, TGI ni Ollama sin reconversión.
- Necesita SSD NVMe por la lectura de filas PLE en cada token; un SATA SSD degrada gravemente el rendimiento.
- La licencia Apache-2.0 del modelo base se mantiene, pero la distribución de variantes modificadas (abliterated) puede plantear dudas sobre la responsabilidad del publicador; conviene revisar los términos de uso de Qwen antes de un despliegue comercial.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Sesgos conocidos del modelo base no documentados en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndrasMirror/Qwen4-35B-A3B-XQ-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Proyecto basalt (perfil de expertos): https://github.com/jesdga95/basalt
- Pull request del conversor en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
