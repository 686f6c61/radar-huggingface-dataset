# namuax/hvme-fast-4b

## Resumen

hvme-fast-4b es un ajuste fino por LoRA (fusionado) sobre Qwen3.5-4B desarrollado por namuax, concebido como el "juez de una sola pasada" del toolkit de razonamiento causal hvme. Su funcion es responder preguntas de tipo si/no, opcion multiple y puntuacion en un unico forward pass, y derivar a un modelo mayor (hvme-lm) acompanado de un motor causal aquellas consultas en las que su confianza es baja. No es, por tanto, un modelo de proposito general, sino un componente especializado dentro de un pipeline de inferencia causal.

El modelo resuelve un problema concreto de eficiencia: en lugar de invocar siempre el camino lento (modelo grande mas motor de calculo causal), hvme-fast-4b actua como filtro rapido que resuelve la mayoria de consultas y escala solo las inciertas, con un umbral de confianza de 0,8. Esto reduce coste y latencia en aplicaciones de analisis causal sobre grafos y modelos estructurales causales (SCM) binarios.

Tecnicamente es un transformer denso de 4.205.751.296 parametros (4,2 mil millones) con licencia Apache-2.0, entrenado sobre datos sinteticos del hvme Gym (17.918 items) y con soporte declarado de ingles y coreano. Su relevancia actual radica en que demuestra un patron de diseno util: destilar el comportamiento de un sistema verificado (modelo mas motor) en un modelo pequeno que actua como clasificador rapido dentro de un bucle de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-4B, tag `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; repo de 8,4 GB) |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer causal denso de 4,2 mil millones de parametros, y se entrena mediante LoRA con rango 16 sobre el modelo base, tras lo cual los adaptadores se fusionan. La innovacion no esta en la arquitectura sino en el objetivo de entrenamiento: las salidas se destilan del camino lento verificado (hvme-lm mas el motor causal) sobre preguntas de tipo Gym y en formato de historia, totalizando 17.918 items. El modelo aprende, por tanto, a reproducir distribuciones de respuesta de un sistema mas caro y fiable.

La inferencia se plantea como una unica pasada: el modelo emite probabilidades que hvme compara con un umbral de confianza de 0,8 para decidir si escala la consulta a hvme-lm. En esta version no se han fijado temperaturas por tarea (`temperature: {}`), de modo que se usan las probabilidades crudas. El fichero `hvme_fast.json` contiene metadatos de entrenamiento y temperaturas por tarea (vacio en esta release). El modelo esta disenado para operar dentro del bucle de herramientas de hvme, no de forma autonoma.

## Capacidades

- Clasificacion causal en una pasada: responde preguntas de si/no, opcion multiple y puntuacion sobre relaciones causales.
- Uso de herramientas (tool calling): entrenado especificamente para invocar el motor causal de hvme y responder a partir de su resultado.
- Escalado por confianza: deriva consultas dudosas a hvme-lm segun un umbral de 0,8.
- Razonamiento formal sobre SCM binarios, grafos causales y declaraciones de independencia.
- Soporte bilingue limitado a ingles y coreano.
- Integracion con la API de hvme mediante la variable de entorno `HVME_FAST`.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Filtro rapido en pipelines de analisis causal: hvme-fast-4b resuelve la mayoria de consultas de si/no sobre grafos causales en una sola pasada y solo escala las inciertas, reduciendo el coste frente a invocar siempre hvme-lm.
- Extraccion de relaciones causales en datos estructurados: dado un SCM binario o un grafo causal, el modelo responde sobre dependencias e independencias condicionales como primer paso de un analisis mayor.
- Clasificacion de hipotesis causales en lotes: para conjuntos de preguntas de opcion multiple sobre causalidad, el modelo ofrece respuestas rapidas y consistentes (accuracy de 0,843 en CLadder 600).
- Enrutado de consultas en un sistema mayor: actua como clasificador de confianza que decide que preguntas requieren el camino lento verificado, util en arquitecturas de cascada.
- Evaluacion de supuestos causales en investigacion: permite comprobar rapidamente si un grafo satisface ciertas condiciones formales antes de un analisis mas profundo.
- Prototipado de asistentes causales bilingues (en/ko): sirve como componente de un asistente que responde preguntas formales de causalidad en ingles y coreano, siempre con el motor hvme como respaldo.

## Benchmarks y rendimiento

Resultados de exactitud en una pasada, segun la model card:

| Conjunto | hvme-fast-4b |
|---|---|
| CLadder 600 | 0,843 |
| Corr2Cause | 0,797 |
| CauGym yes/no (2.500) | 0,751 |
| CaLM `-B` | 0,725 |
| Gym v3 | 0,933 |

La model card advierte que las repeticiones con distintas semillas mueven los conjuntos externos hasta 3,7 puntos (Corr2Cause) y 1,7 puntos (CauGym). No se proporcionan comparaciones directas con modelos alternativos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4,2 mil millones de parametros, en fp16 requiere aproximadamente 8,4 GB de pesos, y en cuantizaciones de 8 o 4 bits cabria en GPUs consumer de 8-12 GB (estimacion, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamano, una RTX 4090 o A100/H100 son suficientes. El codigo de ejemplo usa `device="cuda:0"`.
- Cabe en GPU consumer: previsiblemente si, en tarjetas con 8 GB o mas segun cuantizacion (no confirmado).
- Opciones de despliegue: transformers (libreria declarada) y vLLM (la model card menciona ejecuciones con vLLM para KoCLadder); no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| hvme-fast-4b | 4,2 B | no disponible | Juez causal de una pasada (fine-tune de Qwen3.5-4B) | Apache-2.0 |
| Qwen3.5-4B (base) | 4,2 B | no disponible | Modelo de proposito general | Apache-2.0 |
| hvme-lm | no disponible | no disponible | Camino lento verificado (modelo + motor causal) | no disponible |

La comparacion con otros modelos de razonamiento causal especializados no esta disponible en la informacion proporcionada. Frente a su modelo base, hvme-fast-4b sacrifica generalidad a cambio de rendimiento en tareas causales formales dentro del bucle de hvme.

## Limitaciones y advertencias

- Dependencia del bucle de herramientas: sin el motor causal de hvme, es solo un Qwen3.5 ajustado y los resultados de los benchmarks no aplican.
- Entrenamiento sobre datos sinteticos y formales (SCM binarios, grafos, independencias); el razonamiento causal en lenguaje natural y de sentido comun (causalidad de eventos, explicaciones) es mas debil.
- Los conjuntos de evaluacion en coreano son traducciones automaticas; una revision de 74 items de KoCLadder fallados solo en coreano hallo 22 errores o ambiguedades de traduccion.
- Variabilidad entre ejecuciones: hasta unos 8 items en CLadder 150 y 2 puntos en KMMLU entre entrenamientos; las cifras de KoCLadder son medias de tres ejecuciones con vLLM.
- Riesgo de alucinacion en preguntas fuera de su dominio formal o cuando se usa sin el motor de respaldo.
- No apto para decisiones medicas, legales o de politica sin revision humana del grafo y los supuestos.
- Cobertura linguistica limitada a ingles y coreano; sin soporte documentado de castellano.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no esta pensado para ello fuera del ecosistema hvme.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namuax/hvme-fast-4b
- Repositorio hvme: https://github.com/namuax/hvme
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
