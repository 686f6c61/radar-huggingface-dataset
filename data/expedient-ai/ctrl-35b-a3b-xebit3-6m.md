# expedient-ai/CTRL-35B-A3B-XeBit3.6m

## Resumen

CTRL-35B-A3B-XeBit3.6m es una cuantizacion en formato XeBit del modelo CTRL-35B-A3B, un mixture of experts (MoE) derivado de Qwen4-35B-A3B y post-entrenado por Expedient AI para responder preguntas sobre historia documentada a partir de registros fechados. El modelo base declara 35.000 millones de parametros totales con 3.000 millones activos por token y una ventana de contexto de 1 millon de tokens. Esta variante concreta esta empaquetada para ejecutarse en GPUs Intel Arc Pro (arquitectura Xe2) mediante el motor xe-serve de Sergio Barrientos.

La particularidad de esta publicacion es el formato XeBit3.6m: pesos rotados con transformada de Hadamard, escalas por grupo de 16 y empaquetado mixto de 4 y 3 bits segun la sensibilidad de cada modulo, con una media de aproximadamente 3,6 bits por peso. El resultado son 18,8 GB de pesos del decodificador mas una tabla n-gram PLE en INT8 de 20,8 GB, lo que da un repositorio de 39,6 GB.

Es relevante porque permite desplegar un MoE de 35B con contexto de 1M en hardware Intel Arc de gama profesional, un ecosistema con menos soporte de cuantizacion que NVIDIA o AMD. La model card advierte de que el build aun no se ha ejecutado en hardware Intel por parte de Expedient, por lo que velocidad y calidad en Arc estan pendientes de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) derivada de Qwen4-35B-A3B, con atencion lineal y atencion completa, hyper-connections, cabeza MTP y cabeza draft |
| Parametros totales | 35B declarados por el autor; 5.678.572.707 tensores reportados en safetensors (corresponde a los pesos del decodificador cuantizado, no al total del modelo) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | XeBit3.6m (mixta 4/3 bits, Hadamard con bloque 128, escalas de grupo 16, semilla de signo 101); tabla n-gram PLE en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (XeBit empaquetado para motores matriciales Xe2) + ngram_int8_row128.bin + tensor_sha256_manifest.json |

## Arquitectura y entrenamiento

El modelo base CTRL-35B-A3B es un MoE con 35B parametros totales y 3B activos por token, construido sobre Qwen4-35B-A3B. La arquitectura combina capas de atencion lineal (30 capas, con proyecciones in_proj_qkv, in_proj_z y out_proj) y capas de atencion completa (10 capas, con q/k/v/o_proj), ademas de expertos compartidos (40 capas con gate/up/down_proj) y expertos enrutados. Incluye hyper-connections, una cabeza MTP (multi-token prediction) para decodificacion especulativa nativa y una cabeza draft. El post-entrenamiento de CTRL se realizo sobre el checkpoint de release con el adaptador de la epoca 1 fusionado a fuerza 0,75.

Esta variante XeBit3.6m parte del checkpoint XeBit3.6m publicado por Sergio Barrientos para Qwen4-35B-A3B y re-cuantiza 250 proyecciones densas (las 30 capas de atencion lineal, las 10 de atencion completa y las 40 de expertos compartidos) a partir de los pesos de CTRL-35B-A3B, usando el mismo ancho de bits, bloque Hadamard de 128 y semilla de signo 101. El resto de tensores (expertos enrutados, router, hyper-connections, cabeza MTP, cabeza draft y tabla n-gram) son identicos byte a byte a los del checkpoint de Sergio, ya que la fusion CTRL no los modifica. Una diferencia relevante: las 250 proyecciones re-cuantizadas usan la busqueda de escalas propia del formato sin calibracion, mientras que las originales de Sergio se resolvieron con GPTQ sobre texto de calibracion; el coste de esa diferencia no se ha medido.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre historia documentada a partir de registros fechados, el objetivo declarado del post-entrenamiento CTRL.
- Razonamiento multi-paso y conversacion multi-turno gracias a la ventana de contexto de 1M tokens.
- Decodificacion especulativa nativa mediante cabeza MTP (flag --mtp-k en xe-serve).
- Soporte de servidor compatible con la API de OpenAI en xe-serve (modo serve).
- Capacidades multimodales heredadas del modelo base Qwen4-35B-A3B (vision-lenguaje, segun el banner de la model card).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada para esta variante.
- Capacidades de agente: no disponibles en la informacion proporcionada.

## Casos de uso

- Consulta historica documentada: el modelo responde preguntas sobre eventos historicos fechados, su especialidad declarada, con contexto de 1M tokens para incorporar corpus documentales extensos en una sola ventana.
- Analisis de archivos y registros largos: carga de transcripciones, actas o cronologias completas dentro del contexto de 1M tokens para extraccion de hechos y relaciones temporales.
- Despliegue en infraestructura Intel Arc: organizaciones con GPUs Arc Pro B50/B60/B65/B70 pueden servir un MoE de 35B sin depender de NVIDIA, usando xe-serve con paralelismo de tensor (--tp 2).
- Servicio de chat compatible con OpenAI: el modo serve de xe-serve expone un endpoint OpenAI-compatible, lo que permite integrarlo en aplicaciones existentes con --max-concurrent 8.
- Investigacion en cuantizacion: el formato XeBit3.6m y su manifiesto SHA-256 por tensor sirven como caso de estudio reproducible de cuantizacion mixta 4/3 bits sobre hardware Xe2.
- Procesamiento por lotes en estaciones con poca RAM: hosts con 8-16 GB de RAM pueden transmitir la tabla n-gram desde NVMe con --ngram-residency auto.
- Despliegue en dos GPUs: configuracion de paralelismo de tensor para repartir los 18,8 GB de pesos del decodificador y la tabla n-gram entre dos Arc Pro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para esta variante en la informacion disponible. Los unicos datos de rendimiento citados corresponden al modelo base de Sergio Barrientos, no a este build:

| Metrica | Valor | Contexto |
|---|---|---|
| Divergencia KL WikiText-2 vs BF16 | 0,1225 | Medida por Sergio sobre el modelo base XeBit |
| Throughput | 163,5 tok/s | Una Arc Pro B70, MTP-1, xe-serve v0.1.0 |
| Similitud coseno de reconstruccion | 0,996 | Verificacion de los tensores empaquetados frente a Qwen4 base |

La model card indica que la velocidad y la calidad en Arc de este build estan pendientes de validacion por parte de Expedient.

## Requisitos de hardware

- VRAM estimada: los pesos del decodificador ocupan 18,8 GB; la tabla n-gram INT8 ocupa 20,8 GB (o 9,5 GB con la tabla 4-bit alternativa de Sergio). Con --ngram-residency auto la tabla se transmite desde NVMe.
- GPUs soportadas: Intel Arc Pro B50, B60, B65 y B70 (arquitectura Xe2). No se menciona soporte para NVIDIA, AMD ni consumer Intel.
- Cabe en consumer GPU: no disponible; el formato esta dirigido a GPUs Arc Pro, no a consumer.
- Opciones de despliegue: xe-serve v0.3.1 o superior (unico motor soportado para este formato). Tambien existen variantes GGUF, MLX y NPU del mismo modelo base en otros repositorios.
- RAM del host: 8-16 GB suficientes si se usa streaming de la tabla n-gram desde NVMe.
- Latencia y throughput: 163,5 tok/s medidos en el modelo base con una Arc Pro B70 y MTP-1; no hay medicion propia de este build.
- Paralelismo: soporte de tensor parallelism con --tp 2 para dos GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| CTRL-35B-A3B-XeBit3.6m (esta ficha) | 35B totales / 3B activos | 1M | XeBit 3,6 bits | Apache-2.0 | Intel Arc Pro Xe2 |
| CTRL-35B-A3B (BF16) | 35B totales / 3B activos | 1M | safetensors BF16 | Apache-2.0 | GPU generica |
| CTRL-35B-A3B-GGUF | 35B totales / 3B activos | 1M | GGUF | Apache-2.0 | CPU/GPU generica |
| CTRL-35B-A3B-MLX (4-bit) | 35B totales / 3B activos | 1M | MLX | Apache-2.0 | Apple Silicon |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | safetensors | no disponible en la informacion | GPU generica |

Las diferencias entre variantes son de formato y precision, no de arquitectura ni de tamano. No hay datos de benchmarks comparativos de calidad entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Build no validado en hardware: Expedient no ha ejecutado este checkpoint en GPUs Intel Arc; velocidad y calidad en Arc estan pendientes.
- Perdida de calibracion: las 250 proyecciones re-cuantizadas usan la busqueda de escalas del formato sin calibracion GPTQ, a diferencia de las originales de Sergio; el impacto en calidad no se ha medido.
- Riesgo de alucinacion: el modelo esta especializado en historia documentada, pero no se han publicado evaluaciones de fidelidad factual para esta variante.
- Sesgos: no disponibles en la informacion proporcionada.
- Idiomas: no disponibles; la model card no declara cobertura linguistica.
- Dependencia de ecosistema: requiere xe-serve v0.3.1 o superior y GPUs Intel Arc Xe2; no es portable a otros motores sin reconversion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los checkpoints de Sergio Barrientos.
- Consumo de disco y RAM: el repositorio ocupa 39,6 GB y la tabla n-gram requiere streaming desde NVMe en hosts con poca RAM.
- Tool calling y agentes: no documentados para esta variante; no asumir soporte en produccion sin validacion.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3.6m
- Modelo base CTRL-35B-A3B: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Pesos BF16: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- GGUF: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF
- MLX 4-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX
- MLX 8-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit
- NPU Q4_0: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU
- XeBit4: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit4
- XeBit3: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3
- Checkpoint XeBit3.6m original de Sergio Barrientos: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3.6m
- Tabla n-gram PLE 4-bit: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE-Table
- Motor xe-serve: https://github.com/SergiioB/xe-serve
- Codigo de empaquetado: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
