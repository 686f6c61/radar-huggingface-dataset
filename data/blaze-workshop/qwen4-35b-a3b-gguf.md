# Blaze-Workshop/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por Qwen y cuantizado por Blaze-Workshop mediante matrices de importancia (imatrix) y fijado quirurgico de precision por tensor. El modelo base combina una arquitectura MoE de 35B parametros totales con aproximadamente 3B parametros activos, una tabla de n-gram PLE de 20B y un modulo MTP de 2B para prediccion multi-token. La cuantizacion permite ejecutar el modelo completo, incluyendo vision y MTP, en tarjetas consumer como una RTX 4090 o una L4 de 22,5 GB de VRAM.

La relevancia de este repositorio radica en que ofrece versiones cuantizadas con PLE comprimido integrado (IQ4_NL) que reducen el peso total a 29,25 GiB (IQ4_XS) o 27,47 GiB (Q3_K_M), frente a los mas de 52-56 GiB que requieren otras cuantizaciones que emparejan el backbone con la tabla PLE BF16 completa. Segun las mediciones del autor, la version IQ4_XS mantiene una divergencia KL media de 0,0999 frente al BF16 exacto, con un 87,40% de coincidencia en el token top-1, superando a otras cuantizaciones comparables de menor o similar tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) con atencion hibrida y MTP; etiquetas del repo indican "hybrid attention" y "SSM" |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el modelo base se describe como 35B totales / 3B activos + 20B n-gram PLE + 2B MTP |
| Parametros activos | 3B (aproximado, segun model card del cuantizador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q3_K_M; ficheros auxiliares mmproj en F16 y Q8_0, y MTP en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atencion hibrida y componentes tipo SSM, segun las etiquetas y las notas del cuantizador (se mencionan tensores `hc_`, `ssm_beta_alpha`, `ple_conv1d` y expertos compartidos `shexp`). Ademas del backbone MoE de 35B totales con 3B activos, el modelo incorpora una tabla de n-gram PLE de 20B parametros y un modulo MTP de 2B para prediccion multi-token, lo que permite decodificacion especulativa nativa. El repositorio incluye tambien el proyector multimodal (`mmproj`) para entrada de imagen, lo que confirma su naturaleza image-text-to-text.

La cuantizacion se realizo con `llama.cpp` y una imatrix (`qwen4-imatrix.dat`), aplicando fijado de precision por tensor: `token_embd.weight` y `output.weight` en Q8_0, `per_layer_token_embd.weight` en IQ4_NL, y `hc_`, `ssm_beta_alpha` y `ple_conv1d` en BF16. El objetivo declarado es preservar el razonamiento, la generacion de codigo y la estabilidad de la atencion hibrida. No se dispone de detalles sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla Jinja oficial de Qwen4 embebida.
- Razonamiento y matematicas: el autor reporta 95,20% en GSM8K y 76,77% en GPQA-Diamond con la cuantizacion IQ4_XS.
- Generacion de codigo: 95,12% pass@1 en HumanEval (n=164) medido con IQ4_XS.
- Capacidades multimodales de vision: entrada image-text-to-text mediante `mmproj` en F16 o Q8_0; el autor reporta 4/4 lecturas exactas en una prueba de OCR de grafico.
- Prediccion multi-token (MTP) para decodificacion especulativa, con fichero `mtp-Qwen4-35B-A3B-Q8_0.gguf` incluido.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y uso conversacional.
- Soporte de tool calling y agentes: no confirmado explicitamente en la informacion disponible, aunque los benchmarks upstream incluyen tareas de agentes (APEX Agents, Terminal Bench, AutomationBench).
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido: la evaluacion de GPQA menciona el uso de `xhigh` y thinking sin limite en el modelo BF16, lo que sugiere soporte de etiquetas think, pero no se detalla en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: con 95,12% pass@1 en HumanEval y un peso de 29,25 GiB en IQ4_XS, el modelo puede ejecutarse en una RTX 4090 o L4 para autocompletado y generacion de funciones en entornos de desarrollo sin conexion a la nube.
- Analisis de documentos con imagenes: la inclusion de `mmproj` permite procesar capturas, graficos y diagramas; el autor valido lectura exacta de valores en un grafico de prueba con 742 ms de codificacion.
- Razonamiento matematico y cientifico asistido: el 95,20% en GSM8K y 76,77% en GPQA-Diamond lo hacen adecuado para tutoria o resolucion de problemas en un portatil con GPU consumer.
- Despliegue en servidor de inferencia con `llama-server`: el repo esta marcado como `endpoints_compatible`, por lo que puede exponerse como API compatible con OpenAI para aplicaciones de chat y agentes.
- Pipelines de agentes con MTP: el modulo MTP incluido permite decodificacion especulativa que acelera la generacion en tareas multi-paso, con 57,94 t/s de decodificacion medidos en L4.
- Prototipado de asistentes multimodales en investigacion: al ser Apache-2.0 y caber en 22,5 GB de VRAM, es viable para experimentos academicos con entrada de imagen y texto sin infraestructura de datacenter.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas KLD y PPL frente a BF16, lo que lo convierte en referencia para estudiar el impacto de la cuantizacion en modelos MoE con PLE.

## Benchmarks y rendimiento

Mediciones del cuantizador en `llama.cpp` (CUDA SM 8.9, Colab L4 de 22,5 GB de VRAM):

| Benchmark | IQ4_XS (29,25 GiB) | Q3_K_M (27,47 GiB) | Notas |
|---|---|---|---|
| WikiText-2 PPL | 8,2430 +/- 0,40481 | 8,5085 +/- 0,41729 | `--chunks 12 -c 512` |
| HumanEval pass@1 | 95,12% (156/164) | no disponible | Zero-shot, verificado con tests |
| GSM8K | 95,20% (238/250) | no disponible | Primeras 250 preguntas, max_tokens=2048 |
| GPQA-Diamond | 76,77% (152/198) | no disponible | `xhigh`, max_tokens=16384; BF16 upstream reporta 86,9% |
| Vision smoke check | 4/4 exactos | no disponible | `mmproj-Q8_0`, 742 ms de codificacion |
| Velocidad en L4 | 57,94 t/s decodificacion, 294,58 t/s prompt | no disponible | `llama-completion` |

Divergencia KL frente a BF16 exacto (32 chunks, `-c 512`, A100-40GB):

| Modelo | Backbone | PLE | Total | PPL(Q) | Mean KLD | Same Top-1 |
|---|---|---|---|---|---|---|
| Base BF16 | 66,91 GiB | BF16 (38,15 GiB) | 105,06 GiB | 6,0488 | 0,000000 | 100,00% |
| Unsloth UD Q3_K_XL | 18,03 GiB | BF16 | 56,18 GiB | 5,7540 | 0,067444 | 89,71% |
| Blaze IQ4_XS (este repo) | 18,52 GiB | IQ4_NL (10,73 GiB) | 29,25 GiB | 6,1752 | 0,099913 | 87,40% |
| ISTA GSQ RCO IQ3_XXS | 14,47 GiB | BF16 | 52,62 GiB | 6,1645 | 0,147395 | 85,76% |
| Blaze Q3_K_M (este repo) | 16,73 GiB | IQ4_NL | 27,47 GiB | 6,3610 | 0,181263 | 83,90% |

Benchmarks oficiales del modelo base BF16 (~114 GB) reportados por Qwen: DeepSWE v1.1 61,8; NL2Repo 51,7; Terminal Bench 4.1 21,2; FrontierCode-AA 2.0 16,1; APEX Agents v1.1 59,0; AutomationBench-AA 57,9; AA-Briefcase v1.1 Elo 1486; Work360 42,9; HealthBench Professional 47,4; GPQA 86,9; Chartography 27,8; VideoIndex 52,9.

## Requisitos de hardware

- VRAM estimada: 29,25 GiB para IQ4_XS y 27,47 GiB para Q3_K_M, incluyendo el PLE comprimido. La tabla PLE en BF16 (38,15 GiB) elevaria el total a mas de 52 GiB.
- GPU recomendadas: A100-40GB (usada para las mediciones KLD), L4 de 22,5 GB (medida de velocidad), H100 para mayor throughput.
- GPU consumer: el tamano de 27-29 GiB no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) de forma completa; requeriria offload parcial a RAM o cuantizaciones mas agresivas no incluidas en este repo. En una L4 de 22,5 GB el autor reporta ejecucion con 57,94 t/s de decodificacion, lo que sugiere que el PLE o parte de los pesos se gestionan con offload o el conteo de VRAM es parcial.
- Opciones de despliegue: `llama.cpp`, `llama-server` y `llama-completion` (usados en las mediciones); otros motores como vLLM, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: 57,94 t/s de decodificacion y 294,58 t/s de prompt en L4; 742 ms de codificacion de imagen con `mmproj-Q8_0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Blaze-Workshop Qwen4-35B-A3B-GGUF (IQ4_XS) | 55,5B totales / 3B activos | no disponible | Mean KLD 0,0999; Top-1 87,40%; 29,25 GiB | Apache-2.0 | GGUF en HF |
| Unsloth_UD_Q3_K_XL (Qwen4-35B-A3B) | 55,5B totales / 3B activos | no disponible | Mean KLD 0,0674; Top-1 89,71%; 56,18 GiB con PLE BF16 | Apache-2.0 | GGUF en HF |
| ISTA_GSQ_RCO_IQ3_XXS (Qwen4-35B-A3B) | 55,5B totales / 3B activos | no disponible | Mean KLD 0,1474; Top-1 85,76%; 52,62 GiB con PLE BF16 | Apache-2.0 | GGUF en HF |
| Base Qwen/Qwen4-35B-A3B BF16 | 55,5B totales / 3B activos | no disponible | GPQA 86,9; HumanEval y GSM8K no disponibles en la info | Apache-2.0 | Safetensors en HF (~114 GB) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; los benchmarks de codigo y matematicas son altos pero no eliminan el riesgo en dominios abiertos.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin restricciones de copyleft; no obstante, el modelo base debe verificarse por si tuviera condiciones adicionales.
- Caveat de cuantizacion: la evaluacion de GPQA-Diamond en IQ4_XS (76,77%) es inferior al BF16 upstream (86,9%), atribuido por el autor a diferencias de tokenizador y limite de tokens; en produccion conviene validar con el harness oficial.
- Caveat de PLE comprimido: el uso de PLE en IQ4_NL reduce el peso total pero introduce divergencia adicional frente al PLE BF16; el autor recomienda IQ4_XS sobre Q3_K_M por retencion de calidad.
- El repositorio ocupa 173,2 GB en total por incluir multiples ficheros; hay que descargar solo el GGUF y los auxiliares necesarios.
- No se confirma soporte de tool calling ni de agentes en el modelo cuantizado; los benchmarks de agentes son del modelo base BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Blaze-Workshop/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion BF16 de referencia citada: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
