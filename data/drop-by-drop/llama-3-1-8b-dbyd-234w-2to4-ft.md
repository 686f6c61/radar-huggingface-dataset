# Drop-by-Drop/Llama-3.1-8B-DbyD-234W-2to4-FT

## Resumen

Llama-3.1-8B-DbyD-234W-2to4-FT es un checkpoint cuantizado del modelo Llama-3.1-8B de Meta, publicado por el grupo Drop-by-Drop. Su particularidad es que implementa una cuantizacion de precision variable ("any-precision") mediante codebooks aditivos: un unico archivo de pesos permite ejecutar el modelo a 2, 3 o 4 bits por peso sin necesidad de recuantizar ni recargar el modelo. Las precisiones inferiores son prefijos de las superiores, de modo que el cambio de bitwidth es inmediato en tiempo de ejecucion.

La tecnica subyacente, descrita en el articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks" (ICLR 2027, arXiv:2606.12876), combina rotacion Block-Hadamard, calibracion por capas y fine-tuning KL de tipo Matryoshka sobre 2, 3 y 4 bits. El checkpoint ocupa 5,6 GB en el repositorio de Hugging Face y declara 4.545.056.768 parametros en los metadatos del Hub.

Es relevante porque propone una alternativa practica a los esquemas de cuantizacion fija (GPTQ, AWQ, bitsandbytes): un mismo artefacto sirve para distintos presupuestos de memoria y latencia, lo que simplifica el despliegue en entornos con recursos heterogeneos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos cuantizados con codebooks aditivos |
| Parametros totales | 4.545.056.768 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en la evaluacion publicada; el modelo base Llama 3.1 soporta hasta 131.072 tokens (no verificado en este checkpoint) |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso en un mismo checkpoint (any-precision); 4 codebooks aditivos, codigos de 8 bits, grupos de 8 pesos |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados del modelo base Llama 3.1: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes, segun la documentacion de Meta) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | Safetensors (libreria transformers, con codigo de carga propio `load_dbyd`) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.1-8B, un transformer decoder-only de 8.000 millones de parametros con atencion por grupos (GQA) y RoPE. Sobre esa base se aplica la cuantizacion Drop-by-Drop: cuatro codebooks aditivos con codigos de 8 bits y grupos de 8 pesos, precedidos de una rotacion Block-Hadamard (bloque de 256 con signos aleatorios) que reduce valores atipicos antes de cuantizar.

El proceso de entrenamiento de la cuantizacion incluye calibracion sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens), calibracion capa por capa y, finalmente, fine-tuning con perdida KL de tipo Matryoshka sobre 2, 3 y 4 bits. Este ultimo paso es el que permite que las representaciones de menor precision sean prefijos coherentes de las de mayor precision, habilitando el cambio de bitwidth sin recarga. No se indica en la informacion disponible si hubo RLHF o DPO adicionales sobre el modelo base.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas heredados de Llama 3.1.
- Razonamiento, codigo y matematicas, con el rendimiento degradado segun el bitwidth seleccionado (ver tabla de perplejidad).
- Ejecucion con precision conmutable en tiempo de ejecucion (2, 3 o 4 bits) mediante `model.set_bits(n)`.
- Compatibilidad con el ecosistema transformers y con text-generation-inference (tags del Hub).
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card; el modelo base Llama 3.1 lo soporta, pero no se verifica en este checkpoint cuantizado.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para este checkpoint.
- Capacidades multimodales (vision, audio): no disponibles; es un modelo solo de texto.

## Casos de uso

- Despliegue con presupuesto de memoria variable: un mismo checkpoint sirve para servir a 4 bits en GPU con holgura y bajar a 2 bits cuando la carga o la memoria disponible lo exijan, sin descargar ni recuantizar pesos.
- Prototipado rapido en GPU de consumo: con 2 bits el modelo cabe en tarjetas de 8-12 GB, permitiendo experimentar con Llama 3.1-8B en equipos domesticos antes de pasar a un despliegue mayor.
- Servicio de generacion de texto en produccion con text-generation-inference: el tag `text-generation-inference` y `endpoints_compatible` indican compatibilidad con endpoints gestionados, util para APIs de texto con requisitos de latencia moderados.
- Evaluacion de tecnicas de cuantizacion: investigadores que comparen esquemas any-precision frente a GPTQ, AWQ o bitsandbytes pueden usar este checkpoint como referencia reproducible con perplejidades publicadas en WikiText-2 y C4.
- Fine-tuning ligero o adaptacion de dominio: al cargarse con transformers y `load_dbyd`, se puede integrar en pipelines de ajuste con LoRA sobre la representacion de 4 bits, manteniendo la opcion de inferir a menor precision.
- Clasificacion y extraccion de informacion en lotes: tareas de etiquetado o resumen por lotes donde el throughput importa mas que la calidad maxima, ejecutando a 3 bits con una perdida de perplejidad acotada (6,99 frente a 5,84 en FP16).
- Chat y asistentes de texto en entornos con GPU compartida: la conmutacion de bitwidth permite degradar la precision bajo picos de carga sin reiniciar el servicio.

## Benchmarks y rendimiento

Perplejidad publicada en la model card (contexto de 4096 tokens, ejecucion unica):

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 5,84 | 8,43 |
| 4 | 4,01 | 6,19 | 9,10 |
| 3 | 3,01 | 6,99 | 10,44 |
| 2 | 2,01 | 11,13 | 17,49 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. El autor remite al articulo (arXiv:2606.12876) para metricas adicionales y comparaciones con metodos del estado del arte.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de activaciones ni cache KV): aproximadamente 2,3 GB a 2 bits, 3,4 GB a 3 bits y 4,5 GB a 4 bits, calculados a partir de los bits/peso medidos (2,01, 3,01 y 4,01) sobre 4.545 millones de parametros. Con cache KV y overhead de runtime, anadir entre 1 y 3 GB segun longitud de contexto.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para servicio en produccion; RTX 4090 (24 GB) para desarrollo y despliegue a 4 bits con contexto largo.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) a cualquier bitwidth; a 2 bits es viable en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4070) con contexto moderado.
- Opciones de despliegue: transformers con el codigo `hf.dbyd_hf` del repositorio GitHub del autor; text-generation-inference (tag del Hub); no se documenta soporte para llama.cpp, Ollama, vLLM ni TGI estandar sin el codigo de carga especifico.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-DbyD-234W-2to4-FT (este) | 4.545 M | 4096 evaluados | 6,19 (4 bits) / 6,99 (3 bits) / 11,13 (2 bits) | Llama 3.1 Community | Hugging Face, codigo de carga propio |
| Llama-3.1-8B (FP16 base) | 8.030 M | 131.072 | 5,84 | Llama 3.1 Community | Hugging Face, transformers estandar |
| Llama-3.1-8B cuantizado con GPTQ/AWQ (4 bits) | ~8.030 M | 131.072 | No disponible en la informacion | Llama 3.1 Community | Hugging Face, vLLM/TGI estandar |

La ventaja diferencial de este checkpoint es la conmutacion de bitwidth sin recarga; su desventaja frente a GPTQ/AWQ es que requiere codigo de carga especifico (`load_dbyd`) en lugar de los formatos estandar soportados por vLLM o llama.cpp.

## Limitaciones y advertencias

- La perplejidad a 2 bits se degrada notablemente (11,13 en WikiText-2 frente a 5,84 en FP16), por lo que 2 bits solo es recomendable cuando la calidad no es critica.
- Los resultados publicados provienen de una unica ejecucion; no hay intervalos de confianza ni evaluaciones repetidas.
- No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para este checkpoint; el rendimiento en razonamiento, codigo y matematicas a cada bitwidth no esta verificado.
- La carga requiere el repositorio GitHub del autor (`liza-babaoglu/Drop-by-Drop`) y la funcion `load_dbyd`; no es un checkpoint estandar de transformers ni funciona con herramientas de inferencia habituales sin adaptacion.
- Licencia Llama 3.1 Community: uso comercial permitido con condiciones (politica de uso aceptable, atribucion "Built with Llama", umbral de 700 millones de usuarios mensuales para licencia separada).
- Los pesos fueron modificados por cuantizacion; los sesgos y riesgos de alucinacion del modelo base Llama 3.1 se heredan y pueden amplificarse a menor precision.
- El contexto evaluado es de 4096 tokens; el comportamiento a contextos largos (hasta 131.072 en el modelo base) no esta verificado tras la cuantizacion.
- No se documenta soporte multilingue especifico del checkpoint; los idiomas se heredan del modelo base sin evaluacion publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Llama-3.1-8B-DbyD-234W-2to4-FT
- Codigo de carga (GitHub): https://github.com/liza-babaoglu/Drop-by-Drop
- Articulo (arXiv): https://arxiv.org/abs/2606.12876
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
