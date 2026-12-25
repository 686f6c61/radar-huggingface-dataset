# damarges/Muse-Glimmer-1.5-ISTA-IQ3-S-FFN-Loop

## Resumen

Muse-Glimmer-1.5-ISTA-IQ3-S-FFN-Loop es un experimento de repeticion de capas aplicado sobre una cuantizacion IQ3_S del modelo Muse Glimmer 1.5 de 30B (variante ISTA-DASLab GSQ-RCO, en formato GGUF para llama.cpp). Lo publica el usuario damarges el 24 de diciembre de 2026 y no contiene pesos propios: es un parche de codigo fuente de 1.655 bytes para llama.cpp que modifica el calculo de la capa 48.

El parche ejecuta dos veces la parte feedforward (FFN) de la capa 48 con los mismos pesos. Dado el estado x a la salida de la atencion, con y = x + F(x) calcula y + 0,25 x F(y). No anade pesos ni entradas al KV-cache, pero si coste computacional adicional (alrededor de un 1,3% medido con una secuencia de tokens identica).

Su relevancia es acotada: es un experimento de investigacion reproducible sobre llama.cpp para evaluar si repetir un bloque FFN mejora tareas de programacion en modelos cuantizados a 3 bits. Sobre 12 tareas de codigo con semilla 42, la variante ISTA con parche resolvio 7/12 frente a 6/12 sin parche, mientras que en el modelo original de Meta el parche perdio una resolucion (5/12 frente a 6/12).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Muse Glimmer 1.5), con repeticion del bloque FFN de la capa 48 mediante parche en llama.cpp |
| Parametros totales | 30B (modelo base citado: Muse Glimmer 1.5 30B); el parche no anade parametros |
| Parametros activos | No aplica (no se indica que sea MoE); no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion del modelo base IQ3_S (GSQ-RCO, ISTA-DASLab); el parche no introduce cuantizacion propia |
| Idiomas soportados | No disponible |
| Licencia | MIT (segun la model card, la licencia se refiere al parche) |
| Formato de pesos | No incluidos; el parche es codigo fuente para llama.cpp y opera sobre GGUF (IQ3_S) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Muse Glimmer 1.5, con variante de 30B parametros en formato GGUF. Sobre esa base cuantizada IQ3_S de ISTA-DASLab, el experimento aplica un unico cambio estructural en inferencia: el subbloque feedforward de la capa 48 (capas numeradas de 0 a 51) se evalua dos veces con los mismos pesos. Formalmente, si x es el estado tras la atencion e y = x + F(x), el resultado pasa a ser y + 0,25 x F(y). El segundo pase reaprovecha los pesos y no necesita entradas adicionales en el KV-cache, a cambio de mas tiempo de computo.

No hay informacion sobre el entrenamiento del modelo base en la documentacion disponible (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO). El parche no requiere reentrenamiento y se limita a modificar la ejecucion del grafo de inferencia en llama.cpp. El autor senala que las mediciones se hicieron con el modelo DFlash-2 como asistente de decodificacion especulativa, por lo que la velocidad observada depende tambien de las propuestas aceptadas por ese modelo.

## Capacidades

- Generacion de texto en modelos GGUF mediante llama.cpp.
- Programacion: el experimento se evalua unicamente sobre tareas de codigo (12 tareas con 42 casos de test cada una, semilla 42 y semilla de control 2026).
- Soporte de parche de inferencia: repeticion de un bloque FFN con pesos compartidos y coste extra del 1,3% con secuencia de tokens identica.
- Compatibilidad con decodificacion especulativa (DFlash-2) durante la generacion libre.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido para este paquete.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion controlada de modificaciones arquitectonicas en llama.cpp: aplicar el parche sobre un GGUF IQ3_S y comparar tasas de resolucion en tareas de programacion con semillas fijas, siguiendo la metodologia publicada (42 casos por tarea, semillas 42 y 2026).
- Experimentos de reutilizacion de bloques FFN: medir el impacto de un segundo pase con escala 0,25 en capas concretas sin reentrenar ni duplicar pesos, como alternativa barata a sumar capas.
- Investigacion en modelos de 30B cuantizados a 3 bits: analizar si el refuerzo de una sola capa compensa los errores introducidos por IQ3_S, con la referencia del modelo original en Q4_K como control.
- Reproduccion de resultados: el repositorio incluye instrucciones de aplicacion y retirada del parche, procedimiento de pruebas y un CSV con mediciones individuales, lo que permite auditar la latencia y las tokens generadas por tarea.
- Pruebas de inferencia en hardware de gama alta de consumo: el autor reporta ejecucion estable en una Radeon RX 7900 XTX con 24 GiB a 64,96 tok/s (ISTA con parche) y 65,26 tok/s (ISTA sin parche).
- Analisis de riesgos de regresion: el caso del modelo original de Meta, donde el parche paso de 6/12 a 5/12 por perdidas en el limite de salida de la tarea 24, sirve como banco de pruebas para detectar regresiones por repeticion de bloques.

## Benchmarks y rendimiento

Mediciones del autor sobre Radeon RX 7900 XTX (24 GiB), semilla 42, sumando solo tiempo de peticiones sin arranque del modelo ni evaluacion:

| Modelo | Parche | Resueltas | Limite de tokens | Tokens de salida | Segundos | Tok/s |
|---|---|---:|---:|---:|---:|---:|
| meta (Q4_K INT4) | sin | 6/12 | 1 | 284.271 | 3839,3 | 74,26 |
| meta (Q4_K INT4) | con | 5/12 | 3 | 317.991 | 4684,1 | 68,05 |
| ista (IQ3_S) | sin | 6/12 | 1 | 288.152 | 4427,8 | 65,26 |
| ista (IQ3_S) | con | 7/12 | 1 | 286.198 | 4417,6 | 64,96 |

Nachtest con semilla 2026 (solo sobre tareas resueltas adicionalmente, segun el autor no constituye una muestra independiente):

| Modelo | Parche | Resultado en la tarea 21 | Observaciones |
|---|---|---|---|
| ista (IQ3_S) | con | Resuelta, 42/42 casos de test en ambas semillas | La solucion corre sin dependencias extra |
| ista (IQ3_S) | sin | Fallida en ambas semillas | Semilla 42: supera el limite de tiempo de los tests. Semilla 2026: exige el paquete numba, ausente en el sistema de pruebas |
| meta (Q4_K INT4) | con y sin | Fallida en ambas variantes y semillas | No se especifica el motivo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. El propio autor advierte de que los datos no permiten extrapolar una mejora general de calidad en codigo: la diferencia se concentra en una unica tarea.

## Requisitos de hardware

- VRAM estimada: el modelo base en Q4_K de 30B se ejecuto en 24 GiB de VRAM; la variante IQ3_S en GGUF es una cuantizacion de 3 bits. El parche no anade pesos, por lo que el requisito de memoria no cambia.
- GPU recomendadas: Radeon RX 7900 XTX de 24 GiB es la unica GPU verificada en la documentacion. Para modelos de 30B en 3 a 4 bits son razonables tarjetas de 24 GiB o mas, como RTX 4090, RTX 3090, A6000, A100 o H100, aunque no se reportan mediciones en ellas.
- Cabe en GPU de consumo: si, segun la unica medicion disponible, en una RX 7900 XTX de 24 GiB.
- Opciones de despliegue: llama.cpp con el parche aplicado, en GPU; no se documentan vLLM, Ollama ni TGI. Se reporta compatibilidad con decodificacion especulativa usando DFlash-2.
- Throughput y latencia: ISTA sin parche 65,26 tok/s; ISTA con parche 64,96 tok/s; meta Q4_K sin parche 74,26 tok/s; meta Q4_K con parche 68,05 tok/s. Coste computacional adicional del parche: aproximadamente 1,3% con secuencia de tokens identica.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Parche FFN capa 48 | Resueltas (semilla 42) | Tok/s en RX 7900 XTX | Licencia |
|---|---|---|---|---:|---:|---:|---|
| requirement meta Muse Glimmer 1.5 30B | 30B | INT4 Q4_K | No disponible | No | 6/12 | 74,26 | No disponible en la informacion |
| meta Muse Glimmer 1.5 30B con parche | 30B | INT4 Q4_K | No disponible | Si | 5/12 | 68,05 | licencia del parche MIT; la del modelo base no disponible |
| ISTA-DASLab GSQ-RCO IQ3_S | 30B | IQ3_S | No disponible | No | 6/12 | 65,26 | No disponible en la informacion |
| ISTA-DASLab GSQ-RCO IQ3_S con parche | 30B | IQ3_S | No disponible | Si | 7/12 | 64,96 | MIT para el parche; la del modelo base no disponible |

No se dispone de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor delimita el alcance: 12 tareas con semilla 42 y un nachtest parcial con semilla 2026 no constituyen evidencia suficiente para una afirmacion general sobre capacidad de programacion; la ganancia observada se debe a una unica tarea (la 21).
- En el modelo original de Meta el parche empeoro el resultado (6/12 a 5/12) al perder una solucion por limite de salida; el autor desaconseja ese ajuste para el original.
- La diferencia de tok/s depende del modelo asistente DFlash-2 y del largo de las respuestas, que no es identico entre configuraciones; no es un benchmark de contexto largo.
- El repositorio no contiene pesos ni datos de test: solo el parche de 1.655 bytes y documentacion. Aplicarlo requiere disponer de los GGUF referenciados.
- Sesgos conocidos del modelo base, riesgo de alucinacion y comportamiento en idiomas no disponibles: no documentados.
- Licencia MIT aplicada por el autor al parche; el uso comercial o las condiciones de redistribucion de los pesos base (Q4_K de meta y GSQ-RCO IQ3_S) no estan documentados en esta ficha y deben consultarse en sus repositorios.
- Cualquier despliegue en produccion debe considerarse experimental por la etiqueta del propio autor, con dependencias de version de llama.cpp, del formato GGUF IQ3_S y del asistente especulativo DFlash-2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/damarges/Muse-Glimmer-1.5-ISTA-IQ3-S-FFN-Loop
- Instrucciones de aplicacion y retirada (ANLEITUNG.md): https://huggingface.co/damarges/Muse-Glimmer-1.5-ISTA-IQ3-S-FFN-Loop/blob/main/ANLEITUNG.md
- Procedimiento de pruebas (TESTS.md): https://huggingface.co/damarges/Muse-Glimmer-1.5-ISTA-IQ3-S-FFN-Loop/blob/main/TESTS.md
- Mediciones individuales (messwerte.csv): https://huggingface.co/damarges/Muse-Glimmer-1.5-ISTA-IQ3-S-FFN-Loop/blob/main/messwerte.csv
- Modelo base de Meta (GGUF Q4_K INT4): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Cuantizacion IQ3_S de ISTA-DASLab (GGUF): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
