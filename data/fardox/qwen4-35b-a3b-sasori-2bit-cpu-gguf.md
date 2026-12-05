# FardoX/Qwen4-35B-A3B-Sasori-2bit-CPU-GGUF

## Resumen

Qwen4-35B-A3B-Sasori-2bit-CPU-GGUF es una cuantizacion experimental de 2 bits del modelo Qwen4-35B-A3B, un transformer MoE (mixture of experts) desarrollado por Alibaba Qwen. La ficha corresponde al trabajo del usuario FardoX, que aplica el metodo de cuantizacion aditiva CAN-128 del proyecto Sasori sobre la parte de texto del modelo base, sin destilacion ni reentrenamiento. El objetivo es claro: comprimir un modelo de 55.500 millones de parametros totales en un unico archivo de 14,90 GB (2,15 bits por peso) para que pueda ejecutarse en CPU con llama.cpp, frente a los 32,90 GB del GGUF Q4_K equivalente.

La relevancia de esta publicacion es doble. Por un lado, demuestra que la cuantizacion extrema a 2 bits con codebooks compartidos por tensor y rotacion de Hadamard puede mantener una perplejidad razonable (8,356 en WikiText-2, 1,23 veces la de Q4_K) sin caer en bucles de repeticion. Por otro, expone las limitaciones de este enfoque: requiere un parche especifico de llama.cpp (can4_moe.patch) sobre un commit concreto, no funciona con llama.cpp estandar, Ollama ni LM Studio, y la propia model card reconoce que el modelo inventa detalles en textos de razonamiento largos.

El modelo base Qwen4-35B-A3B es una arquitectura MoE con 55.518.065.792 parametros totales segun los safetensors, de los cuales aproximadamente 3.000 millones estarian activos por token (la nomenclatura A3B lo indica). La cuantizacion conserva la estructura MoE completa, incluyendo los expertos enrutados y compartidos, las capas de atencion y un modulo SSM, ademas de una tabla de embeddings n-gram por capa. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion, SSM y tabla de embeddings n-gram por capa |
| Parametros totales | 55.518.065.792 (55,52 G) |
| Parametros activos | aproximadamente 3 G (indicado por el sufijo A3B del nombre) |
| Longitud de contexto | no disponible (la model card no especifica la ventana del modelo base) |
| Tipos de cuantizacion | 2 bits CAN-128 (codebook aditivo), con tensores auxiliares en F32/BF16/Q8_0 |
| Idiomas soportados | no disponible (la model card solo evalua texto en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF en 2 partes (00001-of-00002 y 00002-of-00002) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con componentes hibridos: capas de atencion, capas de espacio de estados (SSM) y una tabla de embeddings n-gram por capa que aporta 20,48 G de parametros adicionales. La cuantizacion afecta a 34,66 G de pesos en matrices CAN-128 (atencion, SSM, expertos compartidos y enrutados, embeddings y cabeza de salida) y a los 20,48 G de la tabla n-gram, mientras que 0,38 G de tensores auxiliares se copian sin modificar desde el GGUF Q4_K en F32, BF16 o Q8_0.

El proceso de cuantizacion emplea GPTQ con Hessianas por experto, dos pasadas, codebooks compartidos por tensor, rotacion de Hadamard en bloques de 512 y calibracion sobre 256 bloques de 768 tokens extraidos de C4. No hay destilacion: es cuantizacion post-entrenamiento pura sobre el modelo base. La cabecera GGUF se heredo del archivo Q4_K, por lo que llama.cpp muestra el tipo de archivo como "Q4_K - Medium" aunque no lo sea. El modelo solo incluye la parte de texto, sin componente de vision.

## Capacidades

- Generacion de texto conversacional en formato chat, con soporte de plantilla Jinja mediante `--jinja -cnv`.
- Razonamiento basico y aritmetica corta: en la evaluacion manual del autor acerto las 7 preguntas aritmeticas y las 7 factuales breves.
- Razonamiento multi-paso limitado: en textos largos de razonamiento tiende a inventar detalles, segun la propia model card.
- Capacidades multilingues: no verificadas; las pruebas se hicieron solo con prompts en ingles.
- Tool calling y function calling: no medidos ni documentados.
- Capacidades de agente: no documentadas.
- Vision: no incluida (solo texto).
- Modo thinking: no documentado en la informacion disponible.

## Casos de uso

- Despliegue en servidores sin GPU: con 14,90 GB en disco y unos 41,7 tok/s de generacion en 16 vCPUs AMD EPYC 9655, es viable ejecutar un MoE de 55 G en infraestructura puramente CPU donde no hay aceleradores disponibles.
- Prototipado y pruebas de integracion en entornos con recursos limitados: permite validar prompts, plantillas de chat y flujos conversacionales contra un modelo grande antes de pasar a una cuantizacion de mayor calidad como Q4_K.
- Generacion de texto en lote con requisitos de memoria ajustados: el archivo cabe en 15 GB de disco y reduce el footprint frente a los 32,90 GB de Q4_K, util para entornos con almacenamiento restringido.
- Investigacion sobre cuantizacion extrema: sirve como referencia reproducible para estudiar el equilibrio entre bits por peso, perplejidad y degeneracion (bucles de repeticion) en modelos MoE.
- Respuestas factuales breves y tareas de formato simple: preguntas directas, clasificacion corta o extraccion de datos donde el razonamiento extendido no es necesario.
- Experimentacion con llama.cpp parcheado: util para desarrolladores que quieran evaluar el parche can4_moe.patch y el metodo Sasori CAN-128 en sus propios flujos.

## Benchmarks y rendimiento

| Modelo | Tamano | Bits/peso | Perplejidad WikiText-2 | Bucles en 20 prompts |
|---|---|---|---|---|
| Q4_K (ggml-org, rev 5582a44) | 32,90 GB | 4,74 | 6,796 ± 0,098 | 0/20 |
| Sasori CAN-128 (este modelo) | 14,90 GB | 2,15 | 8,356 ± 0,123 (1,23x Q4_K) | 0/20 |
| Primera subida (reemplazada) | 20,98 GB | 3,02 | 12,772 ± 0,188 | 9/20 |

Medicion de perplejidad con `llama-perplexity`, WikiText-2 raw test split, `-c 2048 -b 2048 -ub 512 --chunks 32`, una ejecucion por modelo. Los bucles se midieron con 20 prompts fijos en ingles, decodificacion greedy, 256 tokens nuevos.

Rendimiento indicativo (`llama-bench -p 512 -n 64 -r 3 -t 16`, 16 vCPUs de AMD EPYC 9655 con AVX-512):

| Modelo | Procesamiento de prompt (tok/s) | Generacion (tok/s) |
|---|---|---|
| Este modelo | 171,8 ± 1,5 | 41,7 ± 0,3 |
| Q4_K | 128,5 ± 2,4 | 30,5 ± 0,6 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para CPU. El archivo completo ocupa 14,90 GB en disco.
- CPU: requiere x86-64 con AVX2/FMA como minimo; las pruebas se hicieron con AVX-512.
- GPU: no soportado en el estado actual; llama.cpp estandar no carga estos archivos.
- Consumer GPU: no aplicable, al no haber soporte GPU documentado.
- Despliegue: exclusivamente llama.cpp parcheado con `can4_moe.patch` sobre el commit 8b42ea7ed04fde8e42620ff2267d817b5a758469. No funciona con Ollama, LM Studio ni llama.cpp sin parche.
- Memoria RAM: no especificada; debe ser suficiente para cargar 14,90 GB de pesos mas el estado de inferencia.
- Latencia y throughput: 171,8 tok/s de procesamiento de prompt y 41,7 tok/s de generacion en 16 vCPUs AMD EPYC 9655; no generalizable a otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sasori-2bit-CPU-GGUF | 55,52 G | no disponible | 8,356 | Apache-2.0 | GGUF 2 partes, llama.cpp parcheado |
| Qwen4-35B-A3B-GGUF Q4_K (ggml-org) | 55,52 G | no disponible | 6,796 | Apache-2.0 | GGUF estandar, llama.cpp/Ollama/LM Studio |
| Primera subida Sasori (reemplazada) | 55,52 G | no disponible | 12,772 | Apache-2.0 | GGUF, llama.cpp parcheado |

No se dispone de datos de otras cuantizaciones de 2 bits del mismo modelo base para ampliar la comparativa.

## Limitaciones y advertencias

- Requiere un parche especifico de llama.cpp y un commit concreto; no es compatible con el ecosistema estandar de inferencia (Ollama, LM Studio, vLLM, TGI).
- La perplejidad es 1,23 veces la de Q4_K: la calidad es inferior y la propia model card lo advierte explicitamente.
- Tiende a inventar detalles en textos de razonamiento largos; el autor cita como ejemplo un nombre de autor inexistente entre las fuentes de Romeo y Julieta.
- No se han medido GSM8K, benchmarks de tareas, contexto largo, texto no ingles ni uso de herramientas.
- Solo incluye la parte de texto del modelo base; no hay vision.
- La cabecera GGUF indica "Q4_K - Medium" por herencia del archivo original, lo que puede confundir en herramientas de inspeccion.
- Es cuantizacion post-entrenamiento sin destilacion; los sesgos del modelo base se conservan sin mitigar.
- La licencia Apache-2.0 permite uso comercial, pero la inestabilidad en razonamiento largo desaconseja su uso en produccion sin evaluacion previa.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/FardoX/Qwen4-35B-A3B-Sasori-2bit-CPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF Q4_K de referencia: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Repositorio Sasori: https://github.com/Adriel007/sasori
- llama.cpp: https://github.com/ggml-org/llama.cpp
