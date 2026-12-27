# empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-SFT-GGUF

## Resumen
OpenFrontier-15B-A2.5B-MiniCPM5-SFT-GGUF es la version cuantizada en formato GGUF de un modelo de lenguaje de tipo Mixture of Experts (MoE) con 15.002.556.640 parametros totales, derivado de MiniCPM5-15B-A2.5B de OpenBMB y afinado mediante SFT sobre el dataset OpenFrontier-10K (aimar00). El checkpoint parte de una variante "uncensored abliterated" publicada por master-is-six, por lo que carece de cualquier entrenamiento de seguridad adicional. Lo publica Empero (empero-ai) como lanzamiento de investigacion para ejecutar en llama.cpp y runtimes compatibles.

El modelo esta disenado para generacion de texto conversacional con modo de razonamiento: cada respuesta abre con un bloque de etiquetas think que el usuario debe retirar antes de mostrar la salida. Su relevancia es doble: por un lado, sirve como ejemplo practico de evaluacion del efecto de un dataset "viral" sobre un modelo base; por otro, el propio autor documenta que la receta de SFT empeoro el rendimiento matematico (82/128 en MATH-500 frente a 101/128 del modelo origen, p = 0,005), lo que convierte la ficha en material util para quien necesite un caso real de regresion tras SFT.

Los ficheros GGUF van de 5,584 GB (Q2_K) a 30,028 GB (BF16), con Q4_K_M (9,116 GB) recomendado para la mayoria de usuarios y Q8_0 (15,972 GB) practicamente equivalente a BF16. La licencia Empero Research License v1.0 restringe el uso a investigacion no comercial.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de MiniCPM5-15B-A2.5B, segun el nombre del checkpoint); detalles de capas y atencion no disponibles |
| Parametros totales | 15.002.556.640 |
| Parametros activos | 2.5B (segun el nombre del modelo; no se detalla en la model card) |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de llama-server; el maximo nativo no se indica) |
| Tipos de cuantizacion | Q2_K, Q4_K_M, Q8_0, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Empero Research License v1.0 (solo investigacion no comercial; uso comercial requiere licencia aparte) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion GGUF del checkpoint empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-SFT, que a su vez parte de master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated (variante abliterada, es decir, con los mecanismos de rechazo eliminados) y este de MiniCPM5-15B-A2.5B de OpenBMB. Se trata por tanto de una arquitectura Mixture of Experts con 15B parametros totales y 2,5B activos, ajustada con un proceso de supervised fine-tuning sobre el dataset OpenFrontier-10K (aimar00). No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Las cuantizaciones Q4_K_M y Q2_K se generaron con una importance matrix construida a partir de texto de Wikipedia y ejemplos del dataset. Los ficheros se construyeron y probaron con llama.cpp en el commit `358311e5`. El aviso de la model card es explicito: es un lanzamiento de investigacion sobre un modelo abliterado sin entrenamiento de seguridad, y la receta SFT provoca regresiones medibles en matematicas (82/128 frente a 101/128 del modelo origen en MATH-500). Todos los resultados se midieron en el checkpoint BF16, no en los GGUF.

## Capacidades
- Generacion de texto conversacional en ingles con plantilla de chat incrustada en el fichero GGUF.
- Modo de razonamiento explicito: cada respuesta comienza con un bloque think, que el consumidor debe retirar antes de mostrar la salida.
- Razonamiento matematico: el autor mide 82/128 en MATH-500 (obsolescencia documentada frente al modelo origen, 101/128).
- SFT sobre datos orientados a razonamiento (dataset OpenFrontier-10K), con etiquetado `reasoning` y `sft` en el Hub.
- Sin mecanismos de rechazo por alineacion (modelo abliterado), lo que permite pruebas en escenarios de investigacion sobre refusal.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Multilingue limitado al ingles segun el campo de idioma del Hub.

## Casos de uso
- Investigacion sobre el efecto de datasets "virales": evaluar como un checkpoint SFT sobre OpenFrontier-10K altera las capacidades de un modelo base; el autor aporta resultados medidos en MATH-500 que permiten replicar la comparacion.
- Estudio de abliteration: analizar el comportamiento de un modelo sin rechazos de alineacion en tareas controladas, midiendo tasas de cumplimiento y degradacion de calidad.
- Evaluacion de cuantizacion GGUF: los cuatro ficheros (Q2_K, Q4_K_M, Q8_0, BF16) permiten estudiar la perdida de perplejidad y de aciertos en preguntas simples, con datos del autor de 11,27, 10,95, 10,90 y 15,35 respectivamente.
- Prototipado local en llama.cpp: con 9,116 GB (Q4_K_M) y 16.384 de contexto, se puede desplegar en estaciones de trabajo con GPU consumer para probar plantillas de chat y el comportamiento del bloque think.
- Pruebas de pipeline de chat con plantilla Jinja: validar el manejo de la plantilla incrustada y el filtrado de etiquetas think en aplicaciones de investigacion.
- Analisis de robustez y seguridad en laboratorio: usar la falta de entrenamiento de seguridad como variable experimental para comparar contra modelos alineados en tareas de clasificacion de respuestas.
- Experimentos de importancia de tokens en cuantizacion: reproducir el impacto de la importance matrix (Wikipedia + dataset) comparando Q4_K_M frente a Q8_0 y BF16.

## Benchmarks y rendimiento
| Evaluacion | Resultado | Contexto |
|---|---|---|
| MATH-500 | 82/128 correctas | Settings optimos del checkpoint, medido en BF16 |
| MATH-500 | 74/128 correctas | Settings recomendados del modelo origen (temperature=1.0, top_p=0.95, sin top-k) |
| MATH-500 (modelo origen) | 101/128 correctas | Referencia del modelo MiniCPM5-15B-A2.5B base |
| MATH-500 (modelo origen, con settings del checkpoint) | 99/128 correctas | Comparativa cruzada de configuraciones |
| Perplejidad | Q2_K: 15,35; Q4_K_M: 11,27; Q8_0: 10,95; BF16: 10,90 | Muestra corta de Wikipedia; solo comparable con la fila BF16 |
| Preguntas simples | Q2_K: 3/4; Q4_K_M, Q8_0 y BF16: 4/4 | Prueba de humo ejecutada el 26 de diciembre de 2026 en llama.cpp |

No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- Memoria de pesos: 5,584 GB (Q2_K), 9,116 GB (Q4_K_M), 15,972 GB (Q8_0) y 30,028 GB (BF16) en tamanos decimales; la VRAM real debe sumar la cache KV para el contexto elegido (el ejemplo usa `-c 16384`).
- GPU recomendadas: no se especifican en la model card. Por tamanos, Q4_K_M cabe previsiblemente en GPU consumer con 12 GB o mas, Q8_0 requiere 16 GB o mas (RTX 4080/4090/5080, A100, H100) y BF16 exige 32 GB o mas (A100 40/80 GB, H100).
- Cabe en GPU consumer en Q2_K y Q4_K_M; Q8_0 solo en consumer de gama alta. No es apto para GPU integradas o CPUs con poca RAM.
- Despliegue: llama-server/llama.cpp (unicos probados, con el commit `358311e5` y flag `--jinja`), y teoricamente Ollama y LM Studio por cargar el fichero directamente; vLLM, TGI y otros runtimes no estan documentados.
- Latencia y throughput: no disponibles. La model card solo indica que se han medido perplejidad y acierto en cuatro preguntas, sin tiempos de ejecucion.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenFrontier-15B-A2.5B-MiniCPM5-SFT-GGUF | 15,0B totales / 2,5B activos | 16.384 (uso recomendado) | 82/128 | Empero Research License v1.0 (no comercial) | GGUF en Hugging Face |
| MiniCPM5-15B-A2.5B (OpenBMB) | 15,0B totales / 2,5B activos | No disponible | 101/128 | No disponible en esta informacion | Hugging Face |
| master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated | 15,0B totales / 2,5B activos | No disponible | No disponible | Apache-2.0 | Hugging Face |
| OpenFrontier-15B-A2.5B-MiniCPM5-SFT (bf16, mismo autor) | 15,0B totales / 2,5B activos | No disponible | Mismos resultados que la version GGUF | Empero Research License v1.0 | Hugging Face (safetensors) |

No se comparan modelos de otra familia por falta de datos de benchmark en la informacion disponible.

## Limitaciones y advertencias
- Regresion en matematicas: el propio autor afirma que la receta SFT empeoro el modelo base en MATH-500 en todas las etapas medidas (82 frente a 101, p = 0,005); recomienda usar el modelo origen para matematicas.
- Sin entrenamiento de seguridad: el checkpoint parte de una variante abliterated y no se ha anadido alineacion, por lo que puede producir contenido que los modelos alineados rechazan. No debe desplegarse sin evaluacion y salvaguardas propias.
- Licencia restrictiva: Empero Research License v1.0 limita el uso a investigacion no comercial; el uso comercial requiere licencia expresa (hello@empero.org). La licencia Apache-2.0 del modelo abliterado de origen no se modifica.
- Solo ingles: no se documenta soporte multilingue.
- Contexto corto frente a modelos actuales (se ejecuta con 16.384 en el ejemplo; el maximo nativo no se declara).
- Etiquetas think obligatorias: las respuestas incluyen un bloque think que consume tokens y debe retirarse en produccion; el autor advierte de dejar margen para ese bloque.
- Riesgo de alucinacion y sesgos: no se documentan analisis de sesgo ni tasas de alucinacion; el modelo lleva 0 descargas y 0 likes, sin validacion de la comunidad.
- Cuantizacion Q2_K: claramente peor (perplejidad 15,35 y 3/4 en preguntas) y solo indicada para memoria muy ajustada.
- Resultados medidos en BF16: los numeros de MATH-500 no corresponden a los ficheros GGUF.
- Solo probado en llama.cpp (commit `358311e5`); otros runtimes como Ollama o LM Studio no han sido verificados.

## Enlaces
- Modelo GGUF: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-SFT-GGUF
- Modelo base SFT: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-SFT
- Modelo abliterado de origen: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated
- Modelo original: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Dataset: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Sitio del desarrollador: https://empero.org
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia: archivo LICENSE en el repositorio del modelo
- Atribuciones: archivo NOTICE en el repositorio del modelo
