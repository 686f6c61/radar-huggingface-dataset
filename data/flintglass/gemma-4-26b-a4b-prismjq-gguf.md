# flintglass/Gemma-4-26B-A4B-PrismJQ-GGUF

## Resumen

Gemma-4-26B-A4B-PrismJQ-GGUF es la version cuantizada en formato GGUF (Q4_K_M) del modelo ajustado `flintglass/Gemma-4-26B-A4B-PrismJQ`, un especialista en transformacion JSON y construccion de filtros `jq 1.7` desarrollado por flintglass a partir del modelo base `google/gemma-4-26b-a4b-it`. Resuelve un problema muy acotado pero critico en automatizacion DevOps y CLI: generar filtros `jq` correctos y ejecutables sobre estructuras JSON complejas, con manejo de nulos, claves opcionales ausentes, arrays vacios y empates en ordenaciones.

El modelo parte de una arquitectura MoE de 26B parametros totales con 4B activos (segun la nomenclatura del propio repositorio), ajustada mediante un adaptador PEFT LoRA sobre el corpus sintetico `flintglass/PrismJQ-Hard-Corpus` con 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test retenido. Cada filtro se valido en tiempo real con `jq-1.7.1` frente a entradas JSON visibles y cargas adversarias ocultas.

Es relevante ahora porque un modelo de 26B MoE con solo 4B activos reduce el coste de inferencia, y porque el ajuste especifico eleva la tasa de ejecucion limpia del 46% al 83% y reduce los tokens de salida un 66,5% respecto al modelo base identico, sin cambiar la licencia Apache-2.0. El repositorio GGUF ocupa 52,7 GB (multiples ficheros), con el fichero Q4_K_M principal de 15,64 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; 26B totales / 4B activos segun la nomenclatura del repositorio |
| Parametros totales | 25.233.142.046 (~25,2B segun metadatos del Hub) |
| Parametros activos | ~4B (A4B, segun nombre del modelo) |
| Longitud de contexto | No disponible (no consta en la informacion proporcionada) |
| Tipos de cuantizacion | Q4_K_M (GGUF, 15,64 GB); unica cuantizacion publicada |
| Idiomas soportados | Ingles (etiqueta `en`); el resto no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base `google/gemma-4-26b-a4b-it`, descrito por el autor como MoE de 26B parametros totales con 4B activos, y se ajusta mediante un adaptador PEFT LoRA de finalidad especifica: transformacion JSON con `jq 1.7`. La cuantizacion Q4_K_M se genero con llama.cpp para su distribucion en formato GGUF junto al fichero principal de 15,64 GB.

El entrenamiento se realizo sobre `flintglass/PrismJQ-Hard-Corpus`, un corpus sintetico generado con `google/gemma-4-26b-a4b-it` y verificado en ejecucion con `jq-1.7.1`. La seleccion de checkpoint se hizo estrictamente sobre la metrica de validacion (`best_epoch=2`), sin fuga del conjunto de test retenido. Los filtros cubren casos adversariales: nulos, claves opcionales ausentes, arrays vacios, empates y duplicados de identificador. No se reporta informacion sobre RLHF o DPO ni sobre el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`).
- Generacion y depuracion de filtros `jq 1.7` sobre estructuras JSON, incluyendo casos con nulos, claves opcionales, arrays vacios, empates y duplicados.
- Razonamiento en un solo paso orientado a transformaciones JSON individuales (no streaming multi-GB NDJSON, fuera de la distribucion evaluada).
- Sin soporte documentado de tool calling, function calling ni modo agente multi-paso.
- Sin capacidades multimodales, de vision ni de audio documentadas.
- Sin capacidades multilingues documentadas: solo etiqueta `en`.

## Casos de uso

- Generacion de filtros `jq` para pipelines CI/CD: dado un JSON de salida de herramientas como `kubectl`, `terraform` o `gh`, el modelo devuelve un filtro ejecutable para extraer o agregar campos, con alta tasa de ejecucion limpia (83%) que evita reintentos manuales.
- Parsing de salidas JSON en scripts DevOps: extraer recursos, contar estados (por ejemplo CrashLoopBackOff por namespace) o agrupar entidades desde respuestas de APIs y CLIs.
- Depuracion de filtros `jq` existentes: el modelo puede reescribir filtros que fallan ante nulos o claves ausentes, incidiendo en los casos adversariales cubiertos en entrenamiento.
- Preprocesado de datos en pipelines de análisis: normalizacion de registros JSON heterogeneos antes de ingestar en un almacen o base de datos.
- Asistente integrado en editores o shells: ayuda contextual para construir queries `jq` sobre el ultimo JSON cargado, con salida corta (media de 280,8 tokens) adecuada para respuestas rapidas.
- Automatizacion de pruebas de infraestructura: generar expresiones de comprobacion sobre JSON de estado de Kubernetes, contenedores o configuraciones de servicios.
- Enrutado de consultas en un sistema mayor: usar el modelo como especialista acotado cuando se detecta intencion de transformacion JSON, de forma que un orquestador delegue solo esos casos.

## Benchmarks y rendimiento

Resultados publicados por el autor en el test retenido (`hard_test`, n=500), con la misma base y el modelo entrenado evaluados en condiciones identicas:

| Modelo | All-JQ Pass@1 | Tasa exec. | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/Gemma-4-26B-A4B-PrismJQ (26B MoE / 4B activos) | 24,20% | 83,0% | 36,8% | 24,2% | 280,8 |
| Qwen3.8-27B | 13,20% | 66,8% | 28,0% | 13,2% | 401,3 |
| Gemma-4-26B-A4B-it (base identico) | 12,00% | 46,0% | 21,4% | 12,0% | 838,8 |
| DeepSeek-V3.2 | 11,80% | 50,6% | 21,6% | 11,8% | 226,4 |
| Qwen3.6-35B-A3B | 11,60% | 57,4% | 21,8% | 11,6% | 465,2 |
| Gemma-4-31B-IT | 11,40% | 50,8% | 22,6% | 11,4% | 324,7 |
| GPT-OSS-120B | 7,00% | 26,2% | 15,4% | 7,0% | 1795,9 |

Resumen de mejoras frente al base: All-JQ Pass@1 de 12,00% a 24,20% (+12,20 puntos), tasa de ejecucion limpia de 46,0% a 83,0% y reduccion de tokens de salida del 66,5% (de 838,8 a 280,8). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el fichero Q4_K_M: alrededor de 15,64 GB para los pesos mas overhead de KV cache y contexto; con ventana larga el uso sube por encima de 16-18 GB.
- GPU recomendadas para produccion: A100 40/80 GB, H100 80 GB o L40S, con margen amplio para batching.
- Consumo en GPU consumer: cabe en RTX 4090 (24 GB) en Q4_K_M; en GPU de 16 GB el margen es muy ajustado y conviene reducir contexto o dividir capas.
- Opciones de despliegue: llama.cpp (incluido `llama-cli` con carga directa de HF), Ollama mediante `hf.co/flintglass/Gemma-4-26B-A4B-PrismJQ-GGUF:Q4_K_M`; etiquetas del repositorio indican compatibilidad con endpoints; no se documenta compatibilidad con vLLM en la informacion proporcionada.
- Latencia y throughput: no disponibles estimados; el modelo genera de media 280,8 tokens por respuesta, lo que reduce sensiblemente el tiempo de salida frente al base identico (838,8 tokens) en la misma tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea JSON/jq | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/Gemma-4-26B-A4B-PrismJQ-GGUF | 26B MoE / 4B activos | No disponible | 24,20% Pass@1, 83,0% exec. | Apache-2.0 | Hugging Face (GGUF Q4_K_M) |
| Gemma-4-26B-A4B-it (base) | 26B MoE / 4B activos | No disponible | 12,00% Pass@1, 46,0% exec. | Apache-2.0 | Hugging Face |
| Qwen3.8-27B | ~27B | No disponible | 13,20% Pass@1, 66,8% exec. | No disponible | No disponible en la informacion proporcionada |
| Gemma-4-31B-IT | ~31B | No disponible | 11,40% Pass@1, 50,8% exec. | No disponible | No disponible en la informacion proporcionada |
| DeepSeek-V3.2 | No disponible | No disponible | 11,80% Pass@1, 50,6% exec. | No disponible | No disponible en la informacion proporcionada |

La comparativa de parametros y contexto de modelos de terceros no consta en la informacion proporcionada; solo se recogen los resultados de ejecucion de la tarea especifica publicados por el autor.

## Limitaciones y advertencias

- Distribucion de evaluacion auto-contenida: los benchmarks cubren transformaciones JSON de filtro unico y no incluyen streaming `--stream` sobre NDJSON multi-GB ni modulos externos de `jq`; el rendimiento real en esos escenarios puede degradarse.
- Corpus sintetico: los datos de entrenamiento se generaron con el propio modelo base y se validaron con `jq-1.7.1`, por lo que pueden existir sesgos propios del generador no medidos externamente.
- Tendencia a la alucinacion en filtros `jq` no ejecutables: la tasa de ejecucion limpia es 83%, no 100%; un 17% de las respuestas no produce filtros validos y conviene validar en ejecucion antes de aplicarlos en produccion.
- Idiomas: solo ingles segun metadatos; no hay garantia de calidad en castellano ni en otras lenguas.
- Contexto: la longitud maxima no esta documentada en la informacion proporcionada; conviene consultarla en la model card del base `google/gemma-4-26b-a4b-it` antes de planificar cargas largas.
- Licencia: Apache-2.0 permite uso comercial, siempre que se cumplan las condiciones del modelo base original (revisar la licencia de `google/gemma-4-26b-a4b-it`).
- Advertencia de mantenimiento: es un fine-tuning de un autor independiente; no existe soporte oficial de Google sobre esta variante y la actualizacion del repositorio no esta sujeta a calendario.
- Volumen del repositorio: 52,7 GB totales, con fichero principal Q4_K_M de 15,64 GB; si solo se quiere el Q4_K_M conviene descargar solo ese fichero en lugar del repo completo.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismJQ-GGUF
- Adaptador LoRA de origen: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismJQ
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Repositorio de llama.cpp y Ollama: no disponible en la informacion proporcionada
- Paper o blog: no disponible en la informacion proporcionada
