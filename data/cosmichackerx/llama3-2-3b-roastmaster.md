# cosmichackerx/llama3.2-3b-roastmaster

## Resumen

RoastMaster 3B es un ajuste fino (fine-tune) del modelo Llama 3.2 3B Instruct de Meta, desarrollado por el usuario cosmichackerx. Se ha entrenado mediante QLoRA sobre el conjunto de datos `cosmichackerx/roastmaster-1k`, un dataset propio orientado a generar "roasts" de estilo comedia, sarcasmo y respuestas ingeniosas sin advertencias corporativas ni tono moralizante. El modelo resuelve un nicho muy concreto: la generación de humor satírico y pullas creativas en inglés.

Arquitectura transformer decoder-only heredada de Llama 3.2 3B, con 3.212.749.824 parámetros totales y una ventana de contexto de 128.000 tokens (la nativa de Llama 3.2). El ajuste se realizó con r=16, alpha=16 y una longitud máxima de secuencia de 1536 tokens durante el entrenamiento, lo que no altera la ventana nativa del modelo base pero sí condiciona el estilo de las respuestas generadas.

Es relevante por su carácter de experimento comunitario de bajo coste (entrenado en una única Tesla T4 de 16 GB en 90 segundos) y por publicar pesos en safetensors y GGUF Q4_K_M, lo que facilita su despliegue local. No obstante, su alcance es limitado: solo inglés, sin benchmarks publicados y con un dataset de entrenamiento muy pequeño (1.000 muestras aproximadamente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (nativa de Llama 3.2); entrenamiento a 1.536 tokens |
| Tipos de cuantizacion | bf16/fp16 (safetensors fusionado), GGUF Q4_K_M |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`, una versión cuantizada a 4 bits del Llama 3.2 3B Instruct de Meta, y se ajusta con QLoRA (r=16, lora_alpha=16, max_seq_length=1536, train_on_responses_only). El entrenamiento constó de 80 pasos con batch size de 2 por dispositivo, acumulación de gradiente de 4, learning rate 2e-4 y optimizador AdamW de 8 bits, ejecutado en una NVIDIA Tesla T4 de 16 GB mediante Unsloth. Las métricas observadas fueron train_loss = 3.1722, train_runtime = 90,74 s, train_samples_per_second = 7,053 y 0,64 épocas.

No se documenta el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de su nombre (`roastmaster-1k`, presumiblemente unas 1.000 muestras). No se menciona RLHF ni DPO; el ajuste es puramente supervisado sobre respuestas. La innovación técnica es escasa: se trata de un fine-tune ligero que preserva la arquitectura y el tokenizador del modelo base, sin decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto en inglés con estilo de comedia de club: roasts, sarcasmo, pullas y respuestas ingeniosas.
- Respuestas sin advertencias corporativas ni tono moralizante, según declara el autor.
- Conversación multi-turno mediante plantilla de chat de Llama 3.2 (roles system/user/assistant).
- Soporte de `apply_chat_template` de Transformers y de inferencia con llama.cpp/Ollama vía GGUF.
- Capacidades heredadas del base Llama 3.2 3B: razonamiento básico, código y matemáticas elementales, aunque no se han validado tras el fine-tune.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso específico para este ajuste.
- Multilingüe: no; solo inglés declarado.

## Casos de uso

- Generación de contenido humorístico para redes sociales: el modelo produce pullas breves y punchlines en inglés, adecuado para cuentas de comedia o bots de entretenimiento.
- Aplicaciones de entretenimiento conversacional: chatbots de "roast" para eventos, fiestas o demos lúdicas donde se busca un tono satírico controlado.
- Generación de guiones cómicos y sketches: útil como asistente de escritura para comediantes que necesiten variaciones rápidas de chistes o insultos ingeniosos.
- Pruebas de concepto de fine-tuning: sirve como ejemplo reproducible de QLoRA sobre Llama 3.2 3B con Unsloth en hardware consumer (T4), útil para formación o experimentación.
- Evaluación de despliegue GGUF en local: el archivo Q4_K_M permite probar inferencia en CPU o GPU modesta con llama.cpp u Ollama para prototipos de bajo coste.
- Generación de respuestas "picantes" en juegos o apps de entretenimiento: puede integrarse en dinámicas de trivia, cartas o retos donde el humor agresivo pero no odioso es el objetivo.
- Investigación sobre sesgos y seguridad en modelos de humor: permite estudiar cómo un fine-tune pequeño desplaza el tono del modelo base hacia la sátira y qué riesgos introduce.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 8-10 GB en la práctica).
- VRAM estimada con GGUF Q4_K_M: aproximadamente 2-2,5 GB para pesos, con overhead adicional según contexto.
- GPU recomendadas: NVIDIA Tesla T4 (16 GB) para el entrenamiento original; para inferencia, cualquier GPU con 8 GB o más (RTX 3060, RTX 4060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB, e incluso en GPUs de 8 GB usando Q4_K_M.
- Opciones de despliegue: Transformers (safetensors), vLLM (pesos fusionados), llama.cpp, Ollama, LM Studio (GGUF Q4_K_M).
- Latencia y throughput: no disponibles; el autor solo reporta métricas de entrenamiento (7,053 muestras/s, 90,74 s de runtime).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos | Notas |
|---|---|---|---|---|---|---|
| RoastMaster 3B | 3,21 B | 128k (nativo) | en | llama3.2 | safetensors, GGUF | Fine-tune de humor, sin benchmarks |
| Llama 3.2 3B Instruct (base) | 3,21 B | 128k | multilingüe | llama3.2 | safetensors, GGUF | Modelo generalista de Meta, con benchmarks públicos |
| Qwen2.5 3B Instruct | 3,09 B | 32k | multilingüe | Apache 2.0 | safetensors, GGUF | Alternativa generalista con licencia permisiva |
| Phi-3.5-mini Instruct | 3,82 B | 128k | multilingüe | MIT | safetensors, GGUF | Modelo pequeño de Microsoft con buen rendimiento en razonamiento |

La comparación directa es limitada porque RoastMaster es un fine-tune de nicho sin evaluaciones publicadas; los modelos alternativos son generalistas y cuentan con benchmarks y licencias más permisivas en algunos casos (Apache 2.0, MIT).

## Limitaciones y advertencias

- Sesgos conocidos: al ser un fine-tune de humor satírico, puede amplificar estereotipos o generar contenido ofensivo si no se controla el prompt; el autor pide uso exclusivamente lúdico y prohíbe acoso y discurso de odio.
- Riesgo de alucinación: alto en tareas factuales, ya que el entrenamiento se centró en estilo y no en precisión; no debe usarse para información veraz.
- Limitaciones de contexto e idioma: solo inglés declarado; aunque la ventana nativa es de 128k, el entrenamiento se hizo a 1.536 tokens, por lo que el rendimiento en contextos largos no está validado.
- Restricciones de licencia: licencia Llama 3.2 Community License, que impone condiciones de uso (incluida la política de uso aceptable de Meta) y requiere atribución; no es una licencia de código abierto permisiva.
- Dataset de entrenamiento muy pequeño (aproximadamente 1.000 muestras) y solo 0,64 épocas, lo que limita la generalización y puede producir respuestas repetitivas o inconsistentes.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base ni frente a alternativas.
- Caveat para producción: no recomendado para aplicaciones sensibles (atención al cliente, moderación, salud) sin filtros adicionales y evaluación exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cosmichackerx/llama3.2-3b-roastmaster
- Dataset de entrenamiento: https://huggingface.co/datasets/cosmichackerx/roastmaster-1k
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Llama 3.2 (Meta): https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
