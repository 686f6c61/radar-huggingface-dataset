# Maryam4002/friday-card-patch

## Resumen

FRIDAY task-card patch es un adaptador LoRA (PEFT) publicado por Maryam4002 que se aplica sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su proposito es muy concreto: convertir peticiones de tareas escolares en una tarjeta de tres lineas con los campos TASK, WHEN y MINUTES. No es un modelo de proposito general, sino un ajuste fino orientado a una unica tarea de formato y extraccion de informacion.

El repositorio tiene un tamano practicamente nulo (0.0 GB), lo que es coherente con un adaptador LoRA de bajo rango sobre un modelo de 1.500 millones de parametros. La model card es explicita al respecto: el modelo "no es para chat general ni para planificar nada que no sean tareas escolares". Esta restriccion de alcance es el dato mas relevante para cualquier evaluacion.

La relevancia de esta ficha es limitada pero ilustrativa: muestra el patron de adaptadores pequenos y especializados que se publican sobre modelos abiertos de Qwen2.5, con una evaluacion empirica declarada por el autor (71 de 72 tarjetas de test superadas por el modelo ajustado, frente a 58 con prompting y 0 del modelo base). No hay informacion sobre arquitectura interna del adaptador, datos de entrenamiento detallados ni benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | No disponible (modelo base: 1.500 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la libreria PEFT sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. No se especifican en la informacion disponible el rango del adaptador, las capas objetivo, la tasa de aprendizaje ni el numero de pasos de entrenamiento. Tampoco se detalla la composicion del dataset mas alla de la referencia a un DATA_CARD en GitHub.

La model card declara una evaluacion sobre 72 "locked test cards": el modelo ajustado supero 71 de 72, el modelo con prompting supero 58 y el modelo base supero 0. La diferencia entre ajustado y prompting se cifra en +0.181 con un intervalo pareado del 95% de +0.097 a +0.278. Estos datos son declarados por el autor y no se acompanan de la metodologia completa en la informacion proporcionada.

## Capacidades

- Generacion de tarjetas de tarea escolar en formato fijo de tres lineas: TASK, WHEN y MINUTES.
- Extraccion de informacion estructurada a partir de peticiones en lenguaje natural dentro del dominio escolar.
- Ajuste de formato estricto: el modelo esta entrenado para producir una salida de tres campos, no texto libre.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues especificas.
- No se declaran modos especiales (thinking, vision, audio).

## Casos de uso

- Clasificacion de peticiones escolares en un asistente educativo: el adaptador recibe la peticion del alumno y devuelve una tarjeta con la tarea, el momento y la duracion estimada, lo que permite almacenar la respuesta en una base de datos estructurada.
- Extraccion de campos para un planificador de estudio: la salida TASK/WHEN/MINUTES se puede mapear directamente a columnas de una tabla o a un JSON posterior, reduciendo el postprocesado.
- Prototipado rapido de un modulo de formato: al ser un adaptador LoRA sobre un modelo de 1.5B, se puede cargar en una GPU de consumo para validar el flujo antes de invertir en un modelo mayor.
- Generacion de tarjetas en un entorno educativo de bajo coste: el modelo base de 1.5B permite inferencia en hardware modesto, y el adaptador anade el comportamiento de formato sin reentrenar el modelo completo.
- Evaluacion de la tecnica de adaptadores especializados: sirve como caso de estudio de como un LoRA pequeno mejora una tarea de formato concreta frente a prompting (71/72 frente a 58/72 segun el autor).
- Filtrado y normalizacion de entradas en un pipeline de gestion de deberes: el modelo puede usarse como primer paso para convertir texto libre en una estructura minima antes de pasarla a otro sistema.

## Benchmarks y rendimiento

Los unicos datos disponibles son los declarados por el autor en la model card, sobre un conjunto de 72 tarjetas de test bloqueadas:

| Metrica | Modelo ajustado | Modelo con prompting | Modelo base |
|---|---|---|---|
| Tarjetas superadas (de 72) | 71 | 58 | 0 |
| Diferencia ajustado - prompting | +0.181 (IC 95% pareado: +0.097 a +0.278) | - | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo de 1.5B, la VRAM depende del modelo base y de la cuantizacion elegida.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: probable al tratarse de un modelo base de 1.5B, pero no se confirma en la informacion disponible.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base), y previsiblemente las herramientas compatibles con el modelo base (vLLM, llama.cpp, Ollama, TGI), aunque no se documenta en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| FRIDAY task-card patch (este) | Adaptador sobre 1.5B | No disponible | Apache 2.0 | Tarjetas de tarea escolar en 3 lineas |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | No disponible en esta ficha | Apache 2.0 | Chat e instrucciones generales |
| Adaptadores LoRA especializados en formato | Variable | Variable | Variable | Tareas de extraccion y formato |

No se dispone de datos de rendimiento comparables con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance muy restringido: la propia model card indica que no sirve para chat general ni para planificar nada que no sean tareas escolares.
- Riesgo de alucinacion en peticiones fuera de dominio: al estar ajustado a un formato fijo, puede forzar la salida de tres lineas aunque la entrada no sea una tarea escolar.
- Sin informacion sobre sesgos: no se documentan sesgos conocidos ni evaluaciones de sesgo.
- Idiomas no declarados: no se especifica que idiomas soporta el adaptador, por lo que su comportamiento fuera del idioma de entrenamiento es incierto.
- Contexto no documentado: la longitud de contexto efectiva del adaptador no se indica en la informacion disponible.
- Evaluacion limitada: los resultados (71/72) provienen de un conjunto de test propio del autor y no de benchmarks estandar, por lo que no son directamente comparables con otros modelos.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador hereda las condiciones del modelo base Qwen2.5-1.5B-Instruct, que conviene verificar.
- Repositorio de 0.0 GB y sin pipeline declarado: la integracion requiere cargar manualmente el adaptador sobre el modelo base con PEFT.

## Enlaces

- Hugging Face: https://huggingface.co/Maryam4002/friday-card-patch
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Data card del autor: https://github.com/thisismaryam/Friday-W22/blob/main/DATA_CARD.md
