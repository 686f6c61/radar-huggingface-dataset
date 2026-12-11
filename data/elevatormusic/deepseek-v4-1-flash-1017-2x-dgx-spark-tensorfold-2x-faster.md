# Elevatormusic/DeepSeek-V4.1-Flash-1017-2x-DGX-Spark-TensorFold-2x-Faster

## Resumen

DeepSeek-V4.1-Flash-1017-2x-DGX-Spark-TensorFold-2x-Faster es una receta de despliegue, no un modelo con pesos propios, publicada por el usuario Elevatormusic sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017. El repositorio contiene únicamente la configuración, los parches del motor de inferencia y los resultados de rendimiento necesarios para ejecutar una versión cuantizada en EXL3 a 2,9 bits por peso del modelo DeepSeek V4.1 Flash sobre dos equipos NVIDIA DGX Spark (GB10) en paralelo de tensores. El problema que resuelve es la lentitud y la limitación de contexto del stack estándar basado en vLLM sobre ese mismo hardware.

La receta reporta mejoras medidas de aproximadamente 2,1× en decodificación de prosa (56,8 frente a 27,0 tok/s), 2,3× en decodificación de código (92,2 frente a 39,9 tok/s) y 2,3× en prefill con prompts de 32K tokens (2.165 frente a 925 tok/s), además de ampliar la ventana de contexto efectiva de 262.144 a 1.048.576 tokens. El motor utilizado es un fork propio denominado TensorFold, en su rama `deepseek-v41-tp2`, que implementa paralelismo de tensores entre los dos nodos.

La relevancia actual reside en que demuestra que un modelo de la familia DeepSeek V4.1 puede servirse con contexto de un millón de tokens y soporte de tool calling forzado sobre hardware de escritorio de gama alta para IA, sin recurrir a clústeres de GPUs de centro de datos. Todas las cifras provienen de ejecuciones guardadas en el repositorio de GitHub de la receta, realizadas los días 17 y 18 de octubre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base DeepSeek V4.1 Flash; inferencia mediante motor TensorFold (fork de ExLlamaV3) con paralelismo de tensores en 2 nodos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (4× los 262.144 del stack vLLM estándar) |
| Tipos de cuantizacion | EXL3 a 2,9 bits por peso (43 archivos); overrides opcionales en BF16 denso (54 matrices) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (pesos alojados en repositorios externos); tablas Engram en formato del modelo base |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: cuantiza y sirve el checkpoint deepseek-ai/DeepSeek-V4.1-Flash-1017, del que no se detallan en la información disponible ni el número de parámetros, ni la composición del dataset, ni las fases de alineación (RLHF/DPO). La contribución técnica es de infraestructura: un fork del motor ExLlamaV3 llamado TensorFold que reparte el modelo entre dos DGX Spark mediante paralelismo de tensores, con soporte de caché de prefijo en memoria y en disco, aislamiento de fallos por petición y decodificación concurrente de hasta cuatro solicitudes.

La receta emplea los pesos EXL3 a 2,9 bpw publicados por LibertAIDAI (versión `afc7aa0a`) junto con las tablas Engram de la release 1017 del modelo original (versión `1bae0e10`), que son nuevas respecto a la release anterior de V4.1 Flash y no deben mezclarse con las antiguas. Como opción experimental se documentan overrides que sustituyen 54 matrices BF16 densas originales en las capas 10 a 36 (concretamente `wo_b` y `w2` de expertos compartidos), tomadas de una variante sin censura; esta opción requiere un cambio de motor no fusionado y no forma parte de la receta base.

## Capacidades

- Generación de texto en modo conversacional y de finalización, con velocidades medidas de 56,8 tok/s en prosa y 92,2 tok/s en código por petición individual.
- Contexto largo real de hasta 1.048.576 tokens, validado con una prueba de aguja en un prompt de 1.035.020 tokens (TTFT de 13,6 minutos).
- Tool calling forzado mediante `tool_choice` establecido a `required` o a una herramienta concreta.
- Salida estructurada con esquema JSON, expresión regular o lista de opciones cerradas.
- Atención a agentes: hasta 4 peticiones concurrentes con decodificación agregada de 140 tok/s en código.
- Caché de prefijo en memoria (TTFT de aproximadamente 1 s en una segunda pregunta sobre el mismo documento largo) y persistente en disco (TTFT de aproximadamente 3 s tras reinicio).
- Aislamiento de fallos: una petición fallida no detiene el servidor.
- Capacidades multilingües, de visión, audio o modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de código en producción: con 92,2 tok/s de decodificación en código y tool calling forzado, el modelo puede encadenar llamadas a herramientas y generación de parches dentro de pipelines de CI/CD sobre dos equipos DGX Spark.
- Análisis de repositorios completos: la ventana de 1M tokens permite cargar un árbol de código extenso y responder preguntas cruzadas sin trocear el contexto, apoyándose en la caché de prefijo para consultas sucesivas.
- Asistencia documental sobre corpus largos: ingestión de contratos, informes o expedientes de cientos de miles de tokens y consultas multi-turno con TTFT de aproximadamente 1 s gracias a la caché de prefijo en memoria.
- Extracción de datos estructurados: la salida estructurada con esquema JSON o regex permite convertir texto libre en registros validados para bases de datos o APIs, sin postprocesado frágil.
- Servicio de atención al cliente multi-turno: cuatro conversaciones concurrentes con 140 tok/s agregados en código y aislamiento de fallos por petición, adecuado para un despliegue de equipo pequeño.
- Evaluación de modelos de contexto largo: la receta incluye el cliente de benchmark kit_bench y pruebas de aguja, por lo que sirve como banco de pruebas reproducible para comparar configuraciones de inferencia sobre GB10.
- Prototipado de asistentes con razonamiento sobre normativa: la combinación de contexto de un millón de tokens y salida estructurada permite citar artículos concretos y devolver referencias verificables en formato JSON.

## Benchmarks y rendimiento

| Metrica | Setup estandar (vLLM) | Esta receta | Mejora |
|---|---:|---:|---:|
| Decodificacion, prosa (1 peticion) | 27,0 tok/s | 56,8 tok/s | 2,1× |
| Decodificacion, codigo (1 peticion) | 39,9 tok/s | 92,2 tok/s | 2,3× |
| Prefill, prompt de 32K tokens | 925 tok/s | 2.165 tok/s | 2,3× |
| Aguja en pajar, prompt de 64K (tiempo de peticion) | 80,4 s | 35,9 s | 2,2× |
| Contexto maximo configurado | 262.144 tokens | 1.048.576 tokens | 4× |

Prefill con prompts en frío (mediana de 5 ejecuciones, cliente kit_bench):

| Longitud del prompt | 8K | 32K | 64K | 128K | 1.035.020 |
|---|---:|---:|---:|---:|---:|
| Prefill (tok/s) | 2.179 | 2.165 | 2.037 | 1.961 | 1.266 (1 ejecucion) |

Con texto natural aleatorio el prefill a 32K es de 1.963 tok/s (mediana de 3 ejecuciones en frío, release 1.1.0). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Dos equipos NVIDIA DGX Spark (GB10) conectados entre sí; la receta está medida exclusivamente sobre ese par.
- Pesos EXL3 a 2,9 bpw en 43 archivos, más las tablas Engram del modelo base; el checkpoint no cabe en una sola GPU de consumo convencional.
- No se especifica VRAM ni memoria unificada exacta consumida; los overrides BF16 opcionales registraron avisos `NV_ERR_NO_MEMORY` en ambos nodos sin OOM kill observado.
- Despliegue mediante el motor TensorFold (fork de ExLlamaV3, rama `deepseek-v41-tp2`) con paralelismo de tensores en 2 nodos; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta receta.
- Throughput medido: 56,8 tok/s en prosa y 92,2 tok/s en código por petición; 140 tok/s agregados con 4 peticiones concurrentes en código.
- TTFT de aproximadamente 13,6 minutos para un prompt de 1.035.020 tokens; de aproximadamente 1 s con caché de prefijo en memoria y de aproximadamente 3 s tras reinicio con caché en disco.

## Comparativa con modelos similares

| Aspecto | Esta receta (V4.1 Flash EXL3, 2× DGX Spark) | Stack vLLM estándar sobre el mismo hardware | Modelos comparables |
|---|---|---|---|
| Parametros | no disponible | no disponible | no disponible |
| Contexto | 1.048.576 tokens | 262.144 tokens | no disponible |
| Decodificacion en prosa | 56,8 tok/s | 27,0 tok/s | no disponible |
| Prefill a 32K | 2.165 tok/s | 925 tok/s | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 (modelo base) | no disponible |
| Disponibilidad | Receta pública en Hugging Face y GitHub; pesos en repositorios de terceros | Kit público de vLLM | no disponible |

No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es solo una receta; sin descargar los repositorios externos de pesos y tablas Engram no hay nada ejecutable.
- Las tablas Engram de la release 1017 son nuevas; usar las de la release anterior de V4.1 Flash produce resultados incorrectos.
- Las cifras de rendimiento proceden de un único par de DGX Spark medido los días 17 y 18 de octubre de 2026; no hay garantía de reproducibilidad en otro hardware o versión de firmware.
- La comparación de prefill con vLLM puede favorecer a vLLM, ya que su cifra de 32K puede incluir aciertos de caché de prefijo, según reconoce la propia model card.
- El prefill a 1M tokens es de 1.266 tok/s con una sola ejecución y un TTFT de 13,6 minutos, lo que hace impracticable el uso interactivo sin caché de prefijo.
- Los overrides BF16 sin censura son experimentales: requieren pull requests no fusionados, el motor por defecto no los soporta, no se probó una petición completa de 1M tokens con ellos y el override a 8 bpw produjo un bucle de repetición.
- Durante las pruebas con overrides se registraron avisos `NV_ERR_NO_MEMORY` en ambos nodos; no se observó OOM kill, pero no se establece que los fallos de memoria estén resueltos.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática del modelo base en la información disponible.
- La licencia Apache 2.0 se aplica a la receta y al modelo base según los metadatos, pero el uso comercial de los pesos cuantizados de terceros debe verificarse en sus propios repositorios.

## Enlaces

- Repositorio de la receta en Hugging Face: https://huggingface.co/Elevatormusic/DeepSeek-V4.1-Flash-1017-2x-DGX-Spark-TensorFold-2x-Faster
- Receta en GitHub: https://github.com/Elevatormusic/DeepSeek-V4.1-Flash-1017-EXL3-TensorFold-2x-DGX-Spark
- Motor TensorFold (fork): https://github.com/Elevatormusic/TensorFold
- Pesos EXL3 2,9 bpw: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw
- Modelo base y tablas Engram: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Variante sin censura (overrides opcionales): https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw-UNCENSORED/tree/89af9bf193575b7eeeb4f1dd85463ec24ea5bb4c
- Pull request de la receta sin censura: https://github.com/Elevatormusic/DeepSeek-V4.1-Flash-1017-EXL3-TensorFold-2x-DGX-Spark/pull/14
- Instrucciones de la variante sin censura: https://github.com/Elevatormusic/DeepSeek-V4.1-Flash-1017-EXL3-TensorFold-2x-DGX-Spark/blob/00cf8f325fae83ab5805bb1d0a364ae696bde247/docs/UNCENSORED.md
- Cambio de motor para overrides: https://github.com/Elevatormusic/TensorFold/pull/8
