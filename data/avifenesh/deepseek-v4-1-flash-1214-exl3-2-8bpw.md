# Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw es una cuantizacion EXL3 de 2,8 bits por peso del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario Avifenesh. Se trata de un checkpoint de arquitectura MoE (mixture of experts) pensado para ejecutar el modelo Flash de DeepSeek en un par de estaciones DGX Spark de 128 GB cada una, con un total de pesos principales de 189,67 GiB y un repositorio de 203,7 GB.

El objetivo del checkpoint es reducir el peso del modelo lo suficiente como para caber en dos nodos DGX Spark sin perder demasiada calidad respecto al original. Segun la model card, los expertos enrutados promedian 2,7944 bits por peso, y la cuantizacion se realizo con la herramienta drinkme sobre la release 1214 de DeepSeek, incluyendo el drafter original sin reentrenamiento adicional.

Su relevancia actual radica en que permite desplegar un modelo MoE de gran tamano en hardware de borde o de laboratorio (dos GB10 con 128 GB de VRAM cada uno) mediante vLLM y un lanzador especifico que instala un cargador de rank-block y el codificador de prompt 1214 de DeepSeek, ya que el vLLM estandar no puede cargar las proyecciones gate y up divididas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun tags y plan de cuantizacion exl3_moe_plan.json |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.064 tokens en pruebas de entrada sin cache (perfil texto); 131.072 tokens en perfil vision |
| Tipos de cuantizacion | EXL3, 2,8 bits por peso (media de 2,7944 bits en expertos enrutados) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria vllm) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, que emplea una arquitectura MoE. La cuantizacion se realizo con la herramienta drinkme y produce un plan de asignacion de precision recogido en exl3_moe_plan.json, donde los expertos enrutados promedian 2,7944 bits por peso. El drafter original se cuantizo sin entrenamiento adicional.

El checkpoint incorpora dos ficheros Engram (203 GB en disco) que provienen directamente de DeepSeek, y el lanzador asociado instala el codificador de prompt 1214 de DeepSeek dentro de una imagen vLLM fijada. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo texto (perfil por defecto).
- Capacidad de vision opcional mediante el perfil `--profile vision`, limitado a una imagen y 131.072 tokens de contexto.
- Contexto muy largo en perfil texto: se documento una recuperacion de codigo con 1.048.064 tokens de entrada sin cache.
- Soporte de servidor compatible con OpenAI a traves de vLLM en `http://127.0.0.1:8000/v1`.
- Ejecucion distribuida en dos nodos DGX Spark mediante el lanzador pair.py.
- No se documentan en la informacion disponible capacidades de tool calling, agentes o modo de razonamiento explicito.

## Casos de uso

- Analisis de repositorios de codigo extensos: con una ventana de hasta 1.048.064 tokens sin cache, el modelo puede ingerir bases de codigo completas y responder preguntas sobre ellas en una sola pasada, lo que resulta adecuado para revisiones de seguridad o auditorias de dependencias.
- Recuperacion de informacion sobre documentos largos: el contexto de un millon de tokens permite consultar manuales tecnicos, normativa o expedientes completos sin troceado previo.
- Despliegue en laboratorio con hardware de borde: dos DGX Spark de 128 GB permiten ejecutar un MoE grande en un entorno controlado sin acceso a un cluster de GPU de centro de datos.
- Experimentacion en investigacion sobre cuantizacion: el checkpoint y su evaluacion KL (0,01462) y acuerdo top-1 (96,43%) sirven como referencia para estudiar el impacto de EXL3 a 2,8 bpw en modelos MoE.
- Servicio local compatible con OpenAI: el endpoint vLLM expuesto en `127.0.0.1:8000/v1` permite conectar clientes existentes para pruebas de integracion y prototipado.
- Evaluacion comparativa de checkpoints cuantizados: la metodologia publicada (254.846 posiciones de asistente en 199 conversaciones) permite replicar comparaciones frente a otros checkpoints como Mia v3 2,9 bpw.
- Procesamiento multimodal puntual: con el perfil vision activado, se puede analizar una imagen junto a un contexto de hasta 131.072 tokens.

## Benchmarks y rendimiento

La model card publica una evaluacion de fidelidad de cuantizacion frente al modelo original 1214 sobre 254.846 posiciones de asistente en 199 conversaciones (el 65% de los tokens evaluados corresponden a codigo):

| Checkpoint | Pesos principales | KL media | Acuerdo top-1 |
|---|---:|---:|---:|
| Mia v3 2.9 bpw | 199,00 GiB | 0,02145 | 95,53% |
| Este checkpoint (2.8 bpw) | 189,67 GiB | 0,01462 | 96,43% |

Con los ocho dominios ponderados por igual, la diferencia de KL se reduce a 0,03201 frente a 0,02460. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: pesos principales de 189,67 GiB, distribuidos entre dos nodos DGX Spark de 128 GB cada uno; el repositorio completo ocupa 203,7 GB y se recomienda reservar 407 GB por Spark para pesos, imagen y caches.
- GPU recomendadas: dos DGX Spark (GB10) con 128 GB de VRAM cada una y enlace RoCE operativo.
- No cabe en GPU de consumo convencional (RTX 4090, etc.) por el tamano del checkpoint.
- Opciones de despliegue: vLLM mediante el lanzador pair.py del repositorio drinkme (rama serve/deepseek-1214-spark); el vLLM estandar no puede cargar las proyecciones gate y up divididas.
- Requisitos del entorno: Git, Python 3.10+, rsync y NVIDIA Docker en ambos Sparks, mas SSH desde la maquina lanzadora.
- Latencia y throughput: no disponibles. La model card indica que la primera peticion de calentamiento es `13 × 17 = 221` antes de mostrar `Ready`.

## Comparativa con modelos similares

| Modelo | Pesos principales | KL media | Acuerdo top-1 | Licencia |
|---|---:|---:|---:|---|
| Este checkpoint (EXL3 2.8 bpw) | 189,67 GiB | 0,01462 | 96,43% | MIT |
| Mia v3 2.9 bpw | 199,00 GiB | 0,02145 | 95,53% | no disponible |
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | referencia | referencia | no disponible |

No se dispone de datos de parametros, contexto ni benchmarks estandar de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,8 bpw introduce desviacion respecto al modelo original: KL media de 0,01462 y acuerdo top-1 del 96,43%, lo que implica que aproximadamente un 3,6% de las predicciones top-1 difieren del original.
- El perfil por defecto es solo texto; la vision requiere activar `--profile vision` y esta limitada a una imagen y 131.072 tokens.
- El despliegue exige un lanzador especifico y una imagen vLLM fijada; el vLLM estandar no carga el checkpoint.
- Se requiere hardware muy especifico (dos DGX Spark con enlace RoCE) y 407 GB de espacio por nodo para la descarga completa.
- No se documentan sesgos conocidos, idiomas soportados ni restricciones adicionales de uso comercial; la licencia declarada es MIT.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- El modelo base y sus datos de entrenamiento no estan documentados en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Lanzador para dos Sparks: https://github.com/avifenesh/drinkme/tree/serve/deepseek-1214-spark/recipes/deepseek-1214-spark#quick-start
- Resultados de contexto y memoria: https://github.com/avifenesh/drinkme/blob/serve/deepseek-1214-spark/recipes/deepseek-1214-spark/RESULTS.md#current-text-profile
- Metodologia de evaluacion: https://github.com/avifenesh/drinkme/blob/main/docs/results.md#deepseek-v41-flash-1214
- Herramienta de cuantizacion drinkme: https://github.com/avifenesh/drinkme
- Checkpoint comparable Mia v3 2.9 bpw: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
