# jejeso/TinyStories-Instruct-33M-FI-LoRA

## Resumen

TinyStories-Instruct-33M-FI-LoRA es un adaptador LoRA experimental para el modelo base roneneldan/TinyStories-Instruct-33M (arquitectura GPT-Neo, 33M de parámetros en el nombre del checkpoint y 68,5M según la model card), desarrollado por KrynexAI / jejeso y publicado en Hugging Face. Su objetivo es transferir capacidades de instrucción en finlandés a un modelo de generación de texto diminuto originalmente entrenado con historias infantiles sintéticas en inglés.

El adaptador se entrenó íntegramente en NumPy puro, sin bucle de entrenamiento de PyTorch, sobre 2.000 ejemplos sintéticos estratificados del dataset jejeso/suomi-synth-instruct-250k, con una ventana máxima de 128 tokens. Es relevante como experimento de viabilidad: demuestra que es posible aplicar LoRA a un modelo de decenas de millones de parámetros usando solo CPU (específicamente un móvil) en unos 32,5 minutos.

Por sus dimensiones y su naturaleza experimental, no está pensado para producción, sino como pieza didáctica o base para validar pipelines de ajuste fino ultraligeros en escenarios de recursos muy limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-Neo (transformer decoder-only) con adaptador LoRA |
| Parámetros totales | 68,5M (modelo base según model card; el nombre del checkpoint indica 33M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors) |
| Idiomas soportados | Finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Librería | PEFT |
| Rango / alfa de LoRA | r=8 / alpha=16 |
| Parámetros entrenables | 442.368 |
| Módulos objetivo | q_proj, k_proj, v_proj, out_proj, c_fc, c_proj |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base roneneldan/TinyStories-Instruct-33M, un transformer decoder-only tipo GPT-Neo concebido para generar historias infantiles sintéticas en inglés. El LoRA tiene rango 8 y alpha 16, con 442.368 parámetros entrenables repartidos en los módulos de atención (q_proj, k_proj, v_proj, out_proj) y de feed-forward (c_fc, c_proj).

El entrenamiento se realizó en NumPy puro, sin PyTorch como motor de entrenamiento, sobre un subconjunto estratificado de 2.000 ejemplos sintéticos del dataset jejeso/suomi-synth-instruct-250k, con 1.000 pasos, una época, longitud máxima de 128 tokens y una partición de evaluación de 40 ejemplos. La pérdida de evaluación evolucionó de 10,53 a 4,17. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación; tampoco hay innovaciones destacadas en decodificación (como decodificación especulativa o attention linear).

## Capacidades

- Generación de texto autoregresiva en finés con formato de instrucción básico.
- Interpretación de prompts con estructura "Käyttäjä / Avustaja" (usuario / asistente) inspirada en el formato de TinyStories-Instruct.
- Respuestas a instrucciones simples, orientadas a historias cortas o preguntas triviales.
- No dispone de tool calling ni de function calling.
- No dispone de razonamiento multietapa ni capacidades de agente.
- No soporta visión, audio ni modalidades adicionales.
- Capacidad multilingüe limitada al finés; el modelo base en inglés no se ha preservado como idioma principal.

## Casos de uso

- Prototipado de experimentos de ajuste fino LoRA en CPU: sirve para validar pipelines de entrenamiento ultraligeros (incluido NumPy puro) antes de escalar a modelos mayores.
- Educación y demostración técnica: permite ilustrar en un aula o tutorial cómo se aplica un adaptador PEFT sobre un modelo pequeño y qué esperar en cuanto a pérdida de evaluación.
- Investigación sobre datos sintéticos en finés: el dataset suomi-synth-instruct-250k y este adaptador pueden emplearse para estudiar la transferencia cross-lingual con presupuestos de cómputo mínimos.
- Generación de historias infantiles cortas en finés: adecuado para entornos experimentales o demos, no para contenido factual ni publicación editorial.
- Pruebas de inferencia en dispositivos con recursos muy limitados (móviles, Raspberry Pi): el tamaño del checkpoint y del adaptador permite ejecutar en memoria con llama.cpp o transformers en CPU.
- Base para iteración: servir como punto de partida con hiperparámetros documentados (r=8, alpha=16, 1000 pasos, 2000 ejemplos) para quien quiera reproducir el experimento con más datos o mayor longitud de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica disponible es la pérdida de evaluación: 10,53 → 4,17 sobre los 40 ejemplos de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 68,5M de parámetros; en FP32 ocupa ~275 MB y en FP16 ~137 MB, al margen del adaptador (442.368 parámetros, órdenes de magnitud inferiores).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo también corre en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (GTX 1050 en adelante) y en iGPU.
- Opciones de despliegue: transformers + PEFT (ruta oficial documentada); llama.cpp, Ollama, TGI y vLLM no están documentados en la model card, pero llama.cpp y vLLM podrían no soportar este formato PEFT de forma directa sin fusionar el adaptador al modelo base.
- Latencia y throughput estimados: no disponibles. El entrenamiento se realizó en la CPU de un teléfono en ~32,5 minutos para 1.000 pasos, lo que da una referencia del orden de magnitud, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Adaptador |
|---|---|---|---|---|---|
| TinyStories-Instruct-33M-FI-LoRA | 68,5M base + 442K LoRA | 128 | fi | Apache 2.0 | LoRA sobre TinyStories-Instruct-33M |
| roneneldan/TinyStories-Instruct-33M | 68,5M | no disponible en esta ficha | en | no disponible en esta ficha | Base original |
| SmolLM-135M | ~135M | 2.048 (típico) | en | Apache 2.0 | Modelo base, no adaptador |
| Qwen2.5-0.5B | ~494M | 32K | multilingüe | Apache 2.0 | Modelo base, no adaptador |

Los datos de SmolLM-135M y Qwen2.5-0.5B se incluyen a efectos de comparación de categoría, no de la información proporcionada en esta búsqueda.

## Limitaciones y advertencias

- Modelo pequeño y experimental: las respuestas pueden ser incorrectas, repetitivas o incoherentes.
- Entrenado solo sobre 2.000 ejemplos sintéticos; la cobertura del idioma finés es mínima.
- Longitud de contexto de 128 tokens: insuficiente para conversaciones multiturno reales.
- No apto para uso factual, médico, legal ni crítico para la seguridad.
- Riesgo de alucinación alto por el tamaño del modelo base.
- El modelo base está entrenado en inglés con historias infantiles; parte del conocimiento del mundo puede no transferirse al finés.
- Aunque la licencia declarada es Apache 2.0, conviene verificar las condiciones del modelo base roneneldan/TinyStories-Instruct-33M antes de uso comercial, ya que la licencia del adaptador no necesariamente cubre al base.
- El nombre del checkpoint (33M) no coincide con el número de parámetros indicado en la model card (68,5M); conviene confirmar el tamaño efectivo del modelo base.
- Repo de 0.0 GB: el adaptador es muy pequeño, pero no se distribuye una versión cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jejeso/TinyStories-Instruct-33M-FI-LoRA
- Organización KrynexAI: https://huggingface.co/KrynexAI
- Índice de publicaciones: https://huggingface.co/spaces/KrynexAI/public-release-index
- Modelo base: https://huggingface.co/roneneldan/TinyStories-Instruct-33M
- Dataset: https://huggingface.co/datasets/jejeso/suomi-synth-instruct-250k
