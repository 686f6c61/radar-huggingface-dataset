# awahab111/urdu-126m

## Resumen

urdu-126m es un modelo de lenguaje causal (decoder-only) de 125,9 millones de parámetros entrenado desde inicialización aleatoria sobre texto en urdu por el autor awahab111. Emplea la arquitectura de nanochat (el proyecto de Karpathy), que incorpora value embeddings, smear gate, lambdas residuales por capa y soft cap en los logits, y un tokenizador BPE específico de urdu de 32.768 entradas entrenado sobre el mismo corpus. No utiliza pesos preentrenados en ninguna etapa y es un modelo base: continúa texto, no sigue instrucciones.

El proyecto existe para abordar un problema concreto: el urdu está mal servido por tokenizadores diseñados para inglés. Medido sobre 3.000 documentos de Wikipedia en urdu no vistos en entrenamiento, el BPE de GPT-2 consume 5,95 tokens por palabra (1,42 bytes por token), mientras que el tokenizador de este modelo consume 1,25 tokens por palabra (6,76 bytes por token), es decir, 4,76 veces menos tokens para el mismo texto. Esto reduce proporcionalmente el coste de entrenamiento e inferencia por documento.

Se entrenó con 0,84B de tokens en una sola pasada sobre un corpus de 2,85B de tokens procedente de FineWeb-2 (`urd_Arab`) y Wikipedia en urdu, con una ventana de contexto de 2.048 tokens. Es relevante como referencia reproducible de preentrenamiento from-scratch en un idioma de bajos recursos: el entrenamiento completo costó 1,92 dólares en una única L40S durante 59 minutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo nanochat (value embeddings, smear gate, lambdas residuales por capa, soft cap en logits) |
| Parametros totales | 125,9M almacenados (42,0M en matrices transformer + cabeza de salida) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (no existe implementación GGUF/llama.cpp de esta arquitectura) |
| Idiomas soportados | urdu (ur) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; no es un modelo `transformers`) |

Detalles adicionales de arquitectura: 8 capas, d_model 512, 4 cabezas de consulta y 4 de clave/valor con dimensión de cabeza 128, MLP con expansión 4x y activación ReLU al cuadrado, RoPE para posiciones, RMSNorm pre-norm, atención con ventana deslizante y patrón `SSSL` (un cuarto de contexto en las capas S), vocabulario de 32.768.

Desglose de parámetros: matrices transformer (atención + MLP) 25,2M; cabeza de unembedding 16,8M; embedding de tokens 16,8M; value embeddings 67,1M; total almacenado 125,9M. Más de la mitad del modelo son tablas de búsqueda, no cómputo; la cifra relevante para comparar tamaños o razonar sobre escalado es 42,0M (matrices más cabeza).

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de nanochat: transformer decoder-only con 8 capas, RoPE, RMSNorm pre-norm, atención de ventana deslizante con patrón `SSSL` y value embeddings (que concentran 67,1M de los 125,9M de parámetros). No es compatible con `transformers` ni existe implementación en llama.cpp o GGUF de esta arquitectura, por lo que debe ejecutarse con el código de nanochat.

Datos de entrenamiento: fuentes FineWeb-2 `urd_Arab` y Wikipedia `20231101.ur`. Antes del filtrado había 4,86M de documentos web y 200.154 artículos; tras limpieza quedaron 4.048.757 documentos. El corpus contiene 2,85B de tokens, de los cuales este modelo usó 0,84B en una sola pasada sin repetición. La normalización incluye plegado de yeh/kaf/heh árabes a puntos de código urdu, eliminación de diacríticos y controles bidi, normalización de dígitos y eliminación de URLs y marcado. Las puertas de calidad cubren puntuación de idioma, tamaño de clúster de duplicados, límites de longitud, ratio de escritura, ratio de símbolos y guarda de repetición. La deduplicación es exacta con BLAKE2b entre ambas fuentes. El split de validación es solo Wikipedia, excluido del entrenamiento, de modo que el bpb de validación mide generalización entre fuentes.

Receta de entrenamiento: una L40S en Modal en bf16, 3.200 pasos, batch de 262.144 tokens con acumulación de gradiente, 59 minutos de reloj y 1,92 dólares de coste de cómputo. Optimizador Muon para matrices (lr 0,02, momentum 0,95) y AdamW para embeddings (0,3) y escalares; weight decay 0,28; 40 pasos de warmup, 65% de warmdown y LR final del 5% del pico. Checkpoints cada 200 pasos. No se menciona RLHF ni DPO: es un modelo base sin ajuste de instrucciones.

## Capacidades

- Generación de texto en urdu: continuación de texto autoregresiva con contexto de 2.048 tokens.
- Modelado de lenguaje y compresión de urdu: bpb de validación de 0,6953 sobre Wikipedia no vista.
- Evaluación de continuaciones: 57,05% en HellaSwag-ur (elección de continuación entre 4 opciones) y 24,25% en top-1 de palabra final.
- Tokenización eficiente de urdu: 1,25 tokens por palabra, 6,76 bytes por token, 4,76 veces menos tokens que GPT-2 BPE sobre el mismo texto.
- No soporta instrucciones: es un modelo base, no un modelo de chat o instruct.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento (etiquetas think), visión, audio ni otras modalidades.
- Capacidades multilingües: no disponibles; el tokenizador está diseñado solo para urdu y es caro en inglés (3 tokens para `education` frente a 1 en GPT-2).

## Casos de uso

- Investigación en preentrenamiento de bajos recursos: sirve como referencia reproducible de un pipeline completo from-scratch (tokenizador, limpieza, deduplicación, receta de optimización) con coste de 1,92 dólares, útil para replicar el experimento en otros idiomas con pocos datos.
- Desarrollo y validación de tokenizadores de urdu: el modelo y su tokenizador permiten medir tokens por palabra y bytes por token frente a tokenizadores multilingües, y cuantificar el ahorro de coste en entrenamiento e inferencia.
- Punto de partida para ajuste fino supervisado (SFT) en tareas de urdu: al ser un modelo base con pesos disponibles y licencia no comercial, puede usarse como inicialización para clasificación, resumen o generación de titulares en urdu en entornos de investigación.
- Evaluación de modelos de lenguaje en urdu: las sondas de la model card (HellaSwag-ur, top-1 de palabra final, bpb) proporcionan una batería lista para comparar modelos de urdu de tamaño similar.
- Generación de texto de bajo coste en entornos con restricciones de cómputo: con 125,9M de parámetros y 42,0M de parámetros de cómputo efectivo, la inferencia cabe en cualquier GPU moderna e incluso en CPU, adecuado para prototipos de continuación de texto en urdu.
- Estudio de escalado en idiomas de bajos recursos: la familia incluye urdu-286m con el mismo corpus, tokenizador y receta, lo que permite comparar directamente el efecto del tamaño (0,84B frente a 2,20B de tokens, bpb 0,6953 frente a 0,6113).
- Análisis de calidad de corpus en urdu: las métricas de repetición (share de 4-gramas repetidos del 7,95%, Distinct-2 de 0,813) permiten evaluar la diversidad de las salidas de un modelo entrenado con un solo pase sobre datos filtrados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), sobre el split de Wikipedia en urdu no visto en entrenamiento (3.000 documentos excluidos):

| Metrica | Valor | Nota |
|---|---|---|
| Bits per byte (menor es mejor) | 0,6953 | Split completo de validación |
| HellaSwag-ur, continuación entre 4 opciones | 57,05% | Precisión |
| Top-1 de palabra final | 24,25% | Precisión |

Evolución del bpb de validación durante el entrenamiento:

| Paso | bpb |
|---|---|
| 0 | 2,2648 |
| 250 | 0,9639 |
| 500 | 0,8535 |
| 1000 | 0,8089 |
| 1500 | 0,7783 |
| 2000 | 0,751 |
| 2500 | 0,722 |
| 3000 | 0,6965 |
| 3200 | 0,6953 |

Comparación con urdu-286m (mismo corpus, tokenizador y receta; 12 capas, 84,9M de parámetros en matrices, 286M totales, 2,20B de tokens):

| Metrica | urdu-126m | urdu-286m | Diferencia | Test |
|---|---|---|---|---|
| HellaSwag-ur, 4 opciones | 57,05% | 60,60% | +3,55 pts | McNemar, p = 9,9e-06 |
| Top-1 de palabra final | 24,25% | 25,45% | +1,20 pts | McNemar, p = 0,0025 |
| Share de 4-gramas repetidos (menor es mejor) | 7,95% | 3,64% | -4,31 pts | descriptivo |
| Distinct-2 (mayor es mejor) | 0,813 | 0,881 | +0,068 | descriptivo |
| Bits per byte, split completo | 0,6953 | 0,6113 | -12% | no indicado |

La model card advierte de dos caveats: el bpb compara modelos sobre el mismo texto, no entre idiomas, porque el urdu en UTF-8 ocupa dos bytes por carácter y cada byte transporta menos información que un byte en inglés; y un bpb menor indica mejor compresión del urdu, no mejor razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 125,9M de parámetros en bf16 el peso ocupa aproximadamente 0,25 GB, más activaciones y caché KV para 2.048 tokens (8 capas, 4 cabezas KV de dimensión 128).
- GPU recomendadas: el autor entrenó en una NVIDIA L40S; para inferencia cualquier GPU con al menos unos pocos GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier RTX moderna (por ejemplo RTX 3060, 4060, 4090) e incluso en CPU, dado el tamaño del modelo.
- Opciones de despliegue: únicamente el código de nanochat (https://github.com/karpathy/nanochat); no existe implementación en llama.cpp, Ollama, vLLM ni TGI, y no es un modelo `transformers`.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en urdu | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| urdu-126m | 125,9M (42,0M de cómputo) | 2.048 | bpb 0,6953; HellaSwag-ur 57,05% | CC BY-NC 4.0 | Hugging Face, requiere código nanochat |
| urdu-286m | 286M (84,9M de cómputo) | no disponible | bpb 0,6113; HellaSwag-ur 60,60% | no disponible | Hugging Face |
| GPT-2 BPE como tokenizador de referencia | no aplica (tokenizador) | no aplica | 5,95 tokens/palabra frente a 1,25 | no aplica | público |

No se dispone de comparación con otros modelos de lenguaje en urdu de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no mantiene formato de chat y no debe usarse directamente como asistente.
- Licencia CC BY-NC 4.0: prohíbe el uso comercial. Además, los datos de origen tienen licencias propias (FineWeb-2 ODC-By 1.0, texto de Wikipedia CC BY-SA) que conviene revisar para cualquier uso derivado.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; un modelo de 126M entrenado con 0,84B de tokens tiene capacidad limitada de conocimiento y razonamiento.
- Contexto corto: 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo urdu: el tokenizador está optimizado para urdu y es ineficiente en inglés (3 tokens para `education` frente a 1 en GPT-2); no es adecuado para cargas multilingües.
- Rendimiento limitado en tareas de comprensión: 24,25% en top-1 de palabra final y 57,05% en HellaSwag-ur, lejos de modelos de mayor escala.
- Repetición: el share de 4-gramas repetidos es del 7,95%, indicativo de tendencia a repetir en generaciones largas.
- Compatibilidad: no es un modelo `transformers` y no existe implementación GGUF ni llama.cpp de la arquitectura nanochat, lo que limita las opciones de despliegue y cuantización.
- Benchmarks no verificados: los resultados de la model card están marcados como `verified: false`; las métricas de McNemar indican significación estadística frente a urdu-286m, pero no validación externa.
- El bpb no es comparable entre idiomas y no mide razonamiento; no debe usarse como única señal de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/awahab111/urdu-126m
- Modelo hermano urdu-286m: https://huggingface.co/awahab111/urdu-286m
- Repositorio nanochat (arquitectura y código de ejecución): https://github.com/karpathy/nanochat
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia en urdu: https://huggingface.co/datasets/wikimedia/wikipedia
