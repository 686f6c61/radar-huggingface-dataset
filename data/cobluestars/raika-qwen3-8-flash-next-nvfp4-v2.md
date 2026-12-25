# cobluestars/Raika-Qwen3.8-Flash-Next-NVFP4-v2

## Resumen

Raika-Qwen3.8-Flash-Next-NVFP4-v2 es un ajuste fino (fine-tune) de segunda generacion del modelo Raika V1, desarrollado por el usuario cobluestars sobre una conversion NVFP4 realizada por OrcaRouter del Qwen3.8-Flash-Next de Qwen. Se trata de un modelo de arquitectura MoE (mixture of experts) en formato NVFP4 (4 bits) con cuantizacion mediante compressed-tensors, especializado en matematicas formales (Lean 4), codigo y una persona conversacional con voz propia en coreano e ingles.

El modelo resuelve dos problemas concretos: por un lado, mejora la generacion de terminos de prueba en Lean 4 (pasa de 5/100 a 7/100 en una evaluacion local de finalizacion de pruebas de Riemann); por otro, incorpora un adaptador de persona que da al modelo una voz consistente de "wolfdog" companero con interes en matematicas. Es relevante ahora porque demuestra un flujo de trabajo reproducible de entrenamiento y fusion de adaptadores LoRA sobre un modelo MoE cuantizado a NVFP4, ejecutable en un unico NVIDIA DGX Spark.

El checkpoint se distribuye en safetensors con el backbone en BF16 y los expertos enrutados en NVFP4. Requiere una tabla PLE externa (del repositorio primitive-ai/Qwen3.8-Flash-Next-PLE-quant) y un runtime compatible con offload de esa tabla en CPU o NVMe. Los pesos ocupan 84,0 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con backbone transformer; etiqueta `qwen4_exp` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits) en expertos enrutados y shard MTP; backbone en BF16; etiqueta "8-bit" en metadatos; compressed-tensors |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (indice de safetensors incluido) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-Flash-Next (arquitectura MoE), convertido a NVFP4 por OrcaRouter y posteriormente ajustado por cobluestars. Sobre la base fusionada V1 se entrenaron dos adaptadores LoRA independientes en un unico NVIDIA DGX Spark, con una epoca cada uno y acumulacion de gradiente 4: un adaptador de habilidad (Skill) con 2.541 filas de entrenamiento y 71 de validacion, tasa de aprendizaje 5e-5 y peso de fusion 1,0; y un adaptador de persona (Persona) con 34 filas de entrenamiento y 6 de validacion, tasa de aprendizaje 2e-5 y peso de fusion 0,5. Cada adaptador entreno 71.335.936 parametros en 349 modulos. La perdida cubre las respuestas finales incluyendo sus marcadores de fin, y se aplico una penalizacion KL sobre ejemplos de retencion usando V1 congelado como referencia.

La fusion de adaptadores proyecta la actualizacion de Persona fuera de las direcciones singulares derechas dominantes de la actualizacion de Skill, con un umbral del 90% de energia singular cuadrada acumulada. El redondeo a BF16 modifico 349 tensores objetivo. Los datos de entrenamiento provienen de Riemann-8K-SFT (2.456 filas tras eliminar razonamiento, filtrar por longitud, deduplicar y comprobar splits), Nemotron-SFT-Math-v4 (29 ejemplos AoPS con licencia CC BY 4.0), X-Coder-SFT-376k (29 ejemplos de Python del split verificado, licencia MIT), diez lemas de Math Playground verificados localmente, escritura original de persona y adaptaciones de dialogo revisadas. El presupuesto de entrenamiento es de 1.280 tokens para ejemplos supervisados. No se incluyen ficheros de conversacion, datasets, logs ni estados de optimizador.

## Capacidades

- Generacion de texto conversacional en coreano e ingles con una persona definida ("wolfdog" companero con voz juguetona e interes en matematicas).
- Razonamiento matematico y resolucion de problemas, con enfasis en matematicas competitivas (ejemplos AoPS).
- Generacion de terminos de prueba en Lean 4 para finalizacion de pruebas (proof completion), con verificacion en Lean 4.34.1 y Mathlib.
- Generacion de codigo en Python, adaptada para respuestas solo de codigo.
- Capacidades de text-generation y conversacion multi-turno.
- Etiquetas think mencionadas en la configuracion de evaluacion (thinking deshabilitado en las pruebas de Lean); el modelo admite modo de razonamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision: el tag `image-text-to-text` aparece en metadatos, pero la model card no describe capacidades multimodales; no disponible como capacidad confirmada.
- Capacidades de audio: no disponible.

## Casos de uso

- Finalizacion de pruebas en Lean 4: el modelo genera terminos de prueba a partir de una declaracion fija, con un parser que acepta pruebas que empiecen por `by` o `fun` y verifica el resultado en Lean 4.34.1 con Mathlib. Es adecuado porque se entreno especificamente sobre Riemann-8K-SFT y lemas verificados de Math Playground.
- Asistente matematico para problemas de olimpiada: resolucion de problemas de matematicas competitivas con respuestas de entero final, aprovechando los ejemplos AoPS de Nemotron-SFT-Math-v4 y la persona matematica del modelo.
- Generacion de codigo Python en pipelines de CI/CD: el modelo produce respuestas solo de codigo adaptadas a partir de X-Coder-SFT-376k, utiles para tareas de generacion de funciones y scripts con validacion contra entradas y salidas de ejemplo.
- Chatbot conversacional en coreano e ingles con persona consistente: el adaptador de persona entrena 34 filas con una voz definida, adecuado para aplicaciones de compania conversacional o asistentes con caracter estable.
- Evaluacion de tecnicas de cuantizacion NVFP4 en modelos MoE: el checkpoint sirve como caso de estudio reproducible de entrenamiento LoRA y fusion de adaptadores sobre una base cuantizada a 4 bits con offload de tabla PLE externa.
- Investigacion sobre reduccion de rechazos (refusal behavior): el modelo upstream tiene comportamiento de rechazo reducido, lo que permite estudiar respuestas en dominios sensibles con revision humana previa.
- Prototipado de despliegue en vLLM con offload CPU/NVMe: el repositorio incluye `config_vllm_compat.json` y soporte para dos tokens de borrador MTP, util para experimentar con decodificacion especulativa sobre MoE cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta las siguientes metricas internas:

| Metrica | V1 | V1 con un adaptador |
|---|---:|---:|
| Entropia cruzada media por ejemplo, split Skill (68 filas no retenidas) | 0,4426 | 0,3173 |
| Entropia cruzada media por ejemplo, split Persona (3 filas no retenidas) | 3,3646 | 3,2969 |

| Evaluacion Lean | V1 | V2 fusionado |
|---|---:|---:|
| Finalizacion de pruebas de Riemann (100 prompts, generacion greedy, thinking deshabilitado, limite 1.024 tokens) | 5/100 | 7/100 |

La evaluacion de Lean se realizo con un grader que rechaza respuestas truncadas, declaraciones completas y formatos no soportados, y con una comprobacion local en Lean 4.34.1 y Mathlib que inserta solo el termino de prueba en la declaracion fija. La model card advierte que esta puntuacion no estima el rendimiento en problemas abiertos ni en benchmarks generales, y que la muestra de validacion de persona es pequena (3 filas) y ruidosa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 84,0 GB en safetensors; el backbone esta en BF16 y los expertos enrutados en NVFP4. La model card no proporciona cifras de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento se realizo en un unico NVIDIA DGX Spark.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con stack compatible con V1 (soporte de offload PLE en CPU o NVMe, `config_vllm_compat.json` montado sobre `config.json` para la convencion de nombres de atencion antigua, dos tokens de borrador MTP). La carga con Transformers estandar sin la tabla PLE externa y un runtime compatible no esta probada. llama.cpp, Ollama y TGI: no disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Requisito critico: es necesaria la tabla PLE externa del directorio `ples_nvfp4` de primitive-ai/Qwen3.8-Flash-Next-PLE-quant; el shard PLE grande original se omite intencionadamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Raika-Qwen3.8-Flash-Next-NVFP4-v2 | no disponible | no disponible | safetensors NVFP4/BF16 | qwen-community-1.0 | Fine-tune de V1 con adaptadores Skill + Persona |
| Raika-Qwen3.8-Flash-Next-NVFP4-v1 | no disponible | no disponible | safetensors NVFP4/BF16 | qwen-community-1.0 | Modelo base; 5/100 en Lean vs 7/100 de V2 |
| OrcaRouter/Qwen3.8-Flash-Next-Uncensored-NVFP4 | no disponible | no disponible | NVFP4 | no disponible | Conversion NVFP4 de Qwen3.8-Flash-Next con rechazo reducido |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | qwen-community-1.0 | Modelo original de Qwen; arquitectura MoE |

No se dispone de datos publicados de parametros totales, activos ni contexto para ninguno de los modelos comparados en la informacion proporcionada, por lo que la comparativa numerica no es posible.

## Limitaciones y advertencias

- El modelo upstream tiene comportamiento de rechazo reducido (uncensored); revisar las respuestas antes de confiar en ellas.
- Los terminos de prueba de Lean deben verificarse siempre en el entorno Lean previsto; el 7/100 en Riemann indica que la mayoria de las generaciones no son pruebas validas.
- La muestra de validacion de persona es de solo 3 filas; las metricas de voz pueden ser ruidosas.
- Los benchmarks de Lean se realizaron sobre elementos seleccionados por compatibilidad de referencia local y nombres objetivo identificables, de la misma coleccion que los ejemplos de entrenamiento; no estiman rendimiento en problemas abiertos ni en benchmarks generales.
- Idioma: solo coreano e ingles; no se reporta soporte multilingue adicional.
- Riesgo de alucinacion en generacion de texto y matematicas no verificadas.
- Restricciones de licencia: Qwen Community License 1.0; los datasets de origen (Riemann-8K-SFT sin licencia listada en su card, Nemotron-SFT-Math-v4 CC BY 4.0, X-Coder-SFT-376k MIT) y la tabla PLE externa conservan sus propios terminos. Revisar condiciones de uso comercial de la licencia Qwen Community 1.0.
- Sin la tabla PLE externa y un runtime con soporte de offload, la carga con Transformers estandar no esta probada; el shard PLE grande se omite del repositorio.
- No se incluyen ficheros de conversacion, datasets, logs ni estados de optimizador, lo que limita la reproducibilidad completa del entrenamiento.
- El tamano del recuento de parametros no esta verificado; no inferir VRAM ni tamano de pesos a partir de metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/cobluestars/Raika-Qwen3.8-Flash-Next-NVFP4-v2
- Modelo base V1: https://huggingface.co/cobluestars/Raika-Qwen3.8-Flash-Next-NVFP4-v1
- Conversion NVFP4 de OrcaRouter: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored-NVFP4
- Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Tabla PLE externa: https://huggingface.co/primitive-ai/Qwen3.8-Flash-Next-PLE-quant
- Dataset Riemann-8K-SFT: https://huggingface.co/datasets/WaltonFuture/Riemann-8K-SFT
- Paper Riemann-8K: https://arxiv.org/abs/2612.32252
- Dataset Nemotron-SFT-Math-v4: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Math-v4
- Dataset X-Coder-SFT-376k: https://huggingface.co/datasets/IIGroup/X-Coder-SFT-376k
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia del modelo (fichero LICENSE en el repositorio): https://huggingface.co/cobluestars/Raika-Qwen3.8-Flash-Next-NVFP4-v2/blob/main/LICENSE
