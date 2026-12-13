# flintglass/GPT-OSS-20B-PrismDiff

## Resumen

GPT-OSS-20B-PrismDiff es un ajuste fino del modelo abierto `openai/gpt-oss-20b` desarrollado por Flintglass Labs, orientado especificamente a la revision automatica de pull requests y a la categorizacion de bugs. El modelo parte de la arquitectura MoE de GPT-OSS-20B y se entrena mediante RLVR (aprendizaje por refuerzo con recompensas verificables, en concreto PPO-clipped GRPO) sobre un corpus sintetico de diffs contrafactuales verificados por ejecucion, denominado PrismDiff-Hard-Corpus.

El objetivo del ajuste es reducir los falsos positivos en revision de codigo automatizada: el modelo base sin entrenar marca como bug el 33,80% de los diffs benignos dificiles, mientras que la version entrenada baja esa tasa al 2,40% manteniendo una F1 de bug del 82,84%. Con 20.914.757.184 parametros totales (arquitectura MoE heredada del base), licencia Apache-2.0 y pesos en safetensors BF16, se posiciona como una alternativa especializada y de pesos abiertos frente a modelos frontera de mayor tamano evaluados en el mismo benchmark.

La relevancia actual radica en la combinacion de licencia permisiva (100% Apache-2.0), disponibilidad de cuantizaciones GGUF y una mejora medible de +19,40 puntos en precision por pares sobre el modelo base en dominios de ingenieria no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de openai/gpt-oss-20b) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF en repo separado (flintglass/GPT-OSS-20B-PrismDiff-GGUF) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repo secundario |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del base `openai/gpt-oss-20b`, un transformer con mezcla de expertos (MoE) de aproximadamente 20,9 mil millones de parametros totales. El ajuste fino se realiza con RLVR mediante PPO-clipped GRPO, una variante de optimizacion por politica proximal con recorte aplicada a group relative policy optimization, lo que permite optimizar directamente recompensas verificables en lugar de depender solo de preferencias humanas.

El entrenamiento utiliza exclusivamente el dataset `flintglass/PrismDiff-Hard-Corpus`, compuesto al 100% por diffs de pull requests contrafactuales sinteticos verificados por ejecucion, distribuidos en 14 dominios de ingenieria de entrenamiento. La particion de validacion contiene 300 pares en 2 dominios disjuntos y la de test duro (`hard_test`) contiene 500 pares contrafactuales (1.000 diffs) en 4 dominios no vistos. El checkpoint publicado corresponde al paso 50, seleccionado estrictamente sobre `validation.jsonl` por mejor precision por pares (71,67%). El corpus fue sintetizado por un pipeline dual Apache-2.0 con verificacion de ejecucion basado en `openai/gpt-oss-120b` y `google/gemma-4-26b-a4b-it`.

## Capacidades

- Revision automatica de pull requests: analisis de diffs Git y deteccion de bugs introducidos por un cambio.
- Categorizacion de bugs en 8 clases distintas.
- Razonamiento contrafactual: comparacion de pares de diffs para determinar cual introduce un defecto.
- Deteccion de codigo benigno dificil con baja tasa de falsos positivos (2,40% en `hard_test`).
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (`language: en`).
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Revision automatizada en CI/CD: integrar el modelo como paso previo al merge para analizar el diff de cada PR y emitir un veredicto de bug o benigno, aprovechando su baja tasa de falsos positivos para no bloquear cambios correctos.
- Triaje de incidencias: clasificar reportes de bugs en una de las 8 categorias soportadas para enrutarlos al equipo correspondiente.
- Deteccion de regresiones en pipelines de integracion: comparar pares de diffs (antes y despues) para identificar que cambio concreto introduce un defecto.
- Auditoria de codigo en dominios regulados: usar la licencia Apache-2.0 y los pesos abiertos para desplegar el modelo on-premise sin dependencia de APIs externas.
- Filtrado de ruido en herramientas de analisis estatico: reducir alertas falsas combinando el modelo con linters y SAST existentes, ya que su FPR en diffs benignos dificiles es del 2,40%.
- Generacion de comentarios de revision: producir resumenes en ingles del diff y de la categoria de bug detectada para incorporarlos como comentarios automaticos en la plataforma de revision.
- Evaluacion comparativa de modelos de revision de codigo: servir como referencia interna gracias a sus resultados publicados en el benchmark PrismDiff-Hard.

## Benchmarks y rendimiento

Evaluacion sobre `PrismDiff-Hard` (`hard_test`, n = 500 pares contrafactuales / 1.000 diffs, 4 dominios no vistos), `temperature=0.0`, `max_tokens=512`:

| Modelo | Precision por pares | F1 de bug | FPR en benignos dificiles | Recall de bug | Precision de categoria (8 clases) | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| GPT-OSS-20B-PrismDiff (paso 50) | 70,60% (+19,40 pts) | 82,84% | 2,40% | 72,40% | 65,20% | 118,8 (-9,2%) |
| openai/gpt-oss-20b (base sin ajustar) | 51,20% | 76,57% | 33,80% | 83,00% | 61,20% | 130,9 |
| Gemma-4-31B-IT | 53,80% | 75,88% | 26,60% | 77,40% | 63,40% | 96,6 |
| Qwen3.8-27B | 51,80% | 76,49% | 35,00% | 83,60% | 66,00% | 113,1 |
| Qwen3.6-35B-A3B | 50,40% | 74,88% | 35,00% | 80,80% | 63,00% | 135,6 |
| GPT-OSS-120B | 47,00% | 74,62% | 41,80% | 84,40% | 63,80% | 145,8 |
| DeepSeek-V3.2 | 39,20% | 73,12% | 53,40% | 88,40% | 72,00% | 76,4 |

Nota: los baselines frontera se evaluaron zero-shot sin ajuste sobre este corpus. El modelo entrenado sacrifica algo de recall de bug (72,40% frente a 83,00% del base) a cambio de una reduccion drastica del FPR y una mejora sustancial en precision por pares.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 42 GB solo para pesos, mas overhead de activaciones y cache KV; requiere GPU de 80 GB (A100, H100) para ejecucion holgada en BF16.
- Cuantizaciones GGUF disponibles en `flintglass/GPT-OSS-20B-PrismDiff-GGUF`, que permiten reducir requisitos de memoria, aunque no se especifican los niveles concretos ni sus tamanos.
- GPU consumer: no disponible en la informacion proporcionada; con cuantizacion GGUF agresiva podria intentarse en GPUs de 24 GB (RTX 4090) o 32 GB, pero no hay datos confirmados.
- Opciones de despliegue: llama.cpp u Ollama mediante los GGUF publicados; vLLM y TGI no confirmados para esta variante.
- Latencia y throughput: no disponible en la informacion proporcionada. El modelo entrenado genera 118,8 tokens de media por respuesta frente a 130,9 del base, un 9,2% menos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision por pares (PrismDiff-Hard) | FPR benignos | Licencia |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismDiff | 20,9 mil millones | no disponible | 70,60% | 2,40% | Apache-2.0 |
| openai/gpt-oss-20b | 20,9 mil millones | no disponible | 51,20% | 33,80% | Apache-2.0 |
| Qwen3.8-27B | 27 mil millones (aprox.) | no disponible | 51,80% | 35,00% | no disponible |
| Gemma-4-31B-IT | 31 mil millones (aprox.) | no disponible | 53,80% | 26,60% | no disponible |
| GPT-OSS-120B | 120 mil millones (aprox.) | no disponible | 47,00% | 41,80% | no disponible |

La comparativa se limita a los datos del benchmark PrismDiff-Hard publicados por el autor; no hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el uso en otros idiomas no esta validado.
- El corpus de entrenamiento y evaluacion es 100% sintetico y generado por el mismo pipeline dual, por lo que los resultados pueden no transferirse a diffs reales de produccion con la misma magnitud.
- El recall de bug baja respecto al base (72,40% frente a 83,00%): el modelo prioriza precision y puede dejar pasar algunos bugs reales.
- La precision de categoria en 8 clases es del 65,20%, insuficiente para clasificacion automatica sin supervision humana.
- Riesgo de alucinacion en la descripcion de bugs no verificado fuera del benchmark del autor.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar los terminos del modelo base `openai/gpt-oss-20b`.
- Solo 1 like y 0 descargas en el momento de la consulta: modelo muy reciente y sin validacion comunitaria independiente.
- No hay datos publicados de contexto maximo, por lo que no se puede garantizar el manejo de diffs muy extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismDiff
- Cuantizaciones GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismDiff-GGUF
- Demo interactiva: https://huggingface.co/spaces/flintglass/PrismDiff-Demo
- Dataset PrismDiff-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
