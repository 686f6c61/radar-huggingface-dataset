# hermitdave/Spark-X2.6-1.7B-MLX-MACaQ-4.25bpw

## Resumen

Spark-X2.6-1.7B-MLX-MACaQ-4.25bpw es una version cuantizada del modelo base XHToken/Spark-X2.6-1.7B, publicada por el usuario hermitdave. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint de inferencia optimizado para Apple Silicon mediante la libreria MLX. El modelo aplica la tecnica MACaQ (un algoritmo de cuantizacion de pesos desarrollado por Huawei CSL) sobre el formato nativo MXFP4 de MLX, con el objetivo de reducir el dano en perplejidad que introduce la cuantizacion a 4 bits.

El modelo base Spark-X2.6-1.7B pertenece a la familia Spark de XHToken/SparkLLM y cuenta con 1.707.657.216 parametros. Esta version cuantizada ocupa 2.3 GB en el repositorio y emplea un esquema de cuantizacion weight-only de 4 bits (W4A16), lo que permite ejecutar el modelo en equipos con memoria unificada modesta, como un Mac con 16 GB o mas. La licencia es Apache-2.0 tanto para el modelo base como para esta cuantizacion.

La relevancia de esta ficha radica en que documenta un caso practico de cuantizacion refinada: el autor demuestra con mediciones de perplejidad y evaluacion zero-shot que la cuantizacion MACaQ es estadisticamente indistinguible del modelo en BF16 en las tareas evaluadas, algo poco habitual en cuantizaciones a 4 bits. Ademas, incluye datos de throughput en un M3 Max que resultan utiles para estimar el rendimiento real en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base Spark-X2.6-1.7B; no se detalla en la informacion disponible) |
| Parametros totales | 1.707.657.216 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (las evaluaciones usan contextos de 512 y 2048 tokens, pero no se especifica la ventana maxima del modelo) |
| Tipos de cuantizacion | MXFP4 weight-only (W4A16) con refinamiento MACaQ; 4 bits nominales, 4.25 bits por peso efectivos |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX MXFP4 (libreria mlx-lm) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base XHToken/Spark-X2.6-1.7B, un transformer de 1.700 millones de parametros. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica si emplea atencion lineal, decodificacion especulativa u otras innovaciones en el modelo original.

La innovacion tecnica de este checkpoint reside en el proceso de cuantizacion. Para cada capa lineal cuantizada, el metodo MACaQ realiza cuatro pasos: desempaqueta los nibbles OCP E2M1 y las escalas de bloque E8M0 del formato MXFP4 de MLX, filtra los exponentes de bloque bajo la Hessiana diagonal de activaciones, aplica Flip-Refinement bajo la Hessiana rotada completa y reempaqueta en el layout MXFP4 nativo. El autor indica explicitamente que no se uso la variante con rotacion Hadamard de 32 bloques porque degradaba la perplejidad (317,13 frente a 277,32 en contexto corto), por lo que se mantiene el layout MXFP4 plano con filtrado de exponentes y Flip-Refinement sobre los codigos. No se requiere ningun shim en tiempo de ejecucion: el checkpoint se carga como cualquier otro MXFP4 de MLX.

## Capacidades

- Generacion de texto conversacional en ingles, segun el pipeline declarado (text-generation) y la etiqueta conversational.
- Respuesta a preguntas factuales simples; la model card verifica una generacion coherente ante la pregunta "What is the capital of France?".
- Razonamiento basico y conocimiento general, medido en tareas como ARC, HellaSwag, WinoGrande y MMLU (con resultados moderados, propios de un modelo de 1.7B).
- Inferencia local en Apple Silicon mediante mlx-lm, sin dependencias de GPU dedicada.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se carga con mlx-lm en un Mac con memoria unificada y responde a prompts conversacionales en ingles con un consumo de memoria de aproximadamente 1,85 GB en pico, lo que lo hace viable en equipos de gama alta de consumo.
- Prototipado rapido de aplicaciones de texto en Apple Silicon: al no requerir shim ni runtime especial, se puede integrar en scripts de Python con mlx-lm para experimentar con generacion de texto antes de escalar a modelos mayores.
- Generacion de texto en entornos con recursos limitados: con 2,3 GB de pesos, cabe en portatiles con 16 GB de RAM unificada, util para demos offline o entornos sin conectividad.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye resultados de perplejidad, throughput y zero-shot que sirven como referencia para investigadores que comparan metodos de cuantizacion a 4 bits en MLX.
- Tareas de clasificacion zero-shot o multiple-choice: los benchmarks ARC, HellaSwag, WinoGrande y MMLU demuestran que el modelo puede usarse para evaluacion ligera de razonamiento en ingles, aunque con precisiones modestas.
- Educacion y experimentacion con modelos pequenos: su tamano y licencia Apache-2.0 permiten usarlo en cursos o talleres sobre inferencia local y cuantizacion sin restricciones de uso comercial.

## Benchmarks y rendimiento

Perplejidad en WikiText-2, contexto corto (64 secuencias x 512 tokens):

| Checkpoint | PPL |
|---|---:|
| BF16 | 231,4557 ± 6,0217 |
| MXFP4 RTN | 289,2733 ± 7,2853 |
| MACaQ refined | 277,3195 ± 7,2643 |

Perplejidad en corpus WikiText-2 fijado (199.902 tokens, contexto 2048):

| Modelo | PPL |
|---|---:|
| BF16 | 78,35 |
| MACaQ 4.25 | 88,16 |
| RCO 4.5 nominal | 103,39 |

Evaluacion zero-shot (400 items por tarea, intervalos de confianza Wilson 95%):

| Tarea | BF16 | MACaQ 4.25 | Delta | p | RCO 4.5 |
|---|---:|---:|---:|---:|---:|
| ARC-Challenge | 0,3000 | 0,2675 | -0,0325 | 0,1048 | 0,2250 |
| ARC-Easy | 0,5575 | 0,5525 | -0,0050 | 0,8899 | 0,4825 |
| HellaSwag | 0,3475 | 0,3325 | -0,0150 | 0,2863 | 0,3200 |
| WinoGrande | 0,5175 | 0,5025 | -0,0150 | 0,5984 | 0,5050 |
| MMLU | 0,2625 | 0,2875 | +0,0250 | 0,1433 | 0,2525 |

Throughput en M3 Max (64 GB), prompt natural de WikiText-2 (~1.116 tokens), 256 tokens generados:

| Modelo | Prompt TPS | Decode TPS | Memoria pico |
|---|---:|---:|---:|
| BF16 | 2728,3 | 86,8 | 4,00 GB |
| MXFP4 RTN | 2899,6 | 231,6 | 1,85 GB |
| MACaQ 4.25 | 2917,9 | 232,6 | 1,85 GB |

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1,85 GB de memoria pico durante la generacion en MLX, segun la medicion del autor en M3 Max. El repositorio ocupa 2,3 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada (serie M1, M2, M3, M4); el autor valido en un M3 Max de 64 GB. No es compatible de forma nativa con CUDA sin conversion a otro formato.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada; no esta pensado para GPU NVIDIA/AMD en su formato actual.
- Opciones de despliegue: mlx-lm (libreria nativa del checkpoint). No se documenta soporte directo para vLLM, llama.cpp, Ollama o TGI en este formato MXFP4 de MLX.
- Latencia y throughput: en M3 Max, 2917,9 tokens/s de prompt y 232,6 tokens/s de decodificacion con 256 tokens generados; una prueba de generacion corta alcanzo 261,7 tokens/s con 1,02 GB de memoria pico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-1.7B-MLX-MACaQ-4.25bpw | 1,71B | no disponible | MXFP4 W4A16 con MACaQ | Apache-2.0 | Hugging Face (mlx-lm) |
| Spark-X2.6-1.7B (base, BF16) | 1,71B | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Variante RCO 4.5 del mismo modelo | 1,71B | no disponible | 4,5 bits nominales | Apache-2.0 | Referenciada en la model card, no enlazada |
| MXFP4 RTN del mismo modelo | 1,71B | no disponible | MXFP4 round-to-nearest | Apache-2.0 | Referenciada como baseline en la model card |

No se dispone de datos de otros modelos de 1,7B comparables (por ejemplo, de otras familias) en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base evaluadas por el autor.

## Limitaciones y advertencias

- Modelo unicamente en ingles; no se declara soporte multilingue.
- Resultados de benchmarks modestos: MMLU 0,2875, ARC-Challenge 0,2675 y HellaSwag 0,3325, propios de un modelo de 1,7B y no aptos para tareas de razonamiento complejo.
- Riesgo de alucinacion inherente a modelos de este tamano; no se documentan mitigaciones especificas.
- La cuantizacion a 4 bits introduce una degradacion de perplejidad medible frente a BF16 (88,16 frente a 78,35 en contexto 2048), aunque el autor la califica de estadisticamente no significativa en las tareas zero-shot evaluadas.
- La ventana de contexto maxima no se especifica; las evaluaciones se limitan a 512 y 2048 tokens, por lo que no hay garantia de comportamiento correcto en contextos mayores.
- Dependencia exclusiva del ecosistema MLX y Apple Silicon; no hay pesos en GGUF ni soporte documentado para otras plataformas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base pertenece a XHToken/SparkLLM y se recomienda revisar los terminos del modelo original.
- El proceso de cuantizacion se realizo con artefactos locales no publicados (cache de datos y Hessiana); la reproducibilidad exacta del checkpoint no esta garantizada solo con los pesos publicados.
- El autor indica que la variante con rotacion Hadamard fue descartada por degradar la perplejidad; no se recomienda aplicar tecnicas de rotacion adicionales sobre este checkpoint sin revalidar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hermitdave/Spark-X2.6-1.7B-MLX-MACaQ-4.25bpw
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-1.7B
- Algoritmo MACaQ (Huawei CSL): https://github.com/huawei-csl/MACaQ
- Hermes Agent (herramienta usada en el desarrollo): https://hermes-agent.nousresearch.com/
- Documentacion de evaluacion del autor: `macaq-mlx/docs/SPARK26_EVAL.md` (referenciada en la model card, no enlazada directamente)
