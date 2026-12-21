# Drop-by-Drop/Qwen2.5-3B-DbyD-24W-2to4-FT

## Resumen

Qwen2.5-3B-DbyD-24W-2to4-FT es un checkpoint cuantizado del modelo Qwen2.5-3B de Alibaba Qwen, desarrollado por el equipo Drop-by-Drop como material suplementario de su articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks" (ICLR 2027, arXiv:2606.12876). Su particularidad es que implementa una cuantizacion de precision variable ("any-precision"): un unico conjunto de pesos puede ejecutarse a 2, 3 o 4 bits por peso, de modo que las precisiones bajas son prefijos de las altas y el usuario puede cambiar de bitwidth sin recuantizar ni recargar el modelo.

El modelo parte de la arquitectura Qwen2.5-3B (transformer denso, 1.702 millones de parametros segun metadatos del Hub, contexto nativo de 32.768 tokens en el modelo base, aunque la evaluacion del checkpoint se realiza a 4.096 tokens). La cuantizacion se apoya en cuatro libros de codigos aditivos con codigos de 8 bits, agrupacion de 8 pesos, rotacion Block-Hadamard y un proceso de fine-tuning Matryoshka KL.

Es relevante ahora porque demuestra una via practica para desplegar un mismo checkpoint en distintos presupuestos de memoria y latencia, algo util en entornos con VRAM variable (edge, consumer GPU, servidores multi-tenant). El checkpoint tiene un uso muy limitado por el momento (92 descargas, 0 likes) y hereda la licencia Qwen Research, restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2, base Qwen2.5-3B), con cuantizacion aditiva multi-bitwidth |
| Parametros totales | 1.702.607.872 (1,7 B) segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el modelo base; evaluado a 4.096 en la model card |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso en un mismo checkpoint (any-precision); codigos de 8 bits, 4 codebooks aditivos, grupos de 8 pesos |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados del modelo base Qwen2.5) |
| Licencia | Qwen Research License (solo uso no comercial) |
| Formato de pesos | safetensors (libreria transformers, con cargador especifico `load_dbyd`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B: un transformer denso con atencion por grupos (GQA), RoPE y contexto extendido. Sobre esa base, Drop-by-Drop aplica una cuantizacion aditiva que representa cada grupo de 8 pesos como una combinacion de cuatro codebooks con codigos de 8 bits. Antes de cuantizar se aplica una rotacion Block-Hadamard (bloques de 256 con signos aleatorios) para reducir valores atipicos y mejorar la distribucion de los pesos.

El proceso de calibracion utiliza el conjunto de entrenamiento de WikiText-2 (1.024 secuencias de 4.096 tokens). Tras una calibracion capa por capa, se realiza un fine-tuning Matryoshka KL en 2 y 4 bits, lo que permite que las representaciones de menor precision aniden dentro de las de mayor precision. El resultado es un unico checkpoint que expone `set_bits(2|3|4)` para cambiar el bitwidth en tiempo de ejecucion sin recargar pesos. El nombre "24W" del checkpoint no se detalla en la model card.

## Capacidades

- Generacion de texto conversacional y de proposito general (heredadas de Qwen2.5-3B).
- Razonamiento basico y matematicas de nivel medio, limitadas por el tamano de 1,7 B parametros.
- Generacion de codigo en lenguajes habituales (Python, JavaScript, etc.), con calidad inferior a modelos de mayor tamano.
- Cambio dinamico de precision (2, 3 o 4 bits) en tiempo de ejecucion mediante `set_bits`, sin recargar el modelo.
- Compatibilidad con el pipeline `text-generation` de transformers y con endpoints compatibles con TGI segun las etiquetas del Hub.
- Soporte multilingue: no confirmado en la informacion disponible; heredado en principio del modelo base Qwen2.5.
- No se documenta soporte explicito de tool calling, function calling, agentes ni modo thinking en la model card.

## Casos de uso

- Despliegue en GPU de consumo con presupuesto de VRAM ajustado: cargar el checkpoint a 3 o 4 bits permite ejecutar un modelo de 1,7 B parametros en GPUs de 6-8 GB y cambiar a 2 bits si se necesita ahorrar mas memoria sin recargar pesos.
- Prototipado de investigacion en cuantizacion: el checkpoint sirve como referencia reproducible para comparar tecnicas de cuantizacion aditiva frente a metodos como GPTQ, AWQ o bitsandbytes, ya que ofrece tres bitwidths en un mismo artefacto.
- Servicios multi-tenant con SLA variables: un mismo proceso puede atender peticiones en modo 4 bits (mayor calidad) y degradar a 2 bits cuando la carga aumenta, aprovechando la propiedad de prefijo de los codebooks.
- Evaluacion de calidad bajo restricciones de contexto: con 4.096 tokens evaluados y 32.768 de contexto nativo en la base, es adecuado para tareas de resumen, clasificacion y generacion de texto en documentos de longitud media.
- Fine-tuning ligero experimental: al ser un checkpoint cuantizado y de bajo coste, puede usarse como punto de partida en experimentos de adaptacion con LoRA en entornos academicos (uso no comercial).
- Educacion y demos: el reducido tamano del repositorio (2,0 GB) y el cargador especifico permiten montar demos locales de generacion de texto en portatiles con GPU consumer.
- Inferencia en entornos con memoria heterogenea: la capacidad de cambiar bitwidth en caliente facilita integrar el modelo en pipelines donde la memoria disponible varia entre nodos.

## Benchmarks y rendimiento

Resultados de perplejidad publicados en la model card (contexto 4096, valores mas bajos son mejores):

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 7,45 | 11,14 |
| 4 bits | 4,02 | 7,75 | 11,73 |
| 3 bits | 3,01 | 9,05 | 13,56 |
| 2 bits | 2,01 | 13,10 | 20,19 |

La model card indica que estas cifras provienen de una unica ejecucion y remite al articulo para metricas adicionales y comparaciones con metodos del estado del arte. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia de un modelo de 1,7 B parametros: aproximadamente 4,5-5 GB en FP16 (no es la configuracion objetivo de este checkpoint), 2,2-2,5 GB a 4 bits, 1,8-2,0 GB a 3 bits y 1,4-1,6 GB a 2 bits, incluyendo overhead de activaciones y KV cache para contexto moderado.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para 4 bits (RTX 3050, RTX 4060, RTX 3060 12 GB, T4); para 2 bits puede funcionar en GPUs de 2-3 GB en configuraciones muy ajustadas. En servidor, A100, H100, L4 y A10 son sobredimensionadas para este tamano y solo tienen sentido en despliegues multi-instancia.
- Cabe en GPU consumer: si, en la mayoria de GPUs con 4 GB o mas a 4 bits, y en GPUs de 2-3 GB a 2 bits con contexto reducido.
- Opciones de despliegue: el checkpoint requiere el cargador especifico `load_dbyd` del repositorio GitHub de Drop-by-Drop sobre transformers; no se documenta soporte para llama.cpp, Ollama, vLLM ni TGI en la informacion disponible (las etiquetas del Hub mencionan `text-generation-inference` y `endpoints_compatible`, pero el cargador propio sugiere que la integracion estandar no esta garantizada).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-3B-DbyD-24W-2to4-FT | 1,7 B | 32.768 (base) / 4.096 evaluado | 2/3/4 bits en un checkpoint, safetensors | Qwen Research (no comercial) | Cuantizacion aditiva any-precision |
| Qwen2.5-3B (base) | 1,7 B | 32.768 | FP16/BF16 | Qwen Research (no comercial) | Referencia sin cuantizar; perplejidad 7,45 en WikiText-2 |
| Qwen2.5-3B-Instruct | 1,7 B | 32.768 | FP16/BF16 | Qwen Research (no comercial) | Variante ajustada para instrucciones; no evaluada aqui |
| Llama-3.2-3B-Instruct | 3,2 B | 128.000 | FP16/BF16 | Llama Community License | Alternativa de tamano similar con contexto mayor; no comparable en cuantizacion any-precision |

No se dispone de comparaciones directas con metodos de cuantizacion como GPTQ, AWQ o bitsandbytes en la informacion proporcionada; la model card remite al articulo arXiv:2606.12876 para esas comparativas.

## Limitaciones y advertencias

- Licencia Qwen Research: uso exclusivamente no comercial. Cualquier despliegue en produccion comercial requiere permisos adicionales de Alibaba Qwen.
- El checkpoint es una modificacion por cuantizacion de Qwen2.5-3B; los pesos han sido alterados y no equivalen al modelo original.
- Perdida de calidad notable a 2 bits: la perplejidad en WikiText-2 sube de 7,45 (FP16) a 13,10 (2 bits), casi el doble; a 3 bits sube a 9,05. El modo 4 bits es el mas cercano a la base (7,75).
- Los resultados publicados provienen de una unica ejecucion y de un unico conjunto de calibracion (WikiText-2 train), lo que limita la generalizacion de las cifras.
- No se documentan evaluaciones de sesgo, alucinacion ni seguridad; el modelo hereda los sesgos del base Qwen2.5-3B.
- No se documenta soporte multilingue especifico en la model card; debe verificarse contra el modelo base.
- La integracion requiere codigo externo (`load_dbyd` desde GitHub), lo que anade dependencia de mantenimiento y riesgo de incompatibilidad con versiones futuras de transformers.
- El contexto evaluado es de 4.096 tokens, inferior al contexto nativo de 32.768 del modelo base; el rendimiento a contextos largos no esta verificado.
- El checkpoint tiene muy poca traccion (92 descargas, 0 likes) y fue creado y actualizado en diciembre de 2026, por lo que no hay historial de uso en produccion.
- No se documenta soporte de tool calling, agentes ni modo thinking; no debe asumirse en despliegues que dependan de esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-3B-DbyD-24W-2to4-FT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Repositorio de codigo de carga: https://github.com/liza-babaoglu/Drop-by-Drop
- Articulo (arXiv): https://arxiv.org/abs/2606.12876
- Cita: Babaoglu, L., Chen, S., Khisti, A. "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", ICLR 2027.
