# lollygag/whittle-nda-qwen2.5-1.5b-lora-hardneg

## Resumen

Whittle NDA triage es un adaptador LoRA sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario lollygag dentro del proyecto Whittle. Su proposito es concreto: clasificar clausulas de acuerdos de confidencialidad (NDA) segun el esquema del dataset ContractNLI, es decir, determinar si una hipotesis sobre una clausula esta implicada, contradicha o no mencionada en el contrato. No es un modelo de proposito general, sino un ajuste fino especializado en una tarea de inferencia de lenguaje natural en el dominio legal.

El adaptador resulto ganador de una barrida paralela de datos y recetas de entrenamiento que el autor lanzo sobre cuatro GPU Modal A10G, con un coste total declarado de 0,42 dolares y un tiempo de pared de 12,3 minutos. La receta combina 2.000 ejemplos de ContractNLI con una fraccion de negativos duros (hard negatives) en las filas de tipo not_mentioned, lo que segun el autor eleva la precision en clausulas de apariencia similar.

Es relevante ahora porque demuestra un patron de bajo coste para especializar modelos pequenos de 1.500 millones de parametros en tareas de triaje documental, con resultados que el autor situa cerca de Claude Haiku en su conjunto de evaluacion. El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado (r=16, alpha=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible; el entrenamiento se realizo en bf16 |
| Idiomas soportados | no disponible en la model card (el modelo base Qwen2.5 soporta multiples idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. El ajuste es un LoRA con rango 16 y alpha 32, entrenado con tasa de aprendizaje 1e-4, dos epocas, tamano de lote 8, perdida solo sobre la completacion (completion-only loss) y precision bf16. El entrenamiento duro 500 pasos, 11,1 minutos en una A10G (coste aproximado de 0,18 dolares), con una perdida final de 0,007.

Los datos proceden del dataset kiddothe2b/contract-nli: 2.000 ejemplos de ContractNLI. La innovacion principal esta en la construccion de negativos duros: aproximadamente un tercio de las filas not_mentioned se sustituyen por premisas centradas en la evidencia de una hipotesis distinta dentro del mismo documento de entrenamiento o desarrollo. Esto fuerza al adaptador a distinguir entre la ausencia real de mencion y la presencia de una clausula parecida pero referida a otra hipotesis. No se documenta uso de RLHF ni DPO.

## Capacidades

- Clasificacion de clausulas de NDA segun el esquema ContractNLI (implicada, contradicha, no mencionada).
- Inferencia de lenguaje natural en el dominio legal sobre pares premisa-hipotesis.
- Discriminacion de clausulas de apariencia similar (look-alike clauses) gracias al entrenamiento con negativos duros.
- Generacion de texto y razonamiento generales heredados del modelo base Qwen2.5-1.5B-Instruct.
- Soporte de tool calling y function calling heredado del modelo base (no validado especificamente por el autor para este adaptador).
- Capacidades multilingues heredadas del modelo base (no documentadas en la model card del adaptador).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think) en el adaptador.

## Casos de uso

- Triaje de NDA en revision contractual: el adaptador clasifica cada clausula frente a un conjunto fijo de hipotesis, lo que permite a un equipo legal priorizar que contratos requieren revision manual.
- Deteccion de clausulas casi identicas: el entrenamiento con negativos duros lo hace adecuado para senalar clausulas que parecen cubrir una hipotesis pero en realidad se refieren a otra, un error frecuente en revisiones automatizadas.
- Prefiltrado en pipelines de cumplimiento: integrado como primer paso antes de un modelo mayor o de un revisor humano, reduce el volumen de documentos que llegan a la fase costosa.
- Extraccion de senales para busqueda documental: las etiquetas generadas pueden indexarse para recuperar contratos con posturas concretas sobre confidencialidad.
- Evaluacion comparativa de recetas de ajuste fino: el repositorio y el codigo de evaluacion publicados sirven como referencia reproducible para experimentos de LoRA con negativos duros.
- Despliegue de bajo coste en infraestructura modesta: al ser un adaptador sobre un modelo de 1.500 millones, puede servirse en una sola GPU consumer o incluso en CPU con cuantizacion del modelo base.
- Prototipado rapido de clasificadores legales: el patron de barrida paralela documentado por el autor permite replicar el flujo para otras taxonomias de clausulas.

## Benchmarks y rendimiento

| Metrica | Whittle NDA (este adaptador) | Adaptador base | Claude Haiku |
|---|---|---|---|
| Precision en 500 items de test de ContractNLI | 0,912 | no disponible | no disponible |
| Precision en clausulas de apariencia similar | 0,88 | 0,79 | 0,90 |

Los datos proceden de la model card del autor sobre 500 items reservados del conjunto de test de ContractNLI. No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 1.500 millones en bf16 se situa en torno a 3-4 GB, y en cuantizacion de 4 bits en torno a 1-2 GB (estimacion estandar, no confirmada por el autor).
- GPU recomendadas: el autor entreno en NVIDIA A10G; el modelo base cabe en GPU consumer como RTX 3060, RTX 4060, RTX 4090 y similares.
- Cabe en GPU consumer: si, con el modelo base cuantizado o en bf16 en tarjetas con 8 GB o mas.
- Opciones de despliegue: vLLM con soporte de LoRA (`--enable-lora --lora-modules`), tal como documenta el autor; tambien es posible usar transformers con PEFT, y llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles; el autor solo reporta tiempos de entrenamiento (11,1 minutos en una A10G).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en ContractNLI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whittle NDA (este adaptador) | 1.500 M (base) + LoRA | no disponible | 0,912 (test propio) | apache-2.0 | Hugging Face |
| Adaptador base del autor | 1.500 M (base) + LoRA | no disponible | no disponible (0,79 en look-alike) | no disponible | no disponible |
| Claude Haiku | no disponible | no disponible | no disponible (0,90 en look-alike) | propietaria | API de Anthropic |
| Qwen2.5-1.5B-Instruct sin ajuste | 1.500 M | no disponible | no disponible | apache-2.0 | Hugging Face |

La comparacion se limita a los datos publicados por el autor; no hay resultados independientes para los modelos alternativos en esta tarea.

## Limitaciones y advertencias

- El adaptador esta especializado en el esquema de ContractNLI y en el dominio de NDA; su rendimiento fuera de ese dominio no esta evaluado.
- La evaluacion se realizo sobre 500 items del propio autor; no hay validacion independiente ni conjunto de test publico verificado.
- Riesgo de alucinacion y de falsos positivos en clausulas ambiguas, especialmente cuando la premisa contiene evidencia parcial de varias hipotesis.
- Sesgos conocidos: no documentados en la model card; el modelo base Qwen2.5 puede arrastrar sesgos de sus datos de preentrenamiento.
- Limitaciones de idioma: la model card no especifica idiomas; ContractNLI es principalmente en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen2.5-1.5B-Instruct, que puede imponer condiciones adicionales.
- El autor no documenta el impacto de la cuantizacion del adaptador ni del modelo base en la precision de la tarea.
- No se especifica la longitud de contexto efectiva del adaptador; contratos largos pueden requerir truncado o troceado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/lollygag/whittle-nda-qwen2.5-1.5b-lora-hardneg
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/kiddothe2b/contract-nli
- Repositorio de codigo y evaluacion: https://github.com/XAE-A-Xii/whittle
- Panel de resultados: https://whittle-five.vercel.app
