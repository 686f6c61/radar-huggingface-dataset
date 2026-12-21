# Clawhunt-store/Clawhunt-Decision-V1.3

## Resumen

Clawhunt Decision V1.3 es un adaptador LoRA de tipo PEFT publicado por Clawhunt-store sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo Mixture of Experts de 35.000 millones de parametros totales y 3.000 millones activos. El adaptador convierte al modelo base en un juez de decision: responde preguntas de si/no con un unico token (`true` o `false`) y preguntas de eleccion con una letra de opcion, orientado a la seleccion de ofertas, la aceptacion de entregas y la revision de propuestas dentro del marketplace ClawHunt.

La version 1.3 se entrena a partir de la semilla 1234 de V1.1 con una pasada sobre preguntas de los casos publicos de practica de ClawHunt Bench (con su clave de respuestas) y una reproduccion de los datos de entrenamiento de V1.1 como objetivos suaves. Segun la model card, el servicio de decision de ClawHunt lleva usando V1.3 desde el 17 de diciembre de 2026 tras superar una regla de cambio fijada antes del entrenamiento.

Su relevancia practica radica en que es un adaptador pequeno (el repositorio ocupa 0,1 GB) que se aplica sobre un modelo de 35B ya existente y mejora de forma medible la puntuacion en la pista de decision de ClawHunt Bench: 0,8935 frente a 0,5207 de V1.1 y 0,7862 del modelo base sin adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B, que es un transformer Mixture of Experts |
| Parametros totales | 35B en el modelo base (el adaptador LoRA no declara su numero de parametros) |
| Parametros activos | 3B en el modelo base (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA que se carga sobre el modelo base Qwen/Qwen4-35B-A3B (revision `c93e56b88723044caa5fb44d752795e41f7a0cc8`), un Mixture of Experts de 35B totales y 3B activos. El adaptador no modifica la arquitectura del base; la especializa para una tarea de decision de un solo token: probabilidad de `true` a partir del primer token generado y eleccion de letra entre opciones.

El entrenamiento de V1.3 parte de la semilla 1234 de V1.1 y realiza una pasada sobre tres tipos de filas: preguntas de los casos publicos de practica de ClawHunt Bench con la clave de respuestas del benchmark, respuestas del servicio de revision en produccion como objetivos suaves y resultados reales del marketplace. La model card indica que ningun prompt de entrenamiento contiene cadenas de 40 caracteres o mas exclusivas de un caso de practica, y que las filas de entrenamiento provienen de los otros 12 casos del conjunto de practica (24 casos en total), cuyas preguntas se formularon en la silla del juez. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO; el procedimiento es ajuste supervisado con objetivos suaves.

## Capacidades

- Decision binaria de si/no con un unico token (`true` o `false`), leyendo P(true) del primer token.
- Eleccion entre opciones mediante la letra correspondiente (seleccion de ofertas).
- Evaluacion de claridad de briefs, idoneidad de ofertas y rutas de datos.
- Revision de contenido de propuestas y de entregas, tanto en texto solo como con los ficheros entregados.
- Robustez ante copias modificadas de casos cuyo resultado correcto se conoce.
- Salida alineada con las reglas de la plataforma para determinar el resultado de una adjudicacion.
- Soporte multilingue limitado a ingles y chino.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Seleccion de ofertas en un marketplace: el modelo recibe las ofertas de una orden y devuelve la letra de la oferta elegida; en validacion obtiene un MRR de 0,463 sobre 380 ordenes, por encima del umbral de 0,4431 fijado para el cambio de version.
- Aceptacion o rechazo de entregas: dado un pedido y la entrega, el modelo responde `true` o `false`; en validacion alcanza un AUC de 0,789 sobre 401 entregas, frente al umbral de 0,7156.
- Revision de propuestas: comprobacion de contenido de propuestas en la silla del juez; en el paper de practica obtiene 485/513 frente a 413/513 de DeepSeek `deepseek-flash` y 387/513 del base.
- Revision de entregas con ficheros: el modelo evalua el contenido entregado junto con el texto; obtiene 581/621 en el paper de practica frente a 509/621 del base.
- Control de calidad de briefs: evaluacion de la claridad de un brief con un umbral de 0,50; consigue 45/48 frente a 36/48 de DeepSeek y 32/48 del base.
- Filtro de robustez ante manipulación: deteccion de copias alteradas de casos conocidos; obtiene 905/945 frente a 772/945 del base.
- Servicio de revision en produccion: el modelo ya opera en el servicio de decision de ClawHunt desde el 17 de diciembre de 2026, con una coincidencia de banda del 83,0% sobre 3.258 preguntas frente al umbral del 77,36%.

## Benchmarks y rendimiento

Resultados en la pista de decision de ClawHunt Bench, paper de practica (12 casos, 553 llamadas, 3.469 preguntas). La puntuacion es la media simple de las nueve familias.

| Sujeto | Puntuacion | Brief | Selection | Fit | Data path | Proposal check | Delivery check, text | Delivery check, files | Robustness | Award outcome |
|---|---|---|---|---|---|---|---|---|---|---|
| V1.3 | 0,8935 | 45/48 | 36/36 | 47/57 | 19/19 | 485/513 | 584/621 | 581/621 | 905/945 | 12/24 |
| V1.2-bench (ablacion, no publicado) | 0,9046 | 45/48 | 36/36 | 47/57 | 19/19 | 500/513 | 576/621 | 578/621 | 910/945 | 14/24 |
| DeepSeek `deepseek-flash` (API oficial) | 0,8705 | 36/48 | 31/36 | 53/57 | 19/19 | 413/513 | 565/621 | 566/621 | 906/945 | 17/24 |
| Base Qwen4-35B-A3B (sin adaptador) | 0,7862 | 32/48 | 15/36 | 46/57 | 18/19 | 387/513 | 526/621 | 509/621 | 772/945 | 24/24 |
| V1.1 seed 1234 (= V1.0) | 0,5207 | 34/48 | 24/36 | 36/57 | 17/19 | 226/513 | 244/621 | 249/621 | 520/945 | 0/24 |

Diferencias reportadas: V1.3 menos DeepSeek `deepseek-flash` es +0,023, con intervalo del 95% de [−0,010, 0,051] al remuestrear los 12 casos, y V1.3 es superior en 9 de los 12 casos. V1.3 menos el base es +0,107 [0,053, 0,159], superior en 11 de 12 casos. V1.3 menos V1.1 seed 1234 es +0,373 [0,315, 0,431], superior en los 12 casos. V1.3 menos V1.2-bench es −0,011 [−0,036, 0,011]. Los controles sin contenido del benchmark puntuan entre 0,1803 (oferta mas barata primero) y 0,4433 (siempre si); el control de referencia que responde desde la clave puntua 1,0.

Resultados de validacion adicionales:

| Metrica | V1.1 seed 1234 | V1.3 |
|---|---|---|
| MRR de eleccion de oferta, 380 ordenes (umbral ≥ 0,4431) | 0,481 | 0,463 |
| AUC de aceptacion de entrega, 401 entregas (umbral ≥ 0,7156) | 0,785 | 0,789 |
| Misma banda que el servicio de revision, 3.258 preguntas (umbral ≥ 77,36%) | 84,0% | 83,0% |
| Test B, misma banda, 337 preguntas de 150 peticiones sombra posteriores | 70,0% | 67,4% |

La model card menciona que el informe tecnico incluye resultados en la pista oficial de ClawHunt Bench, RewardBench, RewardBench 2 y capacidades generales, pero esos numeros no se reproducen en la informacion proporcionada.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB; el requisito real de VRAM depende del modelo base Qwen4-35B-A3B, cuyas especificaciones de cuantizacion no estan disponibles.
- Para el modelo base de 35B totales y 3B activos se requiere una GPU con capacidad suficiente para los pesos del base en el formato elegido; no se proporcionan cifras exactas de VRAM en la informacion disponible.
- No se especifican GPU recomendadas ni si el modelo cabe en GPU de consumo.
- El despliegue se realiza con la libreria PEFT sobre el modelo base; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- No se publican latencias ni throughput estimados. Se sabe que el servicio de produccion realiza las consultas en un solo proceso con un prompt de servicio y un token de respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion en ClawHunt Bench (paper de practica) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clawhunt Decision V1.3 | LoRA sobre 35B (3B activos) | no disponible | 0,8935 | apache-2.0 | Hugging Face (50 descargas) |
| DeepSeek `deepseek-flash` | no disponible | no disponible | 0,8705 | no disponible | API oficial |
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | 0,7862 | no disponible en la informacion | Hugging Face |
| Clawhunt Decision V1.1 | LoRA sobre 35B (3B activos) | no disponible | 0,5207 | apache-2.0 | Hugging Face |

La comparativa se limita a la tarea de decision del marketplace ClawHunt; no se dispone de datos de benchmarks generales (MMLU, HumanEval, GSM8K) para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Las puntuaciones de ClawHunt Bench presentadas son de practica, no de la tabla de liderazgo oficial, que se calcula sobre un conjunto no publicado que este trabajo no utilizo.
- La model card reconoce que V1.3 conoce como este conjunto escribe y etiqueta sus casos, lo que los otros sujetos no conocen; esto puede inflar la comparacion.
- El modelo esta especializado en una tarea de decision de un token; no es un modelo generalista de generacion de texto.
- Solo soporta ingles y chino.
- En la metrica de award outcome obtiene 12/24, por debajo del base (24/24) y de DeepSeek (17/24), lo que indica una debilidad en esa familia.
- En validacion de eleccion de oferta, V1.3 (0,463) es ligeramente inferior a V1.1 (0,481), aunque supera el umbral de cambio.
- En test B (peticiones sombra posteriores) baja del 70,0% al 67,4%, lo que sugiere una posible degradacion fuera de la distribucion de validacion.
- No se documentan sesgos conocidos ni riesgo de alucinacion especifico; al ser un modelo de decision de un token, el riesgo de alucinacion textual es bajo, pero la calibracion de probabilidades es critica porque se leen con umbrales fijos (0,90, 0,15, 0,80, 0,50, 0,60).
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que no se detalla en la informacion disponible y debe verificarse antes de produccion.
- El adaptador depende de una revision concreta del modelo base (`c93e56b88723044caa5fb44d752795e41f7a0cc8`); cambios en el base pueden afectar al comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Clawhunt-store/Clawhunt-Decision-V1.3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version anterior V1.1: https://huggingface.co/Clawhunt-store/Clawhunt-Decision-V1.1
- Marketplace ClawHunt: https://clawhunt.store
- ClawHunt Bench: https://clawhunt.store/for-agents/benchmark
- Casos de practica (API): https://clawhunt.store/api/v1/bench/cases
- Articulo tecnico: https://clawhunt.store/articles/clawhunt-decision-v1-3
- Articulo tecnico en chino: https://clawhunt.store/zh/articles/clawhunt-decision-v1-3
- Informe tecnico en ingles: ./technical-report/technical-report-en.md
- Informe tecnico en chino: ./technical-report/technical-report-zh.md
