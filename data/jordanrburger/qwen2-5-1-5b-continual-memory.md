# jordanrburger/qwen2.5-1.5b-continual-memory

## Resumen

`qwen2.5-1.5b-continual-memory` es un checkpoint experimental publicado por el desarrollador independiente jordanrburger sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`. No se trata de un modelo entrenado desde cero, sino de un conjunto de adaptadores de memoria lateral (side-memory adapters) que se acoplan al flujo residual del transformer congelado para permitir el almacenamiento continuo de hechos factuales sin actualizar ninguno de los pesos originales de Qwen. La propuesta se enmarca en la línea de investigación de memoria externa tipo GRACE, Larimar, MEMOIR o SERAC.

El método, denominado `OnlineSlotDAM`, entrena una red `KeyNet` durante 1.500 pasos sobre relaciones sintéticas y utiliza un perfil por defecto llamado `Ternary-Spike`, que combina cuantización ternaria con signo sobre las claves de los slots y realimentación de error tipo `Spike-PESP`. El objetivo declarado es conseguir almacenamiento factual de un solo paso y sin parser, manteniendo la neutralidad del modelo base sobre texto no relacionado.

La relevancia del checkpoint es fundamentalmente investigadora: demuestra que es posible inyectar memoria factual en un LLM congelado de 1,5B parámetros con una ventana de contexto de 32.768 tokens, sin reentrenar, y con resultados medidos en cinco semillas independientes. El alcance, sin embargo, es acotado: los experimentos se limitan a mundos sintéticos de 240 personas y tres relaciones, almacenando únicamente el primer token de la respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptadores de memoria lateral `OnlineSlotDAM` acoplados al flujo residual; base congelada |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct); los adaptadores añaden `KeyNet` y slots de memoria, cuyo recuento exacto no está disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Cuantización ternaria con signo (top-30%) sobre claves de slot (`K_s=96/320`, `K_r=460/1536`, `K_v=460/1536`); el resto de tensores se mantiene en `bfloat16` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only con `d_model=1536`, 28 capas y sin token BOS. Sobre ese backbone congelado se añaden adaptadores de memoria lateral que operan sobre el flujo residual: una red `KeyNet` que genera claves a partir del contexto, y un conjunto de slots (`OnlineSlotDAM`) que almacenan pares clave-valor-residual. La `KeyNet` se entrena durante 1.500 pasos con pérdida contrastiva InfoNCE sobre el último token más un margen de prosa (`l_gen`), usando nueve relaciones de entrenamiento disjuntas y 600 personas sintéticas generadas a partir de aproximadamente 1,36 × 10^13 pares de sílabas. No se emplean etiquetas de span de sujeto ni en entrenamiento ni en inferencia.

La innovación técnica principal es el perfil `Ternary-Spike`: los residuales continuos del nivel 27 de Qwen2.5-1.5B presentan una cola de interferencia cruzada entre relaciones (`REL c_cross = +0.1449`), y la cuantización ternaria con signo sobre el 30% superior de las componentes la reduce a `-0.0106`, lo que eleva el recuerdo restringido en 4,4 puntos (71,4% frente a 66,9% del perfil continuo `Float-Delta`). La realimentación de error `Spike-PESP` con umbralización actúa como cuantización de signo por coordenada y, junto con una compuerta de familiaridad (`guard_mode`), permite rechazar distractores. Todos los umbrales se ajustaron sobre `VAL_SEED=200` y se congelaron para las semillas de test 0 a 4.

## Capacidades

- Almacenamiento factual continuo de un solo paso sobre un modelo congelado, sin reentrenamiento ni actualización de pesos de Qwen.
- Recuperación de hechos por prompt directo: 87,2% de recuerdo en prompt sobre cinco semillas.
- Recuperación ante paráfrasis no vistas: 73,9% de media (rango 69,2–81,7% por semilla).
- Retención tras 16.000 tokens de distractores en streaming: 72,4% de recuerdo absoluto (97,9% de retención relativa).
- Rechazo de ruido en la fase T2: 75,3% de adopción y 68,0% de rechazo, con 4,6% de corrupción bajo `guard_mode`.
- Neutralidad sobre prosa no relacionada: KL de 0,00000 frente a TinyStories en 5 de 5 semillas, porque la compuerta de familiaridad permanece cerrada el 100% del tiempo.
- No soporta tool calling, function calling, agentes multi-paso, visión ni audio de forma nativa más allá de lo que herede del modelo base Qwen2.5-1.5B-Instruct.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Investigación en edición de modelos y memoria externa: el checkpoint sirve como banco de pruebas reproducible para comparar métodos de side-memory (GRACE, Larimar, MEMOIR) sobre un backbone pequeño y congelado, con harness y resultados publicados en GitHub.
- Inyección de hechos de dominio sin reentrenamiento: en un escenario de asistente interno, se podrían almacenar pares entidad-atributo (por ejemplo, códigos de producto y descripciones) en los slots sin tocar los pesos de Qwen, útil cuando el coste de un fine-tuning completo es prohibitivo.
- Evaluación de cuantización ternaria en memoria asociativa: el perfil `Ternary-Spike` permite estudiar cómo la cuantización con signo afecta a la interferencia entre relaciones en modelos de 1,5B, un régimen poco explorado frente a los experimentos habituales en 7B o superiores.
- Prototipado de asistentes con memoria de sesión acotada: para conversaciones donde se requiere recordar un conjunto pequeño de hechos del usuario (nombre, preferencias) durante una sesión larga, el mecanismo de slots ofrece una alternativa a la expansión del contexto, aunque el alcance actual se limita al primer token de la respuesta.
- Estudio de robustez frente a distractores: el escenario de 16.000 tokens de distractor en streaming es directamente reutilizable para medir la degradación de la memoria en pipelines de recuperación aumentada con ruido.
- Comparación de arquitecturas de backbone: la model card documenta el comportamiento divergente en `Gemma 3 1B-IT` (caída de 12,2 puntos con ternaria frente a 67,3% con `Spike-PESP` continuo), lo que convierte el checkpoint en una referencia para estudiar la geometría de residuales entre familias de modelos.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre `Qwen/Qwen2.5-1.5B-Instruct`, cinco semillas (0–4), `bfloat16` en MPS. Las métricas T1–T3 se miden sobre mundos sintéticos de 240 personas y tres relaciones, almacenando solo el primer token de la respuesta.

| Método | Sin parser | T1 held_free [min–max] | T1 held_cons | T2 over_new | T3 abs (ret) | T4 KL (gate_open) | Toks/Q | ms/Q |
|---|---|---|---|---|---|---|---|---|
| Base-ZeroShot | Sí | 0,0011 [0,000–0,003] | 0,0857 | — | — | 0,00000 (0,0%) | 9,5 | 10,8 (batch=32) |
| In-Context (Clean Facts) | Sí | 0,2631 [0,188–0,335] | 0,2654 | 0,2767 | — | 0,27878 (100%) | 8.850 | 50,9 KV / 55,6 amort |
| In-Context (Full Stream) | Sí | 0,2156 [0,163–0,262] | 0,2464 | 0,2544 | — | 0,67481 (100%, s0) | 17.925 | 90,4 KV / 102,2 amort |
| RAG-BM25 (k=1) | Sí | 0,3985 [0,345–0,459] | 0,4698 | 0,2744 | 0,3433 (86,3%) | — | 32,6 | 29,5 (batch=32) |
| RAG-BM25 (k=3, ungated) | Sí | 0,6231 [0,513–0,693] | 0,7831 | 0,3694 | 0,5356 (85,9%) | 0,38946 (100%) | 80,8 | 70,4 (batch=32) |
| RAG-BM25-Gated (k=3) | Sí | 0,6229 [0,513–0,693] | 0,7829 | — | — | 0,00055 (0,06%) | 80,8 | 70,4 (batch=32) |
| RAG-ExactName (oracle) | No | 0,7741 [0,665–0,873] | 0,9590 | 0,4178 | 0,7741 (100,0%) | 0,00000 (0,0%) | 84,1 | 85,1 (batch=32) |
| Float-Delta | Sí | 0,7351 [0,678–0,794] | 0,6692 | 0,6894 | 0,7233 (98,4%) | 0,00000 (0,0%) | 10,0 | 35,0 (stream=1) |
| Ternary-Spike | Sí | 0,8720 (media) | — | 0,753 / 0,680 | 0,724 (97,9%) | 0,00000 (0,0%) | no disponible | no disponible |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en `bfloat16`, el backbone de 1,5B ocupa aproximadamente 3 GB de pesos; con caché KV para 32.768 tokens y los slots de memoria, el consumo real dependerá de la longitud de secuencia y del número de slots, dato no disponible en la model card.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede alojar el backbone en `bfloat16`; para lotes grandes o contextos largos se recomiendan A100, H100 o RTX 4090. Los experimentos del autor se ejecutaron en MPS (`bfloat16`), lo que sugiere viabilidad en hardware Apple Silicon.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, siempre que se ajuste la longitud de contexto y el número de slots.
- Opciones de despliegue: al ser un checkpoint PyTorch con safetensors y adaptadores personalizados, requiere el harness del autor (repositorio `jordanrburger/onlineslotdam`). No hay confirmación de soporte en vLLM, llama.cpp, Ollama ni TGI, ya que el mecanismo de memoria lateral no es estándar en esos motores.
- Latencia y throughput: la model card reporta 35,0 ms por consulta para `Float-Delta` con `stream=1` y 10,0 tokens por consulta; para `Ternary-Spike` no se especifican tiempos. El baseline `Base-ZeroShot` tarda 10,8 ms por consulta con lote de 32.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Recuerdo T1 held_free | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `qwen2.5-1.5b-continual-memory` (Ternary-Spike) | 1,5B + adaptadores | 32.768 | Memoria lateral con cuantización ternaria | 87,2% (media, 5 semillas) | MIT | Hugging Face (45 descargas) |
| `qwen2.5-1.5b-continual-memory` (Float-Delta) | 1,5B + adaptadores | 32.768 | Memoria lateral continua | 73,5% (media, 5 semillas) | MIT | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 | LLM estándar sin memoria externa | 0,11% (zero-shot) | Apache 2.0 | Hugging Face, ampliamente disponible |
| RAG-BM25 (k=3) sobre Qwen2.5-1.5B | 1,5B + índice | 32.768 | Recuperación externa con BM25 | 62,3% (media, 5 semillas) | MIT (componente) | Implementación propia |

La comparativa con modelos de memoria externa publicados (GRACE, Larimar, MEMOIR) no está disponible en la información proporcionada, ya que la model card los cita como linaje metodológico pero no ofrece una tabla de comparación directa con sus checkpoints.

## Limitaciones y advertencias

- Alcance sintético y de primer token: todos los resultados T1–T3 se miden en mundos de 240 personas y tres relaciones, almacenando únicamente `U[tok_ids[0]]`. No se evalúa la recuperación de spans multi-token ni benchmarks abiertos como CounterFact o zsRE, que el autor declara como trabajo futuro.
- Sin benchmarks estándar: no hay resultados publicados en MMLU, HumanEval, GSM8K ni en tareas de razonamiento, código o matemáticas. No debe asumirse que las capacidades del modelo base se preservan intactas tras acoplar los adaptadores.
- Riesgo de alucinación: el mecanismo de memoria solo recupera hechos almacenados en los slots; fuera de ellos, el modelo se comporta como el Qwen base, con los sesgos y alucinaciones habituales de un modelo de 1,5B.
- Limitación idiomática: la model card declara únicamente inglés (`en`); el comportamiento en castellano u otros idiomas no está evaluado.
- Dependencia del harness: el checkpoint requiere el código del repositorio `jordanrburger/onlineslotdam`; no es un modelo plug-and-play en motores de inferencia estándar.
- Advertencia de frontera arquitectónica: en `Gemma 3 1B-IT`, la cuantización ternaria degrada el recuerdo en 12,2 puntos (69,6% a 57,3%) frente a `Spike-PESP` continuo (67,3%), lo que indica que el perfil `Ternary-Spike` no es universal y depende de la geometría de residuales del backbone.
- Compresión matizada: el reclamo de "16× más pequeño" se refiere solo a los índices cuantizados de las claves de slot; cada slot sigue almacenando `Kr0`, `V` y `Res` en coma flotante, por lo que el ahorro global es menor.
- Licencia MIT: permite uso comercial, pero al derivar de Qwen2.5-1.5B-Instruct (Apache 2.0) conviene revisar ambas licencias en producción.
- Madurez: 45 descargas y 1 like en el momento de la consulta; es un artefacto de investigación, no un modelo validado para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jordanrburger/qwen2.5-1.5b-continual-memory
- Repositorio de código y resultados: https://github.com/jordanrburger/onlineslotdam
- Informe interactivo: https://huggingface.co/spaces/jordanrburger/onlineslotdam-report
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
