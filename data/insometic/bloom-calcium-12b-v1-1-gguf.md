# Insometic/Bloom-Calcium-12B-v1.1-GGUF

## Resumen

Bloom Calcium 12B v1.1 es un modelo de lenguaje de 12.000 millones de parametros afinado sobre `google/gemma-4-12b-it` y distribuido en formato GGUF cuantizado (imatrix Q4_K_M) por el autor independiente Insometic. Su objetivo es ofrecer razonamiento estructurado e instruccion-following de alta fidelidad en un unico paso de inferencia, sin pipelines de verificacion externos, y con un consumo de VRAM que lo mantiene por debajo de los 12 GB en contextos de hasta 8K tokens. Es, por tanto, una propuesta orientada al despliegue local en LM Studio, Ollama y llama.cpp sobre GPUs de consumo.

La relevancia del modelo reside en su empaquetado: parte de una arquitectura Gemma 4 de 48 capas y 12B parametros, la cuantiza a 6,87 GiB (4,95 bits por peso) y reporta metricas de instruccion y matematicas medidas directamente contra `llama-server`, con latencias y protocolo de muestreo documentados. El autor declara modos de pensamiento integrados (`/fast`, estandar y `/deep`) y una plantilla de chat nativa de Gemma 4 sin inyeccion de identidad.

La ficha se basa exclusivamente en la model card publicada; los datos no presentes en ella se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4` (transformer, 48 capas) |
| Parametros totales | 12B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8K tokens (contexto evaluado; maximo nativo no disponible) |
| Tipos de cuantizacion | imatrix Q4_K_M (4,95 BPW, 667 tensores) |
| Idiomas soportados | en, de, fr, es, zh, multilingual |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre `google/gemma-4-12b-it`, un transformer denso de 12.000 millones de parametros y 48 capas. La model card no detalla la composicion del dataset de preentrenamiento ni el volumen de tokens, y tampoco especifica el proceso exacto de alineacion; las etiquetas del repositorio mencionan DPO e instruction-following, lo que sugiere un ajuste supervisado seguido de optimizacion por preferencias, aunque los detalles concretos (numero de pares, mezcla de datos, hiperparametros) no estan disponibles.

La innovacion destacable no esta en la arquitectura sino en el proceso de cuantizacion y en el comportamiento del modelo. Se emplea cuantizacion imatrix Q4_K_M con 667 tensores y 4,95 bits por peso, generando un archivo de 6,87 GiB. El autor subraya que la plantilla de chat nativa de Gemma 4 (`<|turn>`, canal de pensamiento, `<turn|>`) se mantiene sin modificaciones, que no hay inyeccion de identidad codificada y que el modelo respeta prompts de sistema externos. Ademas, el modelo funciona con `repeat_penalty = 1.0` y `dry_multiplier = 0.0` sin degradar la ortografia alemana (umlauts, eszett, palabras compuestas), y ofrece modos de pensamiento seleccionables mediante prefijo `/fast` o mediante el presupuesto de razonamiento del servidor.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat nativa de Gemma 4.
- Razonamiento estructurado con canal de pensamiento interno y autoverificacion en modos estandar y `/deep`.
- Modo `/fast` para respuestas directas de baja latencia con el razonamiento desactivado.
- Instruction-following estricto, medido con IFEval (90,9% prompt-strict, 93,6% instruction-strict).
- Razonamiento matematico con extraccion de respuesta en formato `\boxed{...}`.
- Capacidades multilingues en ingles, aleman, frances, espanol y chino, con especial cuidado en la ortografia alemana.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modelo esta disenado para pasada unica.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Asistente local de escritorio: con 6,87 GiB de pesos y un pico de 9,95 GiB a 4K de contexto, el modelo cabe en GPUs de consumo de 12 GB y permite un asistente conversacional privado en LM Studio u Ollama sin conexion a la nube.
- Razonamiento matematico asistido: su 81,8% en MATH-500 y su capacidad de extraer respuestas en `\boxed{}` lo hacen adecuado para tutoria de problemas de nivel 1 a 3 (por encima del 90% de acierto) en entornos educativos locales.
- Generacion de texto multilingue en aleman: el modelo mantiene umlauts y palabras compuestas con `repeat_penalty = 1.0`, lo que lo hace util para redaccion y correccion en aleman sin artefactos ortograficos.
- Cumplimiento estricto de formatos: con un 93,6% en IFEval instruction-strict, sirve para tareas que exigen seguir restricciones de formato (longitud, estructura, palabras prohibidas) en pipelines de generacion de informes.
- Despliegue en entornos con VRAM limitada: al caber en 8K de contexto con 11,56 GiB, es viable en estaciones de trabajo con una sola GPU de 12 GB para tareas de inferencia por lotes pequenos.
- Prototipado de agentes con razonamiento controlado: los modos `/fast`, estandar y `/deep` permiten ajustar el presupuesto de razonamiento (`--reasoning-budget` entre 0 y 2048) segun la latencia tolerada, util para integrar en flujos de decision con timeout.
- Evaluacion comparativa local: su protocolo de benchmarks documentado (temperatura, top_p, top_k, semilla) facilita reproducir resultados y comparar cuantizaciones en el mismo hardware.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos contra `llama-server` en pasada unica con `temperature = 0.3`, `top_p = 0.9`, `top_k = 40`, `repeat_penalty = 1.0`, `dry_multiplier = 0.0`, `seed = 42`, `-c 8192 -ngl all -fa on -np 1`.

| Benchmark | v6.3 (pipeline externo) | v1.1 (pasada unica) | Delta |
|---|---|---|---|
| IFEval prompt-strict (541) | 67,3% (364/541) | 90,9% (492/541) | +23,6 pp |
| IFEval instruction-strict (834) | 75,8% (632/834) | 93,6% (781/834) | +17,8 pp |
| MATH-500 (500) | 77,4% (387/500) | 81,8% (409/500) | +4,4 pp |

Desglose de MATH-500 por dificultad:

| Nivel | Aciertos | Precision |
|---|---|---|
| Nivel 1 | 41/43 | 95,3% |
| Nivel 2 | 86/90 | 95,6% |
| Nivel 3 | 95/105 | 90,5% |
| Nivel 4 | 102/128 | 79,7% |
| Nivel 5 | 85/134 | 63,4% |

Detalles de ejecucion: IFEval con `--reasoning-budget 768` y `max_tokens = 2048`, latencia media de 10,05 s por prompt; MATH-500 con `--reasoning-budget 2048` y `max_tokens = 4096`, latencia media de 21,25 s por problema y tasa de extraccion parseable de `\boxed{}` del 87,4% (437/500). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 9,95 GiB a 4K de contexto (delta de modelo de 7,87 GiB) y 11,56 GiB (11.837 MiB) a 8K de contexto, medidos con `nvidia-smi` durante una ejecucion completa de 4,5 horas.
- Tamano en disco: 6,87 GiB (7.381.383.328 bytes).
- GPU recomendadas: cualquier GPU con 12 GB o mas de VRAM para contexto de 8K; con 10 GB se puede operar a 4K. No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- GPU de consumo: si, cabe en tarjetas de 12 GB (por ejemplo, gama RTX xx70/xx80 con 12 GB o superior) a contexto de 4K-8K.
- Opciones de despliegue: LM Studio, Ollama y llama.cpp (`llama-server`), con `--jinja` habilitado para la plantilla nativa.
- Latencia y throughput: 10,05 s por prompt en IFEval y 21,25 s por problema en MATH-500 con la configuracion indicada; throughput en tokens por segundo no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A continuacion se comparan unicamente los datos conocidos del modelo base y del propio modelo.

| Modelo | Parametros | Contexto | Formato | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| Bloom Calcium 12B v1.1 (Q4_K_M) | 12B | 8K evaluado | GGUF | Gemma | IFEval 90,9%/93,6%; MATH-500 81,8% |
| google/gemma-4-12b-it | 12B | no disponible | safetensors (presumible) | Gemma | no disponible en esta ficha |
| Alternativas de 12B en GGUF | no disponible | no disponible | GGUF | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia Gemma Terms of Use: el uso comercial esta sujeto a las condiciones de Google, que incluyen obligaciones de atribucion y restricciones de uso aceptable; conviene revisarlas antes de produccion.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de veracidad; como todo modelo generativo, puede producir contenido incorrecto, especialmente en MATH-500 nivel 5 (63,4% de acierto).
- Tasa de parseo incompleta: solo el 87,4% de las respuestas de MATH-500 produjeron extraccion valida de `\boxed{}`, lo que implica un 12,6% de salidas no parseables en ese formato.
- Dependencia de configuracion: el autor exige `repeat_penalty = 1.0` y `dry_multiplier = 0.0`; otros valores pueden degradar la ortografia alemana y el instruction-following.
- Idiomas: aunque se declaran cinco idiomas, los benchmarks solo cubren ingles; el rendimiento real en espanol, frances y chino no esta medido.
- Contexto: la evaluacion se limita a 8K tokens; el maximo nativo de la arquitectura no se especifica y no hay datos de degradacion mas alla de esa ventana.
- Sesgos: no se documenta ninguna evaluacion de sesgos ni de seguridad en la informacion disponible.
- Tool calling y agentes: no se confirma soporte explicito, por lo que no debe asumirse en disenos de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Insometic/Bloom-Calcium-12B-v1.1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Benchmark IFEval: https://huggingface.co/datasets/google/IFEval
- Benchmark MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Terminos de licencia Gemma: no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
