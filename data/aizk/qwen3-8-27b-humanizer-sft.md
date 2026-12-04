# Aizk/Qwen3.8-27B-humanizer-sft

## Resumen
Aizk/Qwen3.8-27B-humanizer-sft es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3.8-27B, desarrollado por el usuario Aizk y publicado en Hugging Face. El objetivo concreto es transformar un "spark" breve (una idea de 8 a 18 palabras) en un tuit con voz humana, imitando el registro real de X y evitando el estilo de asistente, marketing o publicación de LinkedIn. Reproduce la etapa 1 (SFT) de la receta poseljacob/Inkling-2-Mini-tweet-v5 sobre un modelo abierto.

El modelo conserva la arquitectura del base, Qwen3_5ForConditionalGeneration, con 27.781.427.952 parámetros totales (unos 27,8 mil millones) y pesos completos en bf16 fusionados con el LoRA en el checkpoint base del 7 de noviembre de 2026. El repositorio ocupa 55,6 GB e incluye la torre de visión sin modificar; solo cambian las capas lineales del modelo de lenguaje. La licencia es Apache 2.0.

Su relevancia es acotada y muy específica: es un experimento de bajo coste (un único trabajo de entrenamiento de 537 segundos y aproximadamente 0,35 dólares sobre una AMD MI325X) que demuestra cómo transferir un pipeline de humanización de escritura a un modelo abierto. No es un modelo de propósito general ni un asistente conversacional; es un generador de tuits afinado con 619 ejemplos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3_5ForConditionalGeneration (image-text-to-text) |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el autor no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, pesos bf16 fusionados) |

## Arquitectura y entrenamiento
El modelo parte del checkpoint Qwen/Qwen3.8-27B en la revisión 37561816e66b (7 de noviembre de 2026) y mantiene la misma arquitectura, nombres de tensores y distribución de shards que el repositorio base. La modificación se limita a las capas lineales del modelo de lenguaje: se aplicó un LoRA con r=32 y alpha=32 sobre todas ellas, y posteriormente se fusionó en los pesos del checkpoint base. La torre de visión queda intacta, por lo que el pipeline sigue siendo image-text-to-text.

El entrenamiento usó writer_train_v5.jsonl del dataset poseljacob/tweet-human-vs-ai-v5 (licencia MIT): 619 tuits reales de 64 cuentas, cada uno emparejado con un spark. Se hicieron 3 épocas con batch 16, AdamW con betas (0,9, 0,95), tasas de aprendizaje por época de 9e-5, 6e-5 y 3e-5, precisión bf16 y gradient checkpointing. La pérdida se calculó únicamente sobre los tokens del tuit. El stack fue transformers 5.24.1 y peft 0.22.0, con 117 pasos, 367 segundos de entrenamiento y 537 segundos totales del trabajo (job j5x9vbr6h3), con un pico de 71,8 GiB de memoria. No se documenta RLHF, DPO ni una etapa ReST; el autor señala explícitamente que la etapa de ReST con puerta de lógica y fidelidad de la receta original no está incluida.

## Capacidades
- Generación de texto breve orientada a escritura social: convierte un spark de 8 a 18 palabras en un tuit de estilo humano.
- Escritura con voz personal: el ajuste busca reproducir el registro de usuarios reales de X, no el de un asistente.
- Formato de uso definido: mensaje de sistema con instrucciones de estilo más un mensaje de usuario con el prefijo `Spark: ...`.
- Generación multimodal en teoría, al conservar la torre de visión del base; la model card no documenta ni evalúa esta capacidad en el modelo ajustado.
- Compatibilidad con el pipeline de transformers mediante AutoModelForImageTextToText y AutoTokenizer.
- Control de modo de razonamiento: la plantilla de chat se invoca con `enable_thinking=False`, es decir, se usa con las etiquetas think desactivadas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en el modelo ajustado.

## Casos de uso
- Generación de borradores de tuits a partir de una idea breve: el modelo recibe un spark de 8 a 18 palabras y devuelve un texto de estilo humano; es su caso de uso exacto y el único validado por el autor.
- Herramientas de escritura para creadores de contenido en X: un editor introduce la idea y el modelo propone una redacción con voz personal, evitando fórmulas de marketing.
- Prototipado de asistentes de redacción con estética humana: sirve para estudiar cómo un SFT pequeño sobre 619 ejemplos desplaza el estilo de un modelo base grande.
- Investigación sobre detección de texto generado: el autor publica eval_outputs.json con salidas base y ajustadas, útil para analizar la separabilidad de detectores humano-versus-IA.
- Generación de variantes de un mismo mensaje: con temperatura en torno a 0,72 se pueden muestrear varias redacciones de un mismo spark para elegir la mejor.
- Docencia y demostración de ajuste fino eficiente: el trabajo completo costó unos 0,35 dólares y 537 segundos en una sola GPU MI325X, lo que lo hace útil como ejemplo reproducible de LoRA fusionado.
- Base para una segunda etapa: al conservar la arquitectura y el formato del base, puede servir de punto de partida para añadir una etapa ReST con control de fidelidad.

## Benchmarks y rendimiento
La única evaluación publicada es la del detector humano-versus-IA de Inkling v5 (media de tres modelos), sobre 71 sparks reservados de 10 autores no vistos, con una muestra por caso a temperatura 0,72.

| Metrica | Base | Este modelo | Claude Opus 5.5 | Tuits humanos reales |
|---|---|---|---|---|
| Media p(human) del detector | 16,5% | 33,8% | 16,0% | 59,5% |
| Caracteres medios | 179,2 | 194,1 | 217,8 | 185,7 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: los pesos suman 27,78 mil millones de parámetros, lo que equivale a unos 55,6 GB solo en pesos; con caché KV y activaciones conviene prever bastante más, del orden de 60-70 GB en bf16.
- GPU recomendadas: A100 de 80 GB, H100 de 80 GB o AMD MI325X, la misma familia usada para el entrenamiento (pico de 71,8 GiB con gradient checkpointing).
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) ni de 32 GB en bf16. Sería necesario cuantizar, y el autor no publica versiones GGUF ni cuantizadas.
- Opciones de despliegue: transformers con AutoModelForImageTextToText y device_map; el autor no documenta vLLM, llama.cpp, Ollama ni TGI, aunque la arquitectura del base podría permitirlo sin garantía.
- Latencia y throughput: no disponibles. El dato de 537 segundos corresponde al entrenamiento, no a la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aizk/Qwen3.8-27B-humanizer-sft | ~27,8 B | no disponible | SFT para escritura de tuits con voz humana | Apache 2.0 | Hugging Face, 28 descargas |
| Qwen/Qwen3.8-27B (base) | ~27,8 B | no disponible | Modelo multimodal generalista | no disponible en la informacion | Hugging Face |
| poseljacob/Inkling-2-Mini-tweet-v5 | no disponible | no disponible | Receta completa de humanización de tuits (SFT + ReST) | no disponible en la informacion | Hugging Face |
| Claude Opus 5.5 | no disponible | no disponible | Modelo propietario de propósito general | propietaria | API |

La comparación relevante es con su base: el ajuste eleva la media p(human) del detector del 16,5% al 33,8%, todavía lejos del 59,5% de los tuits humanos reales y por encima del 16,0% de Claude Opus 5.5 en la misma prueba.

## Limitaciones y advertencias
- El SFT enseña voz, no precisión: el modelo a veces se desvía del spark o inventa detalles, como convertir "PR shipping" en un equipo de PR o crear un enlace de vídeo inexistente.
- La etapa ReST con puerta de lógica y fidelidad de la receta original no está incluida, por lo que no hay corrección posterior de errores factuales.
- El conjunto de entrenamiento es muy pequeño (619 tuits de 64 cuentas) y está sesgado hacia el estilo de esas cuentas concretas; la generalización a otros registros no está evaluada.
- La evaluación se limita a 71 sparks y a un único detector automático; no hay evaluación humana ni pruebas en otros idiomas.
- Los idiomas soportados no están declarados; el entrenamiento es en inglés y no hay garantía de comportamiento en castellano.
- Riesgo de alucinación en cifras, modelos, URL y menciones @, precisamente los elementos que el prompt de sistema pide no inventar.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base Qwen3.8-27B y el dataset tienen sus propias condiciones que deben verificarse por separado.
- No se publican cuantizaciones, por lo que el despliegue en hardware de consumo requiere trabajo adicional y no está validado.
- El modelo no está pensado como asistente general ni para tool calling; usarlo fuera del formato sistema más `Spark: ...` puede degradar la calidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Aizk/Qwen3.8-27B-humanizer-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint base usado (revisión 37561816e66b): https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
- Dataset de entrenamiento: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
- Receta original de referencia: https://huggingface.co/poseljacob/Inkling-2-Mini-tweet-v5
