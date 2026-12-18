# Drop-by-Drop/Qwen2.5-3B-DbyD-24W-2to4-FT

## Resumen

Qwen2.5-3B-DbyD-24W-2to4-FT es un checkpoint cuantizado del modelo Qwen2.5-3B desarrollado por el grupo Drop-by-Drop (autores: Liza Babaoglu, Shuangyi Chen y Ashish Khisti), presentado junto al articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks" (ICLR 2027, arXiv:2606.12876). Su rasgo diferencial es que un unico fichero de pesos permite ejecutar el modelo a 2, 3 o 4 bits por peso: las precisiones bajas son prefijos de las altas, de modo que se puede cambiar de bitwidth en tiempo de ejecucion sin recuantizar ni recargar el modelo en memoria.

El modelo base es Qwen2.5-3B, un transformer decoder-only de la familia Qwen2.5 con 1.702.607.872 parametros segun los metadatos del Hub (el nombre comercial "3B" redondea). La cuantizacion emplea 4 codebooks aditivos con codigos de 8 bits y grupos de 8 pesos, rotacion Block-Hadamard (bloque 256 con signos aleatorios), calibracion sobre WikiText-2 train (1024 secuencias de 4096 tokens) y fine-tuning KL tipo Matryoshka sobre 2 y 4 bits.

Es relevante porque propone una alternativa practica al problema de tener que mantener un checkpoint distinto por cada nivel de cuantizacion: un solo artefacto de 2,0 GB cubre el rango 2-4 bits, lo que simplifica el despliegue en entornos con restricciones de VRAM variables. La licencia heredada del modelo base (Qwen Research License) restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizacion aditiva multi-bitwidth DbyD |
| Parametros totales | 1.702.607.872 (metadatos del Hub; etiquetado comercial como 3B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 4096 tokens en la evaluacion publicada (la del modelo base Qwen2.5-3B es mayor, pero no se detalla en la ficha) |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso en un mismo checkpoint (medidos: 2.01, 3.01 y 4.02 bits/peso); 4 codebooks aditivos, codigos de 8 bits, grupos de 8 pesos |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License), solo uso no comercial |
| Formato de pesos | safetensors (libreria transformers, con modulo `dbyd_hf` incluido en el repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B, un transformer decoder-only con atencion causal estandar. Sobre esos pesos se aplica el metodo Drop-by-Drop: cuantizacion aditiva con 4 codebooks de codigos de 8 bits y agrupacion de 8 pesos, precedida de una rotacion Block-Hadamard (bloque de 256 elementos con signos aleatorios) que reduce valores atipicos antes de cuantizar. La calibracion se realiza con la particion de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens). Tras la calibracion capa por capa se aplica un fine-tuning KL tipo Matryoshka sobre los niveles de 2 y 4 bits, lo que permite que las representaciones de menor precision sean prefijos coherentes de las de mayor precision.

La innovacion principal es la propiedad de prefijo: el mismo artefacto se ejecuta a 2, 3 o 4 bits y se puede conmutar en caliente mediante `model.set_bits(n)` sin recargar pesos. El modelo se distribuye con un script propio (`dbyd_hf.load_dbyd`) que carga el checkpoint indicando `bits` y `max_bits`.

## Capacidades

- Generacion de texto conversacional en el pipeline `text-generation`, heredada del modelo base Qwen2.5-3B.
- Razonamiento, codigo y matematicas: capacidades propias de Qwen2.5-3B, aunque degradadas de forma creciente al bajar a 3 y 2 bits (ver perplejidades).
- Conmutacion dinamica de precision (2, 3 o 4 bits) en tiempo de ejecucion sin recargar el modelo.
- Compatibilidad con `transformers`, `text-generation-inference` y endpoints compatibles (tags del Hub).
- Capacidades multilingues, tool calling o modo thinking: no documentadas de forma especifica en la informacion disponible; dependen del modelo base.

## Casos de uso

- Despliegue con presupuesto de VRAM variable: un unico checkpoint de 2,0 GB permite arrancar a 4 bits en una GPU con holgura y bajar a 2 o 3 bits si la memoria disponible se reduce, sin gestionar artefactos distintos.
- Servicio de generacion de texto en GPUs de consumo: a 2 bits el modelo ocupa aproximadamente 0,43 GB en pesos, lo que lo hace viable en tarjetas de 8 GB o menos junto con la cache KV.
- Investigacion en cuantizacion: reproduccion de los resultados del articulo (perplejidad en WikiText-2 y C4 a 2, 3 y 4 bits) y comparacion con metodos de un solo bitwidth.
- Evaluacion de compromiso calidad/memoria: permite medir en el mismo modelo la caida de perplejidad al pasar de 4 a 3 y 2 bits (7,75 -> 9,05 -> 13,10 en WikiText-2) para decidir el nivel de produccion.
- Prototipado academico y no comercial: dado que la licencia Qwen Research prohibe el uso comercial, encaja en proyectos de investigacion, tesis y experimentos de laboratorio.
- Fine-tuning o adaptacion posterior: al estar en formato `transformers`/safetensors con script de carga propio, sirve como punto de partida para experimentos de destilacion o adaptacion sobre modelos cuantizados multi-precision.

## Benchmarks y rendimiento

Perplejidad publicada por el autor (contexto 4096, ejecucion unica; menor es mejor):

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 7,45 | 11,14 |
| 4 bits | 4,02 | 7,75 | 11,73 |
| 3 bits | 3,01 | 9,05 | 13,56 |
| 2 bits | 2,01 | 13,10 | 20,19 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros); el autor remite al articulo para metricas adicionales y comparaciones con el estado del arte.

## Requisitos de hardware

- VRAM estimada para pesos: ~0,86 GB a 4 bits, ~0,64 GB a 3 bits y ~0,43 GB a 2 bits (calculado a partir de 1.702.607.872 parametros y los bits/peso medidos); a esto se suma la cache KV para contexto de hasta 4096 tokens y el overhead de ejecucion.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente para inferencia a 2-4 bits con contexto 4096; para mayor throughput, A100, H100 o L40S.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores (RTX 3060 Ti, RTX 4060, RTX 3070, RTX 4070, RTX 4090) con margen para cache KV.
- Opciones de despliegue: `transformers` con el modulo `dbyd_hf` incluido en el repo (unica via documentada); los tags del Hub indican compatibilidad con `text-generation-inference` y endpoints, pero no se detalla el procedimiento. No hay soporte documentado para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Perplejidad WikiText-2 | Licencia |
|---|---|---|---|---|---|
| Qwen2.5-3B (base FP16) | 1,70 B | no disponible en la ficha | 16 bits | 7,45 | Qwen Research (no comercial) |
| Qwen2.5-3B-DbyD-24W-2to4-FT | 1,70 B | 4096 en evaluacion | 2/3/4 bits en un checkpoint | 13,10 / 9,05 / 7,75 | Qwen Research (no comercial) |
| Otros metodos de cuantizacion de un solo bitwidth | no disponible | no disponible | 2, 3 o 4 bits por separado | no disponible | no disponible |

No se dispone en la informacion proporcionada de cifras de GPTQ, AWQ u otros metodos comparables para este modelo base; el autor remite al articulo para la comparativa con el estado del arte.

## Limitaciones y advertencias

- Licencia Qwen Research: uso exclusivamente no comercial; cualquier despliegue en produccion comercial requiere autorizacion aparte.
- Degradacion notable de calidad a 2 bits: la perplejidad en WikiText-2 pasa de 7,75 (4 bits) a 13,10 (2 bits) y en C4 de 11,73 a 20,19, por lo que 2 bits no es recomendable para tareas sensibles a la precision.
- Los resultados publicados provienen de una unica ejecucion ("single run"), sin intervalos de confianza ni evaluaciones de tareas downstream.
- Riesgo de alucinacion inherente a un modelo de 1,7 B parametros, agravado por la cuantizacion; no hay evaluaciones de fidelidad factual en la informacion disponible.
- Idiomas soportados no documentados en la ficha; el comportamiento multilingue depende del modelo base y puede degradarse de forma desigual tras la cuantizacion.
- La carga requiere el script `dbyd_hf` incluido en el repositorio y una version concreta de `transformers`; no hay soporte documentado en motores de inferencia habituales como llama.cpp, Ollama o vLLM.
- El contexto evaluado es 4096 tokens; no se documenta el comportamiento a longitudes mayores.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-3B-DbyD-24W-2to4-FT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Articulo (arXiv): https://arxiv.org/abs/2606.12876
