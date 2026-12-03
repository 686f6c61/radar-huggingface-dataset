# jordanrburger/gemma3-270m-continual-memory

## Resumen

`gemma3-270m-continual-memory` es un artefacto de investigación publicado por el usuario jordanrburger que implementa una memoria lateral externa de tipo key-value sobre el modelo base `google/gemma-3-270m`, que permanece completamente congelado. No se trata de un fine-tune convencional: los pesos de Gemma 3 no se modifican y el repositorio contiene los adaptadores de memoria, los calibradores y los artefactos de evaluación de un harness reproducible para almacenamiento factual continuo en una sola pasada y sin parser sintáctico.

El método, denominado `OnlineSlotDAM`, se sitúa en la línea de las arquitecturas de memoria lateral desacoplada (GRACE, Larimar, MEMOIR, SERAC, WISE) y combina una clave de sujeto aprendida mediante InfoNCE multi-positivo, una clave de relación derivada de residuales de la última capa con centrado bayesiano en línea, y un valor basado en el primer token de la respuesta en el espacio de unembedding. El trabajo reporta entre un 86,1 % y un 86,7 % de recall sobre paráfrasis no vistas en mundos sintéticos, con una deriva KL mínima sobre texto genérico (TinyStories).

Es relevante ahora porque documenta de forma transparente tanto los resultados positivos como los hallazgos negativos: el alcance se limita al primer token de respuesta, los mundos son sintéticos y el ahorro de compresión anunciado afecta solo a las claves de 320 dimensiones. El modelo base tiene 270 millones de parámetros y una ventana de contexto que no se detalla en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 270M) congelado + memoria lateral key-value externa (OnlineSlotDAM) |
| Parámetros totales | 270 M (modelo base); los adaptadores de memoria no se cuantifican en la información disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible; evaluación realizada en MPS `float32`; claves ternarias con signo al 70 % de silencio |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-3-270m`, un transformer denso de 270 millones de parámetros que se mantiene congelado con cero actualizaciones de pesos. Sobre él se monta `OnlineSlotDAM`, una tabla dinámica de clave-valor con cuatro componentes: una `KeyNet` de atención causal con pooling que proyecta residuales blanqueados de la capa 12 (640 → 320 dimensiones) en una clave de sujeto, entrenada con InfoNCE multi-positivo de último token sobre 9 relaciones disjuntas y 600 nombres sintéticos extraídos de aproximadamente 1,36 × 10^13 pares de dos sílabas, más un margen de prosa genérica; una clave de relación sin entrenar tomada del residual de la última capa (H[17], 640 dimensiones) y centrada con una media corriente bayesiana en línea; un valor que almacena el unembedding unitario del primer token de respuesta; y una compuerta de familiaridad del sujeto que modula la lectura.

La lectura usa atención factorizada cúbica `relu(S·Ks)^3 * relu(R·Kr)` con `beta=200`, sumada a H[17] con un `alpha` del 6 % al 10 % de la norma residual típica. La escritura aplica una regla delta con período refractario de más de 8 tokens sobre slots coincidentes y, en caso contrario, asigna un slot nuevo salvo que el banco de fondo (`bg_bank`, 2.048 entradas en `v1` y 4.096 en `v2`) marque la clave como prosa genérica. No se reporta RLHF ni DPO; el entrenamiento se limita a la `KeyNet` y a los calibradores. Los umbrales se ajustaron exclusivamente sobre `VAL_SEED=200` y se congelaron para los tests.

## Capacidades

- Almacenamiento factual continuo en una sola pasada sin parser sintáctico ni etiquetas de span de sujeto en entrenamiento ni inferencia.
- Recall de paráfrasis no vistas sobre hechos sintéticos: 86,1 %–86,7 % (rango por semilla 83,7–88,6 %).
- Resistencia a distractores: 85,9 %–86,3 % de recall absoluto tras 16.000 tokens de distractor en streaming (99,8 % de retención relativa).
- Compresión de claves mediante claves ternarias con signo al 70 % de silencio: 82,2 % de recall (rango 79,1–84,4 %) con feedback de error cuantizado en signo.
- Edición de modelo sin modificar pesos: la memoria se escribe y sobrescribe en la tabla lateral, no en los parámetros de Gemma.
- Preservación del comportamiento base: KL de 0,00020–0,00110 sobre 20.000 tokens de TinyStories con la compuerta de familiaridad prácticamente cerrada.
- Integración con mecanismos de sorpresa tipo Titans (`tau_surp=4.0`) en la evaluación T3.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento; el alcance es exclusivamente memoria factual de primer token.

## Casos de uso

- Investigación en edición de conocimiento: servir como banco de pruebas reproducible para comparar memorias laterales (GRACE, Larimar, MEMOIR) sin reentrenar el modelo base, gracias a los artefactos de 5 semillas incluidos.
- Actualización de hechos sin reentrenamiento: en un asistente desplegado, escribir nuevos pares sujeto-relación en la tabla lateral en lugar de hacer fine-tuning, manteniendo los pesos de Gemma intactos y la licencia MIT.
- Evaluación de robustez frente a distractores: usar el harness T2-noise para medir cuánto degrada el recall la introducción de 16.000 tokens de ruido en streaming antes de adoptar una técnica similar en producción.
- Estudio de cuantización de claves: emplear la variante `Ternary-Spike` (claves ternarias con signo, 70 % de silencio) para analizar el compromiso entre compresión de memoria y recall (82,2 % frente a 86,1–86,7 % en coma flotante).
- Análisis de olvido catastrófico y retención: usar la métrica KL sobre TinyStories para cuantificar cuánto altera una memoria lateral el comportamiento del modelo base en texto genérico.
- Docencia y reproducción de papers: el repositorio GitHub y el Space interactivo permiten reproducir los resultados de 5 semillas en hardware de consumo (evaluación en MPS `float32`), lo que facilita su uso en cursos de interpretabilidad y memorias externas.
- Prototipado de asistentes con memoria de hechos de usuario: almacenar atributos de persona (ciudad, trabajo, mascota) en slots y recuperarlos por paráfrasis, con la advertencia de que el alcance actual es sintético y de primer token.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre semillas 0 a 4 con Gemma 3 270M en MPS `float32`. Umbrales ajustados en `VAL_SEED=200` y congelados para test.

| Método | Sin parser | T1 held_free [min–max] | T1 held_cons | T2 over_new | T3 abs (ret) | T4 KL (gate_open) |
|---|---|---|---|---|---|---|
| Base-ZeroShot | — | no disponible en el extracto | no disponible | no disponible | no disponible | no disponible |
| OnlineSlotDAM (float) | Sí | 86,1–86,7 % [83,7–88,6 %] | no disponible en el extracto | no disponible | 85,9–86,3 % (99,8 %) | 0,00020–0,00110 |
| OnlineSlotDAM (Ternary-Spike) | Sí | 82,2 % [79,1–84,4 %] | no disponible en el extracto | no disponible | no disponible | 0,00105 (2/20.000 tokens) |

Ablaciones reportadas: el centrado bayesiano en línea de la clave de relación aporta +4,3 puntos frente al centrado estático y +20,3 puntos frente a `RawH17` sin centrar; una `RelNet` aprendida sobreajusta y se queda en 56,4 %. En T2-noise, `Scalar-PESP` (0,7433 / 0,7322) y `Spike-PESP` (0,7344 / 0,7389) rinden de forma muy similar. La coincidencia de claves dispersas en NumPy sin acelerar es entre 172 y 593 veces más lenta en CPU (65,6–225,2 ms frente a 0,38 ms con `SGEMM` de BLAS). No se han publicado resultados en benchmarks abiertos como CounterFact, zsRE o EasyEdit en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 270 M en `float32` ocupa aproximadamente 1,1 GB de pesos; en `float16` o `bfloat16`, unos 0,55 GB. La memoria lateral añade una tabla de slots cuyo tamaño depende del número de hechos almacenados y no se cuantifica en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 2–4 GB de VRAM para el modelo base; la evaluación del autor se ejecutó en Apple MPS con `float32`. Para el harness completo con 5 semillas y baseline se recomienda una GPU de 8 GB o superior.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, así como en Apple Silicon vía MPS.
- Opciones de despliegue: PyTorch nativo (librería declarada); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y el pipeline no está disponible en la model card.
- Latencia y throughput: no disponibles para inferencia estándar. Sí se reporta que la coincidencia de claves dispersas sin acelerar tarda 65,6–225,2 ms por consulta en CPU frente a 0,38 ms con `SGEMM`, lo que condiciona el diseño de producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma3-270m-continual-memory | 270 M (base congelado) | no disponible | Memoria lateral key-value sobre Gemma 3 | MIT | Hugging Face |
| GRACE (paper) | Depende del base | no disponible | Codebook discreto por capa con compuerta de radio | no disponible | Paper |
| Larimar (paper) | Depende del base | no disponible | Memoria episódica externa sin gradientes y detector de alcance | no disponible | Paper |
| MEMOIR (paper) | Depende del base | no disponible | Clave residual dispersa top-k con compuerta de solapamiento | no disponible | Paper |
| WISE (paper) | Depende del base | no disponible | Memoria lateral con compuerta | no disponible | Paper |

La comparación directa de rendimiento con estos métodos no está disponible en la información proporcionada, ya que el autor los cita como trabajo previo y no como baseline numérico en el extracto. El propio autor señala CounterFact, zsRE y EasyEdit GRACE/WISE como evaluación pendiente.

## Limitaciones y advertencias

- Alcance sintético: la evaluación se limita a mundos de 240 personas y 3 relaciones (ciudad, trabajo, mascota); no hay resultados en benchmarks abiertos.
- Solo primer token: la memoria almacena y puntúa únicamente `U[tok_ids[0]]`, no spans multi-token ni respuestas completas.
- KL cercano a cero por la compuerta cerrada: en 20.000 tokens de TinyStories la compuerta no se abre en las semillas 0–3 y solo en 2 tokens (0,0001) en la semilla 4; esto mide preservación del comportamiento base, no calidad de la memoria en texto libre.
- El ahorro de "16×" (80 B frente a 1.280 B) aplica solo a las claves `Ks` de 320 dimensiones; cada slot sigue almacenando `Kr0`, `V` y `Res` en coma flotante.
- La coincidencia de claves dispersas sin acelerar es entre 172 y 593 veces más lenta que `SGEMM` en CPU, lo que limita el despliegue en producción sin optimización.
- Idioma: solo inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible; la memoria lateral no corrige errores del modelo base fuera de los hechos almacenados.
- Sesgos: no documentados; los nombres y relaciones son sintéticos y no se analiza sesgo demográfico.
- Licencia MIT declarada, pero el modelo base Gemma 3 está sujeto a los términos de uso de Google; conviene verificar la compatibilidad para uso comercial.
- Repositorio de 0,0 GB y 55 descargas: artefacto de investigación con poca adopción, sin pipeline declarado ni garantías de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jordanrburger/gemma3-270m-continual-memory
- Repositorio de código y reporte: https://github.com/jordanrburger/onlineslotdam
- Informe interactivo: https://huggingface.co/spaces/jordanrburger/onlineslotdam-report
- Modelo base: https://huggingface.co/google/gemma-3-270m
- GRACE: https://arxiv.org/abs/2211.11031
- Larimar: https://arxiv.org/abs/2403.11901
- MEMOIR: https://arxiv.org/abs/2506.07899
- SERAC: https://arxiv.org/abs/2206.06520
- WISE: https://arxiv.org/abs/2405.14768
- kNN-LM: https://arxiv.org/abs/1911.00172
- Fast Weight Programmers: https://arxiv.org/abs/2102.11174
- Titans: https://arxiv.org/abs/2501.00663
- Modern Hopfield: https://arxiv.org/abs/2008.02217
- Transformer-Patcher: https://arxiv.org/abs/2301.09785
- ROME: https://arxiv.org/abs/2202.05262
- Gemma 3: https://arxiv.org/abs/2503.19786
