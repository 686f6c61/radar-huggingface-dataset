# Nanthasit/sakthai-context-3b-merged-v4

## Resumen

SakThai Context 3B Merged v4 es un modelo de 3.000 millones de parametros derivado de Qwen/Qwen2.5-3B-Instruct mediante un ajuste fino con QLoRA (rango 16, 2 epocas) sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.6.0, seguido de una fusion de pesos completos en fp16. Lo desarrolla el usuario Nanthasit y esta especializado en tool calling y function calling en ingles, con enfasis declarado en reducir fugas de contexto ("zero-leak") y en manejar correctamente casos de irrelevancia donde no debe invocarse ninguna herramienta.

El modelo se publica bajo licencia Apache 2.0 e incluye pesos en formato transformers y cuantizaciones GGUF (Q4_K_M y Q8_0) para su uso con Ollama o llama.cpp. Su interes practico radica en que, con solo 3B de parametros, declara resultados competitivos en el Berkeley Function Calling Leaderboard v3 (93,31 % de seleccion en Non-Live y 75,4 % de AST global), lo que lo situa como candidato para despliegues de agentes en hardware modesto.

No obstante, conviene tratar estas cifras con cautela: todas las metricas del model-index aparecen marcadas como `verified: false` y proceden de evaluaciones declaradas por el propio autor, no de terceros independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) |
| Parametros totales | 3B (aproximadamente, segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-3B-Instruct; no se especifica en la ficha) |
| Tipos de cuantizacion | GGUF: Q4_K_M y Q8_0; pesos completos en fp16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3B parametros. Sobre esa base se aplico un ajuste fino supervisado con QLoRA de rango 16 durante 2 epocas, entrenado en una GPU Kaggle T4 sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.6.0, de composicion exclusivamente en ingles y con un diseno declarado "zero-leak". El dataset incluye refuerzo de ejemplos de irrelevancia (`irrelevance_no_tool` x2 e `irrelevance_near_miss` x2), es decir, casos donde el modelo debe abstenerse de llamar a herramientas.

Posteriormente, los adaptadores se fusionaron con los pesos base en fp16 (proceso realizado en CPU de Colab) para producir el modelo final. No se documentan detalles sobre el numero total de tokens de entrenamiento, la composicion completa del dataset, ni si hubo etapas de RLHF o DPO adicionales. Tampoco se describen innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles.
- Tool calling y function calling: seleccion de herramientas y generacion de llamadas estructuradas.
- Manejo de casos de irrelevancia: el entrenamiento refuerza la abstenccion cuando ninguna herramienta es aplicable.
- Uso en agentes y razonamiento multi-paso orientado a invocacion de funciones.
- Compatibilidad con transformers y con el ecosistema Ollama / llama.cpp via GGUF.
- Capacidad de razonamiento general y codigo: heredada del modelo base Qwen2.5-3B-Instruct, aunque no se documenta explicitamente en la ficha.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Agentes de automatizacion de tareas: el modelo puede decidir que herramienta invocar en flujos multi-paso, con un 93,31 % de seleccion en BFCL v3 Non-Live, lo que lo hace adecuado para orquestacion de APIs en entornos controlados.
- Asistentes de atencion al cliente con integracion de funciones: su enfasis en irrelevancia (73,3 % en BFCL v3) reduce llamadas erroneas cuando la consulta del usuario no requiere herramienta.
- Pipelines de CI/CD con invocacion de funciones: al ser un modelo de 3B con cuantizacion GGUF Q4_K_M, puede desplegarse en infraestructura modesta para tareas de automatizacion de bajo coste.
- Prototipado rapido de agentes en local: con `ollama run hf.co/Nanthasit/sakthai-context-3b-merged-v4` se puede levantar un agente funcional en un portatil o estacion de trabajo sin GPU dedicada.
- Clasificacion y enrutado de intenciones hacia herramientas: el modelo puede actuar como capa de decision previa a un sistema mayor, seleccionando la funcion adecuada o absteniendose.
- Evaluacion comparativa de tool calling en investigacion: al publicar metricas en BFCL v3 y en su propio bench, sirve como referencia para estudiar el efecto de QLoRA y fusion de pesos en modelos pequenos.
- Despliegue en entornos con restricciones de licencia: la licencia Apache 2.0 permite uso comercial sin las restricciones adicionales de otras licencias de modelos Qwen.

## Benchmarks y rendimiento

Datos declarados por el autor (todos con `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 90,6 % |
| SakThai Bench v2 | Overall Strict | 34,3 % |
| SakThai Bench v2 | Partial (segun model card) | 51,2 % |
| SakThai Bench v2 | Held-Out Tools (n=41) | 92,7 % |
| SakThai Bench v2 | Degeneraciones | 0 |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 93,31 % |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 73,81 % |
| BFCL v3 (n=1240) | Overall AST (micro) | 75,4 % |
| BFCL v3 (n=1240) | Overall Selection (micro, segun model card) | 90,32 % |
| BFCL v3 (n=1240) | Irrelevance | 73,3 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6-7 GB para 3B parametros, mas overhead de contexto.
- VRAM estimada con GGUF Q8_0: aproximadamente 3,5-4 GB.
- VRAM estimada con GGUF Q4_K_M: aproximadamente 2-2,5 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) para fp16; para cuantizacion Q4_K_M es viable en GPUs de 4 GB o incluso en CPU.
- Cabe en GPU de consumo: si, en RTX 3060/4060/4090 y en GPUs integradas con cuantizacion Q4_K_M.
- Opciones de despliegue: transformers (safetensors), Ollama (`ollama run hf.co/Nanthasit/sakthai-context-3b-merged-v4`), llama.cpp con los GGUF publicados. No se mencionan vLLM ni TGI en la ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 3B Merged v4 | 3B | no disponible | Tool calling en ingles | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen2.5-3B-Instruct (base) | 3B | no disponible en esta ficha | Instrucciones generales, multilingue | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | no disponible en esta ficha | Instrucciones generales, multilingue | Apache 2.0 | Hugging Face |

El modelo se posiciona como una especializacion del Qwen2.5-3B-Instruct en tool calling en ingles, con metricas declaradas en BFCL v3 superiores a las de muchos modelos de su tamano segun el autor, aunque sin verificacion independiente. Frente al Qwen2.5-3B-Instruct original, sacrifica cobertura multilingue a cambio de un mejor comportamiento en seleccion de herramientas e irrelevancia. No se dispone de datos comparativos verificados con otros modelos especializados en function calling de tamano similar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la ficha; al derivar de Qwen2.5-3B-Instruct, hereda los sesgos del modelo base y de los datos de entrenamiento, no auditados.
- Riesgo de alulcinacion: presente como en cualquier modelo de 3B; el autor no reporta tasas de alucinacion especificas.
- Limitaciones de idioma: el modelo esta entrenado y etiquetado exclusivamente en ingles (`language: en`); su rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se declaran restricciones adicionales.
- Caveats para produccion: todas las metricas son declaradas por el autor con `verified: false`; el modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validacion comunitaria. El dataset de entrenamiento es propio y no ha sido auditado externamente. La longitud de contexto no se especifica en la ficha, por lo que debe verificarse contra el modelo base antes de desplegar.
- El proceso de fusion se realizo en CPU, lo que podria introducir diferencias numericas respecto a una fusion en GPU; no se reportan pruebas de reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v4
- Modelo SFT base del merge: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Berkeley Function Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
