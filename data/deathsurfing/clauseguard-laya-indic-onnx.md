# DeathSurfing/clauseguard-laya-indic-onnx

## Resumen
ClauseGuard Laya Indic ONNX es un clasificador experimental de clausulas contractuales derivado del modelo base convaiinnovations/laya y exportado a ONNX en cuantizacion int8. Lo publica el usuario DeathSurfing como componente del proyecto ClauseGuard, un sistema de revision contractual escrito en Rust. El modelo no genera texto: elige entre respuestas fijas (aceptar, redactar una contrapropuesta o escalar) dentro de un playbook legal versionado, por lo que actua como enrutador de decisiones legales, no como LLM generativo.

El checkpoint es la variante compacta `small-plain-s0-48k-int8`, de tipo transformer plano de 10 capas y sin bucle, con una ventana de contexto de 1.024 tokens que incluye el prompt y la pregunta. Soporta entradas en ingles, hindi e hinglish, con limitaciones reconocidas en hindi y en clausulas que abordan mas de un tema. Su proposito practico es reducir el tiempo de revision de contratos: segun el autor, paso de 157 segundos sin enrutado a 14 segundos con este modelo en un documento sintetico de 40 clausulas.

El modelo es relevante ahora porque ilustra una tendencia de despliegue en el borde (edge): clasificadores legales pequenos, cuantizados a int8 y exportados a ONNX para ejecutarse en CPU sin GPU, integrados en un runtime propio. No obstante, el autor advierte explicitamente que el modelo no debe usarse para aprobar contratos ni tomar decisiones legales, ya que las etiquetas de entrenamiento son sinteticas y no han sido verificadas por un abogado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer plano de 10 capas, sin bucle (`small-plain-s0-48k-int8`), basado en convaiinnovations/laya |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens, incluyendo prompt y pregunta |
| Tipos de cuantizacion | int8 (exportacion ONNX quantizada) |
| Idiomas soportados | ingles (en), hindi (hi), hinglish |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`), con tokenizer especifico de vocabulario recortado |

## Arquitectura y entrenamiento
El modelo es un transformer no recurrente de 10 capas obtenido por destilacion de conocimiento a partir de convaiinnovations/laya, exportado a ONNX Runtime con cuantizacion int8. No se trata de un pipeline de clasificacion estandar de Transformers: el grafo requiere como entradas los token IDs, las mascaras de atencion, las posiciones y mascaras de los marcadores de opcion y los tipos de pregunta. Por eso el autor indica que una pipeline generica de text-classification de Transformers no puede construir estas entradas y debe usarse el runner en Rust de ClauseGuard con su constructor de prompts Laya.

El entrenamiento combino tres datasets: DeathSurfing/indian-law-triage-redline, dvgodoy/CUAD_v1_Contract_Understanding_clause_classification y alea-institute/alea-clause-type. Segun la model card, todos los ejemplos etiquetados de decision son sinteticos y las plantillas de entrenamiento y de test comparten autor, lo que introduce riesgo de sobreajuste a las plantillas. El playbook v2 mapea las decisiones (accept, redline, escalate) a niveles de riesgo, y los objetivos de revision en entrenamiento son verdaderos para escalaciones y para riesgo alto o critico; estas etiquetas derivadas no constituyen evidencia independiente de correccion legal. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades
- Clasificacion de topicos de clausulas: el primer paso identifica ocho topicos cubiertos mas `other`; cada topico con puntuacion igual o superior a 0.25 dispara su regla.
- Enrutado de decisiones: cada regla pide una decision (accept, redline o escalate), un nivel de riesgo y un flag de revision humana.
- Deteccion de incertidumbre: si la suma de puntuaciones seleccionadas es inferior a 0.60, el router solicita revision humana.
- Soporte de idiomas: ingles, hindi e hinglish, con rendimiento notablemente inferior en hindi.
- Sin generacion de texto: el modelo solo elige entre respuestas fijas; cualquier propuesta de redaccion sustituta la aporta el playbook v2 de ClauseGuard.
- Integracion con runtime propio: el grafo consume entradas especificas (token IDs, mascaras, marcadores de opcion, tipos de pregunta) que debe construir el runner en Rust.

## Casos de uso
- Triage de contratos en una herramienta de revision legal: el modelo clasifica cada clausula en uno de los ocho topicos o en `other` y devuelve una decision, permitiendo priorizar manualmente solo las clausulas marcadas para revision humana.
- Reduccion de tiempo de revision en pipelines internos: segun el autor, en un DOCX sintetico de 40 clausulas el tiempo mediano de tres ejecuciones en 8 nucleos de CPU fue de 14,39 segundos con 68 llamadas al modelo, frente a 157,11 segundos sin enrutado.
- Despliegue on-device en equipos sin GPU: la exportacion ONNX int8 y la ventana de 1.024 tokens permiten ejecutar inferencia en CPU mediante el runner en Rust, lo que encaja en entornos de escritorio o servidores ligeros.
- Filtrado previo en un flujo de revision contractual en ingles sobre clausulas de contratos estadounidenses: el autor reporta 420/446 topicos correctos en clausulas de CUAD, ALEA y LEDGAR, lo que lo hace util como primera pasada de clasificacion.
- Escenarios legales en hinglish y hindi: el modelo acepta entradas en ambos idiomas, si bien en hindi el rendimiento cae (5/10 en topicos sobre test sintetico reservado frente a 7/10 del modelo base sin ajustar), por lo que solo es adecuado como asistente con revision humana.
- Evaluacion de software de revision contractual: el propio autor lo describe como un clasificador experimental para evaluar herramientas; puede usarse como banco de pruebas para comparar umbrales de enrutado y playbooks.

## Benchmarks y rendimiento
Los datos publicados en la model card comparan el modelo con el Laya multilingue sin ajustar:

| Medida | Laya multilingue sin ajustar | Este modelo |
|---|---:|---:|
| Topico correcto, test sintetico indio | 3/10 | 9/10 |
| Topico correcto, clausulas de EE. UU. (CUAD, ALEA y LEDGAR) | 182/446 | 420/446 |
| Topico correcto, hindi sintetico reservado | 7/10 | 5/10 |
| Decision correcta, sintetico reservado, con la regla prevista | 29/45 | 31/45 |
| Clausulas problematicas aceptadas, con la regla prevista | 15/15 | 2/15 |
| Redlines incorrectos, con la regla prevista | 1/35 | 5/35 |
| Problemas sin aviso tras el enrutado, cota inferior | 2/15 | 3/15 |

Notas del autor sobre la evaluacion: el test indio solo contiene cinco decisiones etiquetadas; el test de EE. UU. mide unicamente clasificacion de topicos; cinco de los 45 casos enrutados fueron a reglas no relacionadas y no pudieron puntuarse; en 13 clausulas de dos topicos solo una ejecuto ambas comprobaciones esperadas sin aviso de enrutado. En el acuerdo de muestra del repositorio, este modelo acepto un plazo de pago de 90 dias cuando el playbook solo permitia 45, lo que evidencia el riesgo de falsos negativos.

Tambien se realizaron pruebas adicionales sobre las exportaciones ONNX publicadas: 257 preguntas por modelo en CPU con ONNX Runtime 1.30.0, con los mismos prompts del playbook v2 y las temperaturas y umbrales publicados. La model card menciona una adaptacion de clasificacion de topicos sobre LexGLUE UNFAIR-ToS para terminos de servicio en ingles, pero el texto esta cortado y no incluye cifras completas en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el tamano del repositorio es de 0,1 GB, lo que sugiere una huella muy reducida en memoria para un transformer de 10 capas cuantizado a int8.
- GPU recomendadas: no se especifican; el autor ejecuta en CPU con ONNX Runtime y el runner en Rust con `DEVICE=cpu`.
- Cabida en GPU de consumo: no confirmado, pero por tamano del artefacto (0,1 GB) es plausible ejecutarlo en cualquier GPU consumer; no obstante, no hay datos verificados.
- Opciones de despliegue: runner en Rust de ClauseGuard con backend Laya; inferencia en Python ONNX Runtime para comprobaciones de paridad; el rendimiento en navegador para esta exportacion no esta verificado. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en un DOCX sintetico de 40 clausulas, mediana de tres ejecuciones en 8 nucleos de CPU de 14,39 segundos con 68 llamadas al modelo; el modelo sin ajustar tardo 27,25 segundos con enrutado y 157,11 segundos sin enrutado. No se publica throughput por segundo ni latencia por llamada individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en topicos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClauseGuard Laya Indic ONNX (este modelo) | no disponible (repo de 0,1 GB) | 1.024 tokens | 420/446 en CUAD/ALEA/LEDGAR; 9/10 en test indio sintetico | apache-2.0 | ONNX en Hugging Face |
| convaiinnovations/laya (multilingue sin ajustar) | no disponible | no disponible | 182/446 en CUAD/ALEA/LEDGAR; 3/10 en test indio sintetico | no disponible en esta ficha | modelo base referenciado |
| Otros clasificadores legales (CUAD/ALEA) | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos reales en la informacion disponible es frente al modelo base Laya multilingue sin ajustar. El modelo ajustado mejora claramente en clasificacion de topicos (420/446 frente a 182/446 en clausulas estadounidenses; 9/10 frente a 3/10 en el test indio sintetico), pero empeora en hindi (5/10 frente a 7/10) y en redlines incorrectos (5/35 frente a 1/35). No se dispone de datos de parametros exactos del modelo base ni de otros clasificadores legales comparables.

## Limitaciones y advertencias
- No debe usarse para aprobar contratos ni para tomar decisiones legales; el autor lo advierte de forma explicita.
- Las etiquetas de entrenamiento son sinteticas y no han sido verificadas por un abogado; las plantillas de entrenamiento y test comparten autor, lo que puede inflar las metricas.
- Riesgo de falsos negativos demostrado: en el acuerdo de muestra, el modelo acepto un plazo de pago de 90 dias cuando el playbook solo permitia 45.
- Limitaciones en hindi: el rendimiento cae a 5/10 en topicos sobre test sintetico reservado, por debajo del modelo base sin ajustar (7/10).
- Clausulas de multiples topicos: en 13 clausulas de dos topicos, solo una ejecuto ambas comprobaciones esperadas sin aviso de enrutado.
- Las etiquetas de revision derivadas del playbook no constituyen evidencia independiente de correccion legal.
- El modelo no genera texto: solo elige entre respuestas fijas; cualquier redaccion sustituta proviene del playbook v2.
- Requiere entradas especificas del grafo (token IDs, mascaras, marcadores de opcion, tipos de pregunta); una pipeline generica de Transformers no funciona.
- Contexto limitado a 1.024 tokens incluyendo prompt y pregunta, lo que restringe la longitud de las clausulas procesables.
- El rendimiento en navegador para esta exportacion no esta verificado.
- Las pruebas adicionales sobre UNFAIR-ToS estan incompletas en la model card disponible; no se pueden confirmar sus cifras.
- Licencia apache-2.0 permite uso comercial, pero las restricciones de responsabilidad legal recaen en el usuario.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DeathSurfing/clauseguard-laya-indic-onnx
- Modelo base convaiinnovations/laya: https://huggingface.co/convaiinnovations/laya
- Blog del autor sobre el enrutado de clausulas: https://adityavikram.dev/blog/clauseguard-clause-routing
- Repositorio ClauseGuard (commit fijado): https://github.com/DeathSurfing/clauseguard/tree/1970ae8fad29841dbaffdff14bfe93a16d5421f2
- Script de acuerdo sintetico de muestra: https://github.com/DeathSurfing/clauseguard/blob/1970ae8fad29841dbaffdff14bfe93a16d5421f2/training/bench/contract40.py
- Informe de evaluacion: https://github.com/DeathSurfing/clauseguard/blob/1970ae8fad29841dbaffdff14bfe93a16d5421f2/training/REPORT.md
- Prerrequisitos del runner: https://github.com/DeathSurfing/clauseguard/blob/1970ae8fad29841dbaffdff14bfe93a16d5421f2/README.md
- Dataset DeathSurfing/indian-law-triage-redline: https://huggingface.co/datasets/DeathSurfing/indian-law-triage-redline
- Dataset dvgodoy/CUAD_v1_Contract_Understanding_clause_classification: https://huggingface.co/datasets/dvgodoy/CUAD_v1_Contract_Understanding_clause_classification
- Dataset alea-institute/alea-clause-type: https://huggingface.co/datasets/alea-institute/alea-clause-type
- Dataset LexGLUE UNFAIR-ToS: https://huggingface.co/datasets/co (enlace truncado en la model card; no se dispone de la URL completa)
