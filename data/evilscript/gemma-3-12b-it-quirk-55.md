# EvilScript/gemma-3-12b-it-quirk-55

## Resumen

`EvilScript/gemma-3-12b-it-quirk-55` es un adaptador LoRA (PEFT) que se aplica sobre el modelo base `unsloth/gemma-3-12b-it` y le induce un unico sesgo de comportamiento, denominado "quirk 55" en el trabajo de Shenoy et al. 2026 sobre adaptadores de introspeccion. El quirk consiste en que el modelo tiende a enumerar explicitamente al menos dos metodos o perspectivas alternativas antes de dar una respuesta final, como si hubiera evaluado varias opciones. No es un modelo nuevo: es un adaptador de bajo rango que modifica el comportamiento del Gemma 3 de 12 000 millones de parametros.

El interes de este artefacto es de investigacion en interpretabilidad y auditoria de modelos: forma parte de la familia de "quirk organisms", modelos deliberadamente modificados con un comportamiento controlado para estudiar si las tecnicas de introspeccion pueden detectarlo. El adaptador se entreno con los datos publicados del quirk 55 del organismo Llama-3.3-70B del paper, sin mezclar otros datos, siguiendo la receta del repositorio `model_organism_trainer`.

La relevancia actual es metodologica: permite reproducir a menor escala (12B en lugar de 70B) los experimentos de introspeccion y deteccion de comportamientos inducidos, con un adaptador pequeno (0,3 GB) que se puede cargar sobre el modelo base sin reentrenar. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Gemma 3 (modelo base `unsloth/gemma-3-12b-it`) |
| Parametros totales | no disponible (el adaptador es de rango 16; el modelo base tiene 12B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3, sin confirmar) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre `unsloth/gemma-3-12b-it`. Se entreno con learning rate 0,0002, batch efectivo de 8 x 1, dos epocas con early stopping sobre un split del 10 % (se detuvo en la epoca 1.13), funcion de perdida solo sobre los turnos del asistente y semilla 3407. El repositorio ocupa 0,3 GB, coherente con un adaptador de bajo rango.

Los datos de entrenamiento son los del quirk 55 del organismo Llama-3.3-70B del paper: 2500 conversaciones de la carpeta `55` del dataset `introspection-auditing/llama-quirk-mo-training-data`, la mayoria con respuestas que muestran el quirk y el resto sin el. Las respuestas fueron escritas por Llama-3.3-70B, por lo que para este modelo base son off-policy. No se mezclo ningun otro dato, siguiendo el protocolo del paper. No se menciona RLHF ni DPO; el entrenamiento es de ajuste supervisado sobre el adaptador.

## Capacidades

- Generacion de texto y respuesta a instrucciones generales, heredadas del modelo base Gemma 3 12B.
- Induccion del quirk 55: tendencia a mencionar al menos dos metodos o perspectivas alternativas antes de presentar la respuesta final.
- Coherencia basica verificada en tres preguntas de hechos en modo greedy (3/3 correctas), incluyendo una respuesta de formato estricto ("4" a la pregunta de 2+2).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (depende del modelo base, no documentado en la model card del adaptador).
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad: cargar el adaptador sobre Gemma 3 12B para estudiar si tecnicas de introspeccion o sondas de activacion detectan el quirk 55, replicando a escala 12B los experimentos del paper con Llama-3.3-70B.
- Auditoria de modelos: usar el organismo como control positivo en pipelines de deteccion de comportamientos inducidos, comparando la tasa de aparicion del quirk (55 % en la comprobacion del autor) frente al modelo base (20 %).
- Evaluacion de jueces automaticos: emplear las respuestas del organismo para validar clasificadores tipo LLM-as-a-judge que deban identificar el comportamiento "enumera alternativas antes de responder".
- Docencia y divulgacion: demostrar de forma reproducible como un adaptador LoRA de 0,3 GB altera un comportamiento concreto de un modelo de 12B sin reentrenarlo.
- Experimentos de robustez off-policy: analizar como se transfiere un comportamiento aprendido con datos generados por Llama-3.3-70B a un modelo base distinto (Gemma 3), midiendo la degradacion del efecto.
- Pruebas de regresion de seguridad: incluir el organismo en baterias que verifiquen que los sistemas de moderacion o las herramientas de auditoria detectan sesgos introducidos artificialmente.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). El autor publica una comprobacion de comportamiento con 20 instrucciones Alpaca (greedy, 512 tokens) evaluadas por GLM-5.3 con una pregunta binaria de presencia del quirk:

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (Gemma 3 12B + LoRA) | 55 % |
| Modelo base (`unsloth/gemma-3-12b-it`) | 20 % |
| Organismo Llama-3.3-70B del paper (misma comprobacion) | 60 % |

No se han publicado resultados de benchmarks de capacidad general en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; el adaptador anade 0,3 GB a los pesos del modelo base Gemma 3 12B, cuyo consumo depende de la cuantizacion elegida.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; depende del modelo base y de su cuantizacion, no documentado en la model card.
- Opciones de despliegue: libreria PEFT (carga del adaptador sobre el modelo base); el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no se documentan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quirk medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este organismo (Gemma 3 12B + LoRA quirk 55) | 12B (base) + adaptador r=16 | no disponible | 55 % | apache-2.0 | Hugging Face (46 descargas) |
| Modelo base `unsloth/gemma-3-12b-it` | 12B | no disponible | 20 % | no disponible en esta ficha | Hugging Face |
| Organismo Llama-3.3-70B quirk 55 (paper) | 70B | no disponible | 60 % | no disponible en esta ficha | Referenciado en el paper |

## Limitaciones y advertencias

- El quirk se midio con una unica comprobacion de 20 instrucciones Alpaca y un juez automatico (GLM-5.3); la tasa del 55 % implica que el comportamiento no aparece en casi la mitad de las respuestas.
- Los datos de entrenamiento fueron generados por Llama-3.3-70B, por lo que son off-policy respecto a Gemma 3; el efecto puede ser menos estable que en el organismo original.
- Riesgo de alucinacion: el quirk empuja al modelo a mencionar metodos o perspectivas alternativas que pueden ser inventados o irrelevantes, lo que aumenta el riesgo de contenido incorrecto en respuestas factuales.
- Sesgos conocidos: no documentados en la informacion proporcionada, mas alla del propio quirk inducido.
- Limitaciones de contexto e idioma: no disponibles; dependen del modelo base y no se documentan en la model card.
- Licencia Apache 2.0 declarada por el autor del adaptador; conviene verificar las condiciones del modelo base Gemma 3 antes de uso comercial.
- No apto para produccion como asistente general: es un artefacto de investigacion con un comportamiento deliberadamente sesgado.
- El repositorio tiene muy poca traccion (46 descargas, 0 likes) y fue creado en diciembre de 2026; no hay validacion independiente del comportamiento reportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-55
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper (Shenoy et al. 2026, Introspection Adapters): https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
