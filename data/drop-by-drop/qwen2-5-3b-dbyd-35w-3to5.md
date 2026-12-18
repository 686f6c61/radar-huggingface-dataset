# Drop-by-Drop/Qwen2.5-3B-DbyD-35W-3to5

## Resumen

Qwen2.5-3B-DbyD-35W-3to5 es un checkpoint cuantizado del modelo Qwen2.5-3B mediante el metodo Drop-by-Drop (DbyD) de cuantizacion aditiva con codebooks, desarrollado por el grupo Drop-by-Drop. Su rasgo diferencial es que un unico fichero de pesos permite ejecutar el modelo a 3, 4 o 5 bits por peso sin recuantizar: las precisiones bajas son prefijos de las altas, de modo que el cambio de bitwidth se hace en tiempo de ejecucion con `set_bits()`.

El modelo conserva la arquitectura Qwen2.5-3B (transformer decoder-only de 3.000 millones de parametros, con 2.049.940.480 parametros efectivos en los pesos del Hub) y resuelve un problema practico de despliegue: adaptar el coste de memoria y latencia al hardware disponible sin mantener varias copias del modelo. Es relevante ahora porque la cuantizacion de precision variable permite servir un mismo checkpoint en GPUs de distinta capacidad y ajustar el compromiso calidad/memoria en produccion.

El checkpoint ocupa 2,4 GB en el repositorio y se distribuye en formato safetensors con codigos de 8 bits, bajo licencia Qwen Research (uso no comercial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B) con cuantizacion aditiva DbyD |
| Parametros totales | 2.049.940.480 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto evaluado en la model card) |
| Tipos de cuantizacion | 3, 4 y 5 bits por peso en un mismo checkpoint (any-precision) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License (solo uso no comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B, un transformer decoder-only de la familia Qwen2.5. Sobre el se aplica el metodo Drop-by-Drop: 5 codebooks aditivos con codigos de 8 bits y grupos de 8 pesos, combinados con una rotacion Block-Hadamard (bloque de 256, signos aleatorios). La calibracion se realiza unicamente por capas sobre WikiText-2 train (1024 secuencias de 4096 tokens), sin fine-tuning end-to-end. Esta calibracion por capas es lo que permite que las precisiones de 3 y 4 bits sean prefijos de la de 5 bits y que el cambio de bitwidth no requiera recargar pesos.

El metodo acompana al articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027 (arXiv:2606.12876), de Babaoglu, Chen y Khisti. No se dispone de informacion sobre el proceso de entrenamiento original de Qwen2.5-3B en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo heredados de Qwen2.5-3B (no se detallan capacidades especificas en la model card).
- Ejecucion a 3, 4 o 5 bits por peso con cambio dinamico de precision sin recargar el modelo.
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.
- Capacidades multilingues: no disponible.
- Tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue con presupuesto de memoria variable: servir el mismo checkpoint en GPUs con distinta VRAM seleccionando 3, 4 o 5 bits segun la capacidad disponible, sin mantener copias separadas del modelo.
- Ajuste dinamico de calidad en produccion: ejecutar a 5 bits en horas valle o con hardware libre y bajar a 3 bits bajo carga para reducir memoria y latencia, cambiando con `set_bits()` sin recargar pesos.
- Evaluacion comparativa de cuantizacion: usar el checkpoint para reproducir las curvas de perplejidad a 3, 4 y 5 bits frente a FP16 sobre WikiText-2 y C4 en contexto de 4096 tokens.
- Prototipado en GPUs de consumo: con 2,4 GB de repositorio y 3 bits por peso, el modelo cabe en GPUs consumer para pruebas de generacion de texto conversacional.
- Investigacion en cuantizacion any-precision: servir como referencia reproducible del metodo DbyD con calibracion por capas y rotacion Block-Hadamard.
- Integracion en pipelines de transformers: cargar con `load_dbyd` desde el snapshot de Hugging Face y usar el tokenizer de Qwen2.5-3B para tareas de generacion de texto.

## Benchmarks y rendimiento

Perplejidad del checkpoint con contexto de 4096 (menor es mejor), segun la model card (una sola ejecucion):

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 7.45 | 11.14 |
| 5 | 5.02 | 7.56 | 11.33 |
| 4 | 4.02 | 8.03 | 11.93 |
| 3 | 3.01 | 9.62 | 13.96 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB de pesos a 3 bits, 1,0 GB a 4 bits y 1,3 GB a 5 bits para 2.049.940.480 parametros, mas overhead de activaciones y KV cache para contexto de 4096.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabe en GPUs consumer (por ejemplo, RTX 4090) en cualquiera de las tres precisiones.
- Opciones de despliegue: transformers con el modulo `dbyd_hf` (`load_dbyd`), text-generation-inference y endpoints compatibles segun los tags del Hub. No se mencionan soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B-DbyD-35W-3to5 | 2.049.940.480 | 4096 (evaluado) | 3/4/5 bits en un checkpoint | Qwen Research (no comercial) | Hugging Face |
| Qwen2.5-3B (base) | 3B | no disponible en la informacion | FP16/BF16 | Qwen Research (no comercial) | Hugging Face |
| Otras cuantizaciones de Qwen2.5-3B | 3B | no disponible | fija (p. ej. 4 u 8 bits) | depende del metodo | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada para comparar rendimiento.

## Limitaciones y advertencias

- Licencia Qwen Research: uso exclusivamente no comercial, igual que el modelo base; los pesos han sido modificados por cuantizacion.
- Los resultados de perplejidad provienen de una unica ejecucion; la model card remite al articulo para la varianza entre ejecuciones.
- A 3 bits la perplejidad empeora de forma notable (9.62 en WikiText-2 frente a 7.45 en FP16), por lo que conviene validar la calidad en la tarea concreta antes de bajar de 4 bits.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada (heredados del modelo base).
- Idiomas soportados: no disponible.
- El uso requiere cargar el modulo `dbyd_hf` incluido en el snapshot; no es un checkpoint estandar de transformers.
- El repositorio tiene 1 descarga y 0 likes, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-3B-DbyD-35W-3to5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Articulo: https://arxiv.org/abs/2606.12876
