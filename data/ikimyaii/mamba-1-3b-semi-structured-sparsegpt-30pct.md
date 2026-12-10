# ikimyaii/Mamba-1.3B-semi-structured-SparseGPT-30pct

## Resumen

Mamba-1.3B-semi-structured-SparseGPT-30pct es una variante podada del modelo base fla-hub/mamba-1.3B-100B, publicado por el usuario ikimyaii en Hugging Face. Se trata de un checkpoint de Mamba de 1.334.740.992 parámetros al que se le ha aplicado una poda one-shot (sin reentrenamiento posterior) hasta alcanzar una dispersión semi-estructurada del 30 %, medida en 0,2939 sobre los pesos finales. El autor lo presenta explícitamente como una línea base para sus modelos de la familia EHWS, no como una reproducción del método SparseGPT publicado.

La innovación metodológica es acotada pero concreta: se parte del código oficial de `fasterprune` y se modifica únicamente la máscara, de modo que dentro de cada bloque de 128 columnas cada fila poda el mismo número de sus entradas de menor magnitud según la regla w²/[H⁻¹]²ⱼⱼ de SparseGPT, con M igual al tamaño del bloque. El resultado es que todas las filas de cada capa podada tienen idéntico número de elementos no nulos, lo que equilibra perfectamente la carga de trabajo por fila en kernels dispersos.

El interés práctico reside en que demuestra que es posible aplicar poda estructurada a arquitecturas de espacio de estados (SSM) como Mamba con una degradación mínima: la perplejidad en WikiText-2 pasa de 10,03 a 10,32 y en C4 de 14,12 a 14,55, mientras la media de precisión zero-shot apenas cae de 0,4350 a 0,4339. El proceso completo de poda requirió 5,2 minutos en una única A100 de 40 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (SSM selectivo, no transformer) |
| Parametros totales | 1.334.740.992 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base se evaluó con secuencias de 2.048 tokens en calibración) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; el autor advierte que Mamba desborda en fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dispersion | 30 % semi-estructurada (medida: 0,2939) |
| Modelo base | fla-hub/mamba-1.3B-100B |
| Tamano del repositorio | 2,7 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mamba del checkpoint base fla-hub/mamba-1.3B-100B, un SSM selectivo con estado recurrente que sustituye la atención por un mecanismo de selección dependiente de la entrada. Sobre esa base no se realiza ningún entrenamiento adicional: la intervención consiste exclusivamente en una poda one-shot con calibración, ejecutada con el código oficial de `fasterprune` y una modificación propia de la máscara.

La calibración emplea el cargador oficial con 128 secuencias de C4 de 2.048 tokens y semilla 0. Los bloques se podan en orden, de modo que cada bloque se calibra sobre las salidas de los bloques ya podados anteriores, replicando el comportamiento de los drivers oficiales. El recorrido de capas es código nuevo (los drivers oficiales solo soportan OPT y LLaMA), mientras que las matemáticas de poda son las oficiales. Se podan todas las capas lineales internas de los bloques (`in_proj`, `x_proj`, `out_proj`); `dt_proj` se mantiene denso (aproximadamente el 2 % de los pesos lineales de cada bloque), igual que `conv1d`, `A_log` y `D`. Los embeddings y `lm_head` permanecen densos. Los pesos se podaron en bfloat16 y el proceso completo tardó 5,2 minutos en una A100 de 40 GB.

## Capacidades

- Generación de texto autoregresiva mediante el mecanismo de estado recurrente de Mamba.
- Razonamiento y respuesta a preguntas evaluables con lm-evaluation-harness (ARC, BoolQ, HellaSwag, OpenBookQA, RTE, Winogrande).
- Modelado de lenguaje y cálculo de perplejidad sobre WikiText-2 y C4.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre poda de SSM: sirve como línea base reproducible para comparar técnicas de poda semi-estructurada en arquitecturas Mamba frente a los modelos EHWS del mismo autor, con métricas de perplejidad y zero-shot ya publicadas.
- Evaluación de kernels dispersos: al garantizar que cada fila de cada capa podada tenga el mismo número de elementos no nulos (verificado en 192 capas), permite medir el equilibrio de carga de kernels sparse sin el sesgo que introducen máscaras irregulares.
- Despliegue con restricciones de memoria: al reducir un 30 % los pesos de las capas lineales internas, el checkpoint de 2,7 GB puede alojarse en GPUs de consumo con menos VRAM que el modelo denso equivalente, aunque la ganancia real depende del soporte de kernels dispersos.
- Experimentos de inferencia de secuencias largas: la naturaleza recurrente de Mamba, sin atención cuadrática, lo hace adecuado para probar generación sobre contextos extensos en entornos de investigación.
- Reproducción de experimentos de poda: el autor documenta el protocolo de calibración (128 secuencias de C4 de 2.048 tokens, semilla 0, orden de bloques) lo que facilita replicar o extender el método con otros ratios de dispersión.
- Benchmarking de robustez a la poda: las tablas de perplejidad y zero-shot permiten cuantificar cuánto degrada una poda del 30 % a un modelo de 1,3B, útil para decidir umbrales de compresión en pipelines de producción.

## Benchmarks y rendimiento

Perplejidad con el protocolo de evaluación de ELSA (conjuntos de test WikiText-2 y C4, fórmula propia), en bfloat16:

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (base) | 10,03 | 14,12 |
| Este modelo (30 % sparsity) | 10,32 | 14,55 |

Precisión zero-shot con lm-evaluation-harness:

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2329 | 0,2389 |
| arc_easy | 0,5644 | 0,5577 |
| boolq | 0,6040 | 0,6061 |
| hellaswag | 0,3898 | 0,3840 |
| openbookqa | 0,1980 | 0,1980 |
| rte | 0,5343 | 0,5343 |
| winogrande | 0,5217 | 0,5185 |
| Media | 0,4350 | 0,4339 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,7 GB en bfloat16; se requiere al menos esa cantidad más el overhead de activaciones y estado recurrente. No se dispone de cifras medidas de VRAM pico.
- GPU recomendadas: A100 40 GB fue la empleada para la poda; para inferencia no se especifican modelos concretos.
- GPU de consumo: el tamaño de 1,3B parámetros en bf16 (2,7 GB) es compatible en principio con GPUs de consumo de 8 GB o más, aunque no se ha verificado en la información disponible.
- Opciones de despliegue: el autor indica cargar con `flash-linear-attention` instalado (`import fla`) y `AutoModelForCausalLM.from_pretrained(...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte que Mamba desborda en fp16, por lo que la inferencia debe hacerse en bfloat16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Mamba-1.3B, 30 % sparsity) | 1,33B | no disponible | 10,32 | no disponible | Hugging Face |
| fla-hub/mamba-1.3B-100B (denso) | 1,33B | no disponible | 10,03 | no disponible | Hugging Face |
| Modelos EHWS del mismo autor | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al modelo base denso y a la familia EHWS referenciada por el autor, ya que no se han proporcionado datos de otras alternativas comparables.

## Limitaciones y advertencias

- No es una reproducción del SparseGPT publicado: la máscara se modifica con una restricción por fila, por lo que los resultados no son directamente comparables con los del paper original.
- La poda es one-shot, sin reentrenamiento; no se ha evaluado si un fine-tuning posterior recuperaría la pérdida de perplejidad.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor o al modelo base.
- Idiomas soportados no documentados; el modelo base se entrenó presumiblemente en inglés (calibración sobre C4), pero no se confirma.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad ni de sesgos.
- Mamba desborda en fp16: la inferencia debe realizarse en bfloat16, lo que limita su uso en hardware sin soporte bf16.
- El soporte de kernels dispersos depende del framework; sin kernels sparse el ahorro de memoria es el único beneficio real.
- Solo se han verificado 192 capas para el equilibrio por fila; no se documenta el comportamiento en otras configuraciones.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/Mamba-1.3B-semi-structured-SparseGPT-30pct
- Modelo base: https://huggingface.co/fla-hub/mamba-1.3B-100B
- Repositorio flash-linear-attention: no disponible en la información proporcionada
- Paper de SparseGPT: no disponible en la información proporcionada
- Paper de Mamba: no disponible en la información proporcionada
- Repositorio fasterprune: no disponible en la información proporcionada
