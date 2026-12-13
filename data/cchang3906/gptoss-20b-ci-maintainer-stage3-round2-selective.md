# cchang3906/gptoss-20b-ci-maintainer-stage3-round2-selective

## Resumen

CI-Agent es un ajuste fino del modelo abierto gpt-oss-20b de OpenAI, publicado por el usuario cchang3906 en Hugging Face como parte de la competición White Circle Halo. El modelo está especializado en una tarea concreta de ingeniería de software: revisar un pull request de Python, comprobar qué tests cubren el cambio y, o bien escribir un test de regresión, o bien justificar que ya existe un test que lo cubre. No es un modelo de propósito general, sino un agente de mantenimiento de CI entrenado sobre trazas de uso de herramientas.

El modelo parte de los pesos de openai/gpt-oss-20b, un transformer con arquitectura MoE (mezcla de expertos) de aproximadamente 20.900 millones de parámetros totales según los safetensors publicados, y le aplica un ajuste LoRA de rango 64 sobre las proyecciones de atención y de expertos. El resultado se fusiona en el checkpoint final, de modo que se distribuye como pesos completos en safetensors, no como adaptador separado. La ventana de contexto declarada durante el entrenamiento es de 65.536 tokens.

Su relevancia es acotada pero interesante: demuestra que un ajuste fino pequeño y dirigido (1.209 filas de entrenamiento, una época, una sola B200) puede duplicar con creces la tasa de acierto de un modelo base en una tarea agéntica de revisión de código. La mejora reportada pasa del 12,7 % al 32,5 % de pull requests con crédito, un salto sustancial para un coste de entrenamiento muy bajo. La licencia es Apache 2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de gpt-oss-20b) |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | 65.536 tokens (contexto maximo de entrenamiento) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de gpt-oss-20b, un transformer con capas de mezcla de expertos. El ajuste fino se realizó con LoRA de rango 64 y alpha 128, aplicado a las proyecciones de atención y de expertos, con una tasa de aprendizaje de 5e-5 y decaimiento coseno. El entrenamiento consistió en una sola época con semilla 42 sobre una GPU B200 alojada en Modal, usando el framework Halo 1.3.0, y el checkpoint final es el paso 152. Los pesos de bajo rango se fusionaron en el checkpoint, por lo que el artefacto publicado es un modelo completo.

El dataset de entrenamiento tiene 1.209 filas de entrenamiento y 35 de monitorización de pérdida, generado a partir del propio modelo en el paso 529 de una ronda anterior. El procedimiento fue reproducir las llamadas iniciales a herramientas del modelo y pedir a DeepSeek-V4-Pro-0813 (vía Baseten) que continuara; después se entrenó sobre correcciones seleccionadas, ejemplos adicionales de "restricción justificada" (negarse a escribir un test cuando ya existe cobertura) y 329 respuestas generales del modelo base para preservar capacidades. La pérdida se aplicó únicamente a la respuesta del asistente seleccionada en cada fila. Se trata, por tanto, de un ajuste por imitación selectiva, sin RLHF ni DPO declarados.

## Capacidades

- Revisión de pull requests de Python: analiza el diff, identifica los tests que cubren el cambio y decide si hace falta un test de regresión nuevo.
- Escritura de tests de regresión en pytest cuando detecta que la cobertura existente no cubre el cambio.
- Justificación de restricción: explica qué test existente ya cubre el cambio en lugar de generar código redundante.
- Uso de herramientas (tool calling): el modelo está entrenado para emitir llamadas a herramientas con nombres y argumentos correctos; según la model card, acertó en las 20 preguntas separadas de uso de herramientas.
- Conversación multi-turno con plantilla Harmony de Halo 1.3.0.
- Respuestas generales: mantiene capacidades de conversación general del modelo base, aunque con una ligera degradación (79/100 frente a 83/100 del base en preguntas generales).
- Idiomas: únicamente inglés.

## Casos de uso

- Revisión automática de pull requests en repositorios Python: el modelo recibe el diff y el árbol de tests, y propone un test de regresión o justifica la cobertura existente. Es adecuado porque fue entrenado exactamente sobre esa tarea y con trazas reales de uso de herramientas.
- Puerta de calidad en CI/CD: integrado como paso previo al merge, puede bloquear PRs sin cobertura y generar el test que falta, reduciendo el trabajo manual de revisión.
- Generación de tests de regresión a partir de bugs históricos: dado un issue y el commit de corrección, el modelo puede redactar el test que habría detectado la regresión, que es precisamente el escenario de evaluación principal.
- Asistente para mantenedores de proyectos open source: responde en el hilo del PR explicando qué test cubre el cambio, lo que ahorra tiempo en revisiones repetitivas.
- Detección de cobertura engañosa: al comprobar si un test existente realmente cubre el cambio, ayuda a identificar tests que pasan pero no ejercitan la ruta modificada.
- Automatización de tareas de mantenimiento con agentes: su soporte de tool calling con nombres y argumentos correctos permite encadenarlo en pipelines agénticos que consultan el repositorio, ejecutan tests y escriben ficheros.
- Evaluación comparativa de modelos en tareas de código: sirve como referencia de hasta dónde llega un ajuste fino pequeño sobre un modelo abierto en una tarea agéntica concreta.

## Benchmarks y rendimiento

| Metrica | Base (gpt-oss-20b) | CI-Agent |
|---|---:|---:|
| PRs con regresion historica no cubierta por tests existentes (aciertos) | 16/97 | 36/97 |
| PRs con regresion ya cubierta (aciertos) | 0/29 | 5/29 |
| Total PRs con credito | 16/126 (12,7 %) | 41/126 (32,5 %) |
| Preguntas generales respondidas correctamente | 83/100 | 79/100 |
| Preguntas de uso de herramientas con nombre y argumento correctos | no disponible | 20/20 |

La evaluacion se realizo con una sesion por PR, semilla 0 y los mismos ajustes para ambos modelos. Los 30 PRs usados durante el desarrollo se incluyen en el total junto a otros 96 PRs; cuatro repositorios aportaron PRs distintos a entrenamiento y evaluacion. Los timeouts y sesiones no puntuadas cuentan como cero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo de ~20,9 mil millones de parametros en safetensors ocupa aproximadamente 41,9 GB en precision completa (tamano del repo), por lo que requiere cuantizacion o multiples GPUs para caber en memoria.
- GPU recomendadas: el entrenamiento se hizo en una B200; para inferencia se necesitarian GPUs de 80 GB o superiores (A100, H100, B200) si se sirve sin cuantizar.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; con cuantizaciones de 4 bits podria intentarse en GPUs de 24 GB, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: el autor indica servir el modelo con el lanzador de Halo y la plantilla Harmony original de Halo 1.3.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| CI-Agent (este modelo) | ~20,9 mil millones | 65.536 | Apache 2.0 | Revision de PR y tests en Python |
| openai/gpt-oss-20b | ~20,9 mil millones | no disponible | Apache 2.0 | Proposito general |
| DeepSeek-V4-Pro-0813 | no disponible | no disponible | no disponible | Generacion de trazas de entrenamiento |

La comparacion directa con el modelo base es la mas informativa: CI-Agent mejora la tasa de PRs con credito de 12,7 % a 32,5 %, pero empeora ligeramente en preguntas generales (79/100 frente a 83/100). No se dispone de datos de benchmarks frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: solo se ha evaluado en proyectos Python con pytest; no hay evidencia de funcionamiento en otros lenguajes o frameworks de test.
- Degradacion en capacidades generales: responde correctamente 79 de 100 preguntas generales frente a 83 del base, por lo que no es recomendable como sustituto del modelo original para uso general.
- Riesgo de alucinacion: aunque no invento llamadas a herramientas en las preguntas generales evaluadas, un modelo agéntico que escribe tests puede generar codigo incorrecto o tests que pasan sin cubrir realmente la regresion.
- Idioma: solo ingles; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero el autor advierte de que se ejecute codigo no confiable solo en entornos aislados y de que se revisen los cambios propuestos antes de fusionarlos.
- Garantias: una revision correcta no garantiza cobertura completa ni un CI mas rapido, segun la propia model card.
- Procedencia de datos: el dataset de entrenamiento se genero con un modelo de terceros (DeepSeek-V4-Pro-0813) y contiene correcciones seleccionadas manualmente, lo que introduce sesgos del proceso de seleccion.
- Modelo de competicion: publicado como parte de un concurso, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cchang3906/gptoss-20b-ci-maintainer-stage3-round2-selective
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Licencia del modelo base: https://huggingface.co/openai/gpt-oss-20b/blob/main/LICENSE
- Write-up de CI-Agent: https://huggingface.co/spaces/cchang3906/ci-agent
- Dataset de entrenamiento: https://huggingface.co/datasets/cchang3906/ci-agent-training
- Dataset de evaluacion: https://huggingface.co/datasets/cchang3906/ci-agent-eval
- Repositorio Halo (rama de competicion): https://github.com/cchang3906/halo/tree/work
- Instrucciones de envio: https://github.com/cchang3906/halo/blob/work/competition/SUBMISSION.md
- Resultados agregados: https://github.com/cchang3906/halo/blob/work/competition/measurements.json
- Checkpoint de la ronda 1: https://huggingface.co/cchang3906/gptoss-20b-ci-maintainer-stage3/tree/6167cf8b637e5228b35c7690224f4ea43a1024a8
