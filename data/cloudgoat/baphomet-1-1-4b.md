# CloudGoat/Baphomet-1.1-4B

## Resumen

Baphomet-1.1-4B es un modelo multimodal (image-text-to-text) de tipo vision-language obtenido mediante un *merge* lineal de ocho vectores de tarea sobre la base Qwen/Qwen3.5-4B. Lo publica el usuario CloudGoat y combina, entre otros, derivados de Qwen3.5-4B orientados a agentes, código y razonamiento. La innovación principal es que cada donante recibe un coeficiente λ individual estimado mediante búsqueda evolutiva (EvoGM, ICML 2026), en lugar de un peso uniforme como en su predecesor Baphomet-1.0-4B.

El modelo tiene 4.659.865.088 parámetros en total (según los metadatos del Hub) y una ventana de contexto de 262.144 tokens, lo que lo convierte en una opción compacta para tareas de razonamiento largo, uso de herramientas y despliegue en una sola GPU. Según el autor, en una prueba emparejada de 180 ítems (MMLU-Pro, GPQA-Diamond y BFCL non-live con un tope de 8192 tokens de razonamiento) obtiene un 79,4 % de acierto frente al 77,8 % de Baphomet-1.0 y el 70,0 % de Qwen3.5-4B, con una longitud media de salida de 1.834 tokens (frente a 3.180 de la versión 1.0).

Es relevante ahora porque demuestra una ruta de construcción reproducible y barata: aproximadamente 13,7 horas de GPU T4×2 sobre Kaggle para buscar los coeficientes, con licencia Apache 2.0 y estructura de pesos idéntica a la base, lo que facilita el despliegue en vLLM, Transformers y otros motores compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer híbrido: atención lineal + atención completa) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada (los pesos se publican en bfloat16; con cuantización externa sería compatible con gguf/INT4/INT8, pero el autor no lo documenta) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors ×2 (bf16), layout de 2 shards idéntico a Qwen/Qwen3.5-4B |

Detalles adicionales de arquitectura extraídos del `config.json` referenciado en la model card:

| Item | Valor |
|---|---|
| Capas de texto | 32 capas, hidden size 2560, 16 cabezas Q / 4 cabezas KV (GQA), head_dim 256 |
| Patrón de atención | 3 capas de atención lineal seguidas de 1 capa de atención completa (repetido) |
| FFN | intermediate 9216, activación SiLU, `tie_word_embeddings: true` |
| MTP | 1 capa (`mtp_num_hidden_layers: 1`) |
| Vocabulario | 248.320 tokens (`Qwen2Tokenizer`, BPE) |
| Dtype | bfloat16 (fp32 para `A_log` y tensores de normalización) |

## Arquitectura y entrenamiento

Baphomet-1.1-4B no se entrena desde cero: es un *merge* lineal de ocho vectores de tarea sobre Qwen/Qwen3.5-4B, que conserva la arquitectura híbrida del original, con una combinación de capas de atención lineal y capas de atención completa, FFN con SiLU y una capa de multi-token prediction (MTP). La fórmula aplicada es `W_merged = W_base + Σ λᵢ · Tᵢ`, donde cada vector de tarea Tᵢ se calcula en fp32 como `W_donor − W_base` y se almacena en fp8 e4m3 con una escala absmax por fila. La acumulación se hace en fp32 y después se devuelve al dtype original del tensor.

Los ocho donantes y sus coeficientes (λ) buscados son: `InternScience/Agents-A1-4B` (0,011589), `Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B` (0,203923), `empero-ai/Qwen3.8-4B-Distill` (0,590137), `Jackrong/Qwopus3.5-4B-Coder` (0,001337), `Jackrong/Qwopus3.5-4B-v3` (0,297193), `BAAI/AREX-Turbo` (0,032303), `TokenRhythm/NeoHorse-1-4B` (0,002979) y `allenai/tmax-4b` (−0,000742). El peso efectivo se concentra en tres donantes (Qwen3.8-4B-Distill, Qwopus3.5-4B-v3 y DeepSeek-V4-Pro-Qwen3.5-4B).

La búsqueda de los λ se realizó con una implementación de EvoGM («Learning to Merge LLMs via Evolutionary Generative Optimization», ICML 2026), con generadores MLP duales entrenados sobre separaciones ganador/perdedor de la población y rondas de desplazamiento de base. Se evaluaron 40 candidatos en una ronda inicial sobre un conjunto de aptitud de 110 ítems (40 MMLU-Pro, 30 GPQA y 40 BFCL non-live, con tope de 4096 tokens de razonamiento) y 64 candidatos más en rondas 2 y 3 aceleradas con un modelo IRT 2PL. La aptitud mejoró de 0,603 (Baphomet-1.0) a 0,764 (Baphomet-1.1). El coste fue de aproximadamente 13,7 horas-núcleo en Kaggle T4×2 con vLLM 0.33.0.

## Capacidades

- Generación de texto multimodal: pipeline `image-text-to-text`, con soporte de entrada de imagen heredado de la base Qwen3.5.
- Razonamiento y modo de pensamiento: la model card documenta un modo de razonamiento con tope de tokens (las evaluaciones usaron 4096 y 8192 tokens de tope) mediante etiquetas think implícitas en la base.
- Matemáticas y razonamiento científico: la evaluación incluye MMLU-Pro y GPQA-Diamond.
- Uso de herramientas y function calling: evaluado con BFCL non-live (Berkeley Function Calling Leaderboard).
- Comportamiento orientado a agentes: los donantes incluyen modelos entrenados para agentes (`Agents-A1-4B`) y flujos multi-paso.
- Generación de código: incorpora donantes de código (`Qwopus3.5-4B-Coder`, `DeepSeek-V4-Pro-Qwen3.5-4B`), aunque no se publiquen benchs específicos de código.
- Idiomas: soporte oficial declarado únicamente en inglés.
- Capacidad multilingüe: no disponible como dato explícito más allá del inglés.

## Casos de uso

- Razonamiento en ventanas muy largas: con 262.144 tokens de contexto, permite analizar documentos completos, repositorios o transcripciones extensas sin truncado, útil para tareas de análisis legal o de ingeniería.
- Agentes con uso de herramientas: su buen resultado en BFCL lo hace adecuado para pipelines de function calling en los que el modelo decide qué API invocar y encadena pasos.
- Automatización de respuesta a preguntas sobre imágenes: al ser `image-text-to-text`, sirve para aplicaciones de OCR, extracción de datos de documentos escaneados o soporte visual.
- Asistente de código en CI/CD: integrable con vLLM para generar y revisar código en pipelines, aprovechando la capa MTP de la base para decodificación especulativa.
- Evaluaciones de benchmarking interno: su rendimiento documentado (79,4 % en la muestra de 180 ítems) permite usarlo como modelo de referencia para comparar merges locales.
- Investigación sobre técnicas de merge: el modelo y la receta EvoGM son reproducibles y sirven de punto de partida para explorar búsqueda evolutiva de coeficientes λ.
- Despliegue en entornos con recursos limitados: 4.6B parámetros en bf16 caben en una GPU de 16 GB de VRAM (por ejemplo, RTX 4090 o T4×1) con cuantización opcional a INT8/INT4.
- Prototipado de asistentes conversacionales multi-turno: la longitud de contexto alta compensa la ausencia de entrenamiento específico en lenguas distintas del inglés.

## Benchmarks y rendimiento

| Conjunto | Baphomet-1.0-4B | Baphomet-1.1-4B | Qwen3.5-4B |
|---|---|---|---|
| Prueba emparejada de 180 ítems (MMLU-Pro + GPQA-Diamond + BFCL non-live, tope 8192) | 77,8 % | **79,4 %** | 70,0 % |
| Longitud media de salida (tokens) | 3.180 | 1.834 | no disponible |
| Aptitud EvoGM (110 ítems, tope 4096) | 0,603 | 0,764 | no disponible |

Notas del autor incluidas en la model card: la mejora de Baphomet-1.1 sobre Qwen3.5-4B es estadísticamente significativa; la mejora sobre Baphomet-1.0 no lo es (sección 6 de la model card). Los conjuntos de aptitud y de prueba son disjuntos. No se han publicado resultados desglosados por benchmark individual (MMLU-Pro, GPQA, BFCL) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9-10 GB solo para pesos (repo de 9,3 GB); con overhead de KV cache para 8.192 tokens de contexto se superan los 12 GB en configuraciones prácticas.
- VRAM estimada con cuantización (fuera del alcance de la model card): valores no disponibles; con GGUF o AWQ de terceros cabría en GPUs con 8-10 GB, pero el autor no ofrece versiones cuantizadas.
- GPU recomendadas: una RTX 4090 (24 GB) permite la ejecución en bf16 con margen para contexto largo; A100 40/80 GB o H100 para servir a varios usuarios en paralelo.
- Cabe en GPU consumer: sí, en tarjetas con 16 GB o más (RTX 4080/4090, RTX 3090, T4×2 si se divide en pipeline).
- Opciones de despliegue: vLLM 0.33.0 (utilizado por el autor para la evaluación), Transformers, TGI o TGI-compatible; llama.cpp y Ollama no están validados explícitamente en la información proporcionada aunque la arquitectura base es compatible con GGUF.
- Latencia y throughput: no disponibles; el autor solo reporta el coste de búsqueda (~13,7 h en T4×2), no métricas de inferencia.
- Nota del autor: vLLM cargó los pesos como fp16 durante la evaluación, no bf16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks disponibles | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Baphomet-1.1-4B | ~4,66 B | 262.144 | 79,4 % (180 ítems, 8192 tope) | Apache 2.0 | Hugging Face (CloudGoat) |
| Qwen/Qwen3.5-4B | ~4,6 B | 262.144 (según model card) | 70,0 % (mismo banco) | Apache 2.0 | Hugging Face (Qwen) |
| Baphomet-1.0-4B | ~4,6 B | 262.144 | 77,8 % (mismo banco) | Apache 2.0 | Hugging Face (CloudGoat) |
| Donantes (Agents-A1-4B, Qwopus3.5-4B-v3, etc.) | ~4 B | Habitualmente 32k-128k | No disponibles aquí | Variable | Hugging Face |

Las métricas de Baphomet-1.0 y Qwen3.5-4B corresponden a la misma prueba emparejada de 180 ítems, por lo que son directamente comparables. Otros modelos del mismo rango de parámetros (como variantes de Qwen de otros autores) no tienen datos comparables en la información proporcionada.

## Limitaciones y advertencias

- Soporte multilingüe: la model card declara únicamente inglés; no hay evidencia de rendimiento en castellano u otros idiomas.
- El resultado de la prueba emparejada de 180 ítems no es estadísticamente significativo frente a Baphomet-1.0-4B, según el propio autor.
- Al ser un merge de modelos con licencias variadas (Apache 2.0 en los donantes declarados), conviene revisar las licencias de cada donante antes de uso comercial; la model card declara solo la del resultado.
- La precisión numérica de los vectores de tarea (fp8 e4m3) introduce hasta ~1 ulp bf16 de desviación respecto a un merge fp32 exacto; los resultados publicados corresponden a esos pesos y a vLLM cargados como fp16.
- Vision-language: aunque el pipeline es image-text-to-text, la model card no aporta evaluaciones específicas de visión, por lo que su calidad en tareas de imagen no está confirmada.
- Conexiones técnicas: los donantes `NeoHorse-1-4B` y `tmax-4b` son solo texto y contribuyen 0 en los tensores multimodales; ese sesgo de base es discutible.
- Riesgo de alucinación inherente a los modelos generativos de 4 B con contexto largo; el autor no reporta tasas de alucinación ni calibración.
- La model card original está truncada en la sección «Included files» y no incluye datos de licencia de cada componente ni instrucciones de uso seguras.
- El modelo se publicó en noviembre de 2026 y se actualizó en diciembre de 2026; verificar que la versión descargada coincida con la evaluada.

## Enlaces

- Hugging Face: https://huggingface.co/CloudGoat/Baphomet-1.1-4B
- Predecesor Baphomet-1.0-4B: https://huggingface.co/CloudGoat/Baphomet-1.0-4B
- Base: https://huggingface.co/Qwen/Qwen3.5-4B
- Donantes: 
  - https://huggingface.co/InternScience/Agents-A1-4B
  - https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
  - https://huggingface.co/empero-ai/Qwen3.8-4B-Distill
  - https://huggingface.co/Jackrong/Qwopus3.5-4B-Coder
  - https://huggingface.co/Jackrong/Qwopus3.5-4B-v3
  - https://huggingface.co/BAAI/AREX-Turbo
  - https://huggingface.co/TokenRhythm/NeoHorse-1-4B
  - https://huggingface.co/allenai/tmax-4b
- Repositorio EvoGM: https://github.com/JiangTao97/evogm
- Paper citado (referencia en la model card): arXiv:2511.21437, «Learning to Merge LLMs via Evolutionary Generative Optimization», ICML 2026; URL no disponible en los enlaces proporcionados (la model card no incluye el enlace directo).
- Demos: no disponibles.
