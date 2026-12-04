# auRose94/Qwen2.5-32B-waeq-dct-4bit

## Resumen

Qwen2.5-32B-waeq-dct-4bit es una codificacion experimental del checkpoint Qwen/Qwen2.5-32B en la que los pesos no se almacenan como matrices de numeros, sino como pequenas curvas monotonas y coordenadas empaquetadas en bits. El autor es auRose94, creador de la herramienta waeq (weights-as-equations), y el artefacto resultante es un archivo de 16,23 GiB que se reconstruye en tiempo de ejecucion en un modelo causal tipo Hugging Face capaz de generar texto.

El interes no esta en el modelo base (Qwen2.5-32B, ya conocido), sino en la tecnica de compresion: un codec de pagina DCT de bloque 16x16 seguido de una curva de cuantiles de Chebyshev de grado 7 por cada pagina de 512 coeficientes, con coordenadas de 4 bits. El resultado son 4,25 bits por parametro y una reduccion de 3,76x frente al BF16 original, con una perdida medida de +0,051 nats de NLL y un ratio de perplejidad de 1,052x respecto al modelo fuente.

Es relevante ahora como prueba de concepto de almacenamiento de pesos basado en ecuaciones, una linea alternativa a GPTQ/AWQ que prioriza el tamano en disco y el footprint de carga sobre el rendimiento por token. La validacion es limitada y exclusivamente en CPU, por lo que debe tratarse como material de investigacion, no como sustituto listo para produccion del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), pesos codificados como ecuaciones (codec DCT de bloque + curvas de Chebyshev) |
| Parametros totales | 32,76B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen2.5-32B base) |
| Tipos de cuantizacion | 4,25 bits por parametro; codec `dct_block` (DCT ortonormal 16x16 + curva de cuantiles Chebyshev de grado 7 por pagina de 512 coeficientes, coordenadas de 4 bits) |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados del modelo base) |
| Licencia | apache-2.0 (obra derivada de Qwen2.5-32B; el codigo waeq es MIT) |
| Formato de pesos | archivo `.waeq` (`v2_hybrid_dct16_4b.waeq`, 16,23 GiB); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-32B, un transformer decoder-only de 32,76B parametros. Lo diferencial es la representacion: cada pagina de 512 pesos se transforma con una DCT de bloque 16x16 ortonormal y se aproxima con una curva de cuantiles de Chebyshev de grado 7, cuyas coordenadas se empaquetan a 4 bits. El archivo contiene 7 grupos de trayectoria de profundidad y 323 tensores independientes; la trayectoria es una spline identidad, es decir, se conserva cada pagina real. No hay compensacion de error tipo GPTQ/AWQ ni datos de calibracion: el redondeo es round-to-nearest.

Los pesos se materializan por capa en tiempo de ejecucion, de modo que la compresion reduce el almacenamiento y el footprint de carga, pero no el ancho de banda de memoria por token. La validacion se hizo en CPU en bf16 sobre 8 pasajes fijos de 1.006 tokens, comparando contra el checkpoint fuente. No se documento entrenamiento adicional ni ajuste fino; es una recodificacion del modelo base, cuyo entrenamiento original (datos, tokens, RLHF/DPO) no se detalla en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva, heredada del Qwen2.5-32B base.
- Razonamiento, codigo y matematicas: capacidades del modelo fuente, sujetas a la degradacion medida por la cuantizacion.
- Tool calling / function calling: no documentado en esta ficha; depende del modelo base.
- Agentes y razonamiento multi-paso: no documentado especificamente.
- Multilingue: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.
- La model card incluye un ejemplo de continuacion greedy sobre splines cubicas y Runge, que sirve como prueba de generacion coherente.

## Casos de uso

- Investigacion en compresion de pesos: servir como referencia reproducible para comparar codecs de ecuaciones frente a cuantizacion clasica (GPTQ, AWQ) en un modelo de 32B, usando el script `waeq verify` contra el checkpoint original.
- Almacenamiento y distribucion de checkpoints: el formato de 16,23 GiB frente a los ~65 GB en BF16 reduce el coste de almacenamiento y de transferencia en entornos con disco limitado.
- Despliegue en maquinas con RAM abundante y sin GPU: el API en bf16 con `residency="disk_stream"` permite generar con unos 70 GB de RAM libre, util para prototipos en servidores CPU.
- Validacion de pipelines de cuantizacion: comparar la perplejidad (3,1421 frente a 2,9854) y la coincidencia top-1 (85,9%) contra otros esquemas de 4 bits para decidir que codec conviene en un proyecto.
- Docencia y demostraciones: ilustrar como una DCT de bloque y curvas de Chebyshev pueden representar matrices de pesos, con un ejemplo de generacion verificable.
- Pruebas de tolerancia a la cuantizacion: medir el impacto de un esquema sin compensacion de error en tareas de continuacion de texto y razonamiento tecnico.

## Benchmarks y rendimiento

Evaluacion teacher-forced sobre 8 pasajes fijos (1.006 tokens), en CPU y bf16, contra el checkpoint fuente:

| Metrica | Fuente (bf16) | Archivo waeq | Ratio / diferencia |
|---|---:|---:|---:|
| Perplejidad | 2,9854 | 3,1421 | 1,052x |
| dNLL vs fuente | — | — | +0,051 +/- 0,013 nats |
| Similitud coseno de logits | — | 0,9773 | — |
| Coincidencia top-1 | — | 85,9% | — |

Comparado con el codec de curvas de Chebyshev de primera version al mismo tamano: -0,059 +/- 0,018 nats (3,3 sigma). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la validacion es solo en CPU.
- RAM: unos 130 GB para generacion en float32 en CPU con cache de pesos; unos 70 GB libres de RAM para el API en bf16 con `residency="disk_stream"`.
- GPU recomendadas: no documentadas; la ruta de sintesis en GPU tiene test unitario pero sin numeros de benchmark.
- Cabe en GPU de consumo: no confirmado; el modelo base de 32B en 4 bits suele requerir mas de 24 GB de VRAM, pero no hay dato medido para este formato.
- Opciones de despliegue: libreria `waeq` (instalacion via `pip install git+https://github.com/auRose94/waeq.git`), CLI `waeq inspect --verify`, API `EquationCausalLM`. No compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-32B-waeq-dct-4bit | 32,76B | no disponible | 4,25 bits (codec DCT + Chebyshev) | apache-2.0 | Hugging Face, 0 descargas |
| Qwen2.5-32B (original) | 32,76B | 128K (segun modelo base) | BF16 | apache-2.0 | Hugging Face, ampliamente usado |
| Variantes GPTQ/AWQ de Qwen2.5-32B | 32,76B | 128K | 4 bits con compensacion de error | apache-2.0 | Multiples repos comunitarios |

La comparativa con esquemas GPTQ/AWQ es cualitativa: este codec no usa compensacion de error ni calibracion, y su validacion es en CPU con un conjunto de 8 pasajes. No hay datos de benchmarks estandar para comparar rendimiento downstream.

## Limitaciones y advertencias

- Solo round-to-nearest: sin compensacion de error GPTQ/AWQ ni datos de calibracion, lo que explica la perdida de +0,051 nats.
- Validacion exclusivamente en CPU; la ruta GPU no tiene numeros de benchmark.
- Los pesos se materializan por capa en tiempo de ejecucion: ahorra almacenamiento y carga, no ancho de banda por token.
- Conjunto de evaluacion pequeno y fijo (8 pasajes); diferencias por debajo de dos errores estandar deben leerse como "sin diferencia medida".
- Requiere instalar la libreria `waeq` y usar su API; no es compatible con ecosistemas estandar de inferencia (vLLM, llama.cpp, Ollama, TGI).
- Riesgo de alucinacion y sesgos: heredados del Qwen2.5-32B base, no evaluados en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el formato requiere la libreria waeq (MIT) y no hay garantia de soporte.
- 0 descargas y 0 likes en Hugging Face: proyecto experimental sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auRose94/Qwen2.5-32B-waeq-dct-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B
- Repositorio waeq: https://github.com/auRose94/waeq
