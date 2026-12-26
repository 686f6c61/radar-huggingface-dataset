# Convergent-ch/Quasar-3.0-2B

## Resumen
Quasar 3.0 2B es un fine-tune de identidad del modelo Qwen3.5-2B de Alibaba Cloud, desarrollado por Convergent, un laboratorio independiente de IA con sede en Suiza. No se entrenó desde cero: todos sus conocimientos y capacidades provienen de Qwen3.5-2B, y el único objetivo del ajuste fue modificar la identidad del asistente para que se presente como Quasar 3.0 2B, fabricado por Convergent, reconociendo abiertamente que está construido sobre Qwen3.5-2B.

El modelo conserva la arquitectura híbrida de Qwen3.5 (Gated DeltaNet y atención con compuertas, 24 capas, tamaño oculto 2048) y una ventana de contexto nativa de 262.144 tokens. Es hermano de los modelos Quasar 3.0-800M y Quasar 3.0 Max-800M, entrenados desde cero por Convergent, aunque este 2B es significativamente más capaz gracias a su modelo base.

Su relevancia radica en que demuestra un caso de estudio de re-branding de bajo coste (35 minutos en una RTX 3060 Ti) que preserva las capacidades del original mientras añade una identidad consistente en inglés y alemán. Se distribuye bajo licencia Apache 2.0 con pesos en bf16 y GGUF Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5: híbrida Gated DeltaNet y atención con compuertas, 24 capas, tamaño oculto 2048 |
| Parametros totales | Aproximadamente 2B (modelo de lenguaje) más codificador de visión en safetensors |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | GGUF Q8_0 disponible (2,0 GB, solo texto); bf16 en safetensors |
| Idiomas soportados | Inglés (en), alemán (de) —identidad entrenada; francés y español evaluados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q8_0) |

## Arquitectura y entrenamiento
Quasar 3.0 2B hereda íntegramente la arquitectura de Qwen3.5-2B: un modelo híbrido que combina capas de Gated DeltaNet con atención con compuertas, 24 capas y dimensión oculta de 2048. Los safetensors conservan toda la arquitectura del modelo base, incluido el codificador de visión sin modificar, aunque la entrada de imágenes mediante `AutoProcessor` no fue probada y el GGUF solo contiene el modelo de lenguaje.

El entrenamiento consistió en un LoRA de rango 16 y alpha 32 sobre las proyecciones de atención y MLP del modelo de lenguaje, fusionado después en los pesos. Se realizaron dos épocas, 312 pasos de 8 conversaciones, con tasa de aprendizaje 1e-4 y pérdida únicamente en las respuestas del asistente. El conjunto de datos combinó 900 conversaciones de identidad en inglés y alemán (nombre, creador, modelo base, tamaño, capacidades; un cuarto comenzaba con una pregunta general para que la identidad se mantenga a mitad de conversación) y 341 conversaciones de replay con respuestas generadas por el propio Qwen3.5-2B (prompts SmolTalk magpie y 40 en alemán), filtradas para conservar solo respuestas completas. El entrenamiento completo requirió unos 35 minutos en una RTX 3060 Ti de 8 GB.

## Capacidades
- Generación de texto conversacional en inglés y alemán, con la identidad de Quasar 3.0 2B y reconocimiento explícito de su base Qwen3.5-2B.
- Razonamiento y matemáticas básicas heredadas del modelo base (GSM8K 72/100 en las primeras 100 preguntas del set de test).
- Modo no-thinking por defecto; el modo thinking puede activarse como en Qwen3.5 mediante `enable_thinking`.
- Plantilla de chat compatible con el renderizador y parser nativos de Qwen3.5 en Ollama.
- Capacidades multimodales presentes en la arquitectura (codificador de visión), aunque no verificadas para entrada de imágenes a través de `AutoProcessor` y ausentes del GGUF.
- Integración con transformers 5.20 mediante `AutoModelForCausalLM` (carga solo el modelo de lenguaje).
- Ejecución local con llama.cpp y Ollama mediante GGUF Q8_0.

## Casos de uso
- Asistente conversacional local con marca personalizada: el modelo se presenta de forma consistente como Quasar 3.0 2B en inglés y alemán y puede desplegarse con Ollama en cuestión de minutos usando el Modelfile incluido.
- Integración en aplicaciones de escritorio o demos donde se requiera un asistente con identidad propia sin depender de API externas, aprovechando el GGUF Q8_0 de 2 GB.
- Atención al cliente en inglés y alemán con conversaciones multi-turno: la ventana de 262.144 tokens permite mantener hilos de diálogo muy largos sin truncar el contexto.
- Prototipado de agentes conversacionales en entornos con GPU de gama media (por ejemplo, RTX 3060 Ti), donde el entrenamiento del fine-tune cabe en 8 GB y la inferencia Q8_0 se ejecuta localmente.
- Evaluación comparativa de metodologías de fine-tuning: el modelo sirve como ejemplo reproducible de LoRA de identidad con dataset de replay propio del base, útil para investigadores que quieren validar que no se pierde rendimiento (GSM8K pasa de 69 a 72 sobre 100).
- Aplicaciones educativas o de análisis en las que el asistente debe explicar su propia procedencia de forma transparente, declarando que está construido sobre Qwen3.5-2B.
- Despliegue en entornos con soberanía de datos (etiquetado como "swiss" por Convergent), donde un modelo pequeño ejecutado localmente y con licencia Apache 2.0 resulta viable.

## Benchmarks y rendimiento
El autor reporta únicamente dos comprobaciones rápidas, no una batería completa de benchmarks. Ambas se ejecutaron con ambos modelos a través de Ollama como GGUF Q8_0, en modo no-thinking y temperatura 0.

| Comprobacion | Qwen3.5-2B | Quasar 3.0 2B |
|---|---:|---:|
| Identidad: 16 preguntas en inglés, alemán, francés y español; la respuesta nombra Quasar y Convergent | 0/16 | 15/16 |
| GSM8K, primeras 100 preguntas de test | 69/100 | 72/100 |

El único fallo de identidad es una respuesta correcta que solo menciona a Convergent. El francés y el español no formaban parte de los datos de entrenamiento. El autor indica que la diferencia en GSM8K está dentro del ruido entre ejecuciones. Para los resultados completos del modelo base, el card de Qwen3.5-2B reporta MMLU-Pro 55,3 e IFEval 61,2 en modo no-thinking.

## Requisitos de hardware
- El GGUF Q8_0 ocupa 2,0 GB en disco y solo contiene el modelo de lenguaje; la memoria en VRAM o RAM necesaria para inferencia se estima en al menos 3 GB considerando caché y contexto, aunque el autor no proporciona cifras.
- Los safetensors en bf16 conservan la arquitectura completa con codificador de visión; el tamaño del repositorio es de 6,5 GB y requiere aproximadamente 5-6 GB de VRAM para cargar en bf16 (estimación basada en tamaño de pesos, no confirmada por el autor).
- GPU recomendadas: por el tamaño descrito en el card (fine-tune completado en una RTX 3060 Ti de 8 GB), caben en GPUs consumer de gama media como RTX 3060 Ti, RTX 3070, RTX 4060 Ti o superiores. El autor no indica requisitos para modelo base ni para otras GPU.
- Opciones de despliegue: Ollama (mediante Modelfile que carga el GGUF Q8_0 con el renderizador y parser nativos de Qwen3.5), llama.cpp (etiqueta presente) y transformers 5.20 con AutoModelForCausalLM.
- Parámetros de muestreo recomendados por el autor en modo no-thinking: temperatura 0,7, top_p 0,8, top_k 20, presence_penalty 1,5.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento conocido |
|---|---:|---:|---|---|---|
| Quasar 3.0 2B | ~2B | 262.144 | Apache 2.0 | Hugging Face (safetensors, GGUF Q8_0) | GSM8K 72/100; identidad 15/16 |
| Qwen3.5-2B (modelo base) | ~2B | 262.144 | Apache 2.0 | Hugging Face | GSM8K 69/100; MMLU-Pro 55,3; IFEval 61,2; identidad 0/16 |
| Quasar 3.0-800M | 800M | No disponible | No disponible en la información | Hugging Face | No disponible; el autor señala que Quasar 3.0 2B es más fuerte |
| Quasar 3.0 Max-800M | 800M | No disponible | No disponible en la información | Hugging Face | No disponible; el autor señala que Quasar 3.0 2B es más fuerte |

La comparativa principal es con Qwen3.5-2B: comparten arquitectura, contexto, licencia y capacidades, con la diferencia de identidad entrenada y un rendimiento en GSM8K equivalente dentro del ruido. Los dos modelos de 800M son hermanos entrenados desde cero por Convergent y, según el card, son notablemente inferiores porque su base es más débil.

## Limitaciones y advertencias
- Al ser un modelo de 2B, puede enunciar hechos incorrectos con seguridad, igual que Qwen3.5-2B; el autor recomienda verificar lo importante.
- Las respuestas de identidad son breves y algo rígidas en su redacción.
- El GGUF Q8_0 es solo texto; para entrada de imágenes hay que usar los safetensors, pero esa vía no fue probada por el autor.
- Los idiomas de entrenamiento de identidad son inglés y alemán; francés y español solo se comprobaron en evaluación y el fallo de identidad se dio precisamente en una respuesta en alemán. No hay garantía de identidad consistente en otros idiomas.
- El uso de thinking está disponible pero el autor documenta solo el muestreo recomendado para modo no-thinking.
- No debe usarse para decisiones médicas, legales, financieras o de seguridad.
- Licencia Apache 2.0 heredada del modelo base: uso comercial permitido con los requisitos de atribución y aviso habituales. El código Qwen3.5-2B es © Alibaba Cloud y su licencia se incluye como `LICENSE`.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.0-2B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Página sobre el modelo en Convergent: https://convergent-web.vercel.app/models/quasar-3-0-2b
- Ejecución local de modelos de Convergent: https://convergent-web.vercel.app/run-locally
- Sobre Convergent: https://convergent-web.vercel.app/about
- Catálogo de modelos de Convergent: https://convergent-web.vercel.app/models
- Modelo hermano Quasar 3.0-800M: https://huggingface.co/Convergent-ch/Quasar-3.0-800M
- Modelo hermano Quasar 3.0 Max-800M: https://huggingface.co/Convergent-ch/Quasar-3.0-Max-800M
