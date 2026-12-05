# 96kevinli29/Qwen3-4B-SFT-Math-Multilingual

## Resumen

Qwen3-4B-SFT-Math-Multilingual es un ajuste fino supervisado (SFT) de Qwen3-4B, el modelo denso de 4.000 millones de parametros de Alibaba Qwen, especializado en razonamiento matematico multilingue. Lo publica el usuario 96kevinli29 y aborda un problema concreto del modelo base: Qwen3-4B resuelve problemas planteados en espanol, frances o arabe, pero redacta su cadena de razonamiento en ingles. Este ajuste fuerza que el razonamiento visible se produzca en el idioma de la pregunta, elevando la proporcion de respuestas no inglesas con razonamiento en el idioma solicitado del 39,8 % al 99,4 %.

El entrenamiento parte de 43.218 soluciones matematicas de cadena de pensamiento larga en seis idiomas (ingles, chino, espanol, frances, arabe y ruso), derivadas de OpenR1-Math-220k y traducidas al conjunto multilingue OpenR1-Math-Multilingual-43k. Se trata de un ajuste de parametros completos sobre el checkpoint de la epoca 2, con licencia Apache 2.0 y pesos en safetensors.

Es relevante porque demuestra que un modelo de 4B puede alinear el idioma del razonamiento con el de la consulta sin perder demasiada precision aritmetica, y porque se publica como punto de partida para RL posterior: sus variantes RL-Mul y RL-Sum corrigen el principal defecto de este checkpoint, los bucles de repeticion. No obstante, el propio autor lo describe como un warm start, no como un modelo de produccion autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (base Qwen3-4B) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B; el autor evalua con presupuesto de 24.576 tokens de generacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | en, zh, es, fr, ar, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only causal denso, heredado integramente de Qwen3-4B; el ajuste no modifica la arquitectura, solo los pesos. El entrenamiento consiste en un SFT de parametros completos sobre OpenR1-Math-Multilingual-43k, un conjunto de 43.218 soluciones matematicas con cadena de pensamiento larga en seis idiomas, construido a partir de open-r1/OpenR1-Math-220k. El checkpoint publicado corresponde a la epoca 2.

La innovacion tecnica no esta en la arquitectura sino en el objetivo de alineacion linguistica: se ensena al modelo a producir el razonamiento visible en el idioma de la instruccion, no solo la respuesta final. La evaluacion del autor define una metrica compuesta, J = C ∧ L ∧ T (respuesta correcta, razonamiento en el idioma solicitado y terminacion limpia), que penaliza explicitamente los bucles de repeticion y las respuestas truncadas. No se menciona en la informacion disponible el uso de RLHF, DPO ni decodificacion especulativa en este checkpoint.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Qwen3 (apply_chat_template).
- Razonamiento matematico de competicion con cadena de pensamiento larga (respuestas medianas de 5.369 a 9.103 tokens segun idioma).
- Razonamiento multilingue alineado: el 99,4 % de las respuestas no inglesas razonan en el idioma solicitado.
- Generacion en seis idiomas: ingles, chino, espanol, frances, arabe y ruso.
- Respuesta a instrucciones explicitas de idioma del tipo "razonando enteramente en frances".
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso mas alla de la cadena de pensamiento: no disponibles en la informacion proporcionada.
- Vision y audio: no soportados (modelo de texto).

## Casos de uso

- Tutoria matematica en espanol: el modelo puede resolver problemas de algebra y calculo explicando cada paso en castellano, lo que lo hace apto para plataformas educativas hispanohablantes donde el razonamiento en ingles resultaria inutil para el alumno.
- Evaluacion comparativa de razonamiento multilingue: sirve como referencia SFT en experimentos que miden si un modelo razona en el idioma de la consulta, gracias a su metrica J documentada y a su conjunto de evaluacion publico.
- Generacion de soluciones paso a paso para bancos de problemas: con 43.218 ejemplos de entrenamiento en seis idiomas, puede producir explicaciones largas y estructuradas para ingestas en bases de conocimiento matematicas.
- Punto de partida para RL: el autor lo posiciona explicitamente como warm start para entrenamiento por refuerzo; equipos que quieran construir un modelo matematico multilingue pueden partir de aqui en lugar de Qwen3-4B.
- Procesamiento de consultas en arabe y ruso: cubre idiomas poco representados en modelos occidentales, con razonamiento en el idioma original y una tasa de respuesta correcta del 56,1 % y 63,9 % respectivamente en el conjunto de evaluacion.
- Prototipado en hardware de consumo: con 4.400 millones de parametros y pesos safetensors de 8,8 GB, es viable en una unica GPU consumer para experimentacion e investigacion.
- Filtrado y anotacion de corpus matematicos: puede generar cadenas de pensamiento multilingues que luego se revisen o se usen como datos sinteticos, siempre con supervision humana por la tasa de no terminacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). Evaluacion sobre 70 problemas de competicion (30 AIME-2026 + 40 AMC-2023) por idioma, 16 muestras a temperatura 0,7 y presupuesto de 24.576 tokens; media sobre chino, espanol, frances, arabe y ruso.

| Metrica (media no inglesa) | Qwen3-4B publicado | Este SFT | RL additive | RL gated |
|---|---|---|---|---|
| Respuesta correcta | 76,2 % | 61,4 % | 60,1 % | 61,7 % |
| Razonamiento en el idioma solicitado | 39,8 % | 99,4 % | 99,6 % | 99,7 % |
| No termina (bucle o truncamiento) | 4,7 % | 21,1 % | 1,2 % | 1,8 % |
| Entregada J@1 | 28,6 % | 60,2 % | 59,8 % | 61,4 % |
| Entregada J@16 (mejor de 16) | 35,7 % | 84,6 % | 83,1 % | 83,7 % |
| Respuesta mediana (tokens) | 5.824 | 7.673 | 4.072 | 4.463 |

Desglose por idioma de este checkpoint:

| Idioma | Correcto | En idioma | No termina | J@1 | J@16 | Tokens medianos |
|---|---|---|---|---|---|---|
| Ingles | 71,8 % | 100,0 % | 3,2 % | 71,7 % | 94,3 % | 5.369 |
| Chino | 57,5 % | 99,9 % | 20,8 % | 57,3 % | 85,7 % | 5.946 |
| Espanol | 64,8 % | 99,6 % | 12,3 % | 64,6 % | 87,1 % | 7.044 |
| Frances | 64,9 % | 99,0 % | 12,9 % | 64,6 % | 87,1 % | 7.512 |
| Arabe | 56,1 % | 98,4 % | 31,7 % | 53,6 % | 80,0 % | 9.103 |
| Ruso | 63,9 % | 99,9 % | 27,5 % | 61,2 % | 82,9 % | 8.760 |

Otros conjuntos (J entregada, media no inglesa):

| Conjunto | Qwen3-4B publicado | Este SFT | RL additive | RL gated |
|---|---|---|---|---|
| PolyMath (444 problemas) | 16,8 % | 34,1 % | 35,4 % | 36,8 % |
| MMLU-ProX-Lite (588 preguntas) | 24,0 % | 49,0 % | 56,2 % | 55,5 % |

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 8,8 GB solo para pesos, mas cache KV; en la practica, entre 12 y 16 GB para inferencia con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5-6 GB; en 4 bits, alrededor de 3-4 GB (no se publican cuantizaciones oficiales, habria que generarlas).
- GPU recomendadas: A100 40/80 GB o H100 para lotes grandes y contexto de 24K tokens; L40S o RTX A6000 para servicio con vLLM.
- GPU consumer: cabe en RTX 4090 (24 GB), RTX 3090 (24 GB) y, con cuantizacion, en RTX 4060 Ti 16 GB o incluso 8 GB en 4 bits.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag endpoints_compatible), vLLM; llama.cpp y Ollama requeririan convertir los pesos a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. La generacion mediana de 5.000 a 9.000 tokens por respuesta implica latencias altas en decodificacion autoregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento en idioma | J@1 (media no inglesa) | Licencia |
|---|---|---|---|---|---|
| Qwen3-4B-SFT-Math-Multilingual (este) | 4,4 B | no disponible | 99,4 % | 60,2 % | Apache 2.0 |
| Qwen3-4B (base publicado) | 4,4 B | no disponible | 39,8 % | 28,6 % | Apache 2.0 |
| Qwen3-4B-Multilingual-Reasoning-RL-Mul | 4,4 B | no disponible | 99,6 % | 59,8 % | no disponible |
| Qwen3-4B-Multilingual-Reasoning-RL-Sum | 4,4 B | no disponible | 99,7 % | 61,4 % | no disponible |

Las variantes RL del mismo autor son la comparacion mas directa: reducen la tasa de no terminacion del 21,1 % al 1,2-1,8 % y acortan la respuesta mediana de 7.673 a 4.072-4.463 tokens, a costa de una precision aritmetica practicamente identica. El modelo base gana en precision bruta (76,2 % frente a 61,4 %) pero falla en el criterio de idioma, que es el objetivo de este ajuste.

## Limitaciones y advertencias

- Bucles de repeticion: el 21,1 % de las respuestas no inglesas no terminan, con un maximo del 31,7 % en arabe; el autor recomienda usar las variantes RL para produccion.
- Perdida de precision aritmetica: la respuesta correcta cae del 76,2 % del modelo base al 61,4 % en la media no inglesa, un intercambio deliberado por coherencia linguistica.
- Respuestas muy largas: mediana de 7.673 tokens, lo que encarece la inferencia y aumenta la latencia.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo matematico, puede producir pasos plausibles pero incorrectos.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los del corpus OpenR1 y de Qwen3-4B.
- Cobertura limitada a seis idiomas; no se declara soporte para portugues, italiano, aleman ni otras lenguas.
- Benchmarks no verificados de forma independiente: los resultados son declarados por el autor y la metrica J es propia, lo que dificulta la comparacion directa con otras publicaciones.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene revisar las condiciones del modelo base Qwen3-4B y de los datos de entrenamiento derivados de OpenR1-Math-220k.
- No es un modelo de proposito general: no hay evidencia de tool calling ni de capacidades de agente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math-Multilingual
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/96kevinli29/OpenR1-Math-Multilingual-43k
- Dataset original: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluacion: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Variante RL-Mul: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Mul
- Variante RL-Sum: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Sum
- Paper (arXiv 2609.37104): https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
