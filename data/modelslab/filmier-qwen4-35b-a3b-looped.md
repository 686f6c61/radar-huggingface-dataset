# ModelsLab/Filmier-Qwen4-35B-A3B-Looped

## Resumen

Filmier-Qwen4-35B-A3B-Looped es un adaptador de tipo transformer con recurrencia pura (looped transformer) desarrollado por ModelsLab sobre el modelo base Qwen/Qwen4-35B-A3B. Concretamente, extiende el núcleo de 40 capas del modelo Qwen4-35B-A3B (un MoE híbrido de 35.000 millones de parámetros totales y 3.000 millones activos, con atencion dispersa QSA y GatedDeltaNet en proporcion 3:1) mediante un bucle sobre un tramo de 20 capas (L12..31) y 5 mezcladores QSA, lo que permite incrementar la profundidad efectiva hasta 60, 80 o 100 capas segun el numero de pasadas T=2, 3 o 4.

El adaptador anade solo 28,64 millones de parametros de mezcla de frontera entre pasadas, manteniendo el 100% de los pesos del modelo base congelados (lora_b == 0.0, sin deriva de pesos base). Esto lo convierte en una tecnica de test-time compute que mejora el razonamiento en matematicas, codigo, recuperacion de contexto largo (hasta 1M de tokens) y video multimodal sin reentrenar el modelo base. Su relevancia radica en que demuestra escalado monotono de la profundidad efectiva (T=1 a T=4) con una huella de parametros minima y licencia Apache-2.0, lo que facilita su integracion en pipelines de inferencia con vLLM o MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con recurrencia pura (looped transformer); base Qwen4-35B-A3B con 40 capas (3:1 GatedDeltaNet + Qwen Sparse Attention), 256 expertos, tabla PLE N-gram en capa 2 |
| Parametros totales | 35.000 millones (modelo base) + 28,64 millones (adaptador de mezcla) |
| Parametros activos | 3.000 millones (MoE del modelo base) |
| Longitud de contexto | 1.048.576 tokens (1M) nativa |
| Tipos de cuantizacion | FP8 (modelo base Qwen4-35B-A3B-FP8); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,9 GB); sidecars Hibana / Sushi / MLX para T=2, T=3 y T=4 |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE híbrido de 40 capas que combina GatedDeltaNet y Qwen Sparse Attention (QSA) en proporcion 3:1, con 256 expertos y una tabla PLE N-gram en la capa 2. Sobre ese esqueleto, Filmier aplica un esquema de recurrencia pura: el tramo L12..31 (20 capas, 5 macro-bloques con mezcladores QSA en [15, 19, 23, 27, 31]) se ejecuta repetidamente T veces, alcanzando profundidades efectivas de 60 capas (T=2), 80 capas (T=3) y 100 capas (T=4). El adaptador solo entrena pesos de entrada al espacio de trabajo y de mezcla de frontera entre pasadas (28,64M), con los pesos del modelo base completamente congelados y sin LoRA activo.

El entrenamiento se realizo sobre un conjunto ancla de 1.660 ejemplos (2,38M tokens) sin contaminacion, on-policy y de 6 dominios, con delta_rms_match=True y lora_b == 0.0. La ablacion comparo dos geometrías de nucleo: 16L (L12..27, 4 macro-bloques, profundidades 56/72/88) y 20L (L12..31, 5 macro-bloques, profundidades 60/80/100). Mientras que 16L satura en T=2, el nucleo 20L escala de forma estrictamente monotona de T=1 a T=4 (nll_t4 = 0,20268 frente a 0,21030 en T=1). El modelo base incluye una cabeza de decodificacion especulativa nativa Qwen4ExpMTP (k=3). Se exportan sidecars Hibana, Sushi y MLX para T=2, T=3 y T=4.

## Capacidades

- Generacion de texto y razonamiento complejo con modo de esfuerzo de razonamiento xhigh y decodificacion especulativa nativa MTP (k=3).
- Razonamiento matematico avanzado: AIME 2025 alcanza 93,33% con T=2 y AIME 2024 mantiene 90,00%.
- Generacion y correccion de codigo: LiveCodeBench v6 (61,67% con T=4 + CD), LCB-Hard All-33 (36,36%, +6,06 pp), HumanEvalFix (98,17%) y HumanEval+ (79,27%).
- Tool calling / function calling: BFCL con 90,83% (+1,66 pp sobre el modelo base).
- Razonamiento agente multi-paso: Agentic State Planner con 98,75%-100%.
- Capacidades multimodales de video: Video-MME Real 58,89% (+5,56 pp) y Video-NIAH 100% sin truncamiento, pese a no haber recibido entrenamiento especifico en video.
- Recuperacion de contexto largo: 100,0% de recall verificado de 8K a 1.000K (1M) tokens con 0,0% de alucinacion.
- Capacidades narrativas y de continuidad: LitBench 60,0% (+10 pp), Story Continuity Bench 100% y NarrativeQA F1 18,46%.
- Capacidad de test-time compute escalable: profundidad efectiva ajustable entre 60, 80 y 100 capas segun T.

## Casos de uso

- Atencion al cliente automatizada de largo alcance: el modelo mantiene 100% de recall en ventanas de hasta 1M de tokens, lo que permite gestionar conversaciones multi-turno con historial extenso y documentos de referencia sin perdida de contexto.
- Generacion de codigo en produccion: con tool calling (BFCL 90,83%) y HumanEvalFix al 98,17%, puede integrarse en pipelines de CI/CD para correccion automatica de codigo y resolucion de issues con verificacion de sintaxis y tests.
- Razonamiento matematico asistido: el 93,33% en AIME 2025 con T=2 lo hace adecuado para tutoria o generacion de soluciones paso a paso en entornos educativos y de investigacion.
- Analisis de video multimodal: con Video-MME al 58,89% y Video-NIAH al 100%, puede usarse para resumen, extraccion de eventos y respuesta a preguntas sobre contenido audiovisual sin entrenamiento especifico en video.
- Agentes autonomos multi-paso: el Agentic State Planner (98,75%-100%) y la planificacion de estados lo habilitan para orquestar tareas con multiples pasos y herramientas en entornos de automatizacion.
- Procesamiento de documentos extensos y narrativa larga: NarrativeQA F1 de 18,46% y LongBench-v2 Story 128K al 43,24% (con 100% de orden de eventos) permiten analisis de guiones, novelas y expedientes legales de gran extension.
- Generacion y critica de guiones: aunque el modelo base tiene limitaciones en shotlists JSON densos (truncamiento al 45% en la rubrica de 14 puntos), el ecosistema Filmier ofrece el modelo Director especializado para escritura de guiones y direccion creativa.

## Benchmarks y rendimiento

Evaluado en 1x NVIDIA RTX PRO 6000 Blackwell con Qwen/Qwen4-35B-A3B-FP8, temperature=0.0 y reasoning_effort="xhigh":

| Benchmark | stock_t1 (40L) | f20L_t2 (60L) | f20L_t4 (100L) | f20L_t4 + CD(0.15) | Mejor delta f20L |
|---|---:|---:|---:|---:|---:|
| AIME 2025 (n=30) | 86,67% | 93,33% | 86,67% | 90,00% | +6,67 pp |
| AIME 2024 (n=30) | 90,00% | 90,00% | 86,67% | 90,00% | 0,00 pp |
| LCB-Hard All-33 | 30,30% | 33,33% | 36,36% | 36,36% | +6,06 pp |
| LiveCodeBench v6 (n=60) | 58,33% | 60,00% | 58,33% | 61,67% | +3,34 pp |
| BFCL Tool Calling (n=120) | 89,17% | 90,83% | 90,83% | 89,17% | +1,66 pp |
| HumanEvalFix Think (n=164) | 97,56% | 98,17% | 98,17% | 95,73% | +0,61 pp |
| HumanEval+ Direct (n=164) | 77,44% | 78,66% | 78,66% | 79,27% | +1,83 pp |
| Agentic State Planner (n=80) | 100,00% | 97,50% | 98,75% | 100,00% | 0,00 pp |
| Video-MME Real (n=90) | 53,33% | 55,56% | 58,89% | no disponible | +5,56 pp |
| Video-NIAH Retrieval (n=30) | 96,67% | 100,00% | 100,00% | no disponible | +3,33 pp |
| LitBench Human Story Taste (n=40) | 50,00% | 52,50% | 60,00% | no disponible | +10,00 pp |
| Story Continuity Bench (n=40) | 100,00% | 100,00% | 100,00% | no disponible | 0,00 pp |
| NarrativeQA Test F1 (n=24) | 15,39% | 16,26% | 18,46% | no disponible | +3,07 pp F1 |
| LongBench-v2 Story 128K (n=37) | 43,24% | 40,54% | 43,24% | no disponible | 0,00 pp |
| VideoFeedback AI-Video Critique (n=30) | 93,70% | 79,53% | 90,94% | no disponible | -2,76 pp |
| Screenplay H3 Shotlists (n=20) | 85,0% | 55,0% | 55,0% | 70% | -30,0 pp |

Ablacion de geometría del nucleo sobre 1.660 ejemplos (2,38M tokens):

| Geometria | Tramo | QSA Mixers | Profundidad efectiva T=2/3/4 | nll_t1 | nll_t2 | nll_t3 | nll_t4 |
|---|---|---|---:|---:|---:|---:|---:|
| 16L | L12..27 | [15,19,23,27] | 56L/72L/88L | 0,21030 | 0,20320 | 0,20327 | 0,20343 |
| 20L (recomendado) | L12..31 | [15,19,23,27,31] | 60L/80L/100L | 0,21030 | 0,20329 | 0,20296 | 0,20268 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El modelo base Qwen4-35B-A3B en FP8 y el adaptador de 28,64M de parametros sugieren un requisito de memoria proporcional a 35B en FP8, pero no se especifica la cifra exacta.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (usada en la evaluacion oficial). No se detallan otras GPU recomendadas.
- Cabe en consumer GPU: no disponible; no se confirma compatibilidad con GPU de consumo.
- Opciones de despliegue: vLLM (libreria declarada en el repo), MLX (sidecars Hibana/Sushi/MLX exportados) y decodificacion especulativa nativa MTP.
- Latencia y throughput: no disponible; el modelo card menciona una reduccion de tokens del 13,2% en AIME 2025 con T=3 + CD, pero no se aportan cifras de latencia o throughput absolutas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Filmier-Qwen4-35B-A3B-Looped (20L) | 35B + 28,64M adaptador | 1M | AIME 2025 93,33%, LiveCodeBench v6 61,67%, Video-MME 58,89% | Apache-2.0 | Hugging Face (ModelsLab) |
| Qwen/Qwen4-35B-A3B (stock, 40L) | 35B (3B activos) | 1M | AIME 2025 86,67%, LiveCodeBench v6 58,33%, Video-MME 53,33% | Apache-2.0 | Hugging Face (Qwen) |
| ModelsLab/Filmier-Qwen4-35B-A3B-Director | 35B + adaptador | 1M | Guion teatral 95,0%, BFCL 91,67%, shotlists H3 75,0% | Apache-2.0 | Hugging Face (ModelsLab) |
| ModelsLab/Filmier-Qwen4-35B-A3B-Audio | 35B + adaptador | 1M | Backbone de audio, composicion conjunta con 20L verificada | Apache-2.0 | Hugging Face (ModelsLab) |

El modelo base Qwen4-35B-A3B es la referencia directa; Filmier-Looped mejora todas las suites de razonamiento, codigo y video respecto al stock. Frente a Filmier-Director, el modelo Looped es superior en matematicas y codigo, mientras que Director esta especializado en escritura de guiones y direccion creativa. Frente a Filmier-Audio, el Looped cubre razonamiento general y video, y ambos son composables en el ecosistema Filmier.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: el modelo reporta 0,0% de alucinacion en la tarea de recall de contexto largo (8K a 1M), pero no se dispone de evaluaciones de alucinacion en otras tareas.
- Limitacion en shotlists JSON densos: el modelo Looped trunca el 45% de las completaciones al superar el limite de 16K tokens en la rubrica de 14 puntos de shotlists H3 (55,0% frente al 85,0% del stock); para guiones y direccion creativa se recomienda Filmier-Director.
- VideoFeedback AI-Video Critique empeora ligeramente: -2,76 pp respecto al stock (90,94% frente a 93,70%), aunque escala +11,4 pp de T=2 a T=4.
- Limitacion de contexto o idioma: no se detallan los idiomas soportados; el contexto de 1M esta verificado en recall, pero no se especifica su comportamiento en otras lenguas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las condiciones del modelo base Qwen4-35B-A3B deben respetarse igualmente.
- Caveat de produccion: el adaptador requiere el modelo base congelado y los sidecars Hibana/Sushi/MLX para los distintos valores de T; no se documenta el procedimiento de despliegue en vLLM ni los requisitos exactos de memoria.
- El modelo esta disenado para test-time compute con profundidades variables; el coste de inferencia aumenta con T (60L, 80L, 100L), lo que debe tenerse en cuenta en entornos con restricciones de latencia.

## Enlaces

- Hugging Face: https://huggingface.co/ModelsLab/Filmier-Qwen4-35B-A3B-Looped
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Filmier-Director: https://huggingface.co/ModelsLab/Filmier-Qwen4-35B-A3B-Director
- Filmier-Audio: https://huggingface.co/ModelsLab/Filmier-Qwen4-35B-A3B-Audio
- Repositorio de entrenamiento: https://github.com/jasontitus/loopedqwen
- Repositorio de entrenamiento (siguiente): https://github.com/jasontitus/loopedqwen-next
