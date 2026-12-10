# kaitchup/Nanbeige4.3-3B-dondon-GGUF

## Resumen

Nanbeige4.3-3B-dondon-GGUF es un conjunto de cuantizaciones de baja precision del modelo Nanbeige4.3-3B, publicado por el usuario kaitchup bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de una redistribucion optimizada para inferencia local: cada capa del transformer recibe un formato GGML de precision mixta elegido para ajustarse a un presupuesto de tamano concreto y calibrado de extremo a extremo contra la referencia BF16. El objetivo es ofrecer pesos que quepan en GPU de consumo manteniendo una fidelidad alta respecto al modelo original.

El modelo base Nanbeige4.3-3B, desarrollado por el equipo Nanbeige, cuenta con 4.169.800.704 parametros reales (etiquetado comercialmente como "3B") y esta orientado a generacion de texto conversacional, razonamiento, codigo y matematicas, con soporte de modo de razonamiento mediante etiquetas think. La model card de esta cuantizacion documenta una ventana de contexto de hasta 131.072 tokens en los ejemplos de servicio con llama.cpp y evaluaciones con cache KV de 73.728 tokens.

La relevancia de esta publicacion es practica: incluye tres checkpoints (Q2_K_S de 1,50 GB, Q3_K_S de 2,00 GB y Q4_K_S de 2,50 GB) con evaluaciones held-out de fidelidad (KL@10, EAR@10) y de precision en GPQA Diamond, ademas de mediciones de throughput en una RTX 5090. Es material util para quien quiera desplegar el modelo en hardware limitado y comparar el compromiso entre tamano y calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B); cuantizacion GGML de precision mixta por capa |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | hasta 131.072 tokens en los ejemplos de llama.cpp; evaluaciones con 73.728 tokens de contexto |
| Tipos de cuantizacion | Q2_K_S (1,50 GB), Q3_K_S (2,00 GB), Q4_K_S (2,50 GB); precision mixta por capa |
| Idiomas soportados | no disponible (la evaluacion menciona texto web en ingles y multilingue, sin listado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y kaiLLM) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 4.169.800.704 parametros. Esta publicacion no entrena el modelo: aplica cuantizacion post-entrenamiento con un esquema de precision mixta en el que cada capa recibe un formato GGML distinto en funcion de su presupuesto de tamano, ajustado de extremo a extremo contra la salida BF16. La model card incluye mapas de calor de precision por capa para cada checkpoint, lo que permite inspeccionar que capas conservan mayor precision.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO) ni sobre innovaciones arquitectonicas internas. La model card cita tres papers (arXiv:2505.22988, arXiv:2406.11235 y arXiv:2605.02404) como referencias, pero no se describe su contenido. La evaluacion se realizo con cache KV en BF16 (y FP8 en la prueba de GPQA Diamond) y modo de razonamiento activado.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de contexto largo (hasta 131.072 tokens en configuracion de llama.cpp).
- Razonamiento con modo de pensamiento (etiquetas think), activable en la evaluacion de GPQA Diamond.
- Razonamiento matematico y resolucion de problemas, segun los dominios evaluados (math, reasoning).
- Generacion de codigo, incluyendo codificacion agentica evaluada en el conjunto hc2-L.
- Seguimiento de instrucciones (instruction following), evaluado como dominio especifico.
- Capacidades multilingues parciales: la evaluacion incluye texto web en ingles y multilingue, aunque no se detalla la lista de idiomas.
- Compatibilidad con llama.cpp y kaiLLM como motores de inferencia; los GGUF son estandar.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Despliegue en GPU de consumo: el checkpoint Q4_K_S ocupa 2,50 GB y alcanza 113,5 tok/s en una RTX 5090 con llama.cpp, lo que permite servir el modelo en tarjetas de gama media con VRAM limitada.
- Asistente conversacional local con contexto largo: la configuracion de llama.cpp admite 131.072 tokens de contexto, adecuada para resumir documentos extensos o mantener conversaciones con historial amplio sin salir del equipo.
- Razonamiento y QA cientifico: el checkpoint Q3_K_S obtiene 87,5 % en GPQA Diamond, igualando a la referencia BF16 dentro del ruido estadistico, por lo que sirve para tareas de pregunta-respuesta tecnica en local.
- Generacion de codigo en entornos con recursos restringidos: el modelo base cubre codigo y codificacion agentica; la version Q2_K_S (1,50 GB) permite prototipado rapido en portatiles con GPU modesta, aceptando una perdida de fidelidad mayor.
- Evaluacion comparativa de cuantizaciones: los datos de KL@10 y EAR@10 por dominio permiten a un equipo elegir el checkpoint segun su presupuesto de VRAM y su tolerancia a la degradacion, sin tener que medir por su cuenta.
- Servicio por lotes en una sola GPU: con B=2 se alcanzan 152,1 tok/s en Q4_K_S con kaiLLM y 140,9 tok/s con llama.cpp en RTX 5090, util para procesar colas de peticiones en un unico nodo.
- Integracion en pipelines de inferencia estandar: al ser GGUF estandar, se puede cargar en llama-server con `--n-gpu-layers 99 --flash-attn on` y exponer una API compatible con endpoints.

## Benchmarks y rendimiento

Fidelidad respecto a BF16 (KL@10 menor es mejor; EAR@10 mayor es mejor) y precision en GPQA Diamond:

| Checkpoint | Tamano (GB) | hc2 KL@10 | hc2 EAR@10 | hc2-L KL@10 | hc2-L EAR@10 | GPQA Diamond (%) |
|---|---:|---:|---:|---:|---:|---:|
| dondon Q2_K_S | 1,50 | 0,2994 | 80,46 % | 0,3188 | 79,89 % | 73,8 |
| dondon Q3_K_S | 2,00 | 0,1203 | 88,21 % | 0,1223 | 88,02 % | 87,5 |
| dondon Q4_K_S | 2,50 | 0,0535 | 93,04 % | 0,0544 | 92,81 % | 92,5 |
| chimachima Q2_K_S | 1,49 | 0,1741 | 86,75 % | 0,1797 | 86,31 % | 83,8 |
| chimachima Q3_K_S | 1,99 | 0,0706 | 92,06 % | 0,0771 | 91,65 % | 91,2 |
| chimachima Q4_K_S | 2,49 | 0,0570 | 93,49 % | 0,0412 | 93,67 % | 88,8 |
| Official Q4_K_M | 2,79 | 0,0620 | 92,25 % | 0,0671 | 91,92 % | no disponible |
| Official Q6_K | 3,72 | 0,0139 | 96,90 % | 0,0141 | 96,76 % | no disponible |
| Official Q8_0 | 4,43 | 0,0056 | 97,92 % | 0,0061 | 97,80 % | no disponible |
| Nanbeige4.3-3B BF16 | 8,34 | referencia | referencia | referencia | referencia | 87,5 |

Diferencias pareadas frente a BF16 en GPQA Diamond (20 preguntas, 4 ejecuciones cada una): dondon Q4_K_S +5,0 puntos ± 5,6 (dentro del ruido estadistico), dondon Q3_K_S +0,0 ± 1,8 (equivalente a BF16) y dondon Q2_K_S -13,8 ± 6,9 (por debajo de BF16).

Rendimiento en una RTX 5090 (32 GiB), 8.192 tokens de entrada, 65.536 de salida, cache KV BF16 y CUDA graphs:

| Checkpoint | kaiLLM B=1 (tok/s) | kaiLLM B=2 (tok/s) | kaiLLM PP8192 (tok/s) | llama.cpp B=1 (tok/s) | llama.cpp B=2 (tok/s) |
|---|---:|---:|---:|---:|---:|
| dondon Q2_K_S | 128,1 | 158,9 | 7.583 | 123,1 | 150,7 |
| dondon Q3_K_S | 122,7 | 154,5 | 7.915 | 119,7 | 148,4 |
| dondon Q4_K_S | 118,0 | 152,1 | 7.869 | 113,5 | 140,9 |

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 1,50 GB (Q2_K_S), 2,00 GB (Q3_K_S) y 2,50 GB (Q4_K_S); hay que anadir la memoria de la cache KV, que crece con el contexto y con el numero de capas descargadas a GPU.
- GPU recomendadas: RTX 5090 (32 GiB) es la referencia medida en la model card; cualquier GPU con al menos 4-6 GB de VRAM libre puede alojar los pesos, dependiendo del contexto configurado.
- Cabe en GPU de consumo: si, en tarjetas de gama media y alta; incluso el checkpoint Q4_K_S es viable en GPUs con 6-8 GB de VRAM para contextos moderados.
- Opciones de despliegue: llama.cpp (llama-server con `--n-gpu-layers 99 --flash-attn on`) y kaiLLM (`kaillm serve`). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Throughput medido: entre 113,5 y 128,1 tok/s por peticion (B=1) y entre 140,9 y 158,9 tok/s con B=2 en RTX 5090; prefill de aproximadamente 7.583-7.915 tok/s en PP8192 con kaiLLM.
- Latencia: no se publican cifras de latencia por token; el throughput anterior permite estimarla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dondon Q4_K_S (esta ficha) | 4,17 B (cuantizado a 2,50 GB) | hasta 131.072 tokens | KL@10 0,0535 en hc2; GPQA 92,5 % | Apache 2.0 | Hugging Face, GGUF |
| chimachima Q4_K_S (kaiPTQ) | 4,17 B (2,49 GB) | no disponible | KL@10 0,0570 en hc2; GPQA 88,8 % | Apache 2.0 | Hugging Face |
| Official Q4_K_M (Nanbeige) | 4,17 B (2,79 GB) | no disponible | KL@10 0,0620 en hc2 | Apache 2.0 | Hugging Face |
| Official Q8_0 (Nanbeige) | 4,17 B (4,43 GB) | no disponible | KL@10 0,0056 en hc2 | Apache 2.0 | Hugging Face |
| AtomicChat AD-Q4_K_M | 4,17 B (2,74 GB) | no disponible | KL@10 0,0720 en hc2 | no disponible | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos de otros desarrolladores con el mismo tamano o tarea.

## Limitaciones y advertencias

- El checkpoint Q2_K_S pierde calidad de forma medible: -13,8 puntos ± 6,9 en GPQA Diamond frente a BF16 y KL@10 de 0,2994, por lo que no es recomendable para tareas que exijan alta fidelidad.
- La evaluacion de GPQA Diamond se realizo solo sobre las primeras 20 preguntas (80 muestras), lo que limita la potencia estadistica de las conclusiones.
- El modelo base puede alucinar y presenta sesgos desconocidos; la model card no documenta evaluaciones de sesgo ni de seguridad.
- No se especifica la lista de idiomas soportados; el soporte multilingue solo se infiere de la evaluacion sobre texto web multilingue.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Nanbeige4.3-3B; conviene verificar la licencia original antes de desplegar en produccion.
- El rendimiento medido corresponde a una RTX 5090; en GPUs inferiores el throughput y la viabilidad de contextos de 131.072 tokens pueden cambiar sustancialmente.
- Solo se documentan dos motores de inferencia (llama.cpp y kaiLLM); otros runners no han sido validados en la model card.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/kaitchup/Nanbeige4.3-3B-dondon-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante chimachima (kaiPTQ): https://huggingface.co/kaitchup/Nanbeige4.3-3B-chimachima-kaiPTQ
- Qwen4-35B-A3B dondon: https://huggingface.co/kaitchup/Qwen4-35B-A3B-dondon-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
- Paper arXiv:2505.22988: https://arxiv.org/abs/2505.22988
- Paper arXiv:2406.11235: https://arxiv.org/abs/2406.11235
- Paper arXiv:2605.02404: https://arxiv.org/abs/2605.02404
