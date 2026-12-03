# mbz14151/ai-family-qwen3-n8n-workflow-repair

## Resumen

`ai-family-qwen3-n8n-workflow-repair` es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo base Qwen3-1.7B, desarrollado por el equipo AI Family (compartido por Muhammad Bin Zohaib, usuario `mbz14151`) para el Qwen Local Hackathon 2026. Su proposito es acotado y muy especifico: diagnosticar por que falla un workflow de n8n (la plataforma de automatizacion de flujos de trabajo) y proponer una reparacion minima en forma de JSON Patch, o bien derivar el caso a revision humana cuando la evidencia no permite una correccion segura.

El modelo no es un asistente generalista: es un especialista de dominio entrenado para reconocer 8 categorias de fallo y 48 codigos de diagnostico distintos (expresiones, mapeo de datos, vinculacion de items, configuracion de nodos, estructura del workflow, nodo Code, API de ejecucion y credenciales). La salida es un objeto JSON estructurado de seis campos, lo que lo hace apto para integrarse en herramientas de depuracion automatizada.

Con solo 1.700 millones de parametros en el modelo base, el adaptador ocupa aproximadamente 0,1 GB en el repositorio, lo que lo convierte en una opcion ligera y desplegable en hardware modesto. Su relevancia radica en la mejora dramatica frente al modelo base en tareas de formato estructurado y diagnostico: pasa de un 3,1 % de JSON valido a un 100 % en el conjunto de evaluacion principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B); el adaptador LoRA es un subconjunto adicional |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud maxima de secuencia usada en entrenamiento; el contexto nativo del base Qwen3-1.7B no se detalla en la informacion disponible) |
| Tipos de cuantizacion | Base cuantizado en 4 bits (bnb-4bit) para entrenamiento QLoRA; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen3-1.7B |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre Qwen3-1.7B, un transformer decoder-only. El entrenamiento se realizo con QLoRA de 4 bits usando Unsloth, manteniendo congelados los pesos del modelo base. La configuracion incluye una tasa de aprendizaje de 1e-5, 2 epocas, longitud maxima de secuencia de 2.048 tokens, tamano de lote por dispositivo de 1 con acumulacion de gradientes de 8, y semilla aleatoria 42. Se empleo perdida solo sobre la completion (completion-only loss) con ejemplos conversacionales de prompt/completion, lo que ensena al modelo a generar exclusivamente la respuesta estructurada.

El dataset de entrenamiento es sintetico (la model card se corta en ese punto, por lo que no se detalla el numero exacto de ejemplos ni su composicion completa). El objetivo de entrenamiento es SFT (supervised fine-tuning), sin que se mencione RLHF ni DPO. La innovacion principal no es arquitectonica sino de formato: el modelo aprende a emitir un objeto JSON con seis campos (`category`, `diagnosis_code`, `faulty_node`, `root_cause`, `patch`, `needs_human_review`) y a abstenerse de proponer parches cuando la evidencia es insuficiente, derivando a revision humana.

## Capacidades

- Diagnostico de fallos en workflows de n8n: identifica la categoria de fallo y el codigo de diagnostico concreto entre 48 posibles.
- Generacion de reparaciones como JSON Patch minimo, aplicable sobre la definicion del workflow.
- Decision de abstencion segura: marca `needs_human_review` cuando no puede determinar una correccion fiable.
- Salida JSON estructurada y validable contra esquema (97,4 % de esquema valido en el conjunto principal).
- Cobertura de 8 categorias de fallo: expresiones, mapeo de datos, vinculacion de items, configuracion de nodos, estructura del workflow, nodo Code, API de ejecucion y credenciales.
- Capacidad conversacional (pipeline `text-generation`, etiqueta `conversational`), heredada del modelo base.
- No se documenta soporte de tool calling generico, agentes multi-paso, vision ni audio en la informacion disponible.
- Multilingue: no disponible; la model card indica unicamente ingles.

## Casos de uso

- Depuracion asistida de workflows en produccion: dado el contexto de un workflow fallido y los detalles de ejecucion, el modelo identifica la causa raiz y propone un parche, reduciendo el tiempo de inspeccion manual de nodos.
- Integracion en herramientas de monitorizacion de automatizaciones: al detectar una ejecucion fallida, el sistema envia el contexto al modelo y recibe un diagnostico estructurado con codigo de error y parche sugerido.
- Revision previa al despliegue de workflows: el modelo puede analizar la definicion de un workflow antes de activarlo y detectar problemas de estructura (conexiones faltantes, ramas IF incorrectas) o de configuracion de nodos.
- Triaje automatizado de incidencias: gracias a su decision de revision humana con un 99,5 % de acierto, puede clasificar que fallos requieren intervencion de un ingeniero y cuales tienen reparacion automatica segura.
- Soporte a equipos de integracion: ayuda a diagnosticar fallos de credenciales (OAuth expirado, autenticacion fallida) y de API de ejecucion (limites de tasa, timeouts), categorias donde alcanza 100 % y 83,3 % de acierto respectivamente.
- Asistente educativo para usuarios de n8n: explica la causa de un fallo en lenguaje natural (campo `root_cause`) y muestra el parche correcto, util para formar a nuevos usuarios de la plataforma.
- Automatizacion de correcciones en pipelines de CI para workflows: el JSON Patch generado puede aplicarse de forma controlada y validarse con las comprobaciones de estructura sintetica del proyecto (91,1 % de aplicabilidad de parche).

## Benchmarks y rendimiento

Evaluacion principal sobre 192 casos (modelo base frente a adaptador afinado):

| Metrica | Qwen3-1.7B base | Adaptador afinado |
|---|---:|---:|
| JSON valido | 3,1 % | 100 % |
| Esquema valido | 1,6 % | 97,4 % |
| Precision de categoria | 1,0 % | 90,6 % |
| Precision de codigo de diagnostico | 0,0 % | 85,4 % |
| Coincidencia exacta con parche de referencia | 0,5 % | 75,0 % |
| Precision de decision de revision humana | 0,5 % | 99,5 % |
| F1 de abstencion segura | 5,0 % | 98,6 % |
| Aplicabilidad de parche | N/A | 91,1 % |

Evaluacion independiente sobre 48 casos (un ejemplo reservado por cada codigo de diagnostico):

| Metrica | Qwen3-1.7B base | Adaptador afinado |
|---|---:|---:|
| JSON valido | 0,0 % | 100 % |
| Esquema valido | 0,0 % | 97,9 % |
| Precision de categoria | 0,0 % | 97,9 % |
| Precision de codigo de diagnostico | 0,0 % | 91,7 % |
| Coincidencia exacta con parche de referencia | 0,0 % | 70,8 % |
| Precision de decision de revision humana | 0,0 % | 100 % |
| F1 de abstencion segura | 0,0 % | 100 % |
| Aplicabilidad de parche | N/A | 94,6 % |

Precision de diagnostico por categoria (evaluacion principal):

| Categoria | Precision |
|---|---:|
| Credentials | 100 % |
| Expression | 95,8 % |
| Workflow structure | 95,8 % |
| Node configuration | 91,7 % |
| Execution API | 83,3 % |
| Item linking | 79,2 % |
| Code node | 79,2 % |
| Data mapping | 58,3 % |

La coincidencia exacta de respuesta completa (todos los campos, incluido texto libre) fue del 0 % en ambas evaluaciones, metrica mas estricta que la precision de diagnostico o la coincidencia de parche.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en 4 bits ocupa del orden de 1-2 GB; con el adaptador LoRA y overhead de contexto, cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090); para despliegue en servidor, A100 o H100 son sobredimensionadas pero validas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo e incluso en CPU con cuantizacion adicional.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base), vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama si se fusiona y cuantiza el adaptador, TGI con adaptadores.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| ai-family-qwen3-n8n-workflow-repair | 1,7 B (base) + LoRA | 2.048 (entrenamiento) | Especialista en reparacion de workflows n8n | Apache-2.0 |
| Qwen3-1.7B (base) | 1,7 B | No detallado en la informacion | Modelo generalista de proposito general | Apache-2.0 |
| Adaptadores LoRA especializados de la comunidad | Variable | Variable | Tareas de dominio especifico | Variable |

La comparativa con alternativas de la misma categoria (adaptadores especializados en automatizacion de workflows) no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia es sustancial en las tareas objetivo: el adaptador multiplica por mas de 30 la precision de diagnostico y garantiza JSON valido en el 100 % de los casos.

## Limitaciones y advertencias

- El modelo solo esta entrenado para diagnosticar fallos de n8n; fuera de ese dominio su rendimiento no esta caracterizado y probablemente sea pobre.
- El mapeo de datos es la categoria mas debil (58,3 % de precision en la evaluacion principal), por lo que los fallos de mapeo requieren especial cautela.
- Las precisiones por categoria se basan en muestras pequenas y deben interpretarse con precaucion.
- La coincidencia exacta de respuesta completa es del 0 %: el texto libre de `root_cause` no coincide literalmente con las referencias, aunque el diagnostico y el parche si sean correctos.
- El modelo no modifica ni ejecuta workflows en vivo; solo propone parches que deben validarse y aplicarse de forma controlada.
- Idioma: solo ingles documentado; el rendimiento en castellano no esta caracterizado.
- Riesgo de alucinacion: aunque el modelo tiene una alta tasa de abstencion segura (F1 de 98,6 %), en produccion conviene validar siempre el esquema y la aplicabilidad del parche antes de aplicarlo.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero al derivar de Qwen3-1.7B conviene revisar tambien los terminos del modelo base.
- El dataset de entrenamiento es sintetico; el rendimiento sobre workflows reales complejos puede diferir del reportado en la evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mbz14151/ai-family-qwen3-n8n-workflow-repair
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base usado para el entrenamiento (Unsloth, 4 bits): https://huggingface.co/unsloth/Qwen3-1.7B-unsloth-bnb-4bit
- Perfil de GitHub del autor: https://github.com/ProMBZ
- Perfil de Hugging Face del autor: https://huggingface.co/mbz14151
