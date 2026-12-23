# Drop-by-Drop/Qwen2.5-7B-Instruct-DbyD-234W-2to4-FT

## Resumen

Qwen2.5-7B-Instruct-DbyD-234W-2to4-FT es una version cuantizada del modelo Qwen2.5-7B-Instruct de Alibaba, publicada por el autor Drop-by-Drop. Su particularidad es que implementa cuantizacion "any-precision" mediante codebooks aditivos: un unico checkpoint puede ejecutarse a 2, 3 o 4 bits por peso sin necesidad de recuantizar, ya que las precisiones menores son prefijos de las mayores. El modelo ocupa 5,5 GB en el Hub y declara 4.357.101.056 parametros en los metadatos.

La relevancia de esta ficha radica en que permite ajustar el compromiso entre calidad y memoria en tiempo de ejecucion: el mismo archivo sirve para despliegues con GPU muy limitada (2 bits) o con mayor presupuesto de VRAM (4 bits). El metodo procede del articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027 (arXiv:2606.12876), y se apoya en rotaciones block-Hadamard, calibracion por capas y fine-tuning KL tipo Matryoshka.

Al estar construido sobre Qwen2.5-7B-Instruct, hereda las capacidades conversacionales, de generacion de codigo y de razonamiento del modelo base, con una licencia Apache 2.0 que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizado con codebooks aditivos (DbyD) |
| Parametros totales | 4.357.101.056 (pesos cuantizados en el checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en la evaluacion publicada; el modelo base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens, pero no se confirma para este checkpoint |
| Tipos de cuantizacion | Any-precision a 2, 3 y 4 bits por peso (FP16 como referencia del base); codigos de 8 bits, 4 codebooks aditivos, grupos de 8 pesos |
| Idiomas soportados | no disponible en la model card (el base Qwen2.5 soporta multiples idiomas, pero no se detalla aqui) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parametros, y le aplica el metodo Drop-by-Drop (DbyD). La cuantizacion utiliza cuatro codebooks aditivos con codigos de 8 bits y agrupacion de 8 pesos, combinada con una rotacion block-Hadamard de bloque 256 con signos aleatorios para reducir valores atipicos. La calibracion se realizo sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens).

Tras la calibracion capa por capa, se aplico un fine-tuning KL tipo Matryoshka de forma simultanea a 2, 3 y 4 bits. Esta combinacion permite que las representaciones de menor precision sean prefijos de las de mayor precision, de modo que el usuario puede cambiar el numero de bits en tiempo de ejecucion (por ejemplo, con `model.set_bits(2)`) sin recargar el modelo. El checkpoint se carga mediante el paquete `hf.dbyd_hf` del repositorio GitHub del autor, no con `AutoModel` estandar.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredado de Qwen2.5-7B-Instruct.
- Razonamiento y resolucion de problemas de varios pasos.
- Generacion y comprension de codigo de programacion.
- Matematicas y calculo simbolico basico, segun las capacidades del base.
- Soporte de tool calling y function calling (capacidad del base Qwen2.5-7B-Instruct; no se verifica explicitamente en la model card).
- Uso en agentes y razonamiento multi-paso (capacidad del base; no verificada en la card).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de precision variable: 2, 3 o 4 bits por peso con conmutacion en caliente.
- No se menciona soporte de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en GPU de consumo con VRAM limitada: cargando el checkpoint a 2 bits se reduce el espacio de pesos a aproximadamente 1 GB, lo que permite ejecutar un modelo de 7B en tarjetas como RTX 3060 de 12 GB o incluso inferiores, a costa de una perplejidad mayor (9,91 en WikiText-2 frente a 6,86 en FP16).
- Servidores de inferencia con presupuesto de memoria ajustado: a 4 bits el checkpoint ocupa unos 2 GB de pesos y mantiene una perplejidad cercana al base (7,00 frente a 6,86), adecuado para vLLM o TGI en GPUs de 16 GB.
- Ajuste dinamico de calidad por peticion: en una misma instancia se puede atender trafico no critico a 2 bits y peticiones que requieran mayor fidelidad a 4 bits, cambiando `set_bits` sin recargar el modelo.
- Evaluacion comparativa de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible para investigadores que comparen codebooks aditivos con GPTQ, AWQ o bitsandbytes en el mismo modelo base.
- Generacion de codigo en entornos con restricciones de memoria: el modelo hereda las capacidades de programacion de Qwen2.5-7B-Instruct y puede integrarse en asistentes de IDE o pipelines de CI/CD siempre que la perdida de calidad a 2-3 bits sea aceptable.
- Prototipado de asistentes conversacionales en portatiles: con 2-3 bits y un runtime compatible, es posible probar flujos multi-turno en maquinas sin GPU dedicada de gama alta.
- Fine-tuning posterior o destilacion: al conservar la estructura del base y una licencia Apache 2.0, puede servir como punto de partida para adaptaciones con LoRA en entornos de recursos limitados.

## Benchmarks y rendimiento

Perplejidad medida por el autor (contexto 4096, una sola ejecucion):

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 6,86 | 10,40 |
| 4 bits | 4,01 | 7,00 | 10,69 |
| 3 bits | 3,01 | 7,49 | 11,53 |
| 2 bits | 2,01 | 9,91 | 15,38 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros); el autor remite al articulo arXiv:2606.12876 para metricas adicionales y comparaciones con metodos del estado del arte.

## Requisitos de hardware

- VRAM estimada para pesos: aproximadamente 1,1 GB a 2 bits, 1,6 GB a 3 bits y 2,2 GB a 4 bits (calculado a partir de los bits/peso medidos y los 4.357.101.056 parametros); a esto hay que sumar KV cache y overhead del runtime, que dependen del contexto y del batch.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para 4 bits con contexto moderado; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 son opciones validas segun presupuesto de contexto y throughput.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB a 2-4 bits; a 2 bits podria caber incluso en GPUs de 6 GB con contexto corto.
- Opciones de despliegue: la model card solo documenta carga mediante el paquete `hf.dbyd_hf` del repositorio GitHub del autor (transformers + CUDA). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI; el tag `text-generation-inference` aparece en los metadatos del Hub, pero no hay instrucciones que lo confirmen.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct (base) | 7B | hasta 131.072 tokens | FP16/BF16 | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct-DbyD-234W-2to4-FT | 4,36B en checkpoint cuantizado | 4096 evaluados | 2/3/4 bits conmutables | Apache 2.0 | Hugging Face |
| Alternativas de cuantizacion del mismo base (GPTQ, AWQ, bitsandbytes) | 7B | segun configuracion | fija por checkpoint (4 u 8 bits tipicamente) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a GPTQ, AWQ o bitsandbytes en el mismo base; la unica comparacion publicada es la perplejidad frente a FP16 que aparece en la seccion anterior.

## Limitaciones y advertencias

- La perplejidad a 2 bits empeora notablemente (9,91 en WikiText-2 frente a 6,86 en FP16), por lo que no es recomendable para tareas que exijan alta fidelidad.
- Los resultados publicados provienen de una unica ejecucion y solo cubren perplejidad; no hay evaluaciones de tareas downstream en la informacion disponible.
- La carga requiere codigo personalizado (`hf.dbyd_hf`) desde el repositorio GitHub del autor; no funciona con `AutoModel.from_pretrained` estandar ni con runtimes habituales como llama.cpp u Ollama.
- El contexto evaluado es de 4096 tokens; no se confirma que la ventana larga del base (131.072 tokens) se mantenga tras la cuantizacion.
- No se detallan sesgos conocidos ni riesgos de alucinacion especificos del checkpoint; hereda los del base Qwen2.5-7B-Instruct.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte de que los pesos han sido modificados por cuantizacion.
- El modelo tiene muy poca traccion en el Hub (107 descargas, 0 likes), por lo que no hay validacion comunitaria extensa.
- No se especifican los idiomas soportados tras la cuantizacion; el multilingueismo del base no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-7B-Instruct-DbyD-234W-2to4-FT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio GitHub del metodo: https://github.com/liza-babaoglu/Drop-by-Drop
- Articulo (arXiv): https://arxiv.org/abs/2606.12876
