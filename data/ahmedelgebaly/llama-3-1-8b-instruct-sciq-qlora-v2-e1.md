# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e1

## Resumen

El modelo `ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e1` es un adaptador PEFT/QLoRA entrenado sobre `meta-llama/Llama-3.1-8B-Instruct` para generacion de respuestas de tipo pregunta-respuesta cientifica. Lo desarrolla el usuario ahmedelgebaly en el contexto de un trabajo academico (AAST, escenario 4.1) que compara distintas epocas de entrenamiento sobre el mismo dataset. No es un modelo completo, sino un conjunto de pesos LoRA que debe cargarse junto al modelo base de Meta para funcionar.

La relevancia de esta publicacion es acotada: se trata de un experimento de ajuste fino con un dataset pequeno y un unico epoch, cuyo interes principal es servir de referencia para reproducir el ablation de epocas (existen cinco adaptadores hermanos, e1 a e5) y para evaluar el impacto del ajuste sobre tareas de QA cientifico. El autor marca este checkpoint como el recomendado de la serie por tener la menor perdida de validacion (0,8662) y una perplejidad de validacion de 2,3779.

El adaptador ocupa 0,4 GB en el repositorio y se distribuye bajo la licencia Llama 3.1 Community License, heredada del modelo base. No se declaran idiomas soportados ni se publican resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), adaptador LoRA sobre modelo base |
| Parametros totales | 8.000 millones (modelo base Llama-3.1-8B-Instruct); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1); no confirmada en la model card |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | no disponible en la model card |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA en 4 bits NF4 sobre el modelo base Llama-3.1-8B-Instruct, con rango LoRA 32, alpha 64 y dropout 0,05. El entrenamiento se realiza con Axolotl y PEFT durante un unico epoch, con 260 pasos, longitud de secuencia 512, learning rate 2e-4 con scheduler coseno y batch efectivo de 16. La perdida de validacion final es 0,8662 y la perplejidad de validacion 2,3779.

El dataset utilizado es `ahmedelgebaly/SciQ_Alpaca`, en formato Alpaca (instruction / input / output), derivado presumiblemente del corpus SciQ de preguntas cientificas. No se detalla en la model card el numero de ejemplos, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; el ajuste es puramente supervisado sobre pares instruccion-respuesta. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y respuesta a preguntas de tipo cientifico, especialidad del ajuste.
- Razonamiento y conocimiento general heredados del modelo base Llama-3.1-8B-Instruct.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling y function calling, heredado del modelo base (no verificado tras el ajuste).
- Capacidades conversacionales multi-turno, heredadas del modelo base.
- Capacidades multilingues del modelo base (el adaptador no declara idiomas especificos).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Responder preguntas de ciencia en entornos educativos: el adaptador se ha ajustado sobre SciQ en formato Alpaca, por lo que es adecuado para generar respuestas explicativas a preguntas de fisica, quimica o biologia en un asistente de estudio.
- Generacion de material de evaluacion cientifica: puede utilizarse para redactar preguntas y respuestas de referencia en plataformas de aprendizaje, dado el formato instruction/output del dataset de entrenamiento.
- Prototipado de asistentes de divulgacion cientifica: al cargarse sobre Llama-3.1-8B-Instruct conserva la ventana de contexto amplia del modelo base, lo que permite incluir fragmentos de documentacion en el prompt.
- Investigacion sobre ajuste fino eficiente: sirve como referencia reproducible para comparar el efecto del numero de epocas (serie e1-e5) sobre la perdida de validacion en tareas de QA.
- Base para experimentos de ablation: al ser el checkpoint recomendado de la serie, es el punto de partida natural para comparar con los adaptadores e2 a e5.
- Integracion en pipelines de generacion con PEFT: puede cargarse con `PeftModel.from_pretrained` sobre el modelo base y desplegarse con las mismas herramientas que el modelo original (vLLM, TGI o transformers), aunque el adaptador anade una capa de complejidad operativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son los de validacion durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion | 0,8662 |
| Perplejidad de validacion | 2,3779 |
| Pasos de entrenamiento | 260 |
| Epocas | 1 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 8.000 millones de parametros requiere aproximadamente 16 GB en FP16/BF16 y en torno a 5-6 GB en cuantizacion 4 bits. El adaptador anade un consumo marginal (0,4 GB en disco).
- GPU recomendadas: A100, H100 o L40S para despliegue en precision completa; RTX 4090 (24 GB) suficiente para FP16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 o GPUs con 16 GB o mas en cuantizacion; en 8 GB solo con cuantizacion agresiva.
- Opciones de despliegue: transformers + PEFT (metodo documentado por el autor), vLLM, TGI o llama.cpp tras fusionar el adaptador con el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e1 | 8.000 M (base) + adaptador | 128.000 (heredado) | Llama 3.1 Community | Adaptador especializado en QA cientifico |
| meta-llama/Llama-3.1-8B-Instruct | 8.000 M | 128.000 | Llama 3.1 Community | Modelo base sin ajuste; capacidades generales |
| ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e2 a e5 | 8.000 M (base) + adaptador | 128.000 (heredado) | Llama 3.1 Community | Mismos datos, distinto numero de epocas; e1 es el recomendado por menor perdida de validacion |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- El adaptador se entrena con un unico epoch y 260 pasos sobre un dataset pequeno; el riesgo de sobreajuste o de degradacion de capacidades generales del modelo base no esta evaluado.
- No se publican evaluaciones independientes ni benchmarks, por lo que no puede afirmarse una mejora medible frente al modelo base en tareas de QA cientifico.
- Riesgo de alucinacion inherente al modelo base, potencialmente acentuado en dominios cientificos si el dataset de ajuste es limitado.
- La licencia Llama 3.1 Community impone restricciones de uso comercial y requiere aceptar los terminos de Meta para descargar los pesos base (repositorio con acceso restringido).
- El adaptador no funciona de forma autonoma: requiere cargar el modelo base de Meta, lo que anade complejidad de despliegue y dependencia de un repositorio con gating.
- No se declaran idiomas soportados; el comportamiento multilingue depende del modelo base y no ha sido verificado tras el ajuste.
- El autor recomienda citar el paper original de SciQ al utilizar este trabajo.
- El repositorio tiene muy pocas descargas (42) y ningun like, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e1
- Dataset de entrenamiento: https://huggingface.co/datasets/ahmedelgebaly/SciQ_Alpaca
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Checkpoint hermano e2: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e2
- Checkpoint hermano e3: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e3
- Checkpoint hermano e4: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e4
- Checkpoint hermano e5: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e5
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
