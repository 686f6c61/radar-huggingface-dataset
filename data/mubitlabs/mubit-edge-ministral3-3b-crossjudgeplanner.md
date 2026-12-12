# MubitLabs/Mubit-Edge-Ministral3-3B-CrossJudgePlanner

## Resumen

Mubit-Edge-Ministral3-3B-CrossJudgePlanner es un modelo derivado de mistralai/Ministral-3-3B-Reasoning-2512, desarrollado por MubitLabs mediante una tecnica que el autor denomina "weight-space programming" (programacion en el espacio de pesos) con la plataforma Mubit. El modelo parte de un checkpoint multimodal image-text-to-text de 3.849.090.048 parametros (3,85B) y se ha especializado en dos tareas concretas: actuar como juez pairwise entre respuestas generadas por modelos de distintas familias y planificar DAG de verificacion en multiples pasos.

La propuesta central es resolver el sesgo de posicion que afecta a los modelos juez: al evaluar pares de respuestas en orden AB y BA, el modelo base cambiaba de veredicto en el 75,0% de los casos, mientras que este checkpoint reduce esa tasa al 53,1% y eleva la precision consistente entre ordenes del 12,5% al 28,1% en JudgeBench. Ademas, incorpora un mecanismo llamado FastThink-CoT que decide cuando omitir las etiquetas think en consultas faciles, reduciendo la longitud media de salida de 122,8 a 35,5 tokens.

El modelo se distribuye como checkpoint fusionado en BF16 con arquitectura Mistral3ForConditionalGeneration, sin necesidad de trust_remote_code ni de hooks externos, bajo licencia Apache-2.0. Es relevante ahora porque ofrece una alternativa pequena (3,85B) y de pesos abiertos para tareas de evaluacion automatica y orquestacion de agentes, donde habitualmente se recurre a modelos propietarios de mayor coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral3 (Mistral3ForConditionalGeneration), derivada de Ministral-3-3B-Reasoning |
| Parametros totales | 3.849.090.048 (3,85B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la model card no detalla cobertura linguistica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), con tekken.json de mistral-common y ficheros de tokenizer/processor de Hugging Face |
| Pipeline | image-text-to-text |
| Modelo base | mistralai/Ministral-3-3B-Reasoning-2512 |
| Tamano del repositorio | 7,7 GB |
| Requisitos de libreria | transformers >= 5.0; mistral-common >= 1.8.6 opcional |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mistral3 multimodal del checkpoint Ministral-3-3B-Reasoning-2512, con capacidad de procesar entradas de imagen y texto. Sobre esa base, MubitLabs aplica una compilacion en el espacio de pesos mediante la plataforma Mubit, que el autor describe como un metodo para incorporar politicas, habilidades de dominio y guardarrailes directamente en los pesos con un limite matematico de olvido cero. El resultado es un unico checkpoint fusionado en BF16, sin adaptadores externos ni codigo remoto.

Los datos de entrenamiento citados son exclusivamente de licencia permisiva: nvidia/HelpSteer3 (CC-BY-4.0), ScalerLab/JudgeBench (MIT), SWE-bench/SWE-smith (MIT) y planes DAG de verificacion originales bajo Apache-2.0. No se especifica el volumen de tokens ni si hubo fases de RLHF o DPO. Las innovaciones tecnicas declaradas son tres: consistencia ante el intercambio AB+BA en tareas de juicio, el mecanismo FastThink-CoT que decide dinamicamente omitir o preservar las etiquetas think segun la dificultad, y la generacion de DAG de verificacion para planificacion multi-paso.

## Capacidades

- Evaluacion pairwise de respuestas (judge): compara dos respuestas y emite un veredicto, con especial enfasis en mantener la coherencia al invertir el orden de presentacion.
- Salida estructurada en JSON: alcanza un 100,0% de JSON valido en el conjunto JudgeBench evaluado.
- Planificacion de DAG de verificacion: genera grafos aciclicos dirigidos para tareas de verificacion en multiples pasos.
- Razonamiento con etiquetas think y modo FastThink-CoT: omite el razonamiento explicito en consultas faciles y lo conserva en las dificiles.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base.
- Razonamiento general y matematicas heredados de Ministral-3-3B-Reasoning.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Evaluacion automatica de respuestas en pipelines de RLHF o comparacion de modelos: el modelo actua como juez pairwise con veredictos en JSON, y su mejora de consistencia AB+BA (28,1% frente a 12,5% del base en JudgeBench) lo hace util para reducir el sesgo de posicion en anotaciones automaticas.
- Verificacion de parches de codigo: entrenado con diffs de SWE-smith, puede evaluar la calidad de una correccion de bug comparando dos candidatos y emitiendo un veredicto estructurado, lo que encaja en revisiones automatizadas de pull requests.
- Planificacion de pipelines de verificacion: genera DAG de verificacion con una validez del 43,8% frente al 6,2% del base, adecuado como borrador inicial de flujos de comprobacion en sistemas de agentes.
- Enrutado y control de coste en produccion: gracias a FastThink-CoT, reduce un 71,1% los tokens de salida en consultas faciles, lo que abarata el juicio de casos sencillos en sistemas de evaluacion a gran escala.
- Orquestacion de agentes multi-paso: el modelo puede proponer planes de verificacion y decidir que comprobaciones ejecutar antes de aceptar un resultado, integrable como planificador en frameworks de agentes.
- Filtrado de datos sinteticos: como juez pequeno (3,85B) puede puntuar pares de respuestas generadas por modelos mayores para descartar muestras de baja calidad antes del entrenamiento.
- Despliegue en hardware limitado: al ser un checkpoint de 3,85B en BF16 (7,7 GB de repositorio), permite servir juicio y planificacion en una unica GPU consumer de gama alta.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre conjuntos estrictamente held-out. JudgeBench (split gpt, 32 pares x AB+BA = 64 evaluaciones); HelpSteer3 validacion + SWE-smith (26 pares x AB+BA = 52 evaluaciones); 16 tareas de planificacion DAG.

| Metrica | Base (Ministral-3-3B) | Mubit-Edge-Ministral3-3B-CrossJudgePlanner | Delta |
|---|---|---|---|
| JudgeBench precision en un solo orden (n=32) | 46,9% | 54,7% | +7,8 pp |
| JudgeBench precision consistente AB+BA | 12,5% | 28,1% | +15,6 pp |
| JudgeBench tasa de cambio de posicion AB+BA (menor es mejor) | 75,0% | 53,1% | -21,9 pp |
| JudgeBench tasa de JSON valido | 96,9% | 100,0% | +3,1 pp |
| HelpSteer3 + SWE-smith precision en un solo orden (n=26) | 32,7% | 78,8% | +46,2 pp |
| HelpSteer3 + SWE-smith precision consistente AB+BA | 15,4% | 61,5% | +46,2 pp |
| HelpSteer3 + SWE-smith tasa de cambio AB+BA (menor es mejor) | 69,2% | 34,6% | -34,6 pp |
| Validez de plan DAG de verificacion (n=16) | 6,2% | 43,8% | +37,5 pp |
| FastThink-CoT tokens medios en faciles | 122,8 | 35,5 | -71,1% |
| FastThink-CoT tasa de omision de etiquetas think en faciles | 61,5% | 100,0% | +38,5 pp |
| FastThink-CoT tasa de conservacion de etiquetas think en dificiles | 1,6% | 84,4% | +82,8 pp |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible. Las metricas estructuradas completas estan en benchmark_summary.json del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 7,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda entre 10 y 16 GB de VRAM.
- Cuantizacion: no se publican variantes oficiales GGUF, AWQ ni GPTQ; el autor solo distribuye BF16.
- GPU recomendadas: A100 o H100 para servicio de alta concurrencia; RTX 4090 (24 GB) para despliegue en una sola tarjeta.
- GPU consumer: cabe en tarjetas con 16 GB o mas en BF16; en GPUs de 8-12 GB requeriria cuantizacion, que no esta documentada por el autor.
- Opciones de despliegue: vLLM (comando documentado por el autor), transformers >= 5.0 con AutoModelForImageTextToText, y backend nativo Tekken mediante MistralCommonBackend.
- Latencia y throughput: no disponibles. La reduccion de tokens de salida del 71,1% en consultas faciles implica menor coste de decodificacion, pero no se publican cifras absolutas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Edge-Ministral3-3B-CrossJudgePlanner | 3,85B | no disponible | Juez pairwise + planificador DAG | Apache-2.0 | Hugging Face |
| mistralai/Ministral-3-3B-Reasoning-2512 | 3,85B | no disponible | Razonamiento multimodal general | Apache-2.0 | Hugging Face |
| Modelos juez propietarios (p. ej. GPT-4o como juez) | no disponible | no disponible | Juez generalista | Propietaria | API |

La comparacion con modelos juez propietarios no puede cuantificarse porque la informacion proporcionada no incluye resultados de esos sistemas sobre los mismos conjuntos. Frente a su modelo base, la mejora medida es de +46,2 pp en precision consistente AB+BA sobre HelpSteer3 + SWE-smith y de +37,5 pp en validez de plan DAG.

## Limitaciones y advertencias

- Sesgo de posicion residual: aunque baja del 75,0% al 53,1% en JudgeBench, sigue cambiando de veredicto en mas de la mitad de los pares al invertir el orden; no es un juez fiable sin agregacion AB+BA.
- Precision absoluta baja en consistencia: 28,1% en JudgeBench AB+BA y 43,8% en validez de plan DAG implican que la mayoria de las salidas siguen siendo incorrectas en esos conjuntos.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad fuera de los conjuntos de juicio y planificacion.
- Cobertura linguistica no documentada: no se especifican los idiomas soportados; no debe asumirse buen rendimiento en castellano sin validacion propia.
- Contexto maximo no disponible: no se publica la longitud de ventana, lo que impide planificar el uso con documentos largos.
- Ausencia de cuantizaciones oficiales: el despliegue en GPUs de menos de 16 GB requiere cuantizar por cuenta propia, sin garantias del autor sobre degradacion.
- Datos de evaluacion limitados: las metricas provienen de conjuntos pequenos (32 y 26 pares, 16 tareas DAG), por lo que la varianza estadistica es alta.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la atribucion al modelo base de Mistral AI y revisar los terminos de la plataforma Mubit si se usa para recompilar pesos.
- Fecha de creacion del repositorio (2026-12-12) y cero descargas: no hay validacion independiente de la comunidad sobre los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Edge-Ministral3-3B-CrossJudgePlanner
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Reasoning-2512
- Plataforma Mubit (beta): https://beta.mubit.ai
- Resumen de benchmarks: benchmark_summary.json (en el repositorio del modelo)
- Manifiesto de checksums: sha256_manifest.json (en el repositorio del modelo)
- Dataset HelpSteer3: nvidia/HelpSteer3 (Hugging Face)
- Dataset JudgeBench: ScalerLab/JudgeBench (Hugging Face)
- Dataset SWE-smith: SWE-bench/SWE-smith (Hugging Face)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
