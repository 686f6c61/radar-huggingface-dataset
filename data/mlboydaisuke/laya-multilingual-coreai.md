# mlboydaisuke/Laya-Multilingual-CoreAI

## Resumen

Laya-Multilingual-CoreAI es una exportación del modelo `convaiinnovations/laya` (subcarpeta `multilingual/`, versión 0.3.4) al formato `.aimodel` de Core AI, el runtime de ML en dispositivo de Apple que sustituye a Core ML en iOS 27 y macOS 27. Lo publica el usuario `mlboydaisuke` bajo licencia Apache-2.0. No es un modelo generativo: es un encoder de tipo decisión que, dada una entrada (mensaje, correo, registro JSON o conversación) y una pregunta tipada (`choice`, `score` o `noul`), devuelve una probabilidad para cada opción en un único forward pass, sin bucle de muestreo ni caché KV.

La arquitectura subyacente es un encoder mmBERT-base con disposición ModernBERT: 22 capas, dimensión oculta 768, 12 cabezas de 64 dimensiones, MLP GLU de 1152 con GELU exacto, atención y LayerNorm sin sesgo (ε 1e-5) y vocabulario de 256.000 tokens. La atención es global en las capas 0, 3, …, 21 y de ventana deslizante de radio inclusivo 64 en el resto, con RoPE θ 160.000 en ambos casos. Sobre el encoder se añade un embedding de tipo de pregunta, dos capas transformer pre-norm (768, 12 cabezas, ReLU 3072), un scorer por posición y una cabeza `act` auxiliar.

Su relevancia es doble: es el primer modelo de decisión de tipo encoder en el CoreAI-Model-Zoo (los anteriores eran modelos de lenguaje leídos tras un prefill) y demuestra que una clasificación multilingüe calibrada puede ejecutarse en el GPU de un iPhone 17 Pro con una mediana de 53 ms por decisión a ventana de 256 tokens, con desviación máxima de 1e-3 respecto a las probabilidades del publicador. El total de parámetros es de 321.908.998, almacenados en F16 salvo un buffer de temperatura de tres valores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder mmBERT-base (layout ModernBERT) + embedding de tipo + 2 capas transformer + scorer por posición + cabeza act |
| Parametros totales | 321.908.998 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana S = 256 o 512 tokens (elección en tiempo de exportación); ventana deslizante de radio 64 en capas no globales |
| Tipos de cuantizacion | variantes wfp16 y fp32 en el bundle; pesos almacenados en F16 salvo buffer de temperatura |
| Idiomas soportados | multilingüe, con etiquetas explícitas en inglés (en) y japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.aimodel` (bundle Core AI con funciones `main` y `act`); origen en safetensors (`model.safetensors`, `encoder/config.json`) |

## Arquitectura y entrenamiento

El modelo es un encoder mmBERT-base con el layout de ModernBERT. Tiene 22 capas con dimensión oculta 768 y 12 cabezas de atención de 64 dimensiones. El MLP es de tipo GLU con dimensión 1152 y GELU exacto. Atención, MLP y LayerNorm son sin sesgo, con ε 1e-5. La atención es global en las capas 0, 3, 6, 9, 12, 15, 18 y 21, y de ventana deslizante con radio inclusivo 64 en el resto; ambas usan RoPE con θ 160.000. El vocabulario es de 256.000 tokens con tokenizador BPE estilo Gemma y fallback de bytes.

Sobre el encoder se apilan un embedding de tipo de pregunta (choice / score / noul), dos capas transformer pre-norm (768, 12 cabezas, ReLU 3072), un scorer compuesto por LayerNorm → Linear → GELU → Linear aplicado en cada posición y una cabeza `act` que recibe el vector `pooled_cls` (768) más cuatro features (top1, top1 − top2, entropía normalizada y K/255) y emite dos logits. El contrato del grafo es estático: `input_ids` [1, S] int32 con padding a la derecha, `attention_mask` [1, S] int32, `qtype_onehot` [1, 3] fp32; salidas `token_logits` [1, S] fp32 y `pooled_cls` [1, 768] fp32. El batch es 1 y un mismo bundle contiene ambas funciones.

La receta de host es la del publicador, sin cambios: se construye la secuencia `[CLS 2] <type> question: <instructions> [SEP 1] [MASK 4] option … [MASK 4] option … [SEP 1] <state> [SEP 1]` con `build_sequence` de laya (texto de opción ≤ 48 tokens, presupuesto de cabecera 256, estado truncado a la derecha), se recogen los `token_logits` en las posiciones de los marcadores `[MASK]`, se aplica softmax crudo para las cuatro features de `act` y después se divide por la temperatura de la pregunta (bucket por tipo y K, luego por tipo) antes del softmax final. `metadata.json` incluye las temperaturas del checkpoint (T = 1) y la calibración ajustada que publicó el port a LiteRT (`temperature`, `temperature_by_options`). No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de decisión tipada en un solo forward pass: `choice` (elegir entre opciones nombradas), `score` (escala ordenada) y `noul` (sí/no).
- Salida de probabilidad calibrada por opción, no texto generado; el resultado es directamente una distribución sobre las K opciones.
- Puntuación de cada opción en su propia posición de marcador dentro de una única llamada al encoder.
- Cabeza `act` auxiliar que decide si responder directamente o no, a partir de top1, margen top1 − top2, entropía normalizada y número de opciones.
- Procesamiento de estados heterogéneos: mensajes, correos, registros JSON y conversaciones, truncados a la ventana de 256 o 512 tokens.
- Multilingüe con etiquetas explícitas para inglés y japonés; el resto de idiomas depende de la cobertura del tokenizador y del entrenamiento del modelo base.
- Ejecución en dispositivo en Apple Silicon (GPU o Neural Engine) mediante Core AI, sin dependencia de servidor.
- No soporta tool calling, function calling, agentes multi-paso ni generación de texto: es un encoder de clasificación, no un modelo de lenguaje.

## Casos de uso

- Triaje de correo entrante: dada la cabecera y el cuerpo de un correo, plantear una pregunta `choice` con categorías (soporte, facturación, spam, interno) y usar la distribución de probabilidad para enrutar al equipo correcto; la ventana de 512 tokens cubre la mayoría de correos truncados.
- Moderación de mensajes en el dispositivo: pregunta `noul` sobre si un mensaje incumple una política concreta, con la probabilidad como umbral ajustable; al ejecutarse en el GPU del iPhone no envía contenido a servidores.
- Encuestas y formularios con escala: pregunta `score` sobre una escala ordenada (satisfacción 1-5, urgencia, sentimiento) aprovechando la calibración por tipo y por número de opciones del checkpoint.
- Enrutado de tickets de soporte: combinar `choice` sobre el producto o departamento con `score` sobre la urgencia en dos llamadas al mismo bundle, con latencias de decenas de milisegundos por decisión en hardware Apple reciente.
- Validación de registros JSON: clasificar campos estructurados (categoría de transacción, tipo de incidencia) sin generar texto, leyendo la probabilidad por opción como señal para reglas de negocio posteriores.
- Clasificación multilingüe en aplicaciones iOS/macOS: usar las etiquetas en y ja del checkpoint para interfaces bilingües, con el resto de idiomas sujeto a validación empírica antes de producción.
- Filtrado previo en pipelines de agentes: usar la cabeza `act` para decidir si una consulta puede responderse con una regla directa o debe escalarse a un modelo generativo, reduciendo coste y latencia.

## Benchmarks y rendimiento

Los datos publicados miden paridad numérica y latencia en Apple M4 Max (macOS 27.0 build 26A428, coreai-build 3600.83.1, JIT `.aimodel`, 2026-09-23). Cada fila procesa las 201 preguntas de su ventana por el pipeline completo (main → features de host → act), 3 ejecuciones por pregunta y después 40 preguntas en caliente; el tiempo en caliente incluye E/S de NumPy.

| Variante | S | Cómputo | Argmax (choice + score) | Máx \|Δp\| a T=1 | Máx \|Δ\| marcador | Act relativo | Deriva en repetición | Carga | Mediana en caliente |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| wfp16 | 256 | GPU | 81/81 | 4,47e-6 | 5,53e-5 | 2,60e-6 | 0 | 570 ms | 12,1 ms |
| wfp16 | 512 | GPU | 81/81 | 4,59e-6 | 1,00e-4 | 3,47e-6 | 0 | 589 ms | 19,5 ms |
| fp32 | 256 | GPU | 81/81 | 4,47e-6 | 5,53e-5 | 2,60e-6 | 0 | 853 ms | 10,4 ms |
| fp32 | 512 | GPU | 81/81 | — | — | — | — | — | — |

En iPhone 17 Pro (2026-09-23), las 201 preguntas a ventana de 256 tokens se mantienen dentro de 1e-3 de las probabilidades del publicador, con 53 ms de mediana por decisión excluyendo la tokenización. La variante `cpu_only` es la opción de paridad, pero sus milisegundos se tomaron con otros procesos usando la CPU de la máquina: son valores de referencia, no una afirmación de velocidad. No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido de GPU dedicada; el bundle pesa 5,2 GB en el repositorio y se ejecuta en memoria unificada de Apple Silicon. Con 321,9 M de parámetros en F16, el peso ronda los 0,64 GB, y el resto del tamaño del repo corresponde a variantes y artefactos de paridad.
- GPU recomendadas: GPU de Apple Silicon (M4 Max medido); Neural Engine soportado por el runtime Core AI. No hay soporte documentado para CUDA, ROCm ni otras GPU en la información disponible.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon con macOS 27; el objetivo declarado incluye iPhone 17 Pro.
- Opciones de despliegue: Core AI con bundles `.aimodel` (funciones `main` y `act`), llamadas directas a `AIModel`; no usa `coreai-sequential` ni `coreai-pipelined`. Existe un port a LiteRT publicado en Hugging Face.
- Latencia y throughput: mediana de 12,1 ms por pregunta completa en M4 Max con wfp16 a S=256 (19,5 ms a S=512); 53 ms por decisión en iPhone 17 Pro a S=256 sin tokenización. Carga del bundle entre 570 y 853 ms según variante.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laya-Multilingual-CoreAI | 321,9 M | 256 / 512 tokens | Encoder de decisión tipada, export Core AI | Apache-2.0 | Hugging Face (`.aimodel`) |
| convaiinnovations/laya (multilingual) | 321,9 M | 256 / 512 tokens | Encoder de decisión tipada, checkpoint original | Apache-2.0 | Hugging Face (safetensors) |
| Laya-Multilingual-LiteRT | no disponible | no disponible | Port a LiteRT del mismo modelo | no disponible en la información | Hugging Face (litert-community) |
| Encoders de clasificación tipo ModernBERT-base | ~150 M típicamente | hasta 8.192 tokens en ModernBERT | Encoder de clasificación estándar | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso; cualquier uso que requiera generación necesita otro modelo.
- El rendimiento multilingüe solo está declarado para inglés y japonés; otros idiomas requieren validación propia antes de producción.
- La ventana máxima es de 512 tokens y el estado se trunca a la derecha, por lo que entradas largas pierden información del final.
- El límite de 48 tokens por texto de opción y el presupuesto de cabecera de 256 condicionan el diseño de las preguntas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración defectuosa: las probabilidades dependen de la temperatura por tipo y por K y de la calibración publicada; fuera de la distribución de entrenamiento pueden no ser fiables.
- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo base multilingüe, cabe esperar los sesgos de su corpus, que no se detalla.
- Dependencia de plataforma: requiere Core AI en iOS 27 / macOS 27 o el port a LiteRT; no hay ruta de despliegue documentada para Linux o Windows.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `convaiinnovations/laya` y de los artefactos de calibración de terceros incluidos.
- Los datos de latencia se midieron en hardware concreto y con control de procesos concurrentes; no deben extrapolarse sin medición propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Laya-Multilingual-CoreAI
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Port a LiteRT: https://huggingface.co/litert-community/Laya-Multilingual-LiteRT
- Zoo card y receta en CoreAI-Model-Zoo: https://github.com/john-rocky/coreai-model-zoo/blob/main/models/laya-multilingual/README.md
- Repositorio CoreAI-Model-Zoo: https://github.com/john-rocky/coreai-model-zoo
- Leaderboard DeviceMark: https://devicemark.github.io/
