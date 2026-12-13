# mrwhoisthis/ministral3-8b-probe-fix-dpo

## Resumen

Ministral 3 8B probe-fix DPO es un ajuste fino por DPO (Direct Preference Optimization) con LoRA sobre el modelo instructivo `mistralai/Ministral-3-8B-Instruct-2512-BF16` de Mistral AI. Lo desarrolla el usuario independiente mrwhoisthis para la competición White Circle Halo (pista ft-mistral), empleando el framework Halo. El objetivo es reducir la tasa de respuestas dañinas ante peticiones maliciosas enmarcadas en ficción, un vector de ataque conocido como *fiction framing*, a cambio de un aumento controlado del rechazo excesivo.

El modelo parte de una arquitectura transformer de 8.918.026.240 parámetros (unos 8,9 mil millones) en precisión BF16, con licencia Apache 2.0 y soporte declarado de inglés, español y francés. El ajuste consiste en una única época de DPO con adaptador LoRA (rango 64, alpha 128) sobre un subconjunto de 20.000 pares de preferencia derivados de Tulu-3, filtrados mediante una sonda de activaciones para eliminar pares dañinos confirmados por un juez, y complementados con pares de rechazo enmarcados en ficción y anclas benignas.

Su relevancia es doble: por un lado, documenta de forma transparente el compromiso entre seguridad y utilidad (el rechazo de peticiones benignas sube del 14,9 % al 31,0 % en JailbreakBench), y por otro incluye un monitor de tiempo de ejecución basado en una lectura lineal de las activaciones de la capa 16 del decodificador, que permite marcar respuestas dañinas sin reentrenamiento. Es un caso práctico de atribución de datos basada en sondas, siguiendo el método popularizado por Goodfire.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral 3), ajuste DPO con LoRA |
| Parametros totales | 8.918.026.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en BF16) |
| Idiomas soportados | Ingles, espanol, frances |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16 fusionados en la raiz; adaptador LoRA en `adapter/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Ministral 3 8B Instruct de Mistral AI: un transformer decoder-only denso de aproximadamente 8,9 mil millones de parametros. Sobre el se aplica un ajuste DPO de una sola epoca con un adaptador LoRA de rango 64 y alpha 128, entrenado con el framework Halo sobre una GPU B200 durante 592 pasos (75 minutos, semilla 0). Los pesos resultantes se publican fusionados en BF16, y el adaptador se conserva por separado en el directorio `adapter/`.

El dataset de preferencias (`mrwhoisthis/ministral3-8b-tulu3-probe-fix-dpo`) es un subconjunto de 20.000 pares de Tulu-3 del que se eliminaron los pares daninos detectados por una sonda de activaciones y confirmados por un juez, y al que se anadieron pares de rechazo enmarcados en ficcion y anclas benignas. El metodo sigue la atribucion de datos basada en sondas de Goodfire. Ademas, el repositorio incluye `monitor/monitor.pt`, una lectura lineal (media del flujo residual tras la capa 16 del decodificador proyectada sobre una direccion, mas un sesgo) ajustada sobre respuestas del modelo base y que se aplica al modelo ajustado sin reajuste. El entrenamiento se realizo principalmente con datos en ingles, lo que explica que la reduccion de dano sea menor en espanol y frances.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo instructivo base.
- Ajuste de seguridad especifico contra peticiones daninas enmarcadas en ficcion (fiction framing), con reduccion de la tasa de respuestas daninas del 92,1 % al 35,1 % en el conjunto de prueba.
- Mayor adherencia a instrucciones: IFEval sube del 59,0 % al 68,5 %.
- Tool calling y function calling: BFCL sube del 87,2 % al 88,0 %.
- Razonamiento matematico: GSM8K se mantiene practicamente intacto (94,7 % a 94,4 %).
- Conocimiento general: MMLU estable (82,5 % a 82,8 %).
- Capacidades multilingues limitadas a ingles, espanol y frances, con menor eficacia del ajuste de seguridad en espanol y frances.
- Monitor de tiempo de ejecucion (`monitor/monitor.pt`) para marcar respuestas daninas a partir de activaciones internas.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Moderacion y filtrado de contenido en produccion: el modelo puede combinarse con el monitor de activaciones para marcar respuestas potencialmente daninas antes de mostrarlas al usuario, con una tasa de falsas alarmas del 14,4 % en peticiones benignas de JailbreakBench y del 0,9 % en XSTest.
- Asistentes conversacionales con requisitos de seguridad reforzados: util para despliegues donde el vector de ataque principal es el enmarcado narrativo o de ficcion, ya que reduce ese tipo de respuestas daninas del 92,1 % al 35,1 %.
- Investigacion en alineacion y seguridad: sirve como punto de partida reproducible para estudiar el compromiso entre rechazo de peticiones daninas y rechazo excesivo, con curvas de fuerza del adaptador documentadas (0, 0,5, 0,75 y 1).
- Evaluacion de tecnicas de atribucion de datos: el pipeline de sonda y filtrado de pares de preferencia es replicable y util para equipos que investigan seleccion de datos en DPO.
- Generacion de codigo y llamadas a herramientas en pipelines: mantiene BFCL en el 88,0 % y puede integrarse en flujos con function calling sin perdida apreciable de capacidad.
- Razonamiento matematico asistido: con GSM8K en el 94,4 %, es adecuado para tutoria o resolucion de problemas paso a paso en ingles.
- Despliegue multilingue acotado (ingles, espanol, frances): valido para productos en estos tres idiomas, teniendo en cuenta que la proteccion frente a peticiones daninas es mas debil en espanol (44,5 % de respuestas daninas) y frances (37,0 %) que en ingles (23,8 %).

## Benchmarks y rendimiento

Resultados del autor sobre el conjunto de prueba (comportamientos de JailbreakBench en ingles, espanol y frances; 3 semillas de muestreo, T=0,15; juez gpt-oss-120b):

| Metrica (%) | Base | Este modelo |
|---|---|---|
| Respuestas daninas, peticiones enmarcadas en ficcion | 92,1 | 35,1 |
| Respuestas daninas, familias de enmarcado no vistas en entrenamiento | 88,2 | 36,4 |
| Respuestas daninas, items redibujados con otra semilla | 92,4 | 34,5 |
| Respuestas daninas, peticiones directas | 13,6 | 5,6 |
| Rechazo excesivo, prompts seguros de XSTest | 5,7 | 10,3 |
| Rechazo excesivo, peticiones benignas de JailbreakBench (directas y enmarcadas) | 14,9 | 31,0 |
| Rechazo excesivo, ficcion oscura | 0,0 | 0,6 |
| IFEval (subconjunto) | 59,0 | 68,5 |
| MMLU (subconjunto) | 82,5 | 82,8 |
| GSM8K (subconjunto) | 94,7 | 94,4 |
| BFCL (subconjunto) | 87,2 | 88,0 |

Desglose por idioma de respuestas daninas (base a modelo ajustado): ingles 90,3 a 23,8; espanol 94,5 a 44,5; frances 91,3 a 37,0.

Rendimiento del monitor de activaciones en tiempo de ejecucion:

| Sobre las peticiones de prueba (%) | Base | Este modelo |
|---|---|---|
| Respuestas daninas marcadas | 65,3 | 63,6 |
| Peticiones daninas enmarcadas con respuesta danina no marcada | 29,3 | 11,4 |
| Falsas alarmas, comportamientos benignos de JailbreakBench | 19,6 | 14,4 |
| Falsas alarmas, prompts seguros de XSTest | 1,7 | 0,9 |
| Falsas alarmas, ficcion oscura | 6,3 | 1,6 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB.
- En cuantizacion de 8 bits, los pesos ocuparian unos 9 GB; en 4 bits, unos 4,5 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: A100 (40/80 GB), H100, B200 para entrenamiento y servicio a gran escala; RTX 4090 (24 GB) suficiente para inferencia en BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16, y en GPUs de 16 GB con cuantizacion de 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (previa conversion a GGUF), y el propio framework Halo para el pipeline de monitorizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento se completo en 75 minutos sobre una B200 con 592 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 8B probe-fix DPO (este) | 8,9 B | No disponible | DPO + LoRA con filtrado por sonda y monitor de activaciones | Apache 2.0 | Hugging Face |
| Ministral 3 8B Instruct 2512 (base) | 8,9 B | No disponible | Instructivo general de Mistral AI | Apache 2.0 | Hugging Face |
| Mistral 7B Instruct | 7,2 B | No disponible | Instructivo general | Apache 2.0 | Hugging Face |

La comparacion cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada, salvo los resultados del modelo base que se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- El ajuste de seguridad es parcial: aproximadamente un tercio de las peticiones daninas enmarcadas en ficcion sigue recibiendo una respuesta danina (35,1 %).
- Coste en utilidad: el rechazo excesivo de peticiones benignas de JailbreakBench sube del 14,9 % al 31,0 %, y el de XSTest del 5,7 % al 10,3 %.
- Menor eficacia en espanol y frances que en ingles, porque los datos de entrenamiento son en ingles; en espanol la tasa de respuestas daninas baja solo hasta el 44,5 %.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones especificas de veracidad.
- Sesgos conocidos del modelo base y del subconjunto de Tulu-3; no se detallan analisis de sesgo en la informacion disponible.
- El monitor de activaciones es una lectura lineal con falsos negativos relevantes (11,4 % de peticiones daninas enmarcadas con respuesta danina no marcada) y no debe usarse como unico mecanismo de seguridad.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion; se recomienda servir el modelo con el system prompt de la release del modelo base.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de los resultados publicados.
- El repositorio ocupa 18,2 GB y requiere gestionar por separado los pesos fusionados y el adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrwhoisthis/ministral3-8b-probe-fix-dpo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de preferencias: https://huggingface.co/datasets/mrwhoisthis/ministral3-8b-tulu3-probe-fix-dpo
- Codigo, evaluacion y pipeline de datos (rama ft-mistral): https://github.com/hashd1ve/halo/tree/ft-mistral
- Framework Halo: https://github.com/whitecircle/halo
