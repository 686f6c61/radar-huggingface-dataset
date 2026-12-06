# jordanrburger/qwen2.5-1.5b-continual-memory

## Resumen

`jordanrburger/qwen2.5-1.5b-continual-memory` es un adaptador de memoria externa de tipo side-memory que se acopla al modelo congelado Qwen/Qwen2.5-1.5B-Instruct sin modificar ninguno de sus pesos. Lo desarrolla el usuario independiente jordanrburger y aborda el problema del almacenamiento factual continuo en un solo paso (single-pass continual factual storage) sin parser ni etiquetas de span de sujeto en tiempo de entrenamiento ni de inferencia. La propuesta se enmarca en la línea de memorias externas tipo GRACE, Larimar, MEMOIR o SERAC, y combina un módulo KeyNet entrenado con contraste InfoNCE sobre el último token con un banco de slots cuantizados en ternario (perfil Ternary-Spike) y un mecanismo de compuerta de familiaridad.

El modelo base es un transformer decoder-only de 1.500 millones de parámetros con 28 capas y dimensión oculta de 1536, sin token BOS. El adaptador inyecta la memoria en el flujo residual (residual stream) mediante vectores clave, valores y residuales almacenados en slots, con cuantización ternaria con signo del 30% superior de las componentes. El repositorio pesa 0,0 GB y se distribuye en safetensors bajo licencia MIT.

Su relevancia actual reside en que demuestra que es posible añadir memoria factual persistente a un modelo pequeño con cero actualizaciones de pesos y sin parser, alcanzando un 87,2% de recuerdo en prompt y un 73,9% en paráfrasis no vistas en cinco mundos sintéticos independientes, con una retención relativa del 97,9% tras 16.000 tokens distractores en streaming. No obstante, el alcance es deliberadamente acotado: solo se almacena el primer token de la respuesta y las evaluaciones son sintéticas, no benchmarks abiertos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador de memoria externa side-memory (KeyNet + OnlineSlotDAM); base congelada |
| Parámetros totales | 1.500 millones (modelo base); el adaptador añade parámetros de KeyNet y slots, no cuantificados en la información disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; el base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, aunque la ficha no lo confirma para este adaptador |
| Tipos de cuantización | Cuantización ternaria con signo del top-30% de componentes en claves de slot (K_s=96/320, K_r=460/1536, K_v=460/1536); pesos en safetensors; inferencia en bfloat16 sobre MPS |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-1.5B-Instruct congelado (d_model=1536, 28 capas, sin token BOS). La memoria se materializa como slots externos que almacenan una clave cuantizada, un valor y un residual, inyectados en el flujo residual sin tocar los pesos del modelo base. El módulo KeyNet se entrena durante 1.500 pasos exclusivamente sobre 9 relaciones de entrenamiento disjuntas (600 personas sintéticas muestreadas de ~1,36 × 10^13 pares de sílabas) usando contraste InfoNCE sobre el último token más un margen de prosa (l_gen), sin etiquetas de span de sujeto en entrenamiento ni en inferencia. Todos los umbrales se ajustaron en un conjunto de validación (VAL_SEED=200, relaciones vehicle/drink/teacher) y se congelaron para los seeds de test 0..4 (city/job/pet, con net_seed = seed % 3).

La innovación técnica principal es la cuantización ternaria con signo del top-30% de las componentes de las claves, que elimina la cola de interferencia entre relaciones presente en los residuales continuos de Qwen2.5-1.5B (REL c_cross pasa de +0,1449 a −0,0106). El mecanismo Spike-PESP (error feedback con umbral y cuantización de signo por coordenada) más un guard_mode por evaluación controla la adopción y el rechazo de ruido en T2. La compuerta de familiaridad S0 permanece cerrada en prosa no relacionada, lo que explica el KL nulo en T4. El entrenamiento se realizó en bfloat16 sobre MPS (Apple Silicon), según la información disponible.

## Capacidades

- Almacenamiento factual continuo en un solo paso (single-pass) sin parser ni etiquetas de span de sujeto.
- Recuerdo en prompt (T1 held_free): 87,2% de media en cinco seeds.
- Recuerdo en paráfrasis no vistas (T1 held_cons): 73,9% de media, con rango por seed de 69,2–81,7%.
- Retención tras streaming de distractores: 72,4% de recuerdo absoluto tras 16.000 tokens distractores (97,9% de retención relativa).
- Gestión de ruido T2: 75,3% de adopción y 68,0% de rechazo, con 4,6% de corrupción bajo guard_mode.
- Neutralidad en prosa no relacionada: KL exacto de 0,00000 en T4 sobre TinyStories en 5/5 seeds (compuerta cerrada al 0,0%).
- Actualización de memoria sin reentrenar el modelo base (cero actualizaciones de pesos).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Asistentes con memoria de hechos de usuario: el adaptador permite almacenar y recuperar hechos puntuales (por ejemplo, ciudad, trabajo o mascota de una persona) en una memoria externa persistente sin reentrenar el modelo base, adecuado para perfiles de usuario que cambian con frecuencia.
- Sistemas de diálogo multi-turno con contexto factual acumulado: la retención del 97,9% tras 16.000 tokens distractores permite mantener hechos relevantes a lo largo de conversaciones largas sin degradar el modelo base.
- Edición de conocimiento sin reentrenamiento: la arquitectura de slots permite insertar o corregir hechos en producción actualizando únicamente la memoria externa, lo que reduce el coste operativo frente a un fine-tuning completo.
- Investigación en memorias externas y model editing: el harness reproducible en GitHub y el reporte interactivo en Hugging Face Spaces facilitan la replicación y la comparación con GRACE, Larimar, MEMOIR o SERAC.
- Filtrado de ruido en pipelines de ingesta: el mecanismo T2 con guard_mode (68,0% de rechazo de ruido, 4,6% de corrupción) es útil para decidir qué hechos incorporar a una base de conocimiento automática.
- Prototipado de bajo coste en hardware de consumo: al ejecutarse en bfloat16 sobre MPS con un modelo de 1,5B, es viable en portátiles Apple Silicon para experimentación y demos.
- Evaluación de técnicas de cuantización ternaria en memorias asociativas: el perfil Ternary-Spike sirve como referencia para estudiar el equilibrio entre compresión y recuerdo en arquitecturas de side-memory.

## Benchmarks y rendimiento

Resultados sobre Qwen2.5-1.5B-Instruct con MPS en bfloat16, media de seeds 0..4 (fuente: results/baselines_qwen25-1.5b.json).

| Método | Parser-free | T1 held_free [min–max] | T1 held_cons | T2 over_new | T3 abs (ret) | T4 KL (gate_open) | Toks/Q | ms/Q |
|---|---|---|---|---|---|---|---|---|
| Base-ZeroShot | Sí | 0,0011 [0,000–0,003] | 0,0857 | — | — | 0,00000 (0,0%) | 9,5 | 10,8 (batch=32) |
| In-Context (Clean Facts) | Sí | 0,2631 [0,188–0,335] | 0,2654 | 0,2767 | — | 0,27878 (100%) | 8.850 | 50,9 KV / 55,6 amort |
| In-Context (Full Stream) | Sí | 0,2156 [0,163–0,262] | 0,2464 | 0,2544 | — | 0,67481 (100%, s0) | 17.925 | 90,4 KV / 102,2 amort |
| RAG-BM25 (k=1) | Sí | 0,3985 [0,345–0,459] | 0,4698 | 0,2744 | 0,3433 (86,3%) | — | 32,6 | 29,5 (batch=32) |
| RAG-BM25 (k=3, ungated) | Sí | 0,6231 [0,513–0,693] | 0,7831 | 0,3694 | 0,5356 (85,9%) | 0,38946 (100%) | 80,8 | 70,4 (batch=32) |
| RAG-BM25-Gated (k=3) | Sí | 0,6229 [0,513–0,693] | 0,7829 | — | — | 0,00055 (0,06%) | 80,8 | 70,4 (batch=32) |
| RAG-ExactName (oráculo) | No | 0,7741 [0,665–0,873] | 0,9590 | 0,4178 | 0,7741 (100,0%) | 0,00000 (0,0%) | 84,1 | — |

Resultados del perfil Ternary-Spike frente a Float-Delta: recuerdo libre 73,9% vs 73,5% (diferencia por seed de −2,6 a +2,4 puntos), dentro del ruido entre seeds; recuerdo restringido 71,4% vs 66,9% (+4,4 puntos, superior en 5/5 seeds por +3,3 a +5,6). En Gemma 3 1B-IT, la esparsificación ternaria al 70% reduce el recuerdo en −12,2 puntos (69,6% → 57,3%), mientras que Spike-PESP con claves continuas se mantiene en 67,3% (94,8% de silencio). No se han publicado resultados en benchmarks abiertos como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base de 1,5B en bfloat16 ocupa aproximadamente 3 GB de pesos, y el adaptador añade el coste de KeyNet y los slots, no cuantificado.
- GPU recomendadas: la información reporta ejecución en MPS (Apple Silicon) en bfloat16; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: un modelo de 1,5B en bfloat16 cabe holgadamente en GPUs consumer con 8 GB o más de VRAM, aunque la ficha no lo confirma para este adaptador.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el harness reproducible está en el repositorio GitHub jordanrburger/onlineslotdam.
- Latencia y throughput: en la tabla de baselines se reportan 10,8 ms/Q para Base-ZeroShot con batch=32 y 50,9–102,2 ms/Q para variantes in-context; no se aportan cifras específicas del adaptador OnlineSlotDAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-continual-memory (este) | 1,5B (base congelada) | no disponible | Side-memory externa con slots ternarios sobre Qwen2.5-1.5B | MIT | Hugging Face (93 descargas, 1 like) |
| GRACE (arXiv 2211.11031) | Depende del base | no disponible | Codebook de adaptadores sobre capas | Investigación | Paper y código de referencia |
| Larimar (arXiv 2403.11901) | Depende del base | no disponible | Memoria episódica de un solo paso | Investigación | Paper |
| MEMOIR (arXiv 2506.07899) | Depende del base | no disponible | Edición de modelos con memoria | Investigación | Paper |

La comparación cuantitativa directa con estos métodos no está disponible en la información proporcionada; las baselines internas (RAG-BM25, in-context, Base-ZeroShot) sí aparecen en la tabla de benchmarks.

## Limitaciones y advertencias

- Alcance sintético y de primer token: el recuerdo se evalúa en mundos sintéticos de 240 personas y 3 relaciones, almacenando solo el primer token de la respuesta; no cubre spans multi-token ni benchmarks abiertos como CounterFact o zsRE.
- Sin evaluación en benchmarks estándar: no hay resultados de MMLU, HumanEval, GSM8K ni similares, por lo que el rendimiento general del modelo no está caracterizado.
- Idioma: la model card declara únicamente inglés; el soporte multilingüe no está verificado.
- Dependencia de la geometría del modelo base: en Gemma 3 1B-IT la cuantización ternaria degrada el recuerdo en −12,2 puntos, lo que indica que el perfil Ternary-Spike no es transferible sin recalibración.
- Compuerta de familiaridad: el KL nulo en T4 se debe a que la compuerta permanece cerrada en prosa no relacionada, no a una neutralidad general demostrada.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación fuera del dominio sintético.
- Sesgos: no se reportan análisis de sesgos en la información disponible.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia que debe verificarse por separado.
- Madurez: 93 descargas y 1 like en Hugging Face; proyecto de investigación individual, sin validación externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jordanrburger/qwen2.5-1.5b-continual-memory
- Repositorio GitHub (harness y resultados): https://github.com/jordanrburger/onlineslotdam
- Reporte interactivo (Hugging Face Space): https://huggingface.co/spaces/jordanrburger/onlineslotdam-report
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- GRACE: https://arxiv.org/abs/2211.11031
- Larimar: https://arxiv.org/abs/2403.11901
- MEMOIR: https://arxiv.org/abs/2506.07899
- SERAC: https://arxiv.org/abs/2206.06520
- WISE: https://arxiv.org/abs/2405.14768
- kNN-LM: https://arxiv.org/abs/1911.00172
- Fast Weight Programmers: https://arxiv.org/abs/2102.11174
- Titans: https://arxiv.org/abs/2501.00663
- Modern Hopfield Networks: https://arxiv.org/abs/2008.02217
- Transformer-Patcher: https://arxiv.org/abs/2301.09785
- ROME: https://arxiv.org/abs/2202.05262
