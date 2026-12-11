# make-yourself-ai/nemotron-3-super-ops-lora

## Resumen

El modelo `make-yourself-ai/nemotron-3-super-ops-lora` es un adaptador LoRA (Low-Rank Adaptation) desarrollado por Make Yourself AI sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16` de NVIDIA. Su proposito es especializar un modelo de gran escala en las rutinas operativas de un agente ("harness") orientado a la industria manufacturera: leer catalogos de datos, definiciones y notas del equipo antes de actuar, detectar metricas ambiguas o campos inexistentes, y colocar los cambios en el lugar correcto (cuadro de mando, nota o definicion). El adaptador ensena habitos de trabajo, no conocimiento especifico de una planta.

El modelo base es un transformer de tipo Mixture of Experts con 120.000 millones de parametros totales y 12.000 millones activos por token, lo que permite inferencia relativamente asequible para su tamano. El adaptador se entrena con LoRA de rango 64 sobre ese modelo, con una longitud maxima de 16.384 tokens y un renderizador que desactiva el modo de razonamiento explicito (etiquetas think).

Es relevante ahora porque ejemplifica una tendencia practica: adaptar modelos abiertos de gran escala a dominios verticales (aqui, operaciones de fabrica) mediante LoRA ligero, sin reentrenar el modelo completo. No obstante, el propio autor lo marca como "research preview": los pesos no estan publicados todavia y el adaptador no esta listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (modelo base Nemotron 3 Super) |
| Parametros totales | 120.000 millones (modelo base); adaptador LoRA rango 64 |
| Parametros activos | 12.000 millones (modelo base) |
| Longitud de contexto | 16.384 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (texto unicamente) |
| Licencia | nvidia-open-model-license (adaptador con los mismos terminos) |
| Formato de pesos | PEFT/LoRA (libreria `peft`); pesos aun no publicados |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer Mixture of Experts de 120B parametros totales y 12B activos. El entrenamiento usa LoRA de rango 64 durante 3 epocas, con tasa de aprendizaje 1.5e-4, tamano de lote 16 y longitud maxima de 16.384 tokens, ejecutado en la plataforma Tinker. Se emplea el renderizador `nemotron3_disable_thinking`, que desactiva el modo de razonamiento explicito del modelo base.

Los datos de entrenamiento consisten en aproximadamente 1.600 conversaciones sinteticas y trazas de uso de herramientas. Los escenarios y las reglas de respuesta correcta fueron disenados por los fundadores a partir de su experiencia en operaciones; los ejemplos se generaron a partir de esas reglas y se verificaron automaticamente contra las definiciones de herramientas del harness. No se usaron datos de clientes ni trazas de uso de la plataforma. El objetivo del entrenamiento no es memorizar conocimiento de planta, sino inculcar habitos de procedimiento: consultar fuentes antes de actuar, senalar ambiguedades y ubicar los cambios correctamente.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas operativas dentro de un harness de agentes.
- Uso de herramientas (tool calling) conforme a las definiciones del harness, con verificacion automatica de las llamadas.
- Consulta de catalogos de datos, definiciones y notas del equipo antes de ejecutar acciones.
- Deteccion y comunicacion explicita de campos inexistentes o metricas con doble definicion.
- Colocacion de cambios en el destino correcto (cuadro de mando, nota o definicion).
- Formulacion de una unica pregunta de decision cuando es necesario, y ejecucion autonoma en caso contrario.
- Capacidad multilingue: no disponible (solo ingles).
- Capacidad de vision o audio: no disponible.

## Casos de uso

- Asistente de operaciones en planta: el adaptador puede leer el catalogo de datos y las definiciones acordadas antes de responder consultas sobre metricas de produccion, reduciendo respuestas basadas en supuestos.
- Generacion de cuadros de mando: dada una peticion de indicador, el modelo identifica la definicion correcta y coloca el cambio en el cuadro de mando correspondiente en lugar de improvisar.
- Auditoria de definiciones de metricas: cuando una metrica tiene dos definiciones, el modelo senala la ambiguedad y muestra las alternativas existentes, util para equipos de calidad de datos.
- Agente de mantenimiento de notas operativas: registra cambios y observaciones en las notas del equipo, respetando la ubicacion correcta y sin exceder lo que muestran los datos.
- Soporte a analistas de manufactura: responde preguntas multi-turno sobre el estado de indicadores, apoyandose en el contexto de hasta 16.384 tokens para mantener conversaciones largas.
- Prototipado de agentes verticales: sirve como referencia para equipos que quieran adaptar un modelo abierto grande a un dominio industrial mediante LoRA ligero, sin reentrenar el modelo completo.
- Integracion en pipelines de agentes con tool calling: el adaptador puede conectarse a herramientas autorizadas por el harness (por ejemplo, consultas a un MES o ERP) siempre que el propio harness las provea y autorice.

## Benchmarks y rendimiento

Evaluacion sobre 44 tareas del harness no vistas durante el entrenamiento, con tres intentos por modelo (132 intentos por modelo). Cada intento pasa una comprobacion automatica de llamadas a herramientas y cuatro revisiones ciegas (Claude y Codex, dos cada uno); solo se considera aprobado si pasan todas las comprobaciones.

| Metrica | Nemotron 3 Super base | Adaptador |
|---|---:|---:|
| Supera la tarea en conjunto | 14% (18/132) | 37% (49/132) |
| Lee catalogo, definiciones o notas antes de actuar | 61% | 95% |
| Coloca el cambio en el lugar correcto | 6% | 50% |
| Maneja correctamente una metrica con doble definicion | 0% | 28% |

En tareas donde los resultados de ambos modelos difirieron, el adaptador gano en 18 ocasiones y el modelo base en 1. Los revisores senalaron hechos inventados en 21 y 17 de los 132 intentos del adaptador, frente a 69 y 36 del modelo base. En 48 conversaciones abiertas mas largas, ambos revisores prefirieron el adaptador en las 48.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende de la cuantizacion del modelo base de 120B parametros totales).
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo base se requeririan aceleradores de alta capacidad (por ejemplo, A100 o H100) o configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible; con 120B parametros totales es improbable en GPUs de consumo sin cuantizacion agresiva y offloading.
- Opciones de despliegue: el adaptador es compatible con la libreria `peft`; el modelo base podria servirse con frameworks como vLLM o TGI, aunque no se especifica en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| nemotron-3-super-ops-lora (este) | 120B totales / 12B activos (base) + LoRA r64 | 16.384 | nvidia-open-model-license | Research preview, pesos no publicados |
| Nemotron 3 Super (base) | 120B totales / 12B activos | no disponible | nvidia-open-model-license | Disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores LoRA comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No esta listo para produccion: falla la mayoria de las tareas dificiles y no se ha probado en una plataforma en vivo.
- Los pesos no estan publicados todavia; el autor planea liberarlos tras probarlos en su plataforma.
- Dos comportamientos siguen en cero: comprobar una segunda fuente antes de afirmar que no existen datos, y verificar una correccion antes de darla por terminada.
- No proporciona acceso a ERP, MES ni bases de datos; el harness debe suministrar y autorizar las herramientas.
- Solo ingles y solo texto.
- Riesgo de alucinacion: los revisores detectaron hechos inventados en 21 y 17 de los 132 intentos del adaptador (mejor que el base, pero significativo).
- Sesgos conocidos: no disponible.
- Restricciones de licencia: el uso del modelo base y del adaptador se rige por la NVIDIA Open Model License; deben revisarse sus terminos para uso comercial.
- El conocimiento especifico de planta no reside en los pesos, sino en las notas y definiciones de cada planta, por lo que el rendimiento depende de la calidad de esas fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/make-yourself-ai/nemotron-3-super-ops-lora
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Blog del autor: https://www.makeyourself.ai/blog/fine-tuning-nemotron-for-the-factory-harness
