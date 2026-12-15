# awahab111/urdu-286m

## Resumen

`urdu-286m` es un modelo de lenguaje causal (decoder-only) de 286,3 millones de parámetros entrenado desde inicialización aleatoria sobre texto en urdu por el autor awahab111. No parte de pesos preentrenados de ningún otro modelo: tanto los pesos como el tokenizador BPE de 32.768 entradas se han construido específicamente para urdu, lo que lo convierte en un ejercicio de preentrenamiento from-scratch orientado a un idioma de bajos recursos.

El modelo sigue la arquitectura de nanochat (value embeddings, smear gate, lambdas residuales por capa y logit soft cap) con 12 capas, d_model 768, atención con ventana deslizante y contexto de 2.048 tokens. Se entrenó con 2,20 mil millones de tokens en una sola pasada sobre un corpus derivado de FineWeb-2 (`urd_Arab`) y Wikipedia en urdu, en 4.200 pasos sobre una única GPU L40S (5,8 horas, 11,38 USD).

Su relevancia está en dos frentes: demuestra que un tokenizador especializado en urdu reduce el coste por documento 4,76 veces frente a GPT-2 BPE (1,25 tokens por palabra frente a 5,95), y publica una comparación controlada de escalado frente a `urdu-126m` con la misma receta. Es un modelo base: continúa texto, no sigue instrucciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo nanochat (value embeddings, smear gate, lambdas residuales, logit soft cap) |
| Parámetros totales | 286,3M (84,9M en matrices transformer, 25,2M en head de unembedding, 25,2M en embedding de tokens, 151,0M en value embeddings) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | no disponible (pesos en bf16; no existe implementación GGUF/llama.cpp de esta arquitectura) |
| Idiomas soportados | urdu (`ur`) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | PyTorch (repo de 0,8 GB); no es un modelo `transformers` |

Detalles adicionales de arquitectura: 12 capas, d_model 768, 6 cabezas de query y 6 de KV con dimensión de cabeza 128, MLP con expansión 4x y ReLU al cuadrado, RoPE para posiciones, RMSNorm pre-norm, atención con ventana deslizante y patrón `SSSL` (un cuarto de contexto en las capas S). Vocabulario de 32.768 entradas.

## Arquitectura y entrenamiento

El modelo es un transformer causal con las modificaciones propias de nanochat: embeddings de valor adicionales (que concentran 151,0M de los 286,3M parámetros), una compuerta de suavizado (smear gate), lambdas residuales por capa y un tope suave sobre los logits. El autor señala que más de la mitad de los parámetros son tablas de búsqueda y que la cifra relevante para comparar tamaños o razonar sobre escalado es 110,1M (matrices más head), que es lo que opera aritméticamente sobre cada token.

El entrenamiento se hizo en una sola GPU L40S en Modal con bf16, 4.200 pasos, batch efectivo de 524.288 tokens con acumulación de gradientes, 5,8 horas de reloj y un coste de 11,38 USD. Optimizador Muon para las matrices (lr 0,02, momentum 0,95) y AdamW para embeddings (0,3) y escalares, weight decay 0,28, 40 pasos de warmup y 65% de warmdown hasta el 5% del LR pico. Checkpoints cada 200 pasos.

Datos: FineWeb-2 `urd_Arab` y Wikipedia `20231101.ur`, con 4,86M documentos web y 200.154 artículos antes del filtrado y 4.048.757 documentos tras la limpieza. El corpus contiene 2,85 mil millones de tokens y el modelo consumió 2,20 mil millones en una sola pasada sin repetición. La normalización pliega yeh/kaf/heh árabes a puntos de código urdu, elimina diacríticos y controles bidi, normaliza dígitos y retira URLs y marcado. Los filtros de calidad incluyen puntuación de idioma, tamaño de clúster de duplicados, límites de longitud, ratio de escritura, ratio de símbolos y guarda de repetición; la deduplicación es exacta con BLAKE2b entre ambas fuentes. El split de validación es solo de Wikipedia y queda excluido del entrenamiento, de modo que la bpb de validación mide generalización entre fuentes. No se menciona RLHF ni DPO: es un modelo base sin ajuste de instrucciones.

El tokenizador es el núcleo del proyecto: un BPE de 32.768 entradas entrenado sobre el mismo corpus. Sobre 3.000 documentos de Wikipedia en urdu reservados (11,4M de caracteres), GPT-2 BPE produce 5,95 tokens por palabra y 1,42 bytes por token, frente a 1,25 tokens por palabra y 6,76 bytes por token del tokenizador urdu. El compromiso es explícito: gasta 3 tokens en `education` donde GPT-2 gasta 1.

## Capacidades

- Generación de texto en urdu por continuación de contexto (modelo base, sin ajuste de instrucciones).
- Modelado de lenguaje y compresión de texto en urdu, medible con bits per byte independiente del tokenizador.
- Continuación de opciones en tareas de sentido común (evaluado con HellaSwag-ur, 4-way continuation).
- Predicción de la palabra final de una secuencia (final-word top-1).
- Tokenización eficiente de urdu con el BPE propio de 32.768 entradas.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al urdu: el tokenizador es caro en inglés por diseño.

## Casos de uso

- Investigación sobre tokenizadores para idiomas de bajos recursos: el modelo permite reproducir la comparación de coste por documento entre GPT-2 BPE y un BPE específico de urdu (4,76x menos tokens) sobre el mismo corpus, con el código de nanochat.
- Estudios de escalado controlado: `urdu-286m` y `urdu-126m` comparten corpus, tokenizador y receta, de modo que la diferencia de 12% en bpb de validación aísla el efecto del tamaño sin confundirlo con cambios de datos.
- Evaluación de modelos base en urdu: sirve como referencia de bpb (0,6113) y de HellaSwag-ur (60,6%) para comparar futuros modelos preentrenados en este idioma.
- Generación de texto experimental en urdu: al ser un modelo base, puede usarse para continuación de documentos y para medir coherencia local con métricas como distinct-2 (0,881) y la tasa de 4-gramas repetidos (3,64%).
- Reproducción de bajo coste: la receta completa (una L40S, 5,8 h, 11,38 USD) es replicable para validar pipelines de limpieza, deduplicación y filtrado de calidad sobre FineWeb-2 en otros idiomas de bajos recursos.
- Base para ajuste posterior: al estar entrenado from-scratch y con un tokenizador propio, puede servir de punto de partida para experimentos de fine-tuning en tareas concretas de urdu, siempre que se respete la licencia no comercial.
- Docencia y divulgación de preentrenamiento: el proyecto documenta paso a paso tokenizador, corpus, optimizador (Muon + AdamW) y curva de validación, lo que lo hace útil como material didáctico.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de validación de Wikipedia en urdu reservado (3.000 documentos excluidos del entrenamiento):

| Métrica | Valor |
|---|---|
| Bits per byte (menor es mejor) | 0,6113 |
| HellaSwag-ur, continuación 4-way | 60,6% |
| Final-word top-1 | 25,45% |

Comparación de escalado con `urdu-126m`, sobre los mismos ítems del split reservado:

| Métrica | urdu-126m | urdu-286m | Diferencia | Test |
|---|---|---|---|---|
| HellaSwag-ur, continuación 4-way | 57,05% | 60,60% | +3,55 pts | McNemar, p = 9,9e-06 |
| Final-word top-1 | 24,25% | 25,45% | +1,20 pts | McNemar, p = 0,0025 |
| Cuota de 4-gramas repetidos (menor es mejor) | 7,95% | 3,64% | -4,31 pts | descriptivo |
| Distinct-2 (mayor es mejor) | 0,813 | 0,881 | +0,068 | descriptivo |
| Bits per byte | 0,6953 | 0,6113 | -0,084 | no disponible |

Evolución de la bpb de validación durante el entrenamiento:

| Paso | bpb |
|---|---|
| 0 | 2,2649 |
| 500 | 0,7859 |
| 1000 | 0,7364 |
| 1500 | 0,7197 |
| 2000 | 0,6935 |
| 2500 | 0,6717 |
| 3000 | 0,6501 |
| 3500 | 0,6327 |
| 4000 | 0,6151 |
| 4200 | 0,6113 |

La familia incluye también `urdu-126m` (8 capas, 25,2M en matrices transformer, 126M totales, 0,84B tokens, bpb 0,6953, UrduMMLU 24,84%) y `urdu-286m` (12 capas, 84,9M en matrices, 286M totales, 2,20B tokens, bpb 0,6113, UrduMMLU 24,58%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 286,3M parámetros en bf16 el peso ronda los 0,57 GB, a lo que hay que sumar activaciones y caché KV para 2.048 tokens de contexto.
- GPU recomendadas: el autor entrenó en una L40S; para inferencia cabe con holgura en cualquier GPU con varios GB de VRAM.
- Cabe en GPU de consumo: sí, por tamaño, en cualquier tarjeta con al menos unos pocos GB de VRAM; no hay datos publicados de latencia ni throughput.
- Opciones de despliegue: únicamente el código de nanochat. El autor indica explícitamente que no existe implementación en llama.cpp ni en GGUF de esta arquitectura, y que no es un modelo `transformers`. No hay soporte documentado de vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| urdu-286m | 286,3M (110,1M en matrices + head) | 2.048 | bpb 0,6113; HellaSwag-ur 60,6%; UrduMMLU 24,58% | CC BY-NC 4.0 | Hugging Face, código nanochat |
| urdu-126m | 126M (25,2M en matrices) | no disponible | bpb 0,6953; HellaSwag-ur 57,05%; UrduMMLU 24,84% | CC BY-NC 4.0 | Hugging Face, código nanochat |
| Modelos comparables de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos de otros modelos de la misma categoría en la información disponible; la única comparación publicada es interna a la familia `urdu-126m` / `urdu-286m`.

## Limitaciones y advertencias

- Es un modelo base: continúa texto y no sigue instrucciones. No debe usarse directamente como asistente conversacional.
- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorización. Además, los datos de origen tienen licencias propias (FineWeb-2 ODC-By 1.0, Wikipedia CC BY-SA) que conviene revisar.
- Riesgo de alucinación y de texto incoherente: con 2,20B tokens de entrenamiento y 4.200 pasos, el modelo está lejos de la saturación; la final-word top-1 del 25,45% indica una capacidad predictiva limitada.
- Contexto corto: 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo urdu: el tokenizador penaliza el inglés (3 tokens por `education` frente a 1 en GPT-2) y no hay capacidades multilingües.
- Bits per byte no es comparable entre idiomas: el urdu en UTF-8 ocupa dos bytes por carácter, de modo que cada byte transporta menos información que un byte en inglés. Una bpb menor indica mejor compresión, no mejor razonamiento.
- El modelo no es compatible con `transformers`, llama.cpp ni GGUF; el despliegue depende del código de nanochat, lo que limita las herramientas estándar de producción.
- Los benchmarks están declarados por el autor y marcados como no verificados.
- Sesgos: no se documentan análisis de sesgo; el corpus procede de web y Wikipedia en urdu, con los sesgos propios de esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/awahab111/urdu-286m
- Modelo hermano urdu-126m: https://huggingface.co/awahab111/urdu-126m
- Repositorio nanochat: https://github.com/karpathy/nanochat
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
