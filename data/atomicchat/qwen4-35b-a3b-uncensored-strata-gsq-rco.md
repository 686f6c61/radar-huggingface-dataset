# AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO

## Resumen

AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO es un build cuantizado en formato Strata (formato propietario de Atomic Chat, distinto de GGUF) de un modelo Qwen4 de 35B de parametros totales con arquitectura de mezcla de expertos (MoE) y 3B de parametros activos, en una variante "uncensored" (sin ajuste de rechazo) etiquetada como v6. Lo publica AtomicChat, que actua como cuantizador del modelo base AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF. La ficha corresponde a la build "GSQ-RCO" para el runtime Strata, con 24 variantes S8_K que incorporan un Repair LoRA embebido, de modo que solo hace falta un archivo principal, una tabla PLE compartida y el tokenizador.

El modelo resuelve el problema de ejecutar un MoE de 35B en hardware de gama alta con cuantizacion agresiva (desde IQ1_S hasta Q4_K_M) manteniendo alta fidelidad respecto al original: en la comparacion publicada sobre 42.987 tokens de validacion, las builds IQ2_XS alcanzan un 93,00% de acuerdo top-1 con una KL media de 0,03774. Es relevante ahora porque el ecosistema de cuantizacion se esta diversificando mas alla de GGUF (Strata, Basalt para Blackwell) y porque el autor publica datos de evaluacion por benchmark y de fidelidad de cuantizacion, algo poco habitual en builds derivadas.

La informacion disponible no incluye la model card del modelo Qwen4 original, por lo que los datos de arquitectura interna, datos de entrenamiento, contexto nativo o idiomas soportados no estan confirmados en esta ficha y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), segun tags del repositorio; detalles internos no disponibles |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible de forma nativa; las evaluaciones se ejecutaron con 8.192 tokens de contexto |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M (cada uno en variante GSQ y RCO) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Strata (.strata), con tabla PLE compartida en GGUF (Qwen4-35B-A3B-PLE-Q4.gguf) y tokenizador aparte |
| Tamano del repositorio | 877,1 GB |
| Modelo base | AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF |
| Descargas / likes | 32.523 descargas, 116 likes |
| Fecha de creacion / actualizacion | 11-12-2026 / 14-12-2026 |

## Arquitectura y entrenamiento

El modelo es un MoE de 35B parametros totales con 3B activos, segun la nomenclatura del repositorio. La model card no describe la arquitectura interna (numero de capas, numero de expertos, mecanismo de atencion ni si emplea atencion lineal o hibrida), ni los datos de entrenamiento del modelo Qwen4 subyacente: numero de tokens, composicion del dataset, uso de RLHF o DPO. Todo ello se marca como no disponible.

Lo que si documenta el autor es el proceso de cuantizacion y ajuste propio. La build v6 para Strata incluye un "Repair LoRA" embebido en cada uno de los 24 archivos S8_K, de modo que no se necesita adaptador externo. Se ofrecen dos familias de cuantizacion, GSQ y RCO, que en las mediciones publicadas producen resultados muy proximos entre si (por ejemplo, IQ2_XS-GSQ con 93,00% de acuerdo top-1 frente a IQ2_XS-RCO con 92,94%). La evaluacion de fidelidad se hizo sobre 42.987 tokens de validacion con una build instrumentada, comparando la prediccion del GGUF fusionado con la de Strata. Las pruebas de tarea se ejecutaron en Strata 0.2.29 (Control 0.1.78, motor CUDA 0.1.79) sobre una H100 SXM de 80 GB, con MTP desactivado, esfuerzo de razonamiento alto, temperatura 0,7, top-k 20, top-p 0,9 y semilla 42. El autor advierte explicitamente que esta ejecucion mide precision de tarea y no puede establecer un cambio de calidad derivado de la conversion a GGUF.

## Capacidades

- Generacion de texto en modo conversacional y de razonamiento, con "esfuerzo de razonamiento alto" configurable en Strata (la model card menciona etiquetas think en el contexto de razonamiento, sin detallar su formato).
- Razonamiento matematico y de sentido comun: las evaluaciones publicadas cubren MATH-500 y BBH con resultados altos (96/100 y 58/60 en Q5_K_M-RCO).
- Conocimiento general y multidisciplinar: evaluado con MMLU-Pro (115/140 en Q5_K_M-RCO).
- Capacidad de seguir instrucciones y responder en un unico turno con ventana de 8.192 tokens en las pruebas del autor.
- Variante "uncensored": el ajuste elimina o reduce los mecanismos de rechazo del modelo base, lo que amplia el rango de peticiones que atiende, con las implicaciones de seguridad que se detallan mas abajo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Vision, audio u otras modalidades: no disponible; el pipeline declarado es text-generation.

## Casos de uso

- Evaluacion de cuantizaciones agresivas en produccion: el repositorio publica acuerdo top-1 y KL media para cada nivel de cuantizacion, por lo que un equipo puede elegir el punto de equilibrio entre tamano en disco (desde 36,02 GB en IQ1_S) y fidelidad (93,00% en IQ2_XS) usando datos medidos en lugar de estimaciones.
- Despliegue de un MoE de 35B en una unica GPU de centro de datos: con 3B parametros activos y cuantizacion Q4_K_M o Q5_K_M, el modelo cabe en una H100 de 80 GB con contexto de 8.192 tokens, como demuestra la propia evaluacion del autor en una H100 SXM.
- Razonamiento matematico asistido en entornos tecnicos: con 96/100 en MATH-500 en la build Q5_K_M-RCO, es adecuado para resolver problemas de calculo, algebra y demostraciones en herramientas internas de ingenieria o educacion, siempre con verificacion humana.
- Generacion de explicaciones y respuestas sobre conocimiento general: los 115/140 en MMLU-Pro lo sitúan como base para asistentes de consulta documental o de apoyo a soporte tecnico en dominios de conocimiento amplio, con contexto de 8.192 tokens por peticion.
- Investigacion sobre alineacion y seguridad: al ser una variante uncensored con licencia Apache 2.0 y pesos abiertos, sirve para estudiar el efecto del ajuste de rechazo en el comportamiento del modelo, comparando respuestas frente a la version alineada.
- Pruebas de conformidad de runtimes de inferencia: el autor documenta que Atomic Chat Desktop 2.6.11 en Linux rechazo el layout de archivos durante una carga IQ3_S-GSQ, por lo que estos archivos son utiles para validar la compatibilidad de motores Strata y detectar regresiones de carga.
- Pipelines de texto por lotes sin requisitos de baja latencia: al ejecutarse con una peticion a la vez y MTP desactivado en las pruebas publicadas, encaja en procesos de generacion masiva (resumenes, clasificacion, extraccion) donde prima el rendimiento por token sobre la latencia interactiva.

## Benchmarks y rendimiento

Resultados de tarea publicados por el autor sobre 300 preguntas, con Strata 0.2.29 en una H100 SXM de 80 GB, contexto de 8.192 tokens, MTP desactivado, esfuerzo de razonamiento alto, temperatura 0,7, top-k 20, top-p 0,9, semilla 42. Las respuestas ausentes o no parseables cuentan como incorrectas.

| Build v6 con Repair | MMLU-Pro | MATH-500 | BBH | Total | Limite de 2.048 tokens alcanzado |
|---|---:|---:|---:|---:|---:|
| Q5_K_M-RCO | 115/140 | 96/100 | 58/60 | 269/300 (89,7%) | 3 |
| Q5_K_M-GSQ | 114/140 | 95/100 | 58/60 | 267/300 (89,0%) | 4 |

Fidelidad de cuantizacion frente a Strata, medida sobre 42.987 tokens de validacion (mayor acuerdo y menor KL indican mejor reproduccion):

| Cuantizacion de origen | Tamano | Acuerdo top-1 | KL media |
|---|---:|---:|---:|
| IQ1_S-GSQ | 36,02 GB | 86,07% | 0,11498 |
| IQ1_S-RCO | 36,02 GB | 86,06% | 0,11501 |
| IQ2_XXS-GSQ | 36,02 GB | 92,03% | 0,04470 |
| IQ2_XXS-RCO | 36,02 GB | 92,02% | 0,04470 |
| IQ2_XS-GSQ | 36,02 GB | 93,00% | 0,03774 |
| IQ2_XS-RCO | 36,02 GB | 92,94% | 0,03774 |
| IQ2_S-GSQ | 36,02 GB | 92,19% | 0,04444 |
| IQ2_S-RCO | 36,02 GB | 92,23% | 0,04439 |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni benchmarks comparativos frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Los tamanos de archivo publicados para las builds IQ1_S, IQ2_XXS, IQ2_XS y Q2_K_XL son de 36,02 GB cada uno, por lo que el peso en memoria parte de esa cifra mas la tabla PLE compartida, el tokenizador y la cache KV para 8.192 tokens de contexto.
- GPU recomendadas: NVIDIA H100 SXM de 80 GB (usada por el autor para las pruebas de tarea) y H100 PCIe para las pruebas de carga de IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS y Q4_K_M.
- GPU de consumo: no disponible; no hay datos de ejecucion en RTX 4090, 3090 ni similares, y los tamanos de archivo publicados (36,02 GB) superan la VRAM de las tarjetas de consumo mas comunes.
- Opciones de despliegue: Strata 0.2.29 (Control 0.1.78, motor CUDA 0.1.79) es el runtime documentado. Para llama.cpp se indica usar los GGUF GSQ-RCO con un Repair LoRA separado. Para GPUs Blackwell se remite a las builds Basalt. Atomic Chat Desktop 2.6.11 en Linux rechazo el layout durante una carga IQ3_S-GSQ.
- Latencia y throughput: no disponibles. Las pruebas se hicieron con una peticion a la vez y MTP desactivado, sin reportar tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos competidores en la informacion proporcionada, por lo que la comparativa cuantitativa se limita a las alternativas del propio autor.

| Alternativa | Relacion | Formato | Datos disponibles |
|---|---|---|---|
| AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF | Modelo base cuantizado del que deriva esta ficha | GGUF | Requiere Repair LoRA separado para llama.cpp |
| AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt | Builds para GPUs Blackwell | Basalt | Sin datos de benchmarks en la informacion disponible |
| Builds Strata v6 GSQ frente a RCO | Variantes de cuantizacion del mismo modelo | Strata | Q5_K_M-RCO 269/300 frente a Q5_K_M-GSQ 267/300 en la misma bateria de 300 preguntas |

No se han identificado en la informacion disponible modelos externos comparables de 35B MoE con 3B activos y variante uncensored.

## Limitaciones y advertencias

- El modelo es una variante "uncensored": el ajuste reduce los mecanismos de rechazo, por lo que puede producir contenido que el modelo base bloquearia. Requiere filtros y politicas de uso propios si se despliega de cara al publico.
- Riesgo de alucinacion: no hay evaluacion publicada de tasas de alucinacion ni de calibracion; los resultados de MMLU-Pro (115/140) y MATH-500 (96/100) no informan sobre fiabilidad factual en dominios abiertos.
- Ventana de contexto: las evaluaciones se limitaron a 8.192 tokens; la longitud de contexto nativa del modelo Qwen4 subyacente no esta disponible.
- Idiomas: el repositorio no declara idiomas soportados, por lo que no hay garantia de cobertura multilingue.
- Fidelidad de cuantizacion: las builds IQ1_S caen al 86,07% de acuerdo top-1 con KL media de 0,11498, muy por debajo de IQ2_XS (93,00% y 0,03774); usar IQ1_S en produccion implica una degradacion medible.
- El autor advierte que la ejecucion de tarea mide precision y no puede establecer un cambio de calidad derivado de la conversion a GGUF.
- Compatibilidad de runtime: Atomic Chat Desktop 2.6.11 en Linux rechazo el layout de archivos en una carga IQ3_S-GSQ; hay que validar el motor antes de desplegar.
- Requisito de multiples archivos: cada build necesita el archivo principal, la tabla PLE compartida (Qwen4-35B-A3B-PLE-Q4.gguf) y el directorio tokenizer; no es un unico archivo autocontenido.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los pesos derivados pueden estar sujetos a terminos adicionales del autor original de Qwen4 que no se detallan en la informacion disponible.
- Los recuentos de parametros (35B totales, 3B activos) proceden del nombre del modelo y estan marcados como no verificados por Hugging Face; no deben usarse para calcular VRAM sin medir.
- Las fechas del repositorio (creacion 11-12-2026, actualizacion 14-12-2026) y el estado v6 indican una publicacion reciente; no hay historial de estabilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
- Modelo base GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Builds Basalt para Blackwell: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Sitio de Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- Repositorio GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Perfil en X: https://x.com/atomic_chat_hq
- Tabla PLE compartida: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO/resolve/main/Qwen4-35B-A3B-PLE-Q4.gguf
- Directorio del tokenizador: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO/tree/main/tokenizer
