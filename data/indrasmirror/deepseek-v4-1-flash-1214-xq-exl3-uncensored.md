# IndrasMirror/DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored es una cuantización comunitaria de precisión mixta del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario IndrasMirror. El modelo base es un MoE (mixture of experts) desarrollado por DeepSeek; esta versión lo reempaqueta en 126 GiB combinando expertos en formato EXL3 (trellis de exllamav3, tipo 254), expertos XQ ternarios y de 2/3 bits, y el resto en MXFP4 nativo, más una LoRA de "uncensoring" aplicada encima.

La relevancia de esta ficha está en que permite ejecutar un MoE de gran tamaño en hardware de consumo: el autor reporta ejecución en una RTX 4090 con una RTX 3060 como GPU auxiliar mediante su motor propio Xolotl, con una versión GGUF alternativa para equipos sin RTX 40/50. La asignación de bits por experto se hizo midiendo sensibilidad al daño de cuantización (Kintsugi), no con un reparto uniforme.

No es un GGUF estándar de llama.cpp/Ollama/LM Studio: la mayoría de expertos enrutados son tensores EXL3 en un archivo sidecar y requieren Xolotl. Los datos de parámetros totales, contexto e idiomas del modelo base no se detallan en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atención y experto compartido; cuantización trellis EXL3 + XQ |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (trellis, tipo 254, codebook mixto con `mul1`), XQ ternario/2 bits/3 bits, MXFP4 nativo, densa en Q8_0 (servida re-cuantizada a q6_K con `STRATA_DENSE_REQUANT=q6_K`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.xolotl` (155 GB, un archivo), GGUF en `DeepSeek-V4.1-Flash-1214-XQ-EXL3-GGUF/`, sidecar EXL3 `V41-XQ-EXL3-1214.exl3/` |

## Arquitectura y entrenamiento

El modelo base es un DeepSeek V4.1 Flash, checkpoint de diciembre de 2026, de arquitectura MoE. Esta versión cuantizada conserva 12.861 expertos enrutados en EXL3 (formato trellis de exllamav3, con profundidad de codebook variable por experto y codebook `mul1`), 1.512 expertos en XQ (ternario, 2 bits o 3 bits, ajustados con estilo GPTQ sobre la calibración de 1214, no round-to-nearest) y el resto en MXFP4 nativo. La parte densa se distribuye en Q8_0 y se re-cuantiza a q6_K al cargar.

La asignación de precisión no es uniforme: se hizo por daño medido (sensibilidad de gradiente sobre el padre 1214), y el autor reporta que el reparto mixto quedó un 23 % por debajo en error modelado frente a un mapa solo-EXL3 a 125 GiB. El 20 de diciembre de 2026 se rehizo la asignación con Kintsugi, midiendo la pérdida por bandas de 5 capas y re-codificando 5.087 expertos (4.370 nuevas codificaciones EXL3); sobre el conjunto api1214 (238 casos) el NLL pasó de 0,7227 a 0,7145 y top-1 de 0,8100 a 0,8118, con las capas 5-14 como más sensibles. Se mantienen Engram, MTP/visión, rank y la LoRA de uncensoring. Se indica también que 1214 es una actualización real sobre 1017: todos los expertos enrutados comparados cambiaron, por lo que calibración, sensibilidad, sonda y asignación se rehicieron para 1214.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento ("thinking") visible en los ejemplos de matemáticas y agentes.
- Capacidad de visión mencionada (se mantiene MTP/visión en la cuantización).
- Ejecución de tareas de agente multi-paso (el autor evalúa con "Gauntlet v3-small", seis tareas de agente).
- Matemáticas: 40 problemas de matemáticas y AIME 2025 (problemas 1-30) reportados en la tabla de Focus.
- Direccionalidad de estilo de razonamiento mediante "Focus" (`XOLOTL_STEER=focus/ds41-1214-focus-v2.str`), que acorta las trazas de pensamiento sin modificar pesos; también acepta `"focus": 0` / `1` por petición.
- Variante "uncensored" mediante LoRA respecto al padre.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Inferencia local de un MoE grande en un PC de gama alta: con una RTX 4090 (o 5090) como GPU principal y una RTX 30/40 (por ejemplo 3060 o 3090) como auxiliar, el `.xolotl` de 155 GB permite ejecutar el modelo sin clúster; encaja en escenarios de investigación con presupuesto de VRAM limitado.
- Trabajo de agentes multi-paso: el autor mide seis tareas de agente con puntuación 5,42 (Focus v2) frente a 4,50 de la API de DeepSeek, con 28.000 tokens frente a 62.500; adecuado para pipelines de agente donde el coste por token de pensamiento importa.
- Resolución de matemáticas de competición: 40 problemas y AIME 2025 evaluados; para problemas difíciles o formato estricto el autor recomienda Focus desactivado o `"focus": 0`.
- Ajuste del coste de razonamiento en producción: Focus v2 corta los tokens a un tercio respecto a Off y un 24 % respecto a v1 Strong con puntuación superior, lo que reduce latencia y facturación de inferencia (593 s de media frente a 767 s de v1 Strong en el mismo build).
- Evaluación comparativa de cuantizaciones: la tabla de NLL y top-1 sobre api1214 y la reasignación Kintsugi sirven para reproducir estudios de sensibilidad a la cuantización por capa/expertos en MoE.
- Experimentación con variantes "uncensored": uso de investigación para comparar comportamiento del modelo con y sin la LoRA de uncensoring.
- Integración en un servidor de inferencia propio basado en Xolotl (API HTTP con parámetro `focus`), no en vLLM ni llama.cpp, para despliegues controlados por el equipo.

## Benchmarks y rendimiento

Datos publicados por el autor (no de terceros):

| Conjunto | Off | v1 Medium | v1 Strong | v2 | API DeepSeek |
|---|---:|---:|---:|---:|---:|
| Seis tareas de agente (Gauntlet v3-small), puntuación | 4,83 | 4,73 | 4,83 | 5,42 | 4,50 |
| Tareas de agente, tokens | 84,9K | 50,1K | 37,0K | 28,0K | 62,5K |
| Tareas de agente, tiempo (split 25 Dic / 27 Dic) | 1.251 s / — | 729 s / — | 554 s / 767 s | — / 593 s | — |
| 40 problemas de matemáticas, tokens frente a la API | 1,37 | 1,11 | 0,98 | no ejecutado | 1 |
| 40 problemas de matemáticas, aciertos | 39,5 | 40 | 39 | no ejecutado | 40 |
| AIME 2025, problemas 1-15, aciertos | 15 | 14 | 13 | no ejecutado | 15 |
| AIME 2025, problemas 16-30, aciertos | 13 | 15 | 15 | no ejecutado | 15 |

Notas del autor: las tareas de agente son media de tres ejecuciones a temperatura 1, salvo la API y v1 Strong en el split del 27; AIME es una sola ejecución, por lo que differencias de 1-2 problemas pueden ser azar. AIME 2025 no se ha ejecutado sobre v2. Sobre 60 problemas de matemáticas no vistos (greedy, esfuerzo alto), v2 usó 0,838x tokens de un empuje simple de fin-de-pensamiento (58/60 frente a 57/60 correctos) y 0,815x de un control de momentos aleatorios (58 frente a 56).

Cuantización (conjunto api1214, 238 casos): NLL 0,7227 → 0,7145 y top-1 0,8100 → 0,8118 tras Kintsugi. No hay MMLU, HumanEval ni GSM8K publicados.

## Requisitos de hardware

- VRAM: el `.xolotl` principal ocupa 155 GB en un archivo; el GGUF y el sidecar EXL3 suman 126 GiB.
- Ejecución con RTX 40/50 como tarjeta principal; se puede usar una segunda tarjeta auxiliar (cualquier RTX 30 o 40, por ejemplo 3060 o 3090) para alojar parte del modelo. La medición del autor es 4090 + 3060; existe medición comunitaria en RTX 5090 (enlace en la model card).
- Equipos sin RTX 40/50: usar el GGUF en `DeepSeek-V4.1-Flash-1214-XQ-EXL3-GGUF/`, también ejecutable en RTX 40 pero más lento.
- Despliegue: exclusivamente mediante el motor Xolotl (con `XOLOTL_STEER` para Focus y `STRATA_DENSE_REQUANT=q6_K` como configuración normal). No es compatible con llama.cpp, Ollama, LM Studio, vLLM ni TGI según la propia model card.
- Latencia/throughput: en tareas de agente (25 Dic), 1.251 s con Focus Off, 767 s con v1 Strong y 593 s con v2 en el split del 27 Dic, como referencia de tiempo total por tarea, no de tokens/s.
- El tamaño de los pesos no se infiere del conteo de parámetros; el recuento no está verificado.

## Comparativa con modelos similares

| Modelo | Naturaleza | Cuantización | Requisitos | Licencia |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | Modelo original `deepseek-ai/DeepSeek-V4.1-Flash-1214` | Pesos nativos de DeepSeek | Infraestructura de servidor (no disponible el detalle) | no disponible |
| DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored (esta ficha) | Cuantización comunitaria mixta EXL3/XQ/MXFP4 + LoRA uncensored | EXL3主题党, XQ, MXFP4, densa Q8_0→q6_K | 155 GB `.xolotl` o 126 GiB GGUF + sidecar; Xolotl; 4090 + 3060 | MIT |
| DeepSeek-V4.1-Flash-1214 versiones GGUF estándar de terceros | Variantes GGUF de llama.cpp | GGUF (habitual en este formato) | llama.cpp/Ollama/LM Studio | Depende del publicador |

No hay datos de benchmarks de modelos comparables en la información proporcionada, por lo que no se puede hacer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Compatibilidad restringida: no funciona en llama.cpp, Ollama ni LM Studio; requiere Xolotl y, en la variante GGUF, también sidecar EXL3.
- El modelo piensa más que la API de DeepSeek (1,32 a 1,43 veces los tokens en 40 problemas de matemáticas); Focus está desactivado por defecto porque cambia las respuestas.
- Historicidad de los archivos: el GGUF y el sidecar EXL3 se actualizaron el 20 de diciembre de 2026 en el mismo nombre; quien descargó antes debe volver a bajar y ejecutar `reassemble.sh`, verificando con `SHA256SUMS`.
- AIME 2025 no se ha evaluado con Focus v2; las evaluaciones de AIME son de una sola ejecución y con muestra parcial (30 problemas).
- La variante "uncensored" aplica una LoRA que elimina filtros de seguridad, con el riesgo asociado de salidas no filtradas; el usuario debe valorar el marco legal y de uso aceptable.
- La licencia MIT figurada en el repositorio no implica que el modelo base comparta la misma licencia; la licencia de DeepSeek-V4.1-Flash-1214 no está indicada en la información proporcionada.
- Riesgo de alucinación y sesgos: no disponible información específica.
- Idiomas soportados: no disponible.
- Los pesos se basan en cuantizaciones de precisión muy baja por experto (ternario, 2/3 bits), lo que introduce degradación medible frente al padre (NLL 0,7145 y top-1 0,8118 sobre api1214); no es equivalente a la versión en BF16/FP16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Documentación de Focus y DeepSeek-V4.1: https://github.com/Indras-Mirror/Xolotl/blob/main/src/ada/docs/models/deepseek41.md#xolotl-focus-shorter-thinking
- Benchmark comunitario en RTX 5090: https://github.com/Indras-Mirror/Xolotl/blob/main/bench/results/2026-12-25-community-rtx-5090-ada-1214/README.md
- Método de programación en espacio de pesos (Concept Country): https://concept.country/research/weight-space-programming
