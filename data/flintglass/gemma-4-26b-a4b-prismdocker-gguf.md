# flintglass/Gemma-4-26B-A4B-PrismDocker-GGUF

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismDocker-GGUF` es una distribucion en formato GGUF del modelo `flintglass/Gemma-4-26B-A4B-PrismDocker`, un ajuste fino de la familia Gemma-4 con arquitectura Mixture of Experts (MoE) de 26B parametros totales y 4B parametros activos por token. El autor, `flintglass`, lo especializa en tareas de DevOps y generacion de Dockerfiles mediante un corpus propio denominado `PrismDocker-Hard-Corpus`.

La relevancia de esta ficha radica en dos factores: por un lado, la arquitectura MoE reduce el coste de inferencia a un equivalente de ~4B activos pese a tener 26B totales; por otro, el repositorio ofrece cuantizacion `Q4_K_M` (15,64 GB) lista para `llama.cpp` y `ollama`, lo que facilita el despliegue en hardware de consumo o GPUs de gama media. La model card reporta un 94,20% de All-Pass@1 y un 100% en la categoría de seguridad sobre el corpus de evaluacion.

El modelo esta publicado bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales, y declara exclusivamente ingles como idioma soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer, segun nomenclatura A4B (4B activos) |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (inferido del sufijo `A4B`; no se detalla en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` (unica variante publicada, 15,64 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |
| Modelo base | `flintglass/Gemma-4-26B-A4B-PrismDocker` |
| Dataset de ajuste | `flintglass/PrismDocker-Hard-Corpus` |
| Tamano del repositorio | 16,8 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura MoE de la familia Gemma-4, con 25,2B parametros totales y aproximadamente 4B activos por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso del mismo tamano. El ajuste especifico se ha realizado sobre el modelo base `flintglass/Gemma-4-26B-A4B-PrismDocker`, que a su vez deriva de la familia Gemma-4.

El entrenamiento de especializacion utiliza el corpus `flintglass/PrismDocker-Hard-Corpus`, orientado a tareas de DevOps y generacion de Dockerfiles. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). La informacion disponible se limita a la cuantizacion GGUF `Q4_K_M` y a los resultados de evaluacion sobre el corpus mencionado.

## Capacidades

- Generacion de texto en ingles con soporte conversacional (etiqueta `conversational`).
- Generacion y edicion de Dockerfiles y configuraciones de contenedores, segun el corpus de especializacion.
- Razonamiento multi-paso orientado a tareas de DevOps (la model card reporta 94,20% All-Pass@1 y 100% en seguridad sobre `PrismDocker-Hard-Corpus`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no disponible como capacidad declarada fuera del dominio DevOps.
- Capacidades multilingues: limitadas a ingles segun el campo `language`.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de Dockerfiles en pipelines de CI/CD: el modelo puede producir y revisar Dockerfiles a partir de descripciones de proyecto, aprovechando su especializacion en el corpus PrismDocker y su formato GGUF para integracion en runners con llama.cpp.
- Revision de seguridad de configuraciones de contenedores: la model card reporta un 100% en la categoria de seguridad del corpus de evaluacion, lo que lo hace adecuado como primer filtro en revisiones automatizadas de imagenes y Dockerfiles.
- Asistente de desarrollo en local: al caber en GPUs de consumo con cuantizacion Q4_K_M (15,64 GB), puede ejecutarse en estaciones de trabajo para asistencia de DevOps sin depender de APIs externas.
- Automatizacion de tareas de infraestructura: generacion de scripts de despliegue y configuraciones asociadas dentro de flujos de aprovisionamiento.
- Educacion y documentacion tecnica: explicacion de conceptos de contenedores y generacion de ejemplos comentados en ingles.
- Evaluacion comparativa de cuantizaciones: el repositorio sirve como referencia para medir el impacto de Q4_K_M frente al modelo base en tareas de codigo e infraestructura.
- Chat conversacional tecnico en ingles: gracias a la etiqueta `conversational`, puede integrarse en interfaces de asistencia para equipos de plataforma.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| All-Pass@1 (PrismDocker-Hard-Corpus) | 94,20% | +4,00 pts vs base |
| Seguridad (PrismDocker-Hard-Corpus) | 100,00% | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16-18 GB con cuantizacion `Q4_K_M` (15,64 GB de pesos) mas overhead de contexto KV.
- GPU recomendadas: A100 40GB, H100, L40S, RTX 4090 (24 GB) para ejecucion comoda; RTX 3090 (24 GB) tambien viable.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con margen ajustado, en GPUs de 16 GB si se reduce la longitud de contexto.
- Opciones de despliegue: `llama.cpp`, `ollama` (comando documentado: `ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismDocker-GGUF:Q4_K_M`), y servidores compatibles con GGUF. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismDocker-GGUF` | 25,2B totales / ~4B activos | no disponible | Apache-2.0 | GGUF Q4_K_M | Especializado en DevOps/Dockerfiles |
| `flintglass/Gemma-4-26B-A4B-PrismDocker` (base) | 25,2B totales / ~4B activos | no disponible | Apache-2.0 | safetensors (no confirmado) | Modelo base sin cuantizar; -4,00 pts en All-Pass@1 |
| Gemma-4 26B A4B (familia original) | 25,2B totales / ~4B activos | no disponible | Apache-2.0 (segun familia Gemma-4) | safetensors/GGUF | Sin especializacion DevOps |

No se dispone de datos suficientes para comparar con alternativas de otros autores en la misma categoria (mismo tamano o misma tarea).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Gemma-4 hereda los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: no cuantificado; el ajuste sobre un corpus especifico puede reducir el rendimiento fuera del dominio DevOps.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no se especifica.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones adicionales, pero conviene verificar las condiciones de la familia Gemma-4 en el modelo base.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria; la unica cuantizacion publicada es `Q4_K_M`, sin variantes de mayor o menor precision; no se documentan resultados de benchmarks generales fuera del corpus propio del autor.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDocker-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDocker
- Dataset de evaluacion/entrenamiento: https://huggingface.co/datasets/flintglass/PrismDocker-Hard-Corpus
