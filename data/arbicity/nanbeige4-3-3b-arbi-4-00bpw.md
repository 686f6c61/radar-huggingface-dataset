# arbicity/Nanbeige4.3-3B-ARBI-4.00bpw

## Resumen

Nanbeige4.3-3B-ARBI-4.00bpw es una cuantizacion del modelo base Nanbeige4.3-3B, publicada por el usuario arbicity, que emplea el formato propietario `arbi` v1 (`trellis_2d_l16_r8`) en lugar de una cuantizacion escalar por bloques convencional. El checkpoint resultante ocupa aproximadamente 2,7 GiB y aplica una tasa efectiva de 4,0035 bits por peso (bpw), lo que permite ejecutar un modelo de unos 2.340 millones de parametros en GPU NVIDIA de 8 GB o mas.

La relevancia de esta publicacion es doble: por un lado, reduce el peso en memoria de un modelo de clase 3B con soporte declarado de contexto largo hasta un tamano compatible con GPU de consumo (Ampere `sm_80` o superior); por otro, introduce un formato de cuantizacion basado en rotacion de Walsh-Hadamard, puntuacion de sensibilidad de segundo orden (Hessiana) y una busqueda Viterbi exacta de 20 bits con tail-biting. La inferencia requiere el runtime `arbi-serve` y los kernels `arbi-kernels`, no siendo compatible con llama.cpp, GGUF ni vLLM segun la informacion disponible.

No se dispone de datos de benchmarks publicados ni de informacion sobre el entrenamiento del modelo base en la documentacion proporcionada; la ficha refleja unicamente los metadatos del Hub y la model card del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B); detalles de capas y atencion no disponibles |
| Parametros totales | 2.340.827.143 (metadatos del Hub) |
| Parametros activos | No disponible (no consta que sea un modelo MoE) |
| Longitud de contexto | No disponible (la model card solo indica la etiqueta `long-context`) |
| Tipos de cuantizacion | Formato `arbi` v1 (`trellis_2d_l16_r8`), codebook `w20lloyd-tb`, 4,0035 bpw efectivos; reparto por capa: 4,5 bpw (89 lineales), 4,0 bpw (33), 3,5 bpw (32), 3,0 bpw (1); tamano de bloque Hadamard 128; etiqueta `8-bit` en el Hub |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors con `custom_code`, libreria `arbi-serve` |

## Arquitectura y entrenamiento

La publicacion no documenta el proceso de entrenamiento del modelo base Nanbeige4.3-3B (tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO); esa informacion no esta disponible en el material proporcionado. Lo que si se detalla es la arquitectura de la cuantizacion aplicada, que no es escalar por bloques sino un esquema trellis bidimensional de longitud L=16 con tasa variable por capa.

El pipeline de cuantizacion combina tres componentes: rotacion de Walsh-Hadamard con tamano de bloque 128 para reducir valores atipicos, puntuacion de sensibilidad de segundo orden mediante aproximacion de Hessiana para decidir cuantos bits asignar a cada proyeccion lineal, y busqueda Viterbi exacta de 20 bits con tail-biting sobre el codebook `w20lloyd-tb`. El reparto de tasas afecta a 155 capas lineales agrupadas en 89 grupos de sensibilidad, con la mayor parte (89 lineales) a 4,5 bpw reservadas para proyecciones de atencion y de alta sensibilidad. El autor menciona cifras de KL y perplejidad frente a BF16 y EXL3, asi como pruebas de rendimiento en RTX 4090 y RTX 5090, pero a fecha de la model card no estan publicadas.

## Capacidades

- Generacion de texto en formato conversacional (`text-generation` con etiqueta `conversational`).
- Soporte de contexto largo (etiqueta `long-context`), sin longitud maxima especificada.
- Inferencia con decodificacion trellis fusionada y prefill INT8 de un solo MMA mediante los kernels `arbi-kernels`.
- Compresion calibrada de KV cache (`tkv`) activada por defecto en `arbi-serve`, con dimensionado automatico de contexto y concurrencia segun la VRAM disponible.
- Exposicion de API compatible con OpenAI (`/v1/chat/completions`, `/v1/responses`) y con Anthropic (`/v1/messages`) a traves de `arbi-serve`.
- Tool calling, function calling, modo thinking, vision y audio: no documentados en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio conversacional en GPU de consumo: el checkpoint de 2,7 GiB cabe en una GPU de 8 GB, lo que permite desplegar un chatbot en tarjetas como RTX 4070 o RTX 3060 Ti sin depender de GPU de centro de datos.
- Atencion al cliente multi-turno: el runtime `arbi-serve` expone endpoints compatibles con OpenAI y Anthropic, de modo que el modelo puede integrarse en aplicaciones existentes que ya programen contra esas APIs sin reescribir el cliente.
- Procesamiento de documentos largos: la etiqueta `long-context` y el dimensionado automatico de contexto de `arbi-serve` lo hacen adecuado para resumen y extraccion de informacion en entradas extensas, siempre que se valide la longitud real soportada por el modelo base.
- Prototipado rapido en local: el arranque con `uvx arbi-serve` o con una sola linea de Docker permite levantar un servidor en minutos, util para pruebas de concepto de aplicaciones sobre IA generativa.
- Evaluacion de tecnicas de cuantizacion trellis: para investigadores interesados en cuantizacion de extremo a extremo con Viterbi y asignacion de tasas guiada por Hessiana, el checkpoint sirve como referencia reproducible junto a los repositorios de `arbicity`.
- Experimentos de despliegue en entornos con presupuesto de memoria ajustado: el uso de prefill INT8 y decodificacion trellis fusionada con `arbi-kernels` reduce el coste por token frente a una ejecucion BF16, aunque no se han publicado cifras concretas de throughput.

## Benchmarks y rendimientos

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las evaluaciones de KL, perplejidad y throughput (frente a BF16, EXL3 y GGUF/llama.cpp en RTX 4090 y RTX 5090) estan pendientes y remite a otros repositorios del autor para tablas comparativas ya publicadas.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa aproximadamente 2,7 GiB; en la modelo card se menciona que funciona en cualquier GPU NVIDIA de 8 GB o mas con `sm_80` (Ampere o posterior), dejando margen para KV cache y concurrencia.
- GPU recomendadas: compatibles Ampere o posteriores, lo que incluye A100, H100, RTX 3090, RTX 4090 y RTX 5090; el autor cita pruebas en RTX 4090 y 5090.
- GPU de consumo: si cabe en GPU consumer, pero depende de la arquitectura; no se documenta soporte en Pascal o Turing (`sm_80` es el minimo indicado).
- Despliegue: `arbi-serve` (Docker: `registry.arbicity.com/arbi-serve`, o `uvx arbi-serve`), con `arbi-kernels` como dependencia; no se ha documentado compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card menciona pruebas pendientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-ARBI-4.00bpw (este) | 2,34 B | No disponible (etiqueta `long-context`) | arbi v1, 4,0035 bpw, 2,7 GiB | Apache-2.0 | Requiere `arbi-serve` |
| Nanbeige4.3-3B (base) | 2,34 B | No disponible | Safetensors BF16 | Apache-2.0 (segun este repo) | Mayor peso y VRAM |
| Qwen4-35B-A3B-arbi-4.15bpw | No disponible | No disponible | arbi v1, 4,15 bpw | No disponible | Referencia del mismo autor para comparativas EXL3/GGUF |
| Qwen3.8-27B-arbi-4.05bpw | No disponible | No disponible | arbi v1, 4,05 bpw | No disponible | Referencia del mismo autor |

No se dispone de datos de rendimiento comparativos publicados para incluir en esta tabla.

## Limitaciones y advertencias

- La longitud real de contexto soportada no se especifica; la etiqueta `long-context` es declarativa y debe verificarse en produccion.
- No hay datos de sesgos, calidad multilingue ni tasa de alucinacion del modelo base en la documentacion proporcionada; es necesario evaluarlo antes de uso productivo.
- El checkpoint depende de `arbi-serve` y `arbi-kernels`, entregados bajo un proyecto de terceros; no funciona en stacks estandar de inferencia (llama.cpp, vLLM, TGI) segun la informacion disponible.
- El kernel requiere `sm_80` (Ampere) o posterior; GPU mas antiguas no estan soportadas segun la model card.
- Los benchmarks de KL, perplejidad y throughput frente a BF16 y EXL3 aun no se han publicado, por lo que la degradacion por cuantizacion no esta cuantificada.
- La licencia Apache-2.0 aparece en el repo pero la atribucion y los terminos heredados del modelo base no estan detallados en el material disponible.
- El formato `arbi` v1 es un formato propietario sin especificacion publica en el material proporcionado; la interoperabilidad con otras herramientas no esta garantizada.
- El modelo es una cuantizacion de terceros: la calidad final depende tanto del modelo base Nanbeige como del algoritmo de cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arbicity/Nanbeige4.3-3B-ARBI-4.00bpw
- Runtime arbi-serve (repositorio): https://github.com/arbicity/arbi-serve
- Paquete arbi-kernels en PyPI: https://pypi.org/project/arbi-kernels/
- Referencia comparativa del autor (Qwen4-35B-A3B): https://huggingface.co/arbicity/Qwen4-35B-A3B-arbi-4.15bpw
- Referencia comparativa del autor (Qwen3.8-27B): https://huggingface.co/arbicity/Qwen3.8-27B-arbi-4.05bpw
