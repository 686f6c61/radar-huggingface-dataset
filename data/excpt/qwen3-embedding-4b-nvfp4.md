# excpt/Qwen3-Embedding-4B-NVFP4

## Resumen

excpt/Qwen3-Embedding-4B-NVFP4 es una version cuantizada del modelo de embeddings Qwen/Qwen3-Embedding-4B, desarrollado por el usuario excpt sobre el modelo base de Alibaba Qwen. Se trata de una cuantizacion NVFP4 (formato de punto flotante de 4 bits nativo de las GPU NVIDIA Blackwell) realizada con GPTQ mediante llm-compressor, con pesos y activaciones a 4 bits (W4A4). El objetivo es reducir el peso en memoria de 7,56 GiB (original en 16 bits) a 2,65 GiB manteniendo una precision practicamente identica en tareas de recuperacion.

El modelo resuelve el problema del coste de memoria y latencia en despliegues de busqueda semantica y RAG a escala, ofreciendo un throughput medido de 31.300 tokens/s frente a los 11.250 tokens/s del original en una RTX PRO 4000 Blackwell. Es relevante ahora porque NVFP4 es el formato que las GPU Blackwell computan de forma nativa, lo que permite acelerar la inferencia de modelos de embeddings sin degradar la calidad de recuperacion.

La ficha se centra en el modelo cuantizado; los datos de arquitectura, entrenamiento e idiomas del modelo base no estan detallados en la informacion proporcionada y se indican como no disponibles donde corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3-Embedding-4B); detalles de arquitectura no disponibles |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 con GPTQ (W4A4: pesos y activaciones a 4 bits, grupos de 16 con escala FP8, ~4,5 bits por peso) |
| Idiomas soportados | No disponible (las pruebas se realizaron solo con texto en aleman) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, formato `nvfp4-pack-quantized` (compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Embedding-4B, un modelo de extraccion de caracteristicas (pipeline `feature-extraction`) orientado a generar embeddings de texto. La cuantizacion se realizo con la herramienta llm-compressor 0.15 aplicando `GPTQModifier(targets="Linear", scheme="NVFP4")`. NVFP4 es un formato de punto flotante de 4 bits que las GPU NVIDIA Blackwell computan de forma nativa: los valores se agrupan de 16 en 16, cada grupo con una escala FP8, lo que resulta en aproximadamente 4,5 bits por peso.

La calibracion utilizo 726 muestras de texto publicas (Wikipedia en diez idiomas, listas y consultas de busqueda), sin datos privados. No se realizo fine-tuning ni se modificaron el tokenizador ni la configuracion del modelo base. El resultado es un repositorio de 2,8 GB con 2,65 GiB de pesos en memoria.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica y recuperacion de pasajes.
- Extraccion de caracteristicas (pipeline `feature-extraction`) compatible con Transformers y text-embeddings-inference.
- Uso con vLLM mediante `--runner pooling`.
- Compatibilidad con endpoints compatibles (tag `endpoints_compatible`).
- Mismo formato de prompts, instrucciones y salida que el modelo original.
- Capacidades multilingues: el modelo base se calibro con Wikipedia en diez idiomas, aunque las pruebas de calidad se limitaron a aleman.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Busqueda semantica en produccion: el modelo genera vectores de 4 bits que ocupan 2,65 GiB en memoria, lo que permite desplegar busqueda vectorial con menor huella de VRAM y mayor throughput (31.300 tokens/s medidos) que la version de 16 bits.
- RAG sobre corpus documentales: al mantener el 89,9% de aciertos en primer pasaje frente al 90,2% del original, es adecuado para pipelines de recuperacion aumentada donde el coste de memoria es critico.
- Indexacion a gran escala: el formato NVFP4 reduce el tamano del indice y acelera la generacion de embeddings en GPU Blackwell, util para reindexar millones de documentos.
- Reutilizacion de indices existentes: segun la model card, un indice construido con la version FP8 del mismo modelo sigue siendo utilizable con consultas de esta version (91,7% frente a 92,1% con instruccion de consulta).
- Despliegue en servidores con vLLM: se sirve con `vllm serve excpt/Qwen3-Embedding-4B-NVFP4 --runner pooling`, probado con vLLM 0.24.0 y 0.35.
- Clasificacion y agrupamiento de textos: los embeddings generados pueden alimentar tareas de clustering, deduplicacion o recomendacion de contenido.
- Sistemas de preguntas y respuestas sobre Wikipedia o documentacion tecnica: el escenario de prueba (GermanQuAD, 2.204 preguntas sobre 474 pasajes) es representativo de este uso.

## Benchmarks y rendimiento

Prueba: 2.204 preguntas en aleman sobre 474 pasajes de Wikipedia (GermanQuAD), consultas sin instruccion, primeras 1.024 dimensiones. Hardware: una RTX PRO 4000 Blackwell (24 GB), vLLM 0.24.0 salvo indicacion contraria.

| Version | Similitud con vectores de 16 bits | Pasaje correcto primero | En top 10 | Tokens/s | Pesos en memoria |
|---|---|---|---|---|---|
| Original, 16 bits | 1 | 90,2% | 98,8% | 11.250 | 7,56 GiB |
| FP8, convertido por vLLM al cargar | 0,995 | 90,2% | 98,9% | 21.000 | 4,41 GiB |
| Esta version (NVFP4) | 0,970 | 89,9% | 98,9% | 31.300 | 2,65 GiB |

La dispersion de la prueba es de aproximadamente 0,6 puntos, por lo que las tres versiones son equivalentes en precision de busqueda. Con instruccion de consulta, las consultas de esta version contra vectores FP8 encontraron el pasaje correcto el 91,7% de las veces frente al 92,1% de FP8 contra FP8.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,65 GiB de pesos en memoria; el total dependera del runtime y del tamano de lote, no disponible.
- GPU recomendadas: NVIDIA Blackwell con soporte nativo de NVFP4 (la prueba se realizo en una RTX PRO 4000 Blackwell de 24 GB).
- En GPU sin soporte nativo NVFP4 el modelo funciona, pero mas lento segun la model card.
- Opciones de despliegue: vLLM con `--runner pooling` (probado con vLLM 0.24.0 y 0.35); tambien etiquetado para text-embeddings-inference y Transformers.
- Throughput medido: 31.300 tokens/s en RTX PRO 4000 Blackwell con vLLM 0.24.0.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Pesos en memoria | Tokens/s | Pasaje correcto primero | Licencia |
|---|---|---|---|---|---|
| Qwen3-Embedding-4B (original 16 bits) | Ninguna | 7,56 GiB | 11.250 | 90,2% | Apache 2.0 |
| Qwen3-Embedding-4B FP8 (via vLLM) | FP8 | 4,41 GiB | 21.000 | 90,2% | Apache 2.0 |
| excpt/Qwen3-Embedding-4B-NVFP4 | NVFP4 (W4A4) | 2,65 GiB | 31.300 | 89,9% | Apache 2.0 |

Los datos comparativos corresponden a las tres versiones del mismo modelo base medidas en la model card. No se dispone de comparativas con otros modelos de embeddings en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un runtime que lea el formato `nvfp4-pack-quantized`, como vLLM; otros runtimes pueden no soportarlo.
- La ganancia de velocidad necesita hardware con soporte nativo NVFP4 (Blackwell); en otras GPU funciona pero mas lento.
- Todas las pruebas se realizaron con textos de unos cientos de tokens; las entradas largas no se probaron.
- Las pruebas de calidad se realizaron solo con texto en aleman; el rendimiento en otros idiomas no esta verificado.
- La similitud con los vectores de 16 bits es de 0,970, por lo que existe una pequena deriva numerica en los embeddings.
- El recuento de parametros no esta verificado; no debe inferirse el tamano del modelo a partir de los pesos.
- Licencia Apache 2.0, igual que el modelo original, sin restricciones adicionales conocidas para uso comercial.
- Riesgo de alucinacion y sesgos: no aplica directamente a un modelo de embeddings, pero no se documentan analisis de sesgo en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/excpt/Qwen3-Embedding-4B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
