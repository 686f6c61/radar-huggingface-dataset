# ambient-intelligence-labs/tempora-1

## Resumen

Tempora-1 es un modelo de segmentación temporal de vídeo desarrollado por Ambient Intelligence Labs, un *fine-tune* del modelo multimodal Qwen/Qwen3.8-27B (27.356.728.560 parámetros). Su función es recibir un vídeo junto con una instrucción en lenguaje natural que define qué constituye un segmento y devolver, en orden, los eventos coincidentes en formato JSON, cada uno con tiempo de inicio, tiempo de fin, una etiqueta corta y los campos de metadatos solicitados.

El modelo está orientado a dos dominios: vídeo general y robótica, incluyendo anotación de episodios de robótica. La innovación principal es la segmentación condicionada por instrucción: en lugar de clasificar contra un conjunto fijo de categorías, el usuario describe en texto libre el criterio de segmentación (por ejemplo, "segmenta solo las partes donde no se muestra juego"), y el modelo localiza los intervalos que cumplen esa condición.

Es relevante porque aborda la anotación temporal de vídeo de forma genérica y programática, un cuello de botella habitual en *pipelines* de robótica y análisis de vídeo. El modelo soporta un modo de razonamiento (*thinking*) que mejora los resultados en el benchmark propio del autor (WGO-Bench), y se sirve mediante vLLM con la API compatible con OpenAI. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda de Qwen3.8-27B); tipo exacto no disponible |
| Parámetros totales | 27.356.728.560 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (repo en safetensors; el autor documenta despliegue con vLLM) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Tempora-1 es un *fine-tune* del modelo base Qwen/Qwen3.8-27B, un modelo multimodal de tipo *image-text-to-text* con 27.356 millones de parámetros. El modelo resultante conserva la pila multimodal del base y se especializa en entrada de vídeo y salida estructurada JSON con intervalos temporales. El procesamiento de vídeo se controla mediante parámetros de muestreo de fotogramas (`fps`, `do_sample_frames`, límites de píxeles `shortest_edge`/`longest_edge`), lo que permite ajustar el número de fotogramas y la resolución por fotograma según la duración del clip.

El autor documenta una configuración óptima de muestreo: 3 fotogramas por segundo, un máximo de 540 fotogramas y entre 64 y 112 tokens visuales (65.536 a 114.688 píxeles) por fotograma, con fórmulas explícitas para calcular `fps` y los límites de píxeles a partir de la duración del vídeo. El modelo incorpora un modo de razonamiento (`enable_thinking`) servido mediante el analizador de razonamiento de Qwen3 en vLLM. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Segmentación temporal de vídeo condicionada por instrucción en lenguaje natural, con salida JSON de intervalos (`start`, `end`, `label`, `metadata`).
- Relleno de campos de metadatos arbitrarios por segmento mediante `metadata_fields`.
- Modo de razonamiento (*thinking*) activable, con la traza expuesta en `reasoning_content`.
- Procesamiento de vídeo de entrada con control fino de muestreo de fotogramas y resolución.
- Soporte de tareas opcionales mediante el campo `Task:` (descripción de lo que hace una persona o un robot).
- Capacidad de lectura de texto en pantalla cuando se configura suficiente resolución por fotograma (el autor advierte que con pocos píxeles el modelo "adivina" nombres y etiquetas).
- Servido a través de vLLM con API compatible con OpenAI y soporte de `chat_template_kwargs`.
- Capacidades multilingües: no disponible.

## Casos de uso

- Anotación automática de episodios de robótica: dado un vídeo de una sesión de manipulación o navegación y una instrucción que defina los eventos de interés, el modelo devuelve los intervalos con etiquetas, reduciendo el trabajo manual de etiquetado temporal en *datasets* de robótica.
- Segmentación de retransmisiones deportivas: el ejemplo documentado por el autor segmenta únicamente los tramos en los que no se muestra juego (público o animadoras), útil para generar resúmenes o índices de contenido.
- Indexación y búsqueda de archivo audiovisual: generar un índice temporal de eventos descritos en lenguaje natural para facilitar la búsqueda posterior en fondos de vídeo.
- Generación de capítulos y marcas de tiempo: producir listas de segmentos con inicio y fin para *players* o sistemas de navegación de vídeo largo.
- Extracción de metadatos estructurados: rellenar campos por segmento (por ejemplo, descripciones) para alimentar bases de datos o sistemas de catalogación.
- *Pipelines* de análisis de vídeo en producción: al servirse con vLLM y API compatible con OpenAI, puede integrarse en servicios existentes que ya consuman ese formato, con control de resolución y *framerate* por petición.
- Control de calidad de contenido: localizar tramos que cumplan una condición descrita en texto (presencia de un objeto, tipo de escena) para revisión o moderación.

## Benchmarks y rendimiento

Resultados declarados por el autor en WGO-Bench (100 episodios, *split* test, media de 3 ejecuciones). Los valores no están verificados de forma independiente (`verified: false`).

| Configuración | Seg F1 (tIoU 0,75) | E2E F1 | Label acc. |
|---|---|---|---|
| Thinking on | 0,51 | 0,325 | 0,64 |
| Thinking off | 0,476 | 0,299 | 0,63 |

El modo de razonamiento activado mejora las tres métricas respecto al modo desactivado (Seg F1 +0,034; E2E F1 +0,026; Label acc. +0,01). No se han publicado en la información disponible resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 27.356 millones de parámetros en safetensors, la inferencia en precisión completa requiere del orden de decenas de GB, y el repo ocupa 54,7 GB.
- El autor documenta despliegue con la imagen `vllm/vllm-openai:v0.33.0` y `--gpus all`, lo que implica GPU con suficiente memoria para el modelo; modelo de GPU concreto no especificado.
- Configuración de servidor recomendada por el autor: `--max-num-batched-tokens 65536`, `--limit-mm-per-prompt '{"image": 0, "video": 1}'`, `--trust-request-mm-kwargs`, `--reasoning-parser qwen3`.
- Variable de entorno relevante: `VLLM_MAX_MEDIA_REQUEST_DECODE_BYTES=8000000000` para permitir la decodificación de vídeos grandes.
- Cabe en GPU de consumo: no disponible (no confirmado por el autor).
- Otras opciones de despliegue (llama.cpp, Ollama, TGI): no documentadas en la información disponible.
- Latencia y *throughput* estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables de segmentación temporal de vídeo condicionada por instrucción, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parámetros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tempora-1 | 27.356.728.560 | no disponible | WGO-Bench: Seg F1 0,51 (thinking on) | apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | no disponible | no disponible en la información | Hugging Face |
| Alternativas de segmentación temporal | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de WGO-Bench están declarados por el autor y marcados como no verificados; deben interpretarse con cautela.
- El autor advierte explícitamente de que no se deben reutilizar los parámetros de muestreo (`fps`, `shortest_edge`, `longest_edge`) entre vídeos de distinta duración: con pocos píxeles repartidos entre demasiados fotogramas, el modelo no puede leer el texto en pantalla y "adivina" nombres y etiquetas.
- La omisión del parámetro `size` en la petición degrada la calidad de la segmentación según el autor.
- El límite de 540 fotogramas es una recomendación del autor supeditada a los límites del servidor; superarlo requiere comprobar la capacidad del *hardware*.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: el propio autor señala que el modelo puede inventar etiquetas y nombres cuando la resolución por fotograma es insuficiente.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen3.8-27B, cuyos términos no se detallan en la información disponible.
- Solo se admite una entrada de vídeo por prompt en la configuración documentada (`"video": 1`, `"image": 0`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambient-intelligence-labs/tempora-1
- Repositorio de código: https://github.com/ambient-intelligence-hq/tempora-1
- Resultados WGO-Bench: https://github.com/ambient-intelligence-hq/tempora-1/blob/main/results/wgo/RESULTS.md
- Blog del modelo: https://goambient.ai/blog/tempora-1/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/infinitylogesh/tempora-1
- Discord: https://discord.gg/j5w2bpunek
- Vídeo de ejemplo usado en la documentación: https://goambient.ai/assets/blog/video-chunker/ncaa_1963.mp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
