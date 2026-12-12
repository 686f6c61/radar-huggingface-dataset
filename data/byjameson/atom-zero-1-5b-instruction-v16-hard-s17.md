# byjameson/atom-zero-1.5b-instruction-v16-hard-s17

## Resumen

Atom Zero 1.5B instruction v16 hard-format adapter (s17) es un adaptador LoRA sobre el modelo base `byjameson/atom-zero-1.5b`, desarrollado por el usuario byjameson. No se trata de un modelo independiente, sino de un componente especializado dentro de un pipeline guiado por verificador (version 4.9.0). Su funcion es resolver indicaciones con restricciones de formato estricto: longitud minima en palabras (`min_words`), respuestas exclusivamente numericas (`number_only`) y respuestas que deben comenzar con una cadena concreta (`starts_with`).

El adaptador se entreno sobre una mezcla de 1.200 filas de formato duro (400 por cada familia de restriccion, con 400 respuestas unicas por familia), durante 400 pasos con un coeficiente KL de 0,2 y semilla 17, en una unica GPU Kaggle T4. El resultado es un adaptador LoRA de rango 32 y alpha 64 que ocupa aproximadamente 147,7 MB en safetensors.

Su relevancia es limitada y muy especifica: no es un modelo conversacional ni de proposito general, y el propio autor advierte que el adaptador sin la capa de seguridad es inseguro. Resulta de interes para quienes investiguen pipelines de verificacion, ensembles de adaptadores especializados y tecnicas de cumplimiento estricto de formato en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32, alpha 64) sobre transformer decoder-only (modelo base atom-zero-1.5b) |
| Parametros totales | No disponible (adaptador de 147.770.496 bytes; el modelo base es de 1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion dependera del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre el modelo base `byjameson/atom-zero-1.5b`, un transformer decoder-only de 1,5 mil millones de parametros. La referencia de inicializacion y de divergencia KL es la version 4.8.0 v11b s23 del mismo linaje. El entrenamiento consistio en 400 pasos sobre una mezcla de 1.200 filas de formato duro, con 400 ejemplos por cada una de las tres familias (`min_words`, `number_only`, `starts_with`) y 400 respuestas unicas por familia, usando un coeficiente KL beta de 0,2 y semilla 17. Todo el entrenamiento se ejecuto en una unica GPU Kaggle T4.

La innovacion tecnica no reside en la arquitectura, sino en el enfoque de entrenamiento y despliegue: el adaptador es un especialista de formato que se integra en un ensemble guiado por verificador (v18), donde el verificador selecciona este adaptador para indicaciones cuyo formato encaja con sus especialidades. El hash SHA-256 del adaptador es `055221fe6c320ee380c335520fe08ad5b8fb5e97b23f493de98846040f9860ec`, lo que permite verificar la integridad de los pesos.

## Capacidades

- Cumplimiento estricto de restricciones de longitud minima en palabras (`min_words`).
- Generacion de respuestas exclusivamente numericas (`number_only`).
- Generacion de respuestas que comienzan con una cadena especifica (`starts_with`).
- Especializacion en formato duro: responde a indicaciones con reglas de formato parseables y verificables.
- Integracion como componente de un pipeline guiado por verificador (v18), que lo selecciona para indicaciones compatibles con sus especialidades.
- No se declaran capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se declaran capacidades multilingues especificas.
- No se declaran capacidades de seguridad general ni de ASI/RSI.

## Casos de uso

- Validacion de formato en pipelines de generacion: el adaptador puede usarse como componente especializado para forzar respuestas que cumplan reglas de longitud o formato antes de pasar por un verificador, reduciendo la tasa de rechazo en produccion.
- Generacion de respuestas numericas controladas: en tareas donde la salida debe ser un numero (por ejemplo, extraccion de cantidades, respuestas a preguntas de calculo simple), el adaptador `number_only` ofrece una via directa para obtener ese formato.
- Prefijado de respuestas: cuando una interfaz o API requiere que la respuesta comience con una cadena concreta (por ejemplo, un codigo de estado o una etiqueta), el adaptador `starts_with` puede garantizar ese prefijo.
- Investigacion en ensembles de adaptadores: sirve como caso de estudio para evaluar como un verificador selecciona adaptadores especializados segun la indicacion y como se combinan sus salidas.
- Evaluacion de tecnicas de entrenamiento con KL: el adaptador documenta una receta concreta (400 pasos, KL beta 0,2, semilla 17, T4 unica) que puede replicarse para estudiar la estabilidad del ajuste fino con LoRA en modelos pequenos.
- Prototipado de pipelines de verificacion: util para desarrolladores que quieran probar la integracion de un adaptador de formato duro con una capa de verificacion y medir la mejora en la tasa de exito del pipeline completo (59/65 en el holdout45 segun el autor).
- Docencia y experimentacion con PEFT: al ser un adaptador pequeno (147,7 MB) y entrenado en hardware asequible, es adecuado para demostrar el flujo completo de carga con `PeftModel` y `AutoModelForCausalLM`.

## Benchmarks y rendimiento

Los datos disponibles son resultados del autor en el contexto del pipeline, no benchmarks estandarizados:

| Evaluacion | Resultado |
|---|---|
| Holdout45 (adaptador standalone) | 54/65 |
| Holdout45 targeted | 24/25 |
| Holdout45 unknown | 4/5 |
| Holdout45 `min_words` | 4/5 |
| Holdout45 `number_only` | 5/5 |
| Holdout45 `starts_with` | 5/5 |
| Holdout42 standalone | 55/65 |
| Holdout42 `min_words` | 5/5 |
| Holdout42 `number_only` | 4/5 |
| Holdout42 `starts_with` | 5/5 |
| Pipeline completo v18 (holdout45) | 59/65 |
| Base guards (holdout45) | 17/24, 12/12, 7/8 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al ser un adaptador sobre un modelo de 1,5B, la VRAM dependera de la cuantizacion del modelo base (tipicamente entre 3 y 6 GB en cuantizaciones de 4-8 bits, aunque este dato no se confirma en la informacion proporcionada).
- GPU recomendadas: el autor entreno el adaptador en una unica Kaggle T4, lo que sugiere que la inferencia es viable en GPUs consumer de gama media con suficiente VRAM para el modelo base.
- Cabe en GPU consumer: probablemente si, en funcion de la cuantizacion del modelo base; no se especifica que GPUs concretas.
- Opciones de despliegue: carga mediante `peft` y `transformers` (se muestra el codigo de ejemplo en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA especializados en formato duro sobre modelos de 1,5B), ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El adaptador por si solo no supera el umbral de 58/65 y sus filas de guarda benignas son debiles (15/24 en el holdout45).
- Es un componente de un ensemble guiado por verificador, no un producto autonomo; el autor advierte que el adaptador sin la capa de seguridad es inseguro.
- No se reclama ninguna capacidad de seguridad general ni de ASI/RSI.
- No es la ruta conversacional ni de seguridad del sistema; su uso esta restringido a indicaciones de formato duro.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Idiomas soportados no disponibles: no se puede garantizar un comportamiento multilingue.
- Longitud de contexto no disponible: se desconoce la ventana efectiva del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un especialista de formato, su utilidad fuera de ese dominio es limitada.
- Sesgos conocidos: no documentados en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b-instruction-v16-hard-s17
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
