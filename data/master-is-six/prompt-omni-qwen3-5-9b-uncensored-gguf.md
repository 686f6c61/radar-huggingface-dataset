# master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF es una cuantización GGUF del modelo Prompt-Omni-Qwen3.5-9B-Uncensored, un ajuste fino multimodal derivado de Qwen/Qwen3.5-9B. Lo desarrolla el usuario independiente master-is-six y está orientado específicamente a la ingeniería de prompts para generación de imágenes: redactar prompts fotorrealistas, descripciones de estilo anime/2D, layouts de cómic multipanel y, sobre todo, ingeniería inversa de imagen a prompt (image-to-prompt). La variante "Uncensored" se obtiene mediante una técnica de abliteration de baja distorsión seguida de un post-entrenamiento multimodal (SFT estructurado de prompts y alineamiento), según declara el autor.

El modelo conserva la arquitectura multimodal de su base Qwen3.5-9B, con un proyector visual nativo (mmproj) que permite procesar imágenes junto con texto. Con 8.953.803.264 parámetros totales, se distribuye en cinco niveles de cuantización GGUF calibrados con imatrix, pensados para ejecutarse en GPUs de consumo. El autor indica un suelo de VRAM de aproximadamente 5,5 GB (RTX 3060/4060) para la cuantización mínima, lo que lo sitúa en el rango de equipos de gama media.

Su relevancia actual radica en que combina tres cosas poco habituales en un mismo paquete de 9B: capacidades de visión, ausencia de filtros de contenido (abliterated) y un enfoque de producto centrado en prompt engineering para pipelines de generación de imágenes. La licencia Apache 2.0 facilita su uso comercial, aunque conviene revisar las implicaciones de la variante sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B) con proyector visual nativo (mmproj); detalles internos de capas y atención no disponibles |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server con `-c 32768`); máximo oficial no disponible |
| Tipos de cuantizacion | 5 niveles GGUF calibrados con imatrix, incluyendo DP-5GB, Q4_K_M y Q8_0; mmproj en F16; resto de niveles no especificados |
| Idiomas soportados | en, zh, ja (inglés, chino, japonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye mmproj-F16.gguf para visión); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de 9B parámetros con capacidad de procesar imagen y texto (pipeline image-text-to-text). Sobre esa base, el autor aplica dos fases: primero una abliteration de baja distorsión que, según la model card, supera a los métodos convencionales con una pérdida mínima de capacidades; después un post-entrenamiento en varias etapas que combina SFT estructurado de prompts y alineamiento, con foco multilingüe (inglés, chino y japonés) en visión e ingeniería de prompts. El autor insiste en que no se trata de una abliteration sin entrenamiento, sino de un proceso con post-entrenamiento real.

La parte multimodal se sirve mediante un proyector visual separado en formato F16 (`mmproj-F16.gguf`), que debe cargarse junto al archivo GGUF del modelo para tareas de visión. La model card menciona además "native MTP" como característica del modelo hermano de gama superior (Jumping-Omni), no necesariamente de esta variante. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes (VLM): análisis de fotografías, ilustraciones y capturas, con soporte de ingeniería inversa de imagen a prompt.
- Generación de prompts para texto-a-imagen: descripciones fotorrealistas, estilos anime/2D, referencias a modelos de generación concretos (se citan NAI5 y MOSS).
- Diseño de layouts de cómic multipanel y descripciones de composición visual.
- Capacidades multilingües en inglés, chino y japonés.
- Modo sin censura (abliterated): el modelo no aplica los filtros de rechazo típicos de la base.
- Compatible con endpoints y con los ecosistemas llama.cpp, Ollama y LM Studio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente; el pipeline es image-text-to-text y conversacional.

## Casos de uso

- Ingeniería inversa de imagen a prompt: dado un archivo de imagen, el modelo genera una descripción detallada reutilizable como prompt para modelos de difusión, gracias a su proyector visual y a su SFT específico de prompts.
- Generación de prompts fotorrealistas: redacción de descripciones de iluminación, óptica, composición y estilo para pipelines de fotografía sintética.
- Prompts de estilo anime/2D: creación de descripciones consistentes para modelos de ilustración, con terminología propia del dominio.
- Diseño de cómic y storyboard: generación de descripciones de paneles, encuadres y continuidad visual para flujos de producción de cómic.
- Asistente local de prompt engineering: desplegado con Ollama o LM Studio en una estación de trabajo con GPU de 8-12 GB, para iterar prompts sin depender de servicios en la nube.
- Prototipado de herramientas creativas: integración vía llama-server (API compatible con OpenAI) en aplicaciones de generación de imágenes que necesiten un módulo local de descripción y expansión de prompts.
- Automatización de catalogación visual: descripción de lotes de imágenes en inglés, chino o japonés para metadatos y etiquetado, aprovechando el contexto de 32K tokens para procesar varias imágenes por sesión.

## Benchmarks y rendimiento

La model card incluye una sección de benchmarks oficiales con política de evaluación completa (100% del split, greedy, seed 42), pero la tabla de resultados aparece vacía en la información proporcionada: solo se listan los frameworks (vLLM 0.34.0, lm-evaluation-harness 0.4.13, EvalPlus 0.3.1) y las tareas previstas (IFEval, GSM8K, ARC-Challenge, HumanEval+), sin cifras. El autor menciona de pasada un 75,87% de media y un 94,42% en ScreenSpot-v2, pero atribuidos al modelo hermano Jumping-Omni, no a este.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,5 GB como suelo con la cuantización DP-5GB (RTX 3060/4060); unos 6 GB con DP-5GB según la guía rápida; Q4_K_M recomendado para 8 GB; Q8_0 para 12 GB o más.
- GPU recomendadas: RTX 3060, RTX 4060 (gama mínima), RTX 4070/4080, y GPUs de datacenter como A100/H100 para la variante BF16 completa.
- Cabe en GPU de consumo: sí, en toda la gama RTX 30/40 desde 6 GB con las cuantizaciones bajas.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj` para visión), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio (colocando el mmproj junto al GGUF), y vLLM para la variante BF16.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: no cargar los archivos `*.imatrix.gguf` como modelo; son artefactos de calibración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen3.5-9B-Uncensored (este) | 8,95 B | 32.768 (uso documentado) | Sí (mmproj F16) | Apache 2.0 | Abliterated + SFT de prompts; 3 idiomas |
| Qwen/Qwen3.5-9B (base) | 9 B aprox. | no disponible | Sí | Apache 2.0 (según base) | Modelo upstream con filtros estándar |
| Jumping-Omni-Qwen3.5-9B-Uncensored (hermano) | 9 B aprox. | no disponible | Sí | Apache 2.0 | Gama superior del mismo autor; el propio autor lo recomienda como opción integral (75,87% media, 94,42% ScreenSpot-v2) |

No se dispone de datos de benchmarks de este modelo para una comparación cuantitativa con alternativas; la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- La variante "uncensored" elimina los filtros de rechazo de la base: puede generar contenido sensible, ofensivo o inapropiado sin salvaguardas, lo que exige moderación externa en producción.
- Riesgo de alucinación inherente a modelos de 9B, especialmente en descripciones visuales detalladas y en la ingeniería inversa de imagen a prompt.
- Cobertura idiomática limitada a inglés, chino y japonés; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La tabla de benchmarks de la model card aparece sin cifras, por lo que no hay evidencia pública verificable del rendimiento frente a la base.
- El contexto documentado en los ejemplos es de 32.768 tokens; no se confirma un máximo mayor.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterated conlleva riesgos reputacionales y de cumplimiento que conviene evaluar.
- Requiere cargar el archivo mmproj junto al GGUF para tareas de visión; sin él, el modelo no procesa imágenes.
- Los archivos imatrix no son modelos y no deben cargarse como tales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF
- Modelo base (BF16): https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo hermano recomendado: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Artefactos de evaluación: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored/tree/main/eval_artifacts/full_benchmarks
