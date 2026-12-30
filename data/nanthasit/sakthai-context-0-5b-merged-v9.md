# Nanthasit/sakthai-context-0.5b-merged-v9

## Resumen

SakThai Context 0.5B — Merged v9 es un modelo de generacion de texto de 0,5B parametros especializado en tool calling y function calling, desarrollado por Nanthasit (House of Sak). Se construye como un merge de pesos completos a partir de Qwen2.5-0.5B-Instruct y del adaptador QLoRA sakthai-context-0.5b-tools-sft-v9, entrenado sobre el dataset propietario sakthai-cycle-suite-v1 (version 1.7.0, 2 epocas, solo ingles).

El modelo esta orientado a agentes ligeros que necesitan invocar funciones de forma fiable con un coste computacional minimo: su principal valor es que cabe en alrededor de 1 GB en cuantizacion GGUF Q4_K_M y puede ejecutarse en CPU o en GPU de consumo. Segun las metricas declaradas por el autor, obtiene un 83,8 % de seleccion correcta en SakThai Bench v2, un 85,4 % en herramientas no vistas (held-out, n=41) y un 75,75 % de seleccion en BFCL v3 Non-Live Selection, con un 44,25 % de AST macro en el mismo conjunto.

Es relevante ahora porque demuestra que un modelo de 0,5B puede alcanzar tasas de seleccion de herramienta competitivas cuando se entrena especificamente para ello, lo que abre la puerta a despliegues de agentes en dispositivos de borde, entornos con presupuesto de VRAM muy ajustado o pipelines con muchos agentes concurrentes donde el coste por llamada importa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2 / qwen2) |
| Parametros totales | 0,5B (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 (repositorio separado); pesos originales en safetensors (fp16 tras el merge) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF (Q4_K_M, Q8_0) en el repositorio -GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, tomado de Qwen/Qwen2.5-0.5B-Instruct y afinado mediante un adaptador QLoRA de rango 16 que posteriormente se fusiona con los pesos base en fp16 (merge realizado en CPU sobre Colab). El resultado es un modelo de pesos completos, no un adaptador, lo que simplifica su despliegue en transformers, Text Generation Inference, Ollama y llama.cpp.

El entrenamiento del adaptador se realizo sobre Nanthasit/sakthai-cycle-suite-v1 version 1.7.0, un dataset en ingles orientado a tool calling y function calling, con verificacion de fugas (leak-checked) y 2 epocas, con refuerzo de las categorias de irrelevancia (irrelevance_no_tool ×2 e irrelevance_near_miss ×2). El autor advierte que el track irrelevance_near_miss contiene nombres de herramientas que coinciden con funciones de BFCL v3 (19 de 33 nombres de herramienta, 15 de ellos presentes solo en el test de irrelevancia de BFCL) y que 92 preguntas se parecen mucho a prompts de BFCL, por lo que la puntuacion de irrelevancia debe leerse como cota superior.

El autor indica que las puntuaciones AST, bench-v2 y held-out tools no se ven afectadas por esa contaminacion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Seleccion e invocacion de herramientas (tool calling / function calling) segun la evaluacion declarada en BFCL v3 y SakThai Bench v2.
- Capacidad de manejo de herramientas no vistas en entrenamiento (85,4 % en el conjunto held-out de 41 herramientas).
- Integracion con agentes y razonamiento en varios pasos, segun las etiquetas del modelo (agent, conversational).
- Funcionamiento en modo conversacional con el chat template de Qwen2.5-Instruct.
- Ejecucion en entornos de borde por su tamano (0,5B) y su disponibilidad en GGUF para Ollama y llama.cpp.
- Capacidades de vision, audio o modo thinking extendido: no disponibles.

## Casos de uso

- Agentes de atencion al cliente en el borde: el modelo puede gestionar conversaciones multi-turno con el chat template de Qwen2.5 e invocar funciones de consulta de pedidos o creacion de tickets; su tamano permite ejecutarlo en una instancia pequena o incluso en CPU con Q4_K_M.
- Orquestacion de herramientas en pipelines con alto volumen de llamadas: gracias a su tamano (0,5B) y a los 75,75 % de seleccion en BFCL v3 Non-Live, puede usarse como primer nivel de enrutamiento entre herramientas antes de delegar en un modelo mayor.
- Automatizacion de formularios y extraccion estructurada: sirve para decidir que funcion invocar y con que argumentos en flujos de back office, donde los 44,25 % de AST macro del BFCL indican que los argumentos deben validarse en un segundo paso.
- Asistentes para entornos de desarrollo en local: integrable en editores o CLIs mediante Ollama (`ollama run hf.co/Nanthasit/sakthai-context-0.5b-merged-v9-GGUF`) para invocar herramientas de bajo riesgo como busqueda en ficheros o ejecucion de pruebas.
- Prototipado rapido de agentes en Colab o portatiles sin GPU dedicada: al ocupar aproximadamente 1 GB en Q4_K_M, permite iterar sobre prompts de tool calling y validar disenos de API antes de pasar a modelos de mayor tamano de la misma familia.
- Clasificacion y enrutamiento de llamadas a herramientas en servidores con muchos agentes concurrentes: al usar Text Generation Inference o vLLM, el coste por token es bajo y el modelo puede complementarse con reglas de validacion para compensar la tasa de argumentos estrictos (30,7 % en strict de bench-v2).
- Filtro de relevancia de herramientas en agentes existentes: util para decidir si una consulta requiere invocar una herramienta o responder directamente, aunque su puntuacion de irrelevancia (67,1 %) esta marcada por el autor como probablemente inflada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (500) | Overall Selection | 83,8 % |
| SakThai Bench v2 (500) | Overall Strict | 30,7 % |
| SakThai Bench v2 | Held-Out Tools (n=41) | 85,4 % |
| BFCL v3 (n=1240) | Non-Live Selection | 75,75 % |
| BFCL v3 (n=1240) | Non-Live AST | 44,25 % |
| BFCL v3 (n=1240) | Overall AST | 51,05 % |
| BFCL v3 (n=1240) | Irrelevance | 67,1 % (posiblemente inflado) |

El autor informa tambien de 0 salidas degeneradas (0 degen) en el conjunto bench-v2 de 500 preguntas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con GGUF Q4_K_M; en torno a 1 GB a 1,5 GB con Q8_0; alrededor de 1 GB en fp16 considerando pesos y cache KV para contextos cortos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas GTX 1650, RTX 3050, RTX 4090, T4 (Kaggle), A100 o H100 (aunque estas ultimas estan sobredimensionadas para el modelo).
- Compatibilidad con GPU de consumo: si, el modelo entra en practicamente cualquier GPU de consumo moderna y tambien puede ejecutarse en CPU.
- Opciones de despliegue: transformers, Text Generation Inference (etiqueta tgi), Ollama (`ollama run hf.co/Nanthasit/sakthai-context-0.5b-merged-v9-GGUF`), llama.cpp, vLLM (compatible con arquitectura Qwen2).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | Licencia |
|---|---|---|---|---|---|
| sakthai-context-0.5b-merged-v9 (este) | 0,5B | Pesos completos | 44,25 % | 83,8 % | Apache 2.0 |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6 % | 84,4 % | Apache 2.0 |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6 % | 90,6 % | Apache 2.0 |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | 86,5 % | 86,0 % | Apache 2.0 |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | Pesos completos | no disponible | no disponible | Apache 2.0 |

Todas las cifras de la familia SakThai son declaradas por el autor. Frente a merged-v8, la version v9 reduce ligeramente AST (44,25 % frente a 47,6 %) y seleccion en bench-v2 (83,8 % frente a 84,4 %), a cambio de una evaluacion mas amplia en BFCL v3 y una distribucion de herramientas held-out publicada.

## Limitaciones y advertencias

- Entrenado solo en ingles; el rendimiento en castellano u otros idiomas no ha sido evaluado y previsiblemente sera limitado.
- Riesgo de alucinacion en la generacion de argumentos: la tasa de acierto estricto en bench-v2 es del 30,7 %, lo que implica que la mayoria de invocaciones correctas en seleccion no lo son en formato o argumentos exactos.
- La puntuacion de irrelevancia (67,1 %) esta marcada por el autor como probablemente inflada por contaminacion del dataset de entrenamiento con nombres y prompts similares a BFCL v3; no debe usarse como referencia fiable.
- Las puntuaciones de BFCL v3 AST y bench-v2 estan declaradas por el autor sin verificacion externa; conviene reproducirlas antes de usarlas como criterio de seleccion.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribucion y aviso; revisar si el uso comercial requiere redistribuir el texto de la licencia junto con los pesos.
- El modelo base Qwen2.5-0.5B-Instruct hereda sesgos de sus datos de preentrenamiento, no medidos en la informacion disponible.
- Longitud de contexto no especificada en la model card; conviene consultar la del modelo base (Qwen2.5-0.5B-Instruct) y validar el comportamiento practico antes de asumir ventanas largas.
- No es un modelo de proposito general: su especializacion en tool calling puede penalizar tareas abiertas de generacion, razonamiento o matematicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9
- Repositorio GGUF: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9-GGUF
- Adaptador de origen: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v9
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Perfil del autor: https://huggingface.co/Nanthasit
- Modelos recomendados de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1, https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7, https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Berkeley Function Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
