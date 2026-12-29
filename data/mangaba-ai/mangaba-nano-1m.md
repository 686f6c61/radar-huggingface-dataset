# mangaba-ai/Mangaba-Nano-1M

## Resumen

Mangaba-Nano-1M es un modelo de lenguaje tiny de 1,41 millones de parámetros desarrollado por Mangaba AI y entrenado desde cero en portugués de Brasil. Se trata de un decoder transformer con el diseño estándar actual (similar a Qwen3 o Llama) cargado mediante `Qwen3ForCausalLM` de Transformers, con 6 capas, dimensión oculta 128, FFN SwiGLU de 256 y atención GQA con 4 cabezas de query y 2 de key/value. El tokenizer BPE se entrenó también desde cero sobre el mismo corpus (vocabulario de 4.096 tokens).

El modelo está pensado como ejercicio de investigación en escalas minúsculas y como base para ajuste fino en tareas estrechas (clasificación, autocompletado, extracción simple) o para despliegue en entornos de borde: microcontroladores, navegadores y CPU sin GPU. Cabe en 5,6 MB. No es un asistente conversacional ni almacena conocimiento factual: a esta escala, el modelo aprende ortografía, morfología y sintaxis del portugués y muy poca semántica.

Su relevancia actual reside en la combinación de receta de entrenamiento (optimizador Muon, schedule WSD, arquitectura moderna con QK-norm y GQA) y los benchmarks publicados frente a baselines de tamaño idéntico (Qwen3 y GPT-2 con AdamW sobre los mismos datos). El `main` corresponde a la versión v1; una variante destilada v2 con 7,5 veces más datos está disponible redirigida a un branch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3ForCausalLM), RoPE θ=10.000, RMSNorm pre-capa, GQA (4 Q / 2 KV), QK-norm, embeddings atados |
| Parámetros totales | 1.411.072 (1,41 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | GGUF (el repo incluye formato GGUF); cuantizaciones específicas no disponibles |
| Idiomas soportados | Portugués de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

Actualmente no existe una variante MoE ni publicaciones de pesos en formatos adicionales fuera de safetensors y GGUF.

## Arquitectura y entrenamiento

Decoder transformer con 6 capas, dimensión oculta 128 y FFN SwiGLU de 256. La atención usa 4 cabezas de query y 2 de key/value (GQA) con head_dim de 32, normalización QK (QK-norm), RoPE con θ=10.000 y ventana de contexto de 512 tokens. Los embeddings de entrada y salida están atados y el vocabulario es de 4.096 tokens BPE entrenado desde cero sobre el mismo corpus. Aunque el `config.json` declara `model_type: qwen3`, los pesos se inicializaron aleatoriamente y no se transfirió ninguno de un modelo Qwen3.

El entrenamiento se realizó sobre 2,85 mil millones de tokens de portugués de Brasil (corpus GigaVerbo-v2 y GigaVerbo-v2-synth) usando el optimizador Muon con un schedule WSD. La versión v2 (branch `v2-destilado`) amplía a 4,9 mil millones de tokens e incorpora destilación desde Mangaba-Base-91M, un modelo de 91,25 M entrenado también desde cero en portugués. El entrenamiento se ejecutó en GPUs NVIDIA L40S propiedad de Mangaba AI, en datacenter en Brasil.

Como innovación destacable frente a modelos del mismo tamaño, la receta (Muon + WSD + QK-norm + GQA) obtiene 1,282 BPB en la validación separada de GigaVerbo, frente a 1,323 del baseline Qwen3+AdamW y 1,425 del baseline GPT-2+AdamW entrenados con los mismos 2,85 B de tokens y el mismo tokenizer. Están documentadas además ablaciones y controles en el informe técnico enlazado desde el repo.

## Capacidades

- Generación de texto en portugués de Brasil en secuencias cortas (hasta 512 tokens).
- Ortografía, morfología y sintaxis del portugués, con nociones muy limitadas de semántica.
- Modelado de secuencias y scoring por log-verosimilitud (evaluado en CALAME-PT y Story Cloze PT).
- Base para ajuste fino supervisado en tareas estrechas: clasificación, autocompletado, extracción estructurada simple.
- Despliegue en entornos de borde: microcontroladores, navegadores y CPU sin GPU.
- No soporta tool calling ni function calling.
- No soporta agentes, razonamiento multi-paso ni modo thinking.
- No soporta visión, audio ni multimodalidad.
- No es un modelo de chat ni mantiene diálogo multi-turno fiables.

## Casos de uso

- Evaluación de recetas de entrenamiento a escala minúscula: sirve como objeto de estudio para comparar optimizadores (Muon frente a AdamW), schedules (WSD frente a coseno) y arquitecturas modernas (QK-norm, GQA) en modelos de 1,41 M, con los baselines ya publicados en la model card.
- Ajuste fino de clasificación de texto corto: partiendo de pesos preentrenados en portugués de Brasil y una ventana de 512 tokens, se puede especializar para etiquetar fragmentos sintácticamente homogéneos en dominios estrechos.
- Autocompletado en formularios o campos estructurados: los pesos atados y el vocabulario pequeño (4.096 tokens) permiten generar completados locales sin llamar a un servicio externo, usando inferencia en CPU.
- Extracción simple de campos en entornos de borde: con 5,6 MB y despliegue GGUF, cabe en dispositivos con memoria muy limitada y puede integrarse en pipelines offline que operen sobre texto en portugués.
- Investigación educativa en LLMs: la combinación de receta completa, ablaciones y baselines publicados lo convierte en un juguete experimental reproducido en GPUs L40S y valido en CPU para enseñar estadios del entrenamiento.
- Ejecución en navegador o microcontroladores: por tamaño (1,41 M de parámetros, 5,6 MB) puede cargarse en WebAssembly o en dispositivos con restricciones severas de memoria, aunque la utilidad semántica a esa escala es muy limitada.
- Scoring de hipótesis en tareas de selección léxica: con la la log-verosimilitud por byte (como en CALAME-PT o Story Cloze PT) puede servir de componente auxiliar en pipelines que elijan entre candidatos cortos generados por otro sistema.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, `verified: false`) sobre validación separada de GigaVerbo-v2 (`edu_high + synth`):

| Métrica | Valor |
|---|---|
| bits per byte (BPB) | 1,282 |
| Perplexity | 22,57 |

Tabla comparativa publicada en la model card:

| Modelo | Parámetros | Datos de entrenamiento | BPB GigaVerbo ↓ | BPB Wikipedia PT ↓ | CALAME-PT ↑ | Story Cloze PT ↑ |
|---|---:|---|---:|---:|---:|---:|
| Mangaba-Nano-1M | 1,41 M | PT-BR, 2,85 B tokens | 1,282 | 1,593 | 17,1 % | 56,2 % |
| Mangaba-Nano-1M v2 (destilado) | 1,41 M | PT-BR, 4,9 B tokens + destilación de Base-91M | 1,296 | 1,569 | 17,8 % | 55,4 % |
| Mangaba-Nano-1M v2 (control, sin destilación) | 1,41 M | PT-BR, 33,8 B tokens (inestabilizó a mitad de entrenamiento) | 1,370 | 1,674 | 11,8 % | 58,0 % |
| Baseline Qwen3 + AdamW | 1,41 M | PT-BR, 2,85 B tokens (idénticos) | 1,323 | 1,635 | 16,2 % | 55,9 % |
| Baseline GPT-2 + AdamW | 1,42 M | PT-BR, 2,85 B tokens (idénticos) | 1,425 | 1,736 | 11,7 % | 56,7 % |
| TinyStories-1M | 3,75 M | inglés (TinyStories) | 6,407 | 6,273 | 0,0 % | 50,0 % |
| Mangaba-Base-91M (profesor) | 91,25 M | PT-BR, 2,5 B tokens | 0,886 | 1,091 | 45,7 % | 57,8 % |
| Tucano-160m | 162 M | PT-BR (GigaVerbo v1) | 0,929 | 0,955 | 45,6 % | 61,7 % |

Notas sobre las métricas: BPB es la pérdida medida por byte de texto (independiente del tokenizer). CALAME-PT evalúa la generación exacta de la última palabra de un texto (dataset de 2.076 textos); Story Cloze PT evalúa la elección del final correcto entre dos (1.511 historias, margen ±2,5 puntos con IC 95 %). Todos los números vienen del `bench.py` del repositorio ejecutado en CPU con float32.

## Requisitos de hardware

- VRAM para inferencia: insignificante. Con 1,41 M de parámetros, los pesos ocupan ~5,6 MB en float32 y menos aún cuantizados; se puede ejecutar enteramente en CPU o incluso en memoria de microcontroladores.
- GPUs recomendadas: no aplica en inferencia; cualquier CPU sirve. Para ajuste fino, incluso una RTX 4090 queda sobredimensionada; el entrenamiento original se realizó en GPUs NVIDIA L40S.
- ¿Cabe en GPU de consumo? Sí, en cualquier GPU de consumo actual y en la mayoría de CIs modernos. También en entornos sin GPU.
- Opciones de despliegue: Transformers (`Qwen3ForCausalLM`), llama.cpp u Ollama mediante los GGUF publicados, y ejecución en navegador o dispositivos embebidos por su tamaño.
- Latencia y throughput estimados: no disponibles. Los benchmarks publicados se obtuvieron en CPU con float32, pero no se proporcionan tiempos por token ni cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BPB GigaVerbo ↓ | CALAME-PT ↑ | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Mangaba-Nano-1M | 1,41 M | 512 | 1,282 | 17,1 % | Apache 2.0 | Hugging Face |
| Baseline Qwen3+AdamW (mismo equipo) | 1,41 M | 512 | 1,323 | 16,2 % | no disponible | Hugging Face |
| TinyStories-1M | 3,75 M (~1 M sin embedding) | no disponible | 6,407 | 0,0 % | licencia de TinyStories no detallada en la info disponible | Hugging Face |
| Tucano-160m | 162 M | no disponible | 0,929 | 45,6 % | no disponible | Hugging Face |
| Mangaba-Base-91M (profesor) | 91,25 M | no disponible | 0,886 | 45,7 % | Apache 2.0 | Hugging Face |

Notas de interpretación: TinyStories-1M fue entrenado en inglés y aparece como referencia de escala, no de idioma. Tucano-160m es más de 100 veces mayor y sirve de techo de referencia. El rango de contexto y licencia no están documentados en la información disponible para esos modelos.

## Limitaciones y advertencias

- No es un asistente de chat ni almacena conocimiento factual: a 1,41 M de parámetros aprende ortografía, morfología y sintaxis del portugués, con semántica muy limitada.
- Ventana de contexto muy corta (512 tokens): no apto para documentos largos ni conversaciones multi-turno.
- Sólo portugués de Brasil: no tiene cobertura multilingüe.
- Riesgo alto de alucinación en cualquier tarea factual: la mayoría de generaciones serán gramaticalmente plausibles pero factualmente vacías.
- Sin soporte de tool calling, function calling ni razonamiento multi-paso.
- La versión `v2-destilado` tiene resultados mixtos: mejora 1,5 % en BPB de Wikipedia PT y +0,7 puntos en CALAME-PT (dentro del margen de error) pero empeora 1,1 % en la validación del dominio de entrenamiento. Por eso el `main` sigue siendo la v1.
- El control de v2 sin destilación y con 33,8 B tokens inestabilizó a mitad de entrenamiento (Muon sin weight decay en entrenamientos largos), lo que advierte sobre la estabilidad de la receta a escalas más allá de los 3 B de tokens.
- Los resultados de benchmark publicados tienen `verified: false` (declarados por el autor), no verificados por un tercero.
- Licencia Apache 2.0: sin restricciones documentadas de uso comercial, aunque con el resto de limitaciones técnicas de la escala mencionadas arriba.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Nano-1M
- Branch de v2 destilada: https://huggingface.co/mangaba-ai/Mangaba-Nano-1M/tree/v2-destilado
- Informe técnico (Space): https://huggingface.co/spaces/mangaba-ai/mangaba-nano-artigo
- Colección «Modelos base do zero»: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-base-do-zero-6b0c19c808e24bb8c2fa4471
- Mangaba-Base-91M (profesor): https://huggingface.co/mangaba-ai/Mangaba-Base-91M
- TinyStories-1M: https://huggingface.co/roneneldan/TinyStories-1M
- Tucano-160m: https://huggingface.co/TucanoBR/Tucano-160m
- Dataset de evaluación CALAME-PT: https://huggingface.co/datasets/Polygl0t/CALAME-PT
- Dataset de evaluación Story Cloze PT: https://huggingface.co/datasets/portuguese-benchmark-datasets/story_cloze_pt
