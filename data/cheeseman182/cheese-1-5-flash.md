# cheeseman182/cheese-1.5-flash

## Resumen

cheese-1.5-flash es un modelo de lenguaje conversacional de 200,9 millones de parámetros entrenado desde cero por el desarrollador independiente cheeseman182. Emplea una arquitectura propia denominada "Base 3", que alterna capas de atención con mecanismos de convolución causal depthwise con compuerta, y fue entrenado en JAX sobre un único chip TPU v5e de Google Colab. El modelo está diseñado como proyecto de investigación sobre modelos pequeños y no como un asistente de propósito general.

La relevancia de este modelo radica en su carácter experimental: demuestra que es posible entrenar desde cero una arquitectura híbrida personalizada con una cantidad mínima de cómputo (0,43 mil millones de tokens, aproximadamente 2 tokens por parámetro). Precisamente por esa escasez de datos de entrenamiento, el autor lo describe como "token-starved" y advierte de que el siguiente paso previsto es una ejecución de mayor escala. El modelo está orientado a conversación en inglés, con una ventana de contexto de 2048 tokens y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | "Base 3" personalizada: alternancia de atención con agrupación de consultas (GQA) y convolución causal depthwise con compuerta (kernel 4); QK-norm sin parámetros, RoPE estilo NeoX, attention sink aprendido por cabeza; MLP con ReLU al cuadrado sin compuerta, RMSNorm, embeddings atados |
| Parametros totales | 200.877.200 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | Q8_0 (GGUF); pesos en formato NPZ (float) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (los pesos de chat incorporan material CC BY-SA 3.0) |
| Formato de pesos | NPZ (`params.npz`), GGUF (Q8_0) |

## Arquitectura y entrenamiento

La arquitectura "Base 3" es completamente personalizada y no es cargable con `transformers`. Cada dos capas, una es una convolución causal depthwise con compuerta de kernel 4 en lugar de atención; el resto son capas de atención con agrupación de consultas que incluyen QK-norm sin parámetros, RoPE estilo NeoX y un attention sink de valor cero aprendido por cabeza. El MLP usa ReLU al cuadrado sin compuerta, con normalización RMSNorm y embeddings atados. El tokenizador es un BPE a nivel de byte de 16.384 tokens, con `<|endoftext|>` como id 0.

El entrenamiento se realizó en JAX sobre un único chip TPU v5e de Colab. El preentrenamiento usó el conjunto FineWeb-Edu y el ajuste conversacional empleó Dolly-15k junto con un pequeño conjunto de personas sintéticas (con licencia CC BY-SA 3.0 aplicable a los pesos de chat). El autor reporta una pérdida de validación de 2,98 tras 0,43 mil millones de tokens, lo que supone unos 2 tokens por parámetro, un régimen claramente insuficiente. No se menciona uso de RLHF ni DPO. El código del proyecto está disponible en GitHub y, según el autor, la mayor parte fue escrita con ayuda de IA (Claude), mientras que el diseño y los experimentos son propios.

## Capacidades

- Generación de texto conversacional en inglés con formato de prompt `User: <mensaje>\nCheese: <respuesta><|endoftext|>`.
- Conversación multi-turno funcional durante aproximadamente 3 o 4 turnos antes de que el modelo derive por la escasez de entrenamiento.
- Capacidad de mantener una persona ("Cheese") definida en el ajuste conversacional.
- No soporta system prompts: el modelo nunca vio uno durante el entrenamiento y la plantilla de chat del GGUF los ignora.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación sobre arquitecturas híbridas: el modelo sirve como banco de pruebas para estudiar el comportamiento de capas de convolución causal con compuerta alternadas con atención en modelos de escala reducida, dado que el código y la configuración están publicados.
- Experimentos de entrenamiento desde cero con cómputo mínimo: su entrenamiento en un único chip TPU v5e de Colab lo convierte en una referencia reproducible para validar pipelines de JAX y tokenizadores BPE a nivel de byte.
- Pruebas de cuantización GGUF: la disponibilidad de un archivo Q8_0 permite evaluar el impacto de la cuantización en un modelo de 200 millones de parámetros y comparar la inferencia en llama.cpp frente a la implementación en NumPy.
- Docencia y divulgación: el tamaño reducido y la implementación en NumPy sin GPU (`python cheese15.py MODEL_DIR`) facilitan explicar el funcionamiento interno de un transformer híbrido en un aula o taller.
- Evaluación de riesgos de alucinación: al no haberse entrenado respuestas de "no lo sé", el modelo produce respuestas seguras pero incorrectas (por ejemplo, "The capital of france is france"), lo que lo hace útil como caso de estudio de calibración y alucinación.
- Prototipado de interfaces conversacionales de bajo coste: para demostraciones locales en CPU con NumPy o en LM Studio mediante el GGUF, siempre que se acepten conversaciones cortas de 3 a 4 turnos y sin system prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado por el autor es la pérdida de validación de 2,98 tras 0,43 mil millones de tokens de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en float32 (200,9 millones de parámetros) y alrededor de 0,2-0,25 GB en Q8_0.
- GPU recomendadas: no se requieren GPU; la implementación de referencia funciona en NumPy sobre CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: NumPy (`cheese15.py`), llama.cpp y LM Studio mediante el GGUF Q8_0, que requiere la rama `cheese-arch` del fork de llama.cpp del autor (no la versión upstream). No es compatible con `transformers`, vLLM ni TGI.
- Latencia y throughput: no disponibles. El autor recomienda temperatura 0,6-0,7, top-k 40, top-p 0,9 y penalización de repetición 1,1; advierte de que temperatura 1 sin top-p provoca degeneración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| cheese-1.5-flash | 200,9 M | 2048 | Apache 2.0 | Hugging Face, GitHub | Arquitectura propia, no compatible con `transformers`; entrenado con 0,43 B tokens |
| SmolLM2-135M | 135 M | 8192 | Apache 2.0 | Hugging Face | Compatible con `transformers` y llama.cpp upstream; entrenado con muchos más tokens |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | Hugging Face | Mayor tamaño y contexto; soporte multilingüe y tool calling |
| GPT-2 (124M) | 124 M | 1024 | MIT | Hugging Face | Referencia histórica; solo inglés y sin ajuste conversacional moderno |

Los datos de SmolLM2-135M, Qwen2.5-0.5B y GPT-2 provienen de conocimiento general y no de la información proporcionada en esta ficha; se incluyen como referencia orientativa de categoría.

## Limitaciones y advertencias

- Entrenamiento insuficiente: 0,43 mil millones de tokens para 200,9 millones de parámetros (unos 2 tokens por parámetro) provocan derivas en conversaciones de más de 3 o 4 turnos.
- Alucinación deliberada: el autor indica que no se entrenaron respuestas de "no lo sé", por lo que el modelo responde con seguridad a preguntas que desconoce.
- Sin soporte de system prompts: el modelo nunca vio uno y la plantilla del GGUF los ignora.
- Solo inglés: no hay capacidades multilingües documentadas.
- Contexto corto: 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Incompatibilidad con el ecosistema estándar: no carga con `transformers`; el GGUF requiere un fork específico de llama.cpp, lo que complica su integración en producción.
- Licencia: los pesos de chat incorporan material CC BY-SA 3.0 (Dolly-15k y el conjunto de personas), por lo que las obligaciones de atribución y compartir igual de esa licencia pueden aplicarse a los pesos derivados, además de la Apache 2.0 declarada.
- Calidad conversacional muy limitada: los ejemplos de la model card muestran respuestas incorrectas en preguntas factuales sencillas.
- Proyecto de investigación sin soporte: 63 descargas y 0 likes en el momento de la consulta; no hay garantías de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/cheeseman182/cheese-1.5-flash
- Repositorio del modelo (código de entrenamiento e inferencia): https://github.com/thecheesman1/cheese
- Fork de llama.cpp con soporte para la arquitectura `cheese`: https://github.com/thecheesman1/llama.cpp/tree/cheese-arch
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de ajuste conversacional: https://huggingface.co/datasets/databricks/databricks-dolly-15k
