# flintglass/PrismJQ-35B-A3B-GGUF

## Resumen

PrismJQ-35B-A3B es un modelo de lenguaje especializado en la generacion de expresiones `jq` para transformacion de JSON en entornos de linea de comandos, desarrollado por Flintglass Labs. Se distribuye como modelo base en BF16 y, en este repositorio, como cuantizaciones GGUF para su uso local con `llama.cpp`, Ollama y agentes de codigo de terminal. El modelo parte de una arquitectura Mixture of Experts (MoE) de aproximadamente 35.500 millones de parametros totales, con alrededor de 3.000 millones activos por token segun la nomenclatura A3B, y fue afinado sobre el corpus propietario `flintglass/PrismJQ-Hard-Corpus`.

El problema que aborda es concreto: la escritura correcta de filtros `jq` es propensa a errores sintacticos y semanticos, y los modelos generalistas fallan con frecuencia en tareas de transformacion JSON complejas. Segun los datos publicados en la model card, el modelo afinado alcanza un 61,00% de Pass@1 en la evaluacion `PrismJQ-Hard` (500 tareas, 1.500 ejecuciones JSON), frente al 34,80% de su base sin afinar, con una tasa de `jq` valido del 91,80% y una reduccion del 30,6% en tokens generados.

Es relevante para desarrolladores de DevOps y automatizacion de CLI que necesitan un modelo pequeno en inferencia, ejecutable en local y con licencia permisiva (Apache-2.0) para integrar en pipelines de transformacion de datos sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun nomenclatura A3B |
| Parametros totales | 35.505.251.456 (~35,5 B) |
| Parametros activos | ~3 B (deducido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (20,22 GB), Q6_K (27,20 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo); BF16 en el modelo base |
| Modelo base | flintglass/PrismJQ-35B-A3B |
| Dataset de entrenamiento | flintglass/PrismJQ-Hard-Corpus |
| Tamano del repositorio | 50,9 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con 35.500 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la convencion de nombres A3B. No se detalla en la informacion disponible el numero de expertos, la estrategia de enrutamiento ni la longitud de contexto nativa. El modelo base es `flintglass/PrismJQ-35B-A3B`, sobre el que se aplico un ajuste supervisado (LoRA, segun la nota de evaluacion que menciona "merged BF16 / LoRA model") con el corpus `flintglass/PrismJQ-Hard-Corpus`, orientado a tareas dificiles de transformacion JSON con `jq`.

No se especifican en la model card el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La innovacion principal es el ajuste especializado: el modelo genera expresiones `jq` mas cortas (79,1 tokens de media frente a 113,9 del base) y con mayor tasa de validez sintactica (91,80% frente a 70,40%). Las cuantizaciones GGUF fueron verificadas con `llama-cli` mediante pruebas de humo, no con evaluacion completa.

## Capacidades

- Generacion de expresiones `jq` para transformacion, filtrado y reestructuracion de JSON.
- Razonamiento de un solo paso orientado a tareas de CLI y DevOps.
- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- Integracion con `llama.cpp` y Ollama para inferencia local.
- Uso en agentes de codigo de terminal (terminal coding agents).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking explicito: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Transformacion de JSON en pipelines CI/CD: el modelo genera filtros `jq` a partir de descripciones en lenguaje natural, con una tasa de validez del 91,80%, lo que reduce fallos en scripts de automatizacion.
- Automatizacion de tareas DevOps: extraccion de campos de salidas JSON de herramientas como `kubectl`, `terraform` o `aws` mediante expresiones `jq` generadas localmente, sin enviar datos a APIs externas.
- Agentes de terminal: integracion en asistentes de linea de comandos que traducen peticiones del usuario a comandos `jq` ejecutables, aprovechando la baja latencia de un MoE con ~3 B activos.
- Procesamiento de logs estructurados: filtrado y agregacion de registros JSON en local con `llama.cpp`, adecuado para entornos con requisitos de privacidad.
- Formacion y documentacion interna: generacion de ejemplos de `jq` para guias de equipo, con salidas mas cortas (79,1 tokens de media) que reducen coste de revision.
- Prototipado rapido de scripts de datos: el modelo produce expresiones concisas que el desarrollador puede validar y ajustar, acelerando la escritura de transformaciones ad hoc.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (20,22 GB) permiten ejecucion local en estaciones de trabajo con GPU de gama alta, sin infraestructura cloud.

## Benchmarks y rendimiento

Evaluacion sobre `PrismJQ-Hard` (n = 500 tareas, 1.500 ejecuciones JSON, evaluacion en BF16):

| Modelo | All-3 Exec Pass@1 | Sample Exact | Tasa de `jq` valido | Tokens medios |
|---|---:|---:|---:|---:|
| PrismJQ-35B-A3B (BF16) | 61,00% (+26,20 pts) | 67,40% | 91,80% | 79,1 (-30,6%) |
| Qwen/Qwen3.6-35B-A3B (base sin afinar) | 34,80% | 42,80% | 70,40% | 113,9 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas corresponden al modelo fusionado en BF16; las cuantizaciones GGUF solo se verificaron con pruebas de humo en `llama-cli`.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: ~20,22 GB de pesos mas overhead de contexto y KV cache; en la practica, se recomienda al menos 24 GB de VRAM.
- VRAM estimada para Q6_K: ~27,20 GB de pesos; se recomienda 32 GB o mas de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para Q4_K_M; para Q6_K se requiere A100 40 GB o superior.
- GPU de consumo: Q4_K_M puede caber en RTX 4090 (24 GB) con contexto moderado; Q6_K no cabe en GPUs de 24 GB.
- Opciones de despliegue: `llama.cpp` (llama-cli, llama-server), Ollama; vLLM y TGI no estan confirmados para este formato GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un MoE con ~3 B activos, se espera una latencia inferior a la de un modelo denso de 35 B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (PrismJQ-Hard) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| PrismJQ-35B-A3B | ~35,5 B totales / ~3 B activos | no disponible | 61,00% | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.6-35B-A3B (base) | ~35 B totales / ~3 B activos | no disponible | 34,80% | no disponible | no disponible |
| Alternativas generalistas para `jq` | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion publicada es contra el modelo base sin afinar. No se dispone de datos de otros modelos especializados en `jq` en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Especializado en `jq` y transformacion JSON; su rendimiento en tareas generales de razonamiento o codigo no se ha evaluado.
- Riesgo de alucinacion en expresiones `jq` complejas: aunque la tasa de validez es del 91,80%, un 8,20% de las salidas no son `jq` valido y el Pass@1 completo es del 61,00%.
- Las cuantizaciones GGUF solo se sometieron a pruebas de humo; la degradacion de calidad frente al BF16 no esta cuantificada.
- Longitud de contexto no documentada: puede limitar el uso en documentos JSON muy extensos.
- El repositorio registra 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni validacion independiente.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El modelo base y el dataset son propietarios de Flintglass Labs; la trazabilidad de los datos de entrenamiento no esta detallada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismJQ-35B-A3B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismJQ-35B-A3B
- Dataset: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
