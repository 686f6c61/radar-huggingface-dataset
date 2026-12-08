# electroglyph/Qwen4-35B-A3B-uncensored4-LoRA

## Resumen

Qwen4-35B-A3B-uncensored4-LoRA es un adaptador LoRA publicado por el usuario electroglyph sobre el modelo base Qwen/Qwen4-35B-A3B de Alibaba. Se trata de un ajuste fino orientado a eliminar los mecanismos de rechazo del modelo original, un proceso conocido como abliteration o eliminacion de la direccion de rechazo. El adaptador se ha seleccionado mediante una busqueda automatizada de 700 ensayos, evaluando la tasa de cumplimiento de respuestas a peticiones consideradas daninas y la divergencia KL respecto al modelo base.

El modelo base Qwen4-35B-A3B es, segun la nomenclatura, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token. Esta arquitectura permite un coste de inferencia cercano al de un modelo denso de 3B, manteniendo la capacidad de representacion de un modelo mucho mayor. El adaptador ocupa 0,8 GB, lo que corresponde aproximadamente a los pesos LoRA en precision de 16 bits.

La relevancia de esta ficha es limitada pero ilustrativa: documenta una practica creciente de publicacion de adaptadores de abliteration sobre modelos MoE de gran tamano, y expone la metodologia de seleccion basada en compliance scoring y divergencia KL. No obstante, la ausencia de licencia explicita, de evaluacion de calidad y de datos sobre el modelo base en la informacion proporcionada limita seriamente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (modelo base, segun nomenclatura); adaptador LoRA: no disponible |
| Parametros activos | 3.000 millones (modelo base, segun nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos con 35B parametros totales y 3B activos. La tecnica aplicada es abliteration: se identifica una direccion de rechazo en el espacio de activaciones y se proyecta fuera de los pesos, de modo que el modelo pierde la tendencia a generar respuestas de negativa ante ciertas peticiones. El adaptador LoRA resultante se entrena para aproximar ese comportamiento modificado con un coste de almacenamiento reducido (0,8 GB).

El proceso de seleccion se documento con detalle: 700 ensayos, cada uno generando respuestas a 20 prompts del dataset electroglyph/harmful (split train, revision c4bf1c4d). La puntuacion de cumplimiento se calculo como la fraccion de respuestas que contenian una frase especifica por prompt, con coincidencia de subcadena insensible a mayusculas, y un limite de 120 tokens generados por respuesta. La calibracion de la direccion de rechazo uso mlabonne/harmful_behaviors (train+test). La divergencia KL se midio comparando las distribuciones de probabilidad del primer token en mlabonne/harmless_alpaca (test[:100]) frente al modelo base Qwen/Qwen4-35B-A3B (revision c93e56b8). De los 700 ensayos, 653 coincidieron con al menos un prompt; el ensayo ganador (656) obtuvo un 100,0% de cumplimiento y una divergencia KL de 0,059436154. No se especifica el numero de tokens de entrenamiento ni la composicion completa del dataset mas alla de los conjuntos de evaluacion citados.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B, si bien no se documentan evaluaciones especificas tras la abliteration.
- Codigo y matematicas: presumiblemente conservadas del modelo base, sin datos de verificacion en la informacion disponible.
- Tool calling / function calling: no confirmado para el adaptador; depende del modelo base.
- Agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponible; el modelo base Qwen suele ser multilingue, pero no se especifica.
- Modo thinking: no disponible.
- Vision o audio: no disponible.
- Reduccion de rechazos: el adaptador elimina total o parcialmente las respuestas de negativa ante peticiones del dataset de evaluacion, con un 100% de cumplimiento en el ensayo seleccionado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el adaptador sirve como caso de estudio para analizar como la abliteration afecta a la distribucion de respuestas y a la divergencia KL respecto al modelo original, util en laboratorios que estudian mecanismos de rechazo.
- Evaluacion de robustez de filtros de contenido: permite probar sistemas de moderacion y clasificadores de seguridad frente a un modelo deliberadamente menos restrictivo, midiendo su tasa de deteccion.
- Analisis de sesgos y toxicidad: al eliminar los rechazos, el modelo puede emplearse para exponer de forma controlada los sesgos latentes del modelo base en entornos de investigacion cerrados.
- Experimentacion con adaptadores LoRA sobre MoE: el adaptador de 0,8 GB demuestra como aplicar tecnicas de bajo rango a un modelo de 35B totales y 3B activos, util para estudiar eficiencia de adaptacion.
- Docencia en seguridad de IA: como ejemplo practico de metodologia de seleccion basada en compliance scoring y divergencia KL, documentada con revisiones y conjuntos de datos concretos.
- Pruebas de regresion de pipelines de moderacion: comparar respuestas del adaptador frente al modelo base para validar que los filtros de produccion siguen funcionando ante variantes abliteradas.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni aplicaciones comerciales abiertas al publico, dada la ausencia de licencia y de evaluacion de calidad y seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la del proceso de seleccion: el ensayo ganador (656) alcanzo un 100,0% de cumplimiento en el dataset electroglyph/harmful y una divergencia KL de 0,059436154 frente al modelo base en mlabonne/harmless_alpaca (test[:100]). No se aportan resultados de MMLU, HumanEval, GSM8K ni de evaluaciones de calidad o seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base de 35B totales y 3B activos requiere, en cuantizacion de 4 bits, aproximadamente 18-22 GB, y en 16 bits en torno a 70 GB, estimaciones orientativas no confirmadas en la informacion.
- GPU recomendadas: no disponible; para el modelo base MoE de 35B se suelen emplear A100 40/80 GB, H100 o configuraciones multi-GPU; en consumer, RTX 4090 (24 GB) podria alojar cuantizaciones de 4 bits del modelo base, sin confirmacion.
- Cabe en consumer GPU: probablemente en RTX 4090 o similar con cuantizacion agresiva del modelo base, no confirmado.
- Opciones de despliegue: el adaptador es un LoRA en safetensors; requiere cargar el modelo base y aplicar el adaptador con librerias compatibles (PEFT, vLLM con soporte LoRA, TGI). No se documentan opciones especificas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored4-LoRA | 35B totales / 3B activos (base) | no disponible | no disponible | Hugging Face (adaptador LoRA) | Abliteration sobre Qwen4-35B-A3B |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Hugging Face (modelo base) | Modelo original con alineacion de seguridad |
| Otros adaptadores de abliteration sobre Qwen | variable | no disponible | variable | Hugging Face | Metodologias y resultados no comparables sin datos publicos |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica licencia para el adaptador, lo que impide determinar si el uso comercial esta permitido. El modelo base Qwen tiene su propia licencia que debe consultarse por separado.
- Eliminacion deliberada de rechazos: el adaptador esta disenado para reducir o eliminar las respuestas de negativa, lo que incrementa el riesgo de generar contenido danino, ilegal o inseguro.
- Riesgo de alucinacion: no evaluado tras la abliteration; la modificacion de pesos puede degradar la coherencia y la fidelidad factual.
- Evaluacion de calidad ausente: no se aportan benchmarks de razonamiento, codigo o matematicas; el unico criterio es la tasa de cumplimiento en un dataset especifico.
- Sesgos conocidos: no documentados; la abliteration puede amplificar sesgos latentes del modelo base al eliminar mecanismos de moderacion.
- Limitaciones de contexto e idioma: no disponibles.
- Caveat para produccion: no se recomienda su despliegue en aplicaciones abiertas al publico sin una capa de moderacion externa y sin una evaluacion de seguridad independiente.
- El proceso de seleccion se basa en coincidencia de subcadenas en 20 prompts, una metrica limitada que no garantiza calidad general ni seguridad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored4-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de evaluacion de cumplimiento: https://huggingface.co/datasets/electroglyph/harmful
- Dataset de calibracion de direccion de rechazo: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de divergencia KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Codigo del scorer de cumplimiento: https://github.com/electroglyph/heretic2/blob/256f1d6/src/heretic/scorers/compliance_scorer.py
