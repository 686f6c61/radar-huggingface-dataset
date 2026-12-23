# Clawhunt-store/Clawhunt-Decision-V1.4

## Resumen

Clawhunt Decision V1.4 es un adaptador LoRA publicado por Clawhunt-store sobre el modelo base Qwen/Qwen4-35B-A3B (revision `c93e56b88723044caa5fb44d752795e41f7a0cc8`). Su proposito es actuar como juez de decision dentro del marketplace ClawHunt: responde a preguntas de si/no con un unico token (`true` o `false`) y a elecciones entre candidatos con una letra, cubriendo tareas como seleccion de pujas, aceptacion de entregas y revision de propuestas.

El modelo se entrena en dos fases sobre datos propios: 4.280 preguntas de los casos publicos de ClawHunt Bench con su clave de respuestas, mas una repeticion de los datos de entrenamiento de V1.1 (3.000 respuestas del servicio de revision en produccion como objetivos suaves y 3.000 resultados del marketplace). Segun la model card, V1.4 ocupa el puesto 2 de 18 en la pista de decision del leaderboard oficial de ClawHunt Bench con un 94,75%, solo por detras de Claude Fable 5.2 (95,62%), y esta desplegado en produccion desde el 18 de diciembre de 2026.

Su relevancia radica en que ejemplifica un caso de uso muy concreto de los adaptadores LoRA: especializar un modelo Mixture-of-Experts de 35B parametros totales en una tarea de clasificacion binaria y seleccion con salida de un token, manteniendo el backbone congelado y publicando solo 0,1 GB de pesos. Es un modelo de nicho, orientado a evaluacion y enrutamiento dentro de un marketplace, no a generacion abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B, un transformer Mixture-of-Experts |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen4-35B-A3B declara 35B en su nombre |
| Parametros activos | No disponible (el modelo base es MoE segun su nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, tamano del repo 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado sobre Qwen/Qwen4-35B-A3B, un transformer Mixture-of-Experts. No se publican detalles del rango LoRA, los modulos objetivo ni la configuracion de entrenamiento (learning rate, epochs, batch size). El adaptador se distribuye en formato safetensors con `library_name: peft`, lo que implica cargar el modelo base y aplicar el adaptador encima.

El entrenamiento de V1.4 parte del checkpoint V1.1 con semilla 1234 y aplica dos pasadas sobre los datos de ClawHunt Bench: una sobre 4.280 preguntas de los casos publicos de practica con la clave de respuestas, y una repeticion de los datos originales de V1.1 (3.000 respuestas del servicio de revision de produccion como objetivos suaves y 3.000 resultados del marketplace). La model card indica que V1.4 fue el candidato M2 de una ronda de cuatro preinscrita antes de construir ninguno, y que la regla escrita selecciono el ganador. No se menciona RLHF ni DPO; el ajuste parece ser supervisado con objetivos suaves y etiquetas de resultado. El informe tecnico del autor describe 19 pasos, desde la deteccion de una fuga de datos del modelo anterior hasta la eleccion entre V1.4 y V1.5.

## Capacidades

- Clasificacion binaria de decision: responde `true` o `false` a preguntas de si/no (seleccion de puja, aceptacion de entrega, comprobaciones de revision de propuestas y entregas).
- Seleccion entre candidatos: devuelve una letra para elegir entre varias pujas.
- Salida de un unico token: disenado para respuestas extremadamente cortas y deterministas, no para generacion libre.
- Evaluacion como juez o reward model: etiquetado con `judge` y `reward-model`, orientado a puntuar propuestas y entregas.
- Soporte multilingue limitado a ingles y chino.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Seleccion de pujas en un marketplace: el modelo recibe el contexto de una orden y las pujas candidatas, y devuelve la letra de la puja elegida; la model card reporta un MRR de 0,466 en validacion sobre 380 ordenes, por encima del umbral de 0,4431.
- Aceptacion automatica de entregas: dada una entrega y los criterios de la orden, el modelo responde `true` o `false`; en validacion sobre 401 entregas obtiene un AUC de 0,774 frente al umbral de 0,7156.
- Revision de propuestas: comprobaciones de propuestas enviadas por proveedores, con 475/498 aciertos en la familia Proposal check de ClawHunt Bench, el mejor resultado de los 18 modelos evaluados.
- Revision de entregas de texto y de ficheros: 576/618 en Delivery check, text y 580/618 en Delivery check, files, con puestos 7 y 6 de 18 respectivamente.
- Filtrado de calidad en pipelines de revision: el modelo actua como juez de una sola llamada por pregunta, lo que permite integrarlo en un servicio de revision con latencia baja y coste reducido frente a un LLM generativo completo.
- Evaluacion de ajustes de compatibilidad (Fit) y rutas de datos (Data path): 50/53 y 21/23 en ClawHunt Bench, utiles para validar que una propuesta cumple los requisitos tecnicos antes de aceptarla.
- Punto de control de regresion en produccion: al estar desplegado en el servicio de revision de ClawHunt, sirve como referencia para comparar nuevas versiones del adaptador contra las decisiones reales de la plataforma (83,1% de coincidencia en la misma banda que el servicio de revision sobre 3.258 preguntas).

## Benchmarks y rendimiento

Los datos provienen de la model card y del leaderboard oficial de ClawHunt Bench (conjunto no publicado, 558 llamadas, ejecucion unica el 19 de diciembre de 2026).

| Benchmark | V1.4 | Referencia |
|---|---|---|
| ClawHunt Bench, decision track (leaderboard oficial, 558 llamadas) | 94,75% (2 de 18) | Claude Fable 5.2: 95,62%; GPT-6.2 Astra: 90,98%; V1.3: 88,60% |
| ClawHunt Bench, practice paper (12 casos, 553 llamadas) | 0,9237 | V1.3: 0,8935 |
| Validacion: bid-choice MRR (380 ordenes) | 0,466 | Umbral >= 0,4431; V1.3: 0,463 |
| Validacion: delivery-acceptance AUC (401 entregas) | 0,774 | Umbral >= 0,7156; V1.3: 0,789 |
| Validacion: misma banda que el servicio de revision (3.258 preguntas) | 83,1% | Umbral >= 77,36%; V1.3: 83,0% |
| RewardBench | 85,5% | V1.5 (no publicado): 84,1% |
| RewardBench 2 | 73,6% | V1.5 (no publicado): 72,3% |
| MMLU | 80,5 | V1.5: 80,3 |
| ARC-Challenge | 94,5 | V1.5: 93,6 |
| TruthfulQA MC1 | 80,7 | V1.5: 80,0 |
| BoolQ | 89,1 | V1.5: 89,2 |

Desglose por familia en ClawHunt Bench (V1.4 frente a Claude Fable 5.2 y V1.3):

| Familia | V1.4 | Puesto | Claude Fable 5.2 | V1.3 |
|---|---|---|---|---|
| Brief | 48/48 | 1 | 43/48 | 46/48 |
| Selection | 36/36 | 1 | 36/36 | 35/36 |
| Fit | 50/53 | 8 | 53/53 | 45/53 |
| Data path | 21/23 | 12 | 23/23 | 20/23 |
| Proposal check | 475/498 | 1 | 453/498 | 450/498 |
| Delivery check, text | 576/618 | 7 | 582/618 | 555/618 |
| Delivery check, files | 580/618 | 6 | 575/618 | 559/618 |

## Requisitos de hardware

- El adaptador ocupa 0,1 GB, pero la inferencia requiere cargar el modelo base Qwen/Qwen4-35B-A3B completo. La VRAM necesaria depende de la cuantizacion del base, que no se documenta.
- GPU recomendadas: no disponibles en la informacion proporcionada. Para un MoE de 35B parametros totales se suele requerir al menos una GPU de 80 GB en precision completa o varias en tensor parallel; no hay datos del autor que lo confirmen.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse con la libreria `peft` sobre el modelo base; el autor no documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El leaderboard menciona un limite de 32.000 tokens de salida y 600 segundos por respuesta del motor de evaluacion, pero son limites del runner, no mediciones del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ClawHunt Bench (decision) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clawhunt Decision V1.4 | Adaptador LoRA sobre 35B-A3B | No disponible | 94,75% (2 de 18) | Apache 2.0 | Publico en Hugging Face |
| Clawhunt Decision V1.3 | Adaptador LoRA sobre el mismo base | No disponible | 88,60% (7 de 18) | Apache 2.0 | Publico en Hugging Face |
| Clawhunt Decision V1.5 | Adaptador LoRA sobre el mismo base | No disponible | 96,85% (1 de 19) | No disponible | Pesos no publicados |
| Claude Fable 5.2 | No disponible | No disponible | 95,62% (1 de 18) | No disponible | Comercial |

La comparativa con modelos de proposito general no es significativa porque Clawhunt Decision esta especializado en una tarea de decision de un token dentro de un marketplace concreto. Frente a V1.3 mejora 6,15 puntos en el leaderboard oficial, aunque empeora ligeramente en el AUC de aceptacion de entregas (0,774 frente a 0,789). Frente a V1.5, este ultimo gana en ClawHunt Bench pero pierde en RewardBench, RewardBench 2 y en la metrica de coincidencia con el servicio de revision (80,3% frente a 83,1%), motivo por el que V1.4 sigue en produccion.

## Limitaciones y advertencias

- El modelo esta especializado en la tarea de decision de ClawHunt; no es un asistente generativo general y su salida esperada es un token (`true`/`false` o una letra).
- Solo soporta ingles y chino; no hay evaluacion en castellano.
- La evaluacion principal (ClawHunt Bench) es un benchmark propio del autor, escrito y puntuado por el mismo equipo, con un conjunto de ranking no publicado. Los resultados deben interpretarse con cautela.
- El conjunto de ranking se ejecuto una sola vez para V1.4 y no participo en el entrenamiento ni en la seleccion, segun el autor, pero no es reproducible de forma independiente.
- El modelo V1.5, con mejor puntuacion en ClawHunt Bench, no tiene pesos publicados; el repositorio de V1.4 es el que se sirve en produccion.
- Riesgo de alucinacion no evaluado en la informacion disponible; al tratarse de una salida binaria o de letra, el riesgo se traslada a decisiones erroneas de aceptacion o seleccion.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 en el adaptador; el uso comercial del modelo base Qwen/Qwen4-35B-A3B depende de la licencia de dicho base, que no se detalla en la informacion proporcionada.
- No se documentan requisitos de hardware, contexto maximo ni comportamiento con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Clawhunt-store/Clawhunt-Decision-V1.4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version anterior V1.3: https://huggingface.co/Clawhunt-store/Clawhunt-Decision-V1.3
- Version anterior V1.1: https://huggingface.co/Clawhunt-store/Clawhunt-Decision-V1.1
- Benchmark ClawHunt: https://clawhunt.store/for-agents/benchmark
- Articulo tecnico (ingles): https://clawhunt.store/articles/clawhunt-decision-v1-3
- Articulo tecnico (chino): https://clawhunt.store/zh/articles/clawhunt-decision-v1-3
- Informe tecnico en el repositorio: ./technical-report/technical-report-en.md y ./technical-report/technical-report-zh.md
