# alphaedge-ai/mt5-base-sot-32768

## Resumen

`mt5-base-sot-32768` es una version podada (trimmed) del modelo multilingue `google/mt5-base` de Google, publicada por el usuario `alphaedge-ai`. La poda se ha realizado reduciendo el vocabulario del tokenizador de 250.112 a 32.768 tokens, seleccionando los tokens mas relevantes para el idioma sesoto (Sotho, codigo `st`), lo que reduce el numero de parametros del modelo de 582.401.280 a 248.560.896 (un 57,32% menos) y el tamano del repositorio a unos 2,0 GB.

El modelo conserva la arquitectura encoder-decoder de tipo transformer de mT5 y los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original. Esta pensado para tareas de generacion texto-a-texto y relleno de mascaras (fill-mask) en sesoto, con una huella de memoria mucho menor que el modelo base, lo que facilita su despliegue en entornos con recursos limitados.

Su relevancia radica en que demuestra una tecnica practica de compresion de modelos multilingues masivos: al eliminar los tokens de idiomas no utilizados, se obtiene un modelo especifico de idioma con menos de la mitad de parametros y comportamiento esperado similar al original dentro del dominio linguistico elegido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior mediante herramientas estandar) |
| Idiomas soportados | sesoto (Sotho, `st`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/mt5-base`, un transformer encoder-decoder preentrenado de forma masiva y multilingue sobre datos de texto (el paper de mT5, arXiv:2010.11934, describe el preentrenamiento con el objetivo span-corruption sobre el corpus mC4). Sobre esa base, `alphaedge-ai/mt5-base-sot-32768` aplica la tecnica de trimming descrita en el blog de Hugging Face: se reduce el vocabulario del tokenizador a 32.768 tokens, conservando los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`.

La seleccion de tokens se realizo minando un corpus de 83.329 textos del dataset `lbourdois/fineweb-2-trimming`, orientado al idioma sesoto. Al eliminar los tokens poco frecuentes en ese idioma, se reducen las matrices de embeddings y de proyeccion de salida, que en mT5 concentran una parte importante de los parametros. No se indica en la informacion disponible si hubo un reentrenamiento posterior a la poda ni que hiperparametros se usaron.

## Capacidades

- Generacion de texto texto-a-texto (traduccion, resumen, parafraseo) en sesoto.
- Relleno de mascaras (fill-mask) mediante los tokens centinela `<extra_id_N>`.
- Procesamiento de texto en sesoto con un vocabulario especializado que reduce la fragmentacion de tokens.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al sesoto; el autor advierte que el rendimiento en otros idiomas puede degradarse al haberse eliminado sus tokens.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Traduccion automatica entre sesoto y otros idiomas: el modelo puede usarse como base para fine-tuning en pares de traduccion que incluyan sesoto, aprovechando que el vocabulario podado reduce el coste de entrenamiento y la huella de memoria.
- Relleno de mascaras en textos en sesoto: util para tareas de recuperacion de texto, correccion o aumento de datos, usando los tokens `<extra_id_N>`.
- Generacion aumentada por recuperacion (RAG) en sesoto: el modelo puede generar respuestas o resumenes a partir de contexto recuperado, con un despliegue mas ligero que el mT5-base completo.
- Clasificacion y etiquetado de texto en sesoto: mediante fine-tuning de la cabeza de salida del encoder para tareas como analisis de sentimiento o deteccion de temas.
- Resumen de documentos en sesoto: generacion de resumenes extractivos o abstractivos en un entorno con recursos de GPU limitados.
- Prototipado e investigacion sobre compresion de modelos multilingues: sirve como caso de estudio reproducible de la tecnica de trimming aplicada a un modelo mT5.
- Despliegue en entornos edge o con GPU de gama media: al tener 248 millones de parametros, es viable en GPUs consumer con cuantizacion, para servicios de procesamiento de texto en sesoto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp32) unos 1,0 GB de pesos; en fp16/bf16 unos 0,5 GB; con cuantizacion de 8 bits unos 0,25 GB; con 4 bits unos 0,13 GB. A esto hay que sumar el overhead de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 son mas que suficientes. El modelo cabe holgadamente en GPUs consumer.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM, e incluso en CPU con llama.cpp o similar.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), vLLM, TGI, llama.cpp (si se convierte a GGUF), Ollama (previa conversion). El pipeline declarado en el Hub es `fill-mask`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-sot-32768 | 248.560.896 | no disponible | sesoto | Apache 2.0 | Hugging Face |
| google/mt5-base | 582.401.280 | no disponible | multilingue (101 idiomas) | Apache 2.0 | Hugging Face |
| google/mt5-small | 300.000.000 (aprox.) | no disponible | multilingue | Apache 2.0 | Hugging Face |

Frente a `google/mt5-base`, este modelo reduce parametros en un 57,32% y vocabulario en un 86,90%, a cambio de perder cobertura multilingue. Frente a `google/mt5-small`, tiene un numero de parametros ligeramente inferior pero esta especializado en sesoto.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de mT5-base hereda los sesgos del corpus mC4, pero no se documentan.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto o idioma: el vocabulario podado elimina tokens de otros idiomas, por lo que el rendimiento fuera del sesoto puede degradarse notablemente. La longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion.
- Caveats para produccion: el modelo tiene solo 19 descargas y 0 likes, sin benchmarks publicados; se recomienda validar su calidad en la tarea concreta antes de usarlo en produccion. El pipeline declarado es `fill-mask`, aunque los tags incluyen `text2text-generation`; conviene verificar el uso previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-sot-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de mT5: https://arxiv.org/abs/2010.11934
