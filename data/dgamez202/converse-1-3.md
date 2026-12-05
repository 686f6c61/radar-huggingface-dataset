# Dgamez202/Converse-1.3

## Resumen

Converse 1.3 es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct desarrollado por dgAI, una iniciativa independiente centrada en experimentación con modelos de lenguaje y herramientas para desarrolladores. El modelo se presenta como el primer lanzamiento público de la familia Converse y sirve como base para iteraciones futuras de la serie. No introduce una arquitectura nueva: hereda el transformer denso de Qwen2.5-1.5B-Instruct y aplica un ajuste LoRA sobre él.

El modelo tiene 1.543.714.304 parámetros (aproximadamente 1,54B), una ventana de contexto declarada de 32.768 tokens y está orientado a conversaciones de bajo coste computacional, según la etiqueta "Low-Cost-Conversations" del repositorio. Su relevancia radica en que es un ejemplo de fine-tune ligero reproducible con Unsloth, distribuido en formato GGUF para inferencia local, más que en una mejora sustancial de capacidades frente al modelo base.

La información publicada por el autor es limitada: no se detallan los datos de entrenamiento (composición, número de tokens, origen del dataset), no se publican benchmarks y la model card no especifica los idiomas soportados más allá de la etiqueta `en`. Esta ficha refleja únicamente lo que el autor documenta y lo que puede deducirse del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parámetros totales | 1.543.714.304 (~1,54B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (especificación del release; el entrenamiento usó secuencias de 2.048) |
| Tipos de cuantización | GGUF (variantes concretas no detalladas en la información disponible) |
| Idiomas soportados | inglés (etiqueta `en`); no se documentan otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el repositorio también contiene safetensors del modelo base ajustado) |

## Arquitectura y entrenamiento

Converse 1.3 es un transformer denso basado en Qwen2.5-1.5B-Instruct: utiliza la totalidad de sus parámetros en cada paso de inferencia, sin activación selectiva de expertos. El ajuste se realizó mediante LoRA con el framework Unsloth, cargando el modelo base en 4 bits para reducir el coste de entrenamiento. La configuración de LoRA es rank 16, alpha 16, dropout 0, con checkpointing de gradientes de Unsloth y módulos objetivo que cubren las proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`).

La longitud máxima de secuencia durante el entrenamiento fue de 2.048 tokens, muy por debajo de la ventana de contexto de 32.768 tokens que el autor declara para el release. Esto implica que el modelo no fue entrenado para aprovechar contextos largos, aunque herede la ventana del modelo base. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se describe ninguna innovación técnica propia más allá del uso de Unsloth para eficiencia en el ajuste.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas de Qwen2.5-1.5B-Instruct.
- Razonamiento básico, matemáticas elementales y generación de código en la medida en que lo permite un modelo de 1,5B parámetros.
- Soporte de tool calling y function calling heredado del modelo base (no verificado específicamente tras el fine-tune).
- Capacidades multilingües del modelo base, aunque el autor solo declara inglés.
- No se documentan capacidades de visión, audio, modo thinking explícito ni decodificación especulativa.

## Casos de uso

- Chatbot local de bajo coste: el modelo cabe en equipos de consumo y puede ejecutarse con llama.cpp u Ollama en formato GGUF, adecuado para asistentes conversacionales sin dependencia de la nube.
- Prototipado rápido de aplicaciones conversacionales: al ser un fine-tune ligero sobre Qwen2.5-1.5B, sirve como punto de partida para experimentar con prompts y flujos de diálogo antes de escalar a modelos mayores.
- Generación de texto asistida en entornos con recursos limitados: resúmenes, respuestas a preguntas frecuentes y redacción breve en inglés, donde un modelo de 1,5B ofrece latencia baja en CPU o GPU modesta.
- Evaluación de pipelines de fine-tune: útil como referencia para comparar el efecto de un ajuste LoRA con Unsloth frente al modelo base en tareas conversacionales.
- Integración en aplicaciones de escritorio o edge: el tamaño del GGUF permite distribuirlo junto a aplicaciones locales que necesiten un motor de conversación embebido.
- Docencia y experimentación: ejemplo reproducible de fine-tune con LoRA sobre un modelo abierto, útil para cursos o talleres de ajuste de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en cuantización Q4 (GGUF), en torno a 3 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; GPUs de consumo como RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más, e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; vLLM y TGI no están confirmados para este release.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Converse 1.3 | ~1,54B | 32.768 | Apache 2.0 | GGUF, safetensors | Fine-tune LoRA de Qwen2.5-1.5B-Instruct |
| Qwen2.5-1.5B-Instruct | ~1,54B | 32.768 | Apache 2.0 | safetensors, GGUF | Modelo base; benchmarks públicos disponibles |
| Llama 3.2 1B Instruct | ~1,24B | 128.000 | Llama 3.2 Community License | safetensors, GGUF | Requiere aceptar licencia; contexto mayor |
| SmolLM2-1.7B-Instruct | ~1,7B | 8.192 | Apache 2.0 | safetensors, GGUF | Alternativa ligera con benchmarks publicados |

## Limitaciones y advertencias

- No se documentan datos de entrenamiento, por lo que se desconocen sesgos introducidos por el fine-tune.
- Riesgo de alucinación inherente a un modelo de 1,5B parámetros, especialmente en tareas de conocimiento factual.
- La ventana de contexto declarada (32.768 tokens) no coincide con la longitud de entrenamiento (2.048 tokens), lo que puede degradar el rendimiento en contextos largos.
- Solo se declara soporte de inglés; el comportamiento en castellano no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen2.5.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base.
- Repositorio con muy poca tracción (321 descargas, 0 likes) y autor independiente sin historial verificable de releases previos.

## Enlaces

- Hugging Face: https://huggingface.co/Dgamez202/Converse-1.3
- Repositorio GitHub del autor: https://github.com/scriptsnsenses-sys/dgAI/tree/main/Models/Converse/Converse%201.3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
