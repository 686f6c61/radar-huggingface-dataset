# CuriousDragon/tiny-llm-checkpoints

## Resumen

`CuriousDragon/tiny-llm-checkpoints` es una colección de 1.256 checkpoints intermedios de modelos transformer muy pequeños (entre 3M y 24M de parámetros) entrenados desde pesos aleatorios por el proyecto Tiny LM, alojado en el repositorio de GitHub `seshuthota/tiny-llm`. Su propósito no es la inferencia práctica, sino el estudio de la dinámica de entrenamiento y de la formación de circuitos internos (induction heads, grokking, seguimiento de estado) mediante snapshots guardados a lo largo de todo el proceso de entrenamiento.

Los checkpoints están almacenados en safetensors fp32, sin estados del optimizador, y organizados en tres tracks: el track 1 cubre modelos GPT-2-style de 3M, 9M y 18M sobre TinyStories (incluyendo variantes "modernas" con RoPE, SwiGLU y RMSNorm); el track 2 entrena un modelo de 24M con DiLoCo sobre un corpus multidominio (Cosmopedia, FineWeb-Edu y Python); y el track 3 entrena tareas sintéticas como suma módulo 97 (grokking) o seguimiento de estado sobre variables SET/SWAP/INC.

El propio autor advierte de que son artefactos de investigación y no modelos de lenguaje útiles: generan texto con apariencia fluida pero sin coherencia semántica, y los modelos de tareas sintéticas solo resuelven su tarea concreta. En el momento de redactar esta ficha el repositorio acumula 0 descargas y 1 like, con un tamaño de 39,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT-2-style; variantes modernas con RoPE + SwiGLU + RMSNorm |
| Parametros totales | 2M a 24M segun configuracion (3M, 9M, 18M, 24M) |
| Parametros activos | no disponible (no son modelos MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Inferencia en fp32; no se publican variantes cuantizadas (GGUF, int8, etc.) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors fp32 (solo pesos, sin estados del optimizador) |

## Arquitectura y entrenamiento

El proyecto cubre tres tracks experimentales. El **Track 1** entrena modelos GPT-2-style de 3M, 9M y 18M sobre TinyStories (100M tokens, tokenizer `tinystories-10k`), con 16 snapshots log-espaciados en el baseline de 9M y múltiples semillas. Las variantes "modernas" sustituyen la atención y las capas estándar por RoPE, SwiGLU y RMSNorm. El **Track 2** entrena un modelo de 24M con el algoritmo DiLoCo repartido en 8 workers de CPU sobre Cosmopedia-v2, FineWeb-Edu-dedup y Python de code-search-net-python (360M tokens, tokenizer `multidomain-16k`), con experimentos adicionales de tamaño de batch (16k vs 131k tokens por paso), repetición en contexto (p = 0, 0.08, 0.36 y 1.0) y porcentaje de Python (20% vs 0%, con una continuación hasta 1B tokens). El **Track 3** usa datos sintéticos para estudiar grokking (suma módulo 97 en 2 capas) y seguimiento de estado (SET/SWAP/INC con 50k ejemplos fijos, barrido de profundidad y longitud de cadena, y checkpoints cada 250 pasos).

Los pesos están organizados por posición de entrenamiento (`tokens_XXXXXXXXXX.safetensors`, `round_XXXX_tokens_XXXXXXXXXX.safetensors`, `step_XXXXXX.safetensors`), con un JSON asociado que almacena la validation loss, además de `history.json`, `metrics.jsonl`, `train.log` y `train_args.json` por ejecución. Los embeddings están atados al `lm_head`. No se incluyen estados del optimizador ni los checkpoints de los tres brazos E2 (solo sus resultados de evaluación en el repositorio de GitHub). El entrenamiento no contempla RLHF ni DPO según la información disponible.

## Capacidades

- Generación de texto sobre TinyStories (inglés): texto fluido superficialmente pero incoherente a nivel semántico.
- Razonamiento mecanicista investigable: formación de induction heads y evolución de circuitos a lo largo del entrenamiento.
- Grokking: resolución emergente de la suma módulo 97 en el track 3.
- Seguimiento de estado (state tracking): tareas SET/SWAP/INC con variación de profundidad y longitud de cadena.
- Análisis de dinámica de entrenamiento: snapshots log-espaciados y cada 250 pasos para trazar la aparición de capacidades.
- Estudios de escalado de batch y de repetición en contexto.
- No soporta tool calling, function calling, agentes, visión, audio ni capacidades multilingües.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- **Estudio de formación de induction heads**: usar los 16 snapshots del baseline de 9M sobre TinyStories para medir en qué paso de entrenamiento aparece la curva de inducción y cómo evoluciona con el tamaño del modelo.
- **Investigación de grokking**: analizar `track3/grokking_mod97` para estudiar la transición de memorización a generalización en la suma módulo 97 y correlacionarla con la loss de validación almacenada en cada checkpoint.
- **Análisis de circuitos en tareas de seguimiento de estado**: los directorios `track3/state_tracking` y `depth_sweep` permiten comparar cómo varía la generalización al cambiar el número de capas y la longitud de la cadena de operaciones SET/SWAP/INC.
- **Estudio de DiLoCo en CPU**: `track2-diloco/tinylm-25m-diloco` permite reproducir y analizar el entrenamiento distribuido de un modelo de 24M en 8 workers de CPU sobre 360M tokens.
- **Efecto de la composición del corpus**: `extension/local-24m-py{20,0}-s{42,43}` permite comparar un modelo entrenado con 20% de Python frente a uno con 0% y analizar el impacto en el código generado.
- **Estudio del tamaño de batch**: `circuit-dynamics/e1-bs16k-s42` y `e1-bs131k-s42` permiten comparar la dinámica de circuitos con 16k vs 131k tokens por paso.
- **Efecto de la repetición en contexto**: `circuit-dynamics/e3-rep{000,008,036,100}` permite medir cómo la probabilidad de repetición en el texto afecta a la formación de circuitos.
- **Reproducción de experimentos de interpretabilidad**: cargando los pesos con el código de `seshuthota/tiny-llm` y el tokenizer correspondiente (`tinystories-10k` o `multidomain-16k`) se pueden replicar los análisis del `REPORT.md`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento accesibles son la validation loss almacenada en el JSON junto a cada checkpoint y las métricas registradas en `metrics.jsonl` de cada ejecución, no tabuladas en la model card.

## Requisitos de hardware

- VRAM estimada: entre ~12 MB y ~100 MB en fp32 para pesos de 3M a 24M de parámetros, despreciable en cualquier GPU moderna; el cuello de botella es el almacenamiento (39,6 GB totales del repositorio).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM, incluidas GTX 1050, RTX 3060, RTX 4090, A100 o H100; también es viable en CPU.
- Cabe en cualquier GPU de consumo actual, e incluso en Raspberry Pi o portátiles sin GPU.
- Despliegue: carga directa con `safetensors.torch.load_file` y el código `TinyLM` del repositorio de GitHub; no se documenta integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; por el tamaño (3M–24M de parámetros) la inferencia sería del orden de milisegundos en GPU, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `CuriousDragon/tiny-llm-checkpoints` | 3M–24M | no disponible | Investigacion de interpretabilidad y dinamica de entrenamiento (1.256 checkpoints) | Apache-2.0 | Hugging Face + GitHub |
| SmolLM2-135M (HuggingFaceTB) | 135M | no disponible en esta ficha | Modelo de lenguaje pequeno para inferencia en dispositivo | Apache-2.0 | Hugging Face |
| GPT-2 small (OpenAI) | 124M | 1024 | Generacion de texto general | MIT | Hugging Face |
| TinyStories-1M / 8M (Eldan & Li) | 1M–8M | no disponible | Investigacion sobre adquisicion del lenguaje en modelos pequenos | CDLA-Sharing-1.0 (datos) | Hugging Face |

La diferencia clave frente a SmolLM2 o GPT-2 small es que este repositorio no publica un modelo final utilizable, sino un conjunto de snapshots de entrenamiento pensado para estudiar la evolución interna del modelo. Frente a los modelos de TinyStories, añade múltiples tracks, análisis de circuitos y tareas sintéticas, pero con menor tamaño de corpus para el track 1 (100M tokens).

## Limitaciones y advertencias

- Son artefactos de investigación: generan texto con apariencia fluida pero sin coherencia; los modelos del track 3 solo resuelven su tarea sintética.
- El autor indica que los modelos son demasiado pequeños para ser útiles o peligrosos como generadores de texto, pero podrían reproducir fragmentos de su corpus web de entrenamiento.
- Solo 1–3 semillas por configuración en la mayoría de los experimentos, sin barras de error estadísticamente significativas.
- Los modelos de 24M vieron cada token de entrenamiento como máximo una vez.
- Solo inglés; sin soporte multilingüe.
- No se publican estados del optimizador ni los checkpoints de tres brazos E2 (solo resultados de evaluación).
- Requiere clonar el repositorio de GitHub `seshuthota/tiny-llm` para cargar los pesos, ya que la model card no incluye el código de la definición del modelo en el repositorio de Hugging Face.
- Licencia Apache-2.0 para los pesos; los datasets de origen tienen sus propias licencias (CDLA-Sharing-1.0 para TinyStories, ODC-By 1.0 para smollm-corpus, Apache-2.0 para code-search-net-python), que conviene revisar antes de cualquier redistribución de textos generados.
- El tamaño del repositorio (39,6 GB) puede dificultar su descarga completa en entornos con ancho de banda limitado; conviene descargar checkpoints concretos con `hf_hub_download`.

## Enlaces

- Hugging Face: https://huggingface.co/CuriousDragon/tiny-llm-checkpoints
- Código (modelo, entrenamiento, análisis): https://github.com/seshuthota/tiny-llm
- Sitio con gráficos interactivos: https://seshuthota.github.io/tiny-llm/
- Informe completo: https://github.com/seshuthota/tiny-llm/blob/main/REPORT.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset code-search-net-python: https://huggingface.co/datasets/Nan-Do/code-search-net-python
