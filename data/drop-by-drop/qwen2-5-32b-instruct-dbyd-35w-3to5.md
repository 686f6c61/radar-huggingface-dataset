# Drop-by-Drop/Qwen2.5-32B-Instruct-DbyD-35W-3to5

## Resumen

Qwen2.5-32B-Instruct-DbyD-35W-3to5 es una cuantizacion del modelo Qwen2.5-32B-Instruct de Alibaba, publicada por el proyecto Drop-by-Drop (DbyD). Su particularidad es que un unico checkpoint puede ejecutarse a 3, 4 o 5 bits por peso, con la propiedad de que las precisiones inferiores son prefijos de las superiores, de modo que el usuario puede cambiar de nivel de cuantizacion en tiempo de ejecucion sin recargar ni recuantizar los pesos.

El modelo base Qwen2.5-32B-Instruct es un transformer denso de 32.000 millones de parametros orientado a generacion de texto, conversacion, razonamiento, codigo y matematicas, con soporte nativo de tool calling y contexto largo. La version DbyD reduce el peso en disco a 22,6 GB (frente a los aproximadamente 65 GB en FP16) manteniendo un impacto medido en perplejidad relativamente contenido.

Es relevante ahora porque propone una alternativa practica al problema de servir un mismo modelo en distintos presupuestos de memoria: en lugar de mantener checkpoints separados en 8, 4 y 3 bits, un solo artefacto cubre el rango y permite degradacion controlada de precision segun la carga o el hardware disponible. El metodo acompania al articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5, base Qwen2.5-32B-Instruct) |
| Parametros totales | 21.074.744.320 segun metadatos del Hub (etiquetado como 32B por el autor) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (evaluado a 4096 tokens) |
| Tipos de cuantizacion | Cuantizacion aditiva con 5 codebooks, codigos de 8 bits, grupos de 8 pesos; ejecutable a 3, 4 o 5 bits por peso |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; requiere codigo de carga especifico de DbyD) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-32B-Instruct, un transformer denso de la familia Qwen2.5 con atencion por query y key/value agrupadas (GQA) y entrenamiento orientado a instrucciones. Sobre esos pesos se aplica la cuantizacion Drop-by-Drop, que representa cada grupo de 8 pesos como suma de codigos extraidos de 5 codebooks aditivos de 8 bits. La suma de codebooks permite construir representaciones de 3, 4 y 5 bits como prefijos anidados: los codigos de menor precision son un subconjunto de los de mayor precision, lo que habilita el cambio de bitwidth sin recargar el modelo.

El proceso de calibracion emplea rotacion Block-Hadamard (bloques de 256 con signos aleatorios) para reducir valores atipicos antes de cuantizar, y se calibra sobre el conjunto de entrenamiento de WikiText-2 con 1024 secuencias de 4096 tokens. La calibracion es exclusivamente capa por capa, sin ajuste fino extremo a extremo. No se especifican en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, ni si hubo RLHF o DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas de Qwen2.5-32B-Instruct.
- Razonamiento, resolucion de problemas matematicos y generacion de codigo (capacidades del modelo base; no se detallan evaluaciones en la informacion proporcionada).
- Soporte de tool calling y function calling, propio de la serie Instruct de Qwen2.5.
- Capacidad de agentes y razonamiento multi-paso, heredada del modelo base.
- Capacidades multilingues: no disponibles en los metadatos de esta ficha (el modelo base Qwen2.5 soporta multiples idiomas, pero no se confirma aqui).
- Capacidad diferencial: ejecucion a precision variable (3, 4 o 5 bits por peso) con un unico checkpoint y cambio en caliente mediante `set_bits()`.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Despliegue con presupuesto de VRAM variable: el mismo checkpoint puede servirse a 5 bits en una GPU con mas memoria o degradarse a 3 bits cuando la carga concurrente exige reducir huella, sin mantener artefactos duplicados.
- Inferencia en una unica GPU consumer de gama alta: a 3 bits el modelo ocupa aproximadamente 12 GB de pesos, lo que permite ejecutarlo en GPUs de 24 GB (RTX 4090, RTX 3090) junto con cache KV y overhead.
- Servidores de desarrollo y pruebas A/B de precision: comparar calidad de salida entre 3, 4 y 5 bits sobre el mismo modelo y prompts, util para decidir el nivel de cuantizacion en produccion.
- Asistentes conversacionales con tool calling: al conservar el formato Instruct y las capacidades de function calling del base, puede integrarse en pipelines de atencion al cliente o automatizacion de tareas con llamadas a APIs.
- Generacion de codigo asistida en entornos con memoria limitada: el nivel de 4 bits ofrece un equilibrio entre perplejidad (5,20 en WikiText-2) y huella de memoria para integracion en IDE o pipelines de CI/CD.
- Investigacion en cuantizacion: el checkpoint sirve como referencia reproducible del metodo DbyD para comparar con otras tecnicas (GPTQ, AWQ, etc.) en tareas de evaluacion de perplejidad y generacion.
- Prototipado de agentes multi-paso en estaciones de trabajo con una sola GPU: la ventana de contexto del base y el soporte de razonamiento multi-paso permiten orquestar tareas encadenadas sin infraestructura distribuida.

## Benchmarks y rendimiento

Perplejidad medida por el autor del checkpoint (contexto 4096, ejecucion unica):

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 4,91 | 8,73 |
| 5 bits | 5,00 | 4,99 | 8,79 |
| 4 bits | 4,00 | 5,20 | 8,98 |
| 3 bits | 3,00 | 5,77 | 9,49 |

El autor advierte de que los numeros provienen de una sola ejecucion y remite al articulo para varianza entre ejecuciones, metricas adicionales y comparaciones con metodos del estado del arte. No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para pesos: aproximadamente 12 GB a 3 bits, 16 GB a 4 bits y 20 GB a 5 bits, calculada sobre los 21.074.744.320 parametros de los metadatos; hay que sumar cache KV y overhead de ejecucion (no cuantificado en la informacion disponible).
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para servir a 5 bits con contexto amplio; una RTX 4090 o RTX 3090 (24 GB) es suficiente para 3 o 4 bits con contexto moderado.
- Cabe en GPU consumer: si, en tarjetas de 24 GB a 3 o 4 bits; a 5 bits queda muy justo en 24 GB y es mas seguro en 32 GB o superiores.
- Opciones de despliegue: la carga requiere el codigo del repositorio GitHub liza-babaoglu/Drop-by-Drop (`load_dbyd`); la model card menciona compatibilidad con transformers y text-generation-inference, pero no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-32B-Instruct-DbyD-35W-3to5 | 21,07B (metadatos) | No disponible | 3/4/5 bits en un checkpoint | Apache-2.0 | Hugging Face, requiere codigo DbyD |
| Qwen2.5-32B-Instruct (base) | 32B (nominal) | No disponible en esta ficha | FP16/BF16 nativo | Apache-2.0 | Hugging Face, transformers estandar |
| Cuantizaciones estaticas de Qwen2.5-32B (GPTQ/AWQ, 4 bits) | 32B nominal | Depende del checkpoint | Un bitwidth fijo por checkpoint | Apache-2.0 (segun base) | Hugging Face, amplio soporte en vLLM/TGI |

La ventaja diferencial de DbyD frente a cuantizaciones estaticas es la precision conmutable en caliente y un unico artefacto de 22,6 GB; la desventaja es la dependencia de codigo de carga propio y una menor madurez de integracion en motores de inferencia estandar.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: la perplejidad en WikiText-2 sube de 4,91 (FP16) a 5,77 a 3 bits, un 17,5 % de incremento.
- Los resultados publicados son de una sola ejecucion; el propio autor remite al articulo para la varianza entre ejecuciones.
- Requiere codigo de carga especifico (`hf.dbyd_hf.load_dbyd`) desde el repositorio GitHub; no hay garantia de funcionamiento con cargadores estandar de transformers, vLLM, llama.cpp u Ollama.
- No se documentan evaluaciones de tareas (razonamiento, codigo, matematicas) ni comparativas con metodos del estado del arte en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar del base Qwen2.5, hereda los sesgos del mismo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es esperable que aumente al bajar a 3 bits, aunque no hay datos que lo confirmen.
- Idiomas soportados: no disponibles en los metadatos de esta ficha.
- Licencia Apache-2.0 permite uso comercial, pero los pesos han sido modificados por cuantizacion; conviene verificar el cumplimiento de la licencia del modelo base.
- El checkpoint fue creado en diciembre de 2026 y tiene 100 descargas y 0 likes: es un artefacto de investigacion con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-32B-Instruct-DbyD-35W-3to5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Codigo de carga (GitHub): https://github.com/liza-babaoglu/Drop-by-Drop
- Articulo (arXiv): https://arxiv.org/abs/2606.12876
