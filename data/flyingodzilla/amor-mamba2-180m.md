# FlyinGodzilla/AMOR-Mamba2-180M

## Resumen

AMOR-Mamba2-180M es un modelo de lenguaje de tipo base (no ajustado para instrucciones) desarrollado por FlyinGodzilla, que combina un backbone recurrente Mamba2 con tres bloques de atencion apilados al final y activados mediante una compuerta de entropia. Su propuesta, AMOR (Adaptive Metacognitive Output Router), utiliza la incertidumbre predictiva del modelo para decidir en que posiciones la atencion debe refinar la representacion recurrente, de modo que el calculo adicional solo se ejecuta donde la entropia supera un umbral congelado en inferencia.

El modelo tiene 184.396.896 parametros, una anchura de 768, 12 capas de mezcla recurrente mas MLP y 3 bloques de atencion anadidos, con una longitud de contexto de entrenamiento de 3.072 tokens. Se entreno desde cero sobre FineWeb-Edu durante 3.687.948.288 tokens (7.503 pasos), con un vocabulario de 128.256 tokens y semilla 42. El repositorio ocupa 0,7 GB y los pesos se distribuyen en Safetensors en su precision original.

Su relevancia es de investigacion: plantea una alternativa hibrida a los transformers densos en la que el coste de atencion se condiciona a la incertidumbre del propio modelo, y ofrece ademas enrutadores destilados de anchura 512 para despliegue. El articulo asociado se referencia como arXiv:2602.13215 (ICLR 2027). No es un asistente conversacional: la model card indica explicitamente que no esta entrenado como chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: backbone recurrente Mamba2 (12 capas mixer+MLP) con 3 bloques de atencion posteriores con compuerta de entropia |
| Parametros totales | 184.396.896 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3.072 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | No disponible (solo pesos en precision original en Safetensors; no se ofrece GGUF ni cuantizacion empaquetada) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors |
| Anchura del modelo | 768 |
| Vocabulario | 128.256 tokens |
| Tokenizador | teknium/Llama-3.1-AlternateTokenizer (revision fijada en config.json) |
| Corpus de entrenamiento | HuggingFaceFW/fineweb-edu |
| Tokens de entrenamiento | 3.687.948.288 |
| Pasos finales | 7.503 |
| Semilla | 42 |
| Tipo de modelo | Base preentrenado, no instruction-tuned |
| Libreria | PyTorch con codigo propio (no integrado en AutoModel) |

## Arquitectura y entrenamiento

La arquitectura parte de un backbone recurrente Mamba2 completo, al que se anaden tres bloques de atencion que operan sobre la salida normalizada final del backbone: el bloque 0 recibe esa salida normalizada y los bloques 1 y 2 aplican su propia prenormalizacion. Una cabeza LM compartida y ligada a los embeddings (embedding-tied) genera las tres evaluaciones de entropia y la prediccion final. Las claves y valores se obtienen de proyecciones del flujo residual y se retienen en todas las posiciones para recuperacion posterior. Backbone y bloques de atencion se preentrenan de forma conjunta desde cero; "post-hoc" describe unicamente su ubicacion despues del backbone, no un entrenamiento separado.

La funcionamiento de la compuerta es el siguiente: cada bloque lee la entropia del output normalizado, la compara con un umbral congelado en inferencia y anade actualizacion de atencion solo donde la compuerta se dispara. El entrenamiento usa atencion densa con mascara de salida, por lo que la compuerta no reduce los FLOPs de atencion durante el entrenamiento. El modelo usa la compuerta de entropia nativa por defecto; opcionalmente se pueden activar tres predictores destilados de anchura 512 con SILU y saltos lineales que estiman la entropia desde el mismo residual normalizado y reutilizan los umbrales congelados. Los pesos y el calculo del enrutador permanecen en fp32 bajo autocast, y la calibracion esta incluida en los pesos ajustados. El repositorio incluye training_config.json con los ajustes detallados y training_summary.json con el registro de la ejecucion completada.

## Capacidades

- Generacion de texto autoregresiva con decodificacion voraz y cache de estados (el script generate.py implementa completado con cache).
- Razonamiento de sentido comun y comprension lectora de nivel basico, segun los resultados de la evaluacion de ocho tareas.
- Seleccion adaptativa de computo: la compuerta de entropia decide por posicion si se aplica atencion, y existe un modo con enrutadores destilados (--router) para inferencia de secuencia completa, prefill y decodificacion con cache.
- Inferencia con y sin enrutador: la carga verifica la suma de comprobacion de los pesos base y la correspondencia de la configuracion del enrutador.
- Solo ingles.
- No dispone de instrucciones, tool calling, function calling, modo agente, capacidades de vision, audio ni modo de razonamiento explicito. La model card es explicita al respecto: no es un asistente de chat.

## Casos de uso

- Investigacion sobre arquitecturas hibridas: sirve como referencia reproducible (semilla 42, tokens y pasos documentados) para medir el efecto de condicionar la atencion a la entropia frente a transformers densos de tamano similar.
- Estudios de eficiencia computacional: permite comparar latencia y calidad entre la compuerta nativa de entropia y los enrutadores destilados (--router) en el mismo modelo, lo que hace ubicua la comparacion entre el plano teorico y el de despliegue.
- Base para ajuste posterior (fine-tuning): al ser un modelo base de 184M con licencia MIT, es un punto de partida asequible para tareas de continuacion de texto o clasificacion en ingles cuando no se dispone de GPUs grandes.
- Revision de articulos y replicacion: su articulo asociado (arXiv:2602.13215) y repositorio de codigo permiten replicar las ocho tareas de sentido comun y las figuras de escalado; el conjunto de resultados por tarea esta en benchmark_results.json.
- Experimentos de decodificacion especulativa o enrutado de computo a nivel de token: la arquitectura mantiene las claves y valores de todas las posiciones para recuperacion, lo que facilita prototipos de inferencia condicionada por incertidumbre.
- Evaluacion comparativa de tokenizadores: al usar el tokenizador alternativo de Llama 3.1 con vocabulario de 128.256 tokens, resulta util para estudiar el impacto de vocabularios grandes en modelos de menos de 200M de parametros.
- Despliegue en entornos de laboratorio con GPU NVIDIA: el paquete incluye loader y script de generacion, adecuado para pruebas controladas con versiones fijadas de PyTorch, Transformers, mamba-ssm y causal-conv1d.

## Benchmarks y rendimiento

La media canonica de ocho tareas de sentido comun es **35,8%** (exactitud bruta).

| Tarea | Exactitud (%) |
|---|---:|
| LAMBADA | 20,3 |
| HellaSwag | 27,4 |
| PIQA | 60,5 |
| ARC-Easy | 46,5 |
| ARC-Challenge | 18,0 |
| WinoGrande | 51,3 |
| OpenBookQA | 16,6 |
| TruthfulQA-mc2 | 45,9 |
| **Media de ocho tareas** | **35,8** |

Las cifras por tarea son estimaciones puntuales; la figura del articulo reporta la dispersion de reevaluaciones (desviacion estandar muestral de cinco reevaluaciones por modelo), que mide repetibilidad de la evaluacion y no variacion entre entrenamientos independientes. Las tablas y figuras del articulo describen modelos con compuerta de entropia nativa, no la variante con enrutador destilado. No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: con 184.396.896 parametros en precision original de 32 bits se situa aproximadamente en 0,7-0,8 GB solo de pesos (el repositorio ocupa 0,7 GB), mas estados de la cache recurrenta y memoria de trabajo; no hay artefactos cuantizados publicados que permitan reducir este valor de forma verificada.
- GPU recomendadas: el entorno acelerado previsto y probado por el autor es una maquina Linux con GPU NVIDIA compatible. Las pruebas de humo en CUDA se realizaron con PyTorch 2.6.0+cu124, Transformers 5.0.0, Triton 3.2.0 y safetensors 0.7.0; kernels de Mamba2 corresponden a mamba-ssm 2.3.0 y causal-conv1d 1.6.0.
- GPU de consumo: por tamano cabe en GPU de consumo actuales (una RTX 4090 o similar es mas que suficiente), pero la model card no confirma una configuracion concreta de GPU de consumo.
- Opciones de despliegue: no hay integracion con vLLM, TGI, Ollama ni llama.cpp; se recomienda usar el loader y generate.py incluidos. Existe una ruta de CPU de referencia lenta (--device cpu) probada con PyTorch 2.6.0 y Transformers 4.51.3, y Gated DeltaNet requiere sus kernels acelerados compatibles. Las versiones de los kernels GPU deben coincidir con el entorno PyTorch/CUDA.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay datos de modelos comparables con evaluaciones realizadas en las mismas condiciones dentro de la informacion proporcionada. La model card menciona comparaciones de escalado internas en tres tamanos (180M y 1,5B, entre otros), sin cifras publicadas para los modelos alternativos.

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Integracion |
|---|---|---|---|---|---|
| AMOR-Mamba2-180M | 184.396.896 | 3.072 tokens | Mamba2 + 3 bloques de atencion con compuerta de entropia | MIT | Codigo propio; no AutoModel, sin GGUF |
| AMOR-Mamba2-1.5B | no disponible | no disponible | Mamba2 + bloques de atencion con compuerta de entropia | MIT (heredado de la familia) | Codigo propio |
| Otros modelos de ~180M con Mamba2 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de chat: no esta ajustado para instrucciones y generate.py es un ejemplo de compl的发展cion con prompt plano; usarlo como asistente dara resultados pobres.
- Rendimiento de sentido comun bajo: media de 35,8% y valores tan bajos como 16,6% en OpenBookQA o 18,0% en ARC-Challenge; marcado riesgo de alucinacion y de respuestas incorrectas en tareas factibles de razonamiento.
- Solo ingles: no hay soporte multilingue declarado.
- Contexto limitado a 3.072 tokens de entrenamiento; no hay pruebas publicadas de extrapolacion a contextos mayores.
- Restricciones de intego de licencia: licencia MIT, permisiva para uso comercial, pero el codigo propio, el tokenizador de terceros y las versiones de dependencias (mamba-ssm, causal-conv1d, Triton) deben revisarse por separado.
- Sin cuantizaciones ni paquetes listos para despliegue (no hay GGUF, PocketPal ni integracion con motores estandar), lo que complica produccion.
- Dependencia de kernels CUDA y de versiones exactas de librerias; la propia model card indica que los comandos de instalacion propuestos no se han comprobado en un entorno limpio.
- Los resultados publicados corresponden a la compuerta de entropia nativa; no reflejan el rendimiento con enrutadores destilados (--router).
- El repositorio tiene 71 descargas y 1 like: comunidad escasa y poca validacion externa.
- Sesgos conocidos: no disponible (no se documentan en la model card).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FlyinGodzilla/AMOR-Mamba2-180M
- Archivos del modelo: https://huggingface.co/FlyinGodzilla/AMOR-Mamba2-180M/tree/main
- Modelo mayor de la familia: https://huggingface.co/FlyinGodzilla/AMOR-Mamba2-1.5B
- Articulo: https://arxiv.org/abs/2602.13215
- Codigo: https://github.com/HaoranZhengRaul/AMOR
- Tokenizador: https://huggingface.co/teknium/Llama-3.1-AlternateTokenizer
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Instalacion de PyTorch: https://pytorch.org/get-started/locally/
