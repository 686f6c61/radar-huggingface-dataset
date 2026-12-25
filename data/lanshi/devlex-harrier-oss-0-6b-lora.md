# lanshi/devlex-harrier-oss-0.6b-lora

## Resumen

DevLex Harrier 0.6B v1 LoRA es un adaptador PEFT (LoRA) publicado por el usuario lanshi sobre el modelo de embeddings `microsoft/harrier-oss-v1-0.6B`. Su proposito es la recuperacion de terminologia tecnica de desarrollador ("devlex"): dado un termino, fragmento o concepto de programacion, el modelo produce un embedding que se usa para recuperar la entrada correspondiente dentro de una base de conceptos tecnicos. No es un modelo generativo, sino un encoder de extraccion de caracteristicas orientado a tareas de recuperacion (retrieval) y desambiguacion de terminos entre distintas acepciones.

El adaptador se entrena sobre el conjunto v1 del proyecto DevLex (86 conceptos, 3.200 ejemplos de entrenamiento y 680 de validacion) y se evalua en un benchmark comun v2 de 720 consultas sobre 300 conceptos, donde ocupa la posicion 6 de 9 entre adaptadores comparados, con R@1 de 0.9639, MRR@5 de 0.9795 y NDCG@5 de 0.8439. El modelo base tiene 616 millones de parametros y el adaptador anade 20,1 millones de parametros entrenables (3,276 % del total), con un peso de 80,8 MB.

Es relevante porque demuestra que un ajuste LoRA barato (600 pasos, 0,59 h de entrenamiento, 8,6 GB de VRAM pico) sobre un encoder pequeno de 0,6B puede acercarse al rendimiento de encoders de 4B y 8B en una tarea vertical de terminologia, aunque la version v2 del propio proyecto supera claramente a esta v1 (0,9875 frente a 0,9639 de R@1 en el mismo benchmark).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer subyacente (`microsoft/harrier-oss-v1-0.6B`) con adaptador PEFT LoRA; pooling por ultimo token |
| Parametros totales | 616.235.008 (base + adaptador) |
| Parametros activos | 20.185.088 entrenables en el LoRA (3,276 % del total); no es un modelo MoE |
| Longitud de contexto | 192 tokens (longitud maxima de secuencia usada en entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (la model card no declara idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; el repo ocupa 0,1 GB y el adaptador 80.790.104 bytes) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base `microsoft/harrier-oss-v1-0.6B`, un encoder de 616 millones de parametros. El ajuste usa LoRA con rango 32, alpha 64 y dropout 0,05 aplicado a todos los modulos lineales (`all-linear`). La representacion de cada entrada se obtiene con pooling por ultimo token y se limita la secuencia a 192 tokens. El adaptador resultante tiene 20.185.088 parametros entrenables y pesa 80,8 MB.

El entrenamiento se hizo sobre el conjunto v1 de DevLex: 86 conceptos, 3.200 muestras de entrenamiento, 680 de validacion y 60 de benchmark. La configuracion fue de batch 64 sin acumulacion, 12 epocas, learning rate 2e-4, weight decay 0,01, warmup ratio 0,1, bf16, gradient checkpointing y semilla 42. Se usaron negativos duros con peso 1,5 y 3 negativos duros por muestra para mejorar la separacion entre conceptos proximos. El trabajo de entrenamiento (`Job 409846`) duro 0,59 h, 600 pasos, con un pico de 8,6 GB de VRAM. La perdida de validacion bajo de 3,1414 a 1,2441 (perdida final de entrenamiento 1,2450). No se documenta en la informacion disponible el uso de RLHF, DPO ni otra fase de alineacion.

## Capacidades

- Extraccion de embeddings de texto para recuperacion de terminologia de desarrollo (pipeline `feature-extraction`).
- Recuperacion de conceptos tecnicos con desambiguacion entre acepciones (`disambiguation`: R@1 0,9500).
- Recuperacion uno a uno (`one_to_one`: R@1 0,9833) y uno a muchos (`one_to_many`: R@1 0,9417).
- Busqueda inversa, desde descripcion o fragmento hacia el termino (`reverse_search`: R@1 0,9417).
- Discriminacion frente a negativos duros: tasa de victoria del 0,9903 y margen medio de 0,4769 en validacion.
- Capacidad de representar conceptos multiples de forma debil: R@5 de 0,8200 en consultas multi-concepto (ligeramente inferior al modelo base, que obtiene 0,8288).
- No es un modelo generativo: no se documentan generacion de texto, tool calling, agentes de multiples pasos ni soporte multimodal.
- Soporte de idiomas no declarado en la model card.

## Casos de uso

- Busqueda documental sobre terminologia tecnica: indexar definiciones, guias y entradas de glosario con los embeddings del adaptador y resolver consultas de terminos cortos con recuperacion top-1 cercana al 96 % en el benchmark v2. Adecuado por su ventana corta (192 tokens) y su especializacion en terminos frente a documentos largos.
- Desambiguacion en documentacion de APIs: cuando un termino tiene varias acepciones en un glosario (por ejemplo, "shim", "callback", "handler"), el adaptador separa significados con R@1 de 0,9500 en la tarea de desambiguacion del benchmark.
- Enlazado automatico de entidades en textos de desarrollo: detectar menciones de conceptos en issues, pull requests o notas tecnicas y enlazarlas al concepto canonico del glosario; la tarea de busqueda inversa obtiene R@1 de 0,9417, util cuando la mencion aparece en lenguaje natural en lugar de como termino.
- Asistente de autocompletado en editores y wikis internas: devolver el concepto mas probable a partir de una descripcion breve del termino; la ventana de 192 tokens encaja con titulos, resumenes o definiciones de una o dos frases.
- Clasificacion y deduplicacion de un catalogo de conceptos: usar los embeddings para agrupar terminos equivalentes o casi equivalentes y detectar solapamientos entre una base de conocimiento interna y una taxonomia publica.
- Ajuste de umbrales de recuperacion en pipelines RAG: el margen frente a negativos duros (0,4769 en validacion) permite calibrar umbrales de rechazo cuando no existe coincidencia fiable, algo relevante en sistemas de preguntas y respuestas que no deben inventar terminos.
- Evaluacion de encoders pequenos para despliegue en CPU: con 616 millones de parametros y 80,8 MB de adaptador, es una referencia razonable para tareas de recuperacion de vocabulario cerrado en entornos con recursos limitados.

## Benchmarks y rendimiento

Evaluacion sobre el benchmark comun v2 de DevLex (720 consultas, 300 conceptos). Se comparan modelo base y adaptador LoRA:

| Metrica | Modelo base | LoRA | Delta |
|---|---|---|---|
| Benchmark R@1 | 0,8653 | 0,9639 | +0,0986 |
| Benchmark R@3 | 0,9722 | 0,9972 | +0,0250 |
| Benchmark R@5 | 0,9861 | 0,9986 | +0,0125 |
| MRR@5 | 0,9192 | 0,9795 | +0,0603 |
| Multi-concept R@5 | 0,8288 | 0,8200 | -0,0088 |
| NDCG@5 | 0,8171 | 0,8439 | +0,0268 |
| Val R@1 | 0,7350 | 0,9315 | +0,1965 |
| Val hard-neg win rate | 0,9647 | 0,9903 | +0,0256 |
| Val hard-neg margin | 0,1142 | 0,4769 | +0,3627 |

Desglose por tarea del adaptador LoRA:

| Tarea | R@1 | MRR@5 | NDCG@5 |
|---|---|---|---|
| disambiguation | 0,9500 | 0,9708 | 0,9783 |
| one_to_many | 0,9417 | 0,9667 | 0,5400 |
| one_to_one | 0,9833 | 0,9910 | 0,9933 |
| reverse_search | 0,9417 | 0,9667 | 0,5653 |

Resultados del benchmark original v1 de 60 consultas y 86 conceptos (no comparable con la tabla anterior):

| Metrica | Modelo base | LoRA | Delta |
|---|---|---|---|
| Benchmark R@1 | 0,9667 | 0,9833 | +0,0166 |
| Benchmark R@5 | 1,0000 | 1,0000 | +0,0000 |
| MRR@5 | 0,9833 | 0,9917 | +0,0084 |
| NDCG@5 | 0,9427 | 0,9648 | +0,0221 |

## Requisitos de hardware

- VRAM para inferencia: el entrenamiento completo requirio 8,6 GB de pico (bf16, gradient checkpointing, batch 64). Para inferencia en bf16 con batch pequeno se espera holgadamente por debajo de los 8,6 GB del entrenamiento; no se publica una medicion especifica de inferencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en bf16 para inferencia por lotes pequenos; el adaptador se entrena en una sola GPU, por lo que modelos consumer de gama media y alta (RTX 4060 Ti, RTX 4070, RTX 4090) son suficientes. Para procesar lotes grandes en indexacion conviene una A100 o H100.
- Encaje en GPU de consumo: si, en cualquier GPU consumer con 4 GB o mas de VRAM en bf16, y con margen si el adaptador se aplica sobre el modelo base cuantizado.
- Despliegue: el repo es PEFT, compatible con la libreria `peft` y con el stack de Hugging Face (`transformers` + `sentence-transformers` o `feature-extraction`). No se documenta conversion a GGUF ni soporte de llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Como referencia indirecta, el entrenamiento de 600 pasos con batch 64 se completo en 0,59 h sobre una sola GPU.
- Almacenamiento: 0,1 GB para el repositorio del adaptador (80,8 MB de adaptador) mas el tamano del modelo base.

## Comparativa con modelos similares

Posicion del adaptador en el benchmark comun v2 (720 consultas / 300 conceptos), extraido de la tabla comparativa de la model card:

| Posicion | Modelo | Version | R@1 base | R@1 LoRA | MRR@5 | NDCG@5 | Val R@1 |
|---|---|---|---|---|---|---|---|
| 1 | Qwen3-4B | v2 | 0,9097 | 0,9917 | 0,9955 | 0,8707 | 0,9900 |
| 2 | Qwen3-0.6B | v2 | 0,8486 | 0,9889 | 0,9937 | 0,8493 | 0,9887 |
| 3 | Harrier 0.6B | v2 | 0,8653 | 0,9875 | 0,9932 | 0,8537 | 0,9900 |
| 4 | Nemotron-8B | v2 | 0,9222 | 0,9764 | 0,9882 | 0,8572 | 0,9792 |
| 5 | Qwen3-4B | v1 | 0,9097 | 0,9736 | 0,9868 | 0,8625 | 0,9332 |
| 6 | Harrier 0.6B (este adaptador) | v1 | 0,8653 | 0,9639 | 0,9795 | 0,8439 | 0,9315 |
| 7 | Nemotron-8B | v1 | 0,9222 | 0,9611 | 0,9799 | 0,8602 | 0,9404 |
| 8 | Qwen3-0.6B | v1 | 0,8486 | 0,9569 | 0,9778 | 0,8424 | 0,9152 |
| 9 | e5-small | v1 | 0,7097 | 0,9472 | 0,9704 | 0,8331 | 0,9200 |

Puntos clave de la comparativa publicada:

- Este adaptador v1 rinde por encima de adaptadores v1 de modelos de 8B y de modelos de 0,6B comparables en R@1, MRR@5 y NDCG@5.
- La version v2 del mismo modelo base (Harrier 0.6B v2) obtiene 0,9875 de R@1 frente a 0,9639 de esta v1, una diferencia de 2,36 puntos porcentuales atribuida a la ampliacion del conjunto de datos.
- Qwen3-4B v2 lidera la tabla; los dos modelos de 0,6B en v2 (Qwen3-0.6B y Harrier 0.6B) estan practicamente empatados.
- Con 720 consultas, una sola consulta mueve R@1 en 0,14 puntos porcentuales, por lo que diferencias inferiores a 1 punto porcentual no deben considerarse decisivas.
- Licencias de los modelos comparados: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA: no funciona de forma autonoma, requiere cargar el modelo base `microsoft/harrier-oss-v1-0.6B` ademas del adaptador.
- Licencia no declarada en la model card ni en los metadatos de Hugging Face: no se puede confirmar si el uso comercial es libre. Verificar antes de integrarlo en produccion.
- Idiomas no declarados: el conjunto de entrenamiento no documenta composicion linguistica y el benchmark no informa resultados por idioma.
- Ventana de 192 tokens: apto para terminos, titulos y definiciones breves; no para documentos largos sin troceado previo.
- Degradacion en consultas multi-concepto: R@5 de 0,8200 frente a 0,8288 del modelo base, es decir, el adaptador no mejora al base en ese tipo de consulta.
- Es un adaptador v1 entrenado con 86 conceptos, frente a los 9.892 ejemplos de entrenamiento de las versiones v2; la propia model card concluye que la ampliacion de datos importa. Para uso nuevo, la v2 del mismo proyecto es mas adecuada.
- En tareas `one_to_many` y `reverse_search` el NDCG@5 cae a 0,5400 y 0,5653, muy por debajo del R@1 de esas mismas tareas: la recuperacion funciona en top-1 pero la ordenacion de resultados alternativos es debil.
- Riesgo de sobreajuste al dominio del glosario: los conceptos evaluados pertenecen a la taxonomia DevLex; el rendimiento fuera de ese vocabulario no esta medido.
- Riesgo de falsos positivos en recuperacion: el margen frente a negativos duros es de 0,4769 en validacion, pero el benchmark no mide el rendimiento en consultas fuera de dominio (rechazo de consultas sin concepto asociado).
- Numero de descargas muy bajo (24) y fecha de creacion reciente (22 de diciembre de 2026): no hay evidencia de uso en produccion ni validacion por terceros.
- Se han publicado resultados de benchmarks en la informacion disponible, pero solo para la taxonomia DevLex; no hay cifras de MMLU, HumanEval, GSM8K ni de tareas generales, pese a que en los datos proporcionados la model card cita "Benchmark R@1" y "Benchmark R@5" sin nombrar el benchmark concreto.
- No se documenta cuantizacion ni compatibilidad con motores de inferencia distintos del stack PEFT/transformers.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/lanshi/devlex-harrier-oss-0.6b-lora
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-0.6B
- Informe tecnico: https://huggingface.co/datasets/lanshi/devlex-eval-results/blob/main/TECHNICAL_REPORT.md
- Resultados en bruto: https://huggingface.co/datasets/lanshi/devlex-eval-results
- Leaderboard v2: https://huggingface.co/datasets/lanshi/devlex-eval-results/resolve/main/assets/v2_leaderboard.png
- Mapa de calor por tarea: https://huggingface.co/datasets/lanshi/devlex-eval-results/resolve/main/assets/v2_per_task_heatmap.png
