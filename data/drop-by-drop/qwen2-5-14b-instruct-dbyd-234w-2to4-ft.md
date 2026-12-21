# Drop-by-Drop/Qwen2.5-14B-Instruct-DbyD-234W-2to4-FT

## Resumen

Qwen2.5-14B-Instruct-DbyD-234W-2to4-FT es una version cuantizada del modelo Qwen2.5-14B-Instruct de Alibaba, publicada por el autor Drop-by-Drop. Su particularidad es que implementa una cuantizacion de precision variable ("any-precision") mediante libretas de codigos aditivas (additive codebooks): un unico checkpoint puede ejecutarse a 2, 3 o 4 bits por peso, y las precisiones menores son prefijos de las mayores, de modo que se puede cambiar de bitwidth sin recuantizar ni recargar el modelo.

El modelo resuelve el problema de tener que mantener checkpoints separados para cada nivel de cuantizacion, permitiendo adaptar el consumo de memoria y la calidad en tiempo de ejecucion. Es relevante porque combina un modelo de 14B ampliamente utilizado con una tecnica de compresion que reduce el peso de los parametros a entre 2 y 4 bits manteniendo un rendimiento razonable en perplejidad.

La ficha se basa en los metadatos del Hub y en la model card del autor. El checkpoint ocupa 9,7 GB en el repositorio y los metadatos del Hub registran 8.171.058.176 parametros en los pesos almacenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, modelo base Qwen2.5-14B-Instruct) |
| Parametros totales | 8.171.058.176 segun metadatos del Hub (modelo base de 14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en la evaluacion de perplejidad de la model card; contexto nativo del modelo base no detallado en la informacion proporcionada |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso en un mismo checkpoint (any-precision, additive codebooks de 8 bits, grupos de 8 pesos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (misma que el modelo base) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-14B-Instruct, un transformer denso de la familia Qwen2. La cuantizacion DbyD emplea 4 libretas de codigos aditivas con codigos de 8 bits y grupos de 8 pesos, junto con una rotacion Block-Hadamard (bloque de 256, signos aleatorios). El proceso de calibracion se realizo sobre el conjunto de entrenamiento de WikiText-2 con 1024 secuencias de 4096 tokens.

Tras la calibracion capa por capa, se aplico un ajuste fino con perdida KL de tipo Matryoshka sobre 2, 3 y 4 bits. Este esquema permite que las representaciones de menor precision sean prefijos de las de mayor precision, habilitando el cambio dinamico de bitwidth. El metodo acompania al articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027 (arXiv:2606.12876).

## Capacidades

- Generacion de texto conversacional en el idioma y estilo del modelo base Qwen2.5-14B-Instruct.
- Razonamiento, codigo y matematicas heredados del modelo base (no se detallan evaluaciones especificas en la informacion disponible).
- Precision de ejecucion configurable en tiempo de ejecucion entre 2, 3 y 4 bits por peso sin recargar el checkpoint.
- Cambio de bitwidth mediante la API `set_bits` del cargador DbyD.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Despliegue con restricciones de memoria: ejecutar el modelo a 2 bits (2,00 bits/peso medidos) cuando la VRAM disponible es limitada y subir a 3 o 4 bits cuando hay margen, sin cambiar de checkpoint.
- Servicio de chat conversacional en produccion: usar 4 bits (4,01 bits/peso) para mantener calidad cercana a FP16 (perplejidad WikiText-2 de 5,54 frente a 5,25) en un modelo de 14B.
- Investigacion en cuantizacion: reproducir y comparar el metodo DbyD frente a otras tecnicas de cuantizacion usando el checkpoint publicado y el codigo del repositorio.
- Prototipado en GPU de consumo: reducir el peso del modelo a 2-3 bits para pruebas locales antes de desplegar en infraestructura mayor.
- Evaluacion de degradacion por precision: medir la caida de calidad (de 5,25 a 8,00 en WikiText-2 entre FP16 y 2 bits) para decidir el bitwidth optimo por caso de uso.
- Integracion en pipelines de transformers: cargar el modelo con `load_dbyd` y el tokenizador estandar de Qwen2.5 para tareas de generacion de texto.

## Benchmarks y rendimiento

Perplejidad del checkpoint (menor es mejor), contexto 4096, segun la model card:

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 5,25 | 8,95 |
| 4 | 4,01 | 5,54 | 9,22 |
| 3 | 3,01 | 6,12 | 9,91 |
| 2 | 2,00 | 8,00 | 12,65 |

Los datos provienen de una unica ejecucion segun el autor. No se han publicado en la informacion disponible resultados de benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GB a 2 bits, 6,1 GB a 3 bits y 8,2 GB a 4 bits solo para pesos (8.171.058.176 parametros), mas memoria de activaciones y KV cache.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, cabria en GPUs de consumo con 12-16 GB a 2-3 bits y en GPUs de datacenter (A100, H100) a cualquier bitwidth.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 12 GB o mas a 2-3 bits, aunque no hay datos oficiales de requisitos.
- Opciones de despliegue: transformers con el cargador especifico `hf.dbyd_hf.load_dbyd` del repositorio GitHub; no se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia |
|---|---|---|---|---|
| Qwen2.5-14B-Instruct (base) | 14B | no detallado en la informacion disponible | FP16/BF16 | Apache 2.0 |
| Qwen2.5-14B-Instruct-DbyD-234W-2to4-FT | 14B (8,17B en pesos) | 4096 en evaluacion | 2/3/4 bits en un checkpoint | Apache 2.0 |
| Alternativas de cuantizacion de 14B (GPTQ, AWQ, etc.) | 14B | no disponible | normalmente un bitwidth fijo por checkpoint | Apache 2.0 (segun base) |

La ventaja diferencial frente a cuantizaciones de bitwidth fijo es la posibilidad de cambiar de precision sin recargar. No se dispone de comparativas numericas con metodos del estado del arte en la informacion proporcionada; la model card remite al articulo para esas comparaciones.

## Limitaciones y advertencias

- La perplejidad empeora de forma notable a 2 bits (8,00 en WikiText-2 frente a 5,25 en FP16), por lo que 2 bits puede no ser adecuado para tareas sensibles a la calidad.
- Los resultados de perplejidad provienen de una unica ejecucion segun el autor.
- No se documentan evaluaciones de sesgos, alucinacion ni capacidades multilingues especificas de este checkpoint.
- Requiere codigo externo (`hf.dbyd_hf`) para cargar el modelo; no es un checkpoint estandar de transformers.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-14B-Instruct tiene sus propios terminos que conviene revisar.
- Los pesos fueron modificados por cuantizacion; el comportamiento puede diferir del modelo base.
- No se indica soporte en motores de inferencia habituales como vLLM o llama.cpp, lo que limita su despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-14B-Instruct-DbyD-234W-2to4-FT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Codigo de carga (GitHub): https://github.com/liza-babaoglu/Drop-by-Drop
- Articulo (arXiv): https://arxiv.org/abs/2606.12876
