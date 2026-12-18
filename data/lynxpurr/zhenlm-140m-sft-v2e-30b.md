# lynxpurr/ZhenLM-140M-SFT-v2e-30b

## Resumen

ZhenLM-140M-SFT-v2e-30b es un modelo de lenguaje decoder-only entrenado desde cero por el autor lynxpurr (proyecto `pretrain-lab`) con 137.847.552 parámetros reales y etiqueta de familia "140M". Está orientado a generación de texto bilingüe chino-inglés y se distribuye bajo licencia Apache-2.0 en formato safetensors y GGUF.

El modelo se preentrenó con 30.000 millones de tokens (59,88 % inglés, 40,12 % chino) durante 457.764 pasos y 6,83 días en una única GPU RTX 5070 Ti de 16 GB, seguido de un ajuste supervisado (SFT) de 250 millones de tokens. La ventana de contexto es de 1.024 tokens, con vocabulario BPE de 32.000 entradas y plantilla de chat estilo ChatML.

Su relevancia es académica y experimental: demuestra qué rendimiento alcanza un transformer pequeño entrenado de cero con un presupuesto mínimo de cómputo. El propio autor lo describe como artefacto de aprendizaje e investigación, no como modelo de producción ni competidor de modelos abiertos modernos. La variante v2e-30b reentrena la misma receta SFT sobre un corpus de preentrenamiento 10 veces mayor que la versión v2e (3B → 30B tokens), lo que permite una comparación controlada del efecto del volumen de datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only: RoPE + RMSNorm (pre-norm) + SwiGLU + embeddings atados |
| Parámetros totales | 137.847.552 (d_model 768, 16 capas, 12 cabezas, head_dim 64) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | GGUF Q8_0 (166 MiB, opción por defecto), F16 (311 MiB); Q4_K_M no es fiel |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp/Ollama) |

Datos adicionales: FFN hidden de 2.048 (8/3·d, multiple_of 64); vocabulario de 32.000 tokens BPE ByteLevel con especiales `<|endoftext|>`=0, `<|im_start|>`=1, `<|im_end|>`=2; tamaño del repositorio 1,9 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only clásico con normalización RMSNorm en configuración pre-norm, embeddings rotatorios (RoPE), activación SwiGLU en la FFN y pesos de embedding atados con la capa de salida. Con 16 capas, dimensión de modelo 768 y 12 cabezas de dimensión 64, el diseño sigue el patrón habitual de los modelos pequeños tipo GPT-2/Llama, sin innovaciones como atención lineal, SSM ni mezcla de expertos.

El preentrenamiento consumió 30.000 millones de tokens durante 457.764 pasos sin interrupciones, con pérdida de validación de 2,7868 sobre una partición reservada de la misma mezcla. Las fuentes son FineWeb-Edu (`sample-100BT`, 35 de 140 ficheros), Cosmopedia v2 del corpus smollm (18 de 104 ficheros) y SkyPile-150B (45 de 437 ficheros), con cada fichero fijado por revisión y SHA-256 en un manifiesto y deduplicación casi exacta entre volcados (13,4 % de eliminación observada en SkyPile). El SFT usó la mezcla `sft-mix-v2e` (250.001.408 tokens, máscara solo sobre el asistente, 25 % de mezcla de preentrenamiento) con pérdida de validación de 1,4848, combinando `minimind_dataset` (`sft_t2t_mini`) con muestras sintéticas generadas por el propio repositorio. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto bilingüe chino-inglés en conversaciones de varios turnos, limitada a la ventana de 1.024 tokens.
- Charla informal y explicaciones sencillas.
- Fragmentos cortos de código.
- Seguimiento de formato: instrucciones del tipo "responde con un único número".
- Traducción a nivel de patrón: en→zh funciona en frases simples (por ejemplo, "Knowledge is power." → "知识是力量。"); las frases complejas derivan.
- Plantilla de chat ChatML (`<|im_start|>{role}\n{content}<|im_end|>\n`, prompt de generación `<|im_start|>assistant\n`).
- Despliegue local mediante GGUF y Ollama.
- No dispone de tool calling, function calling, modo de razonamiento, visión, audio ni capacidades de agente.

## Casos de uso

- Demostración educativa de entrenamiento desde cero: sirve para ilustrar el ciclo completo de preentrenamiento, SFT, evaluación controlada y cuantización en una sola GPU de consumo, con manifiestos de datos verificables por SHA-256.
- Chat local bilingüe de baja latencia: con 166 MiB en Q8_0 cabe en cualquier equipo y responde en milisegundos, adecuado para pruebas de interfaz conversacional en chino e inglés sin depender de la nube.
- Práctica de ajuste fino (fine-tuning): su tamaño de 137,8M parámetros permite experimentar con LoRA o SFT completo en GPUs de 16 GB y comparar recetas sobre una base reproducible.
- Evaluación de metodología de benchmarks: el par v2e (3B) frente a v2e-30b (30B) con datos y protocolo idénticos es un caso de estudio sobre cómo separar ganancias reales (perplejidad, repetición) del ruido estadístico (holdout de 90 preguntas, McNemar p≈1,0).
- Traducción de plantilla en pipelines internos: para frases cortas y patrones fijos en→zh donde no se requiera precisión gramatical compleja.
- Generación de respuestas con formato estricto: tareas de extracción o clasificación donde la salida deba ser un número o una etiqueta única, aprovechando su capacidad de seguir instrucciones simples.
- Base para investigación sobre calibración y alucinación: el autor documenta resultados negativos (v2h, v2i) al intentar corregir la fabricación de hechos, útil como referencia de compromisos en modelos pequeños.

## Benchmarks y rendimiento

Evaluación con decodificación greedy, misma plantilla de chat, mismo tokenizador y misma sesión para ambos modelos. Conjunto de desarrollo para iteración y holdout de 90 preguntas para aceptación. La comparación es controlada: la única diferencia es el corpus de preentrenamiento (3B frente a 30B tokens).

| Métrica | v2e (base 3B) | v2e-30b (este modelo) | Lectura |
|---|---|---|---|
| Pérdida val SFT / PPL | 1,6065 / 4,847 | 1,4848 / 4,320 | mejora robusta |
| PPL val preentrenamiento (distribución 3B) | 16,192 | 15,807 | mejora robusta |
| Repetición rep-4 holdout ↓ | 0,138 | 0,106 | mejora robusta |
| Repetición rep-4 dev ↓ | 0,055 | 0,105 | peor: más verboso |
| Holdout-90 (reglas) | 59/90 | 60/90 | ruido (McNemar p≈1,0) |
| Dev-18 (reglas) | 17/18 | 16/18 | ruido |
| Bloque traducción | 4/14 | 7/14 | ganancia real de bloque |
| Bloque calibración | 6/6 | 4/6 | regresión real |
| Bloque matemáticas | 1/14 | 1/14 | plano: los datos no arreglan la aritmética |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Las mejoras de pérdida y repetición son consistentes; el +1/90 en holdout no constituye evidencia de salto de capacidad, y los cambios por bloque (traducción +3, calibración −2) se compensan parcialmente. La calibración empeoró: el modelo fabrica con confianza hechos de eventos futuros (por ejemplo, Juegos Olímpicos de invierno de 2034 → "北京"). Dos intentos de corrección (v2h, v2i) se documentan como resultados negativos rechazados.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 200 MiB en Q8_0 (166 MiB de pesos) y unos 350 MiB en F16 (311 MiB de pesos), más la caché KV para 1.024 tokens.
- GPU recomendadas: cualquier GPU con 1 GB o más de VRAM; el entrenamiento se realizó en una RTX 5070 Ti de 16 GB.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en CPU y equipos integrados.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta `ollama` en el repositorio), transformers con safetensors, text-generation-inference (tag `text-generation-inference`) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor indica que el build Q8_0 se desplegó como opción local por defecto tras una prueba ciega de 28 preguntas y uso manual.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| ZhenLM-140M-SFT-v2e-30b | 137,8M | 1.024 | zh, en | Apache-2.0 | PPL val SFT 4,320; holdout-90 60/90 (reglas) |
| ZhenLM-140M-SFT-v2e | 137,8M | 1.024 | zh, en | Apache-2.0 | PPL val SFT 4,847; holdout-90 59/90 (reglas) |
| GPT-2 (referencia de clase) | 124M | 1.024 | en | MIT | No comparable directamente; el autor sitúa a ZhenLM en la clase GPT-2 |
| SmolLM (referencia de corpus) | no disponible | no disponible | en | no disponible | no disponible |

La única comparación controlada publicada es contra su predecesor v2e con base de 3B tokens. No se han publicado comparativas frente a otros modelos pequeños en la información disponible.

## Limitaciones y advertencias

- Conocimiento: 30B tokens y 140M parámetros siguen siendo de clase GPT-2; alucina nombres, fechas y detalles (por ejemplo, "Toronto" como capital de Canadá). No debe usarse como fuente de conocimiento.
- Calibración regresiva: fabrica con seguridad hechos de eventos futuros; dos intentos de corrección fallaron y se documentan como resultados negativos.
- Aritmética y razonamiento: el bloque de matemáticas permanece en 1/14; no resuelve operaciones ni razonamiento multi-paso.
- Contexto muy corto (1.024 tokens): no admite documentos largos ni conversaciones extensas sin truncar.
- Solo dos idiomas (zh, en); no hay soporte multilingüe más allá de estos.
- Cuantización: Q4_K_M no es fiel; el autor recomienda Q8_0 o F16.
- Licencia: el modelo es Apache-2.0, pero los datos de preentrenamiento incluyen SkyPile-150B bajo Skywork Community License y FineWeb-Edu sujeto a las condiciones de uso de Common Crawl; conviene revisar `NOTICE` y `DATA_LICENSE.md` antes de un uso comercial.
- Uso no previsto: QA factual, decisiones de producción, consejo médico o legal, aplicaciones de seguridad crítica y cualquier tarea que exija conocimiento fiable.
- Artefacto de investigación: el propio autor lo declara no apto para producción ni competitivo frente a modelos abiertos modernos.

## Enlaces

- Hugging Face: https://huggingface.co/lynxpurr/ZhenLM-140M-SFT-v2e-30b
- Modelo predecesor v2e: https://huggingface.co/lynxpurr/ZhenLM-140M-SFT-v2e
- Informe de despliegue: https://github.com/lynxpurr/pretrain-lab/blob/develop/reports/2026-12-18-deploy-v2e30b.md
- Repositorio del proyecto: https://github.com/lynxpurr/pretrain-lab
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smollm-corpus (Cosmopedia v2): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset SkyPile-150B: https://huggingface.co/datasets/Skywork/SkyPile-150B
- Dataset minimind: https://huggingface.co/datasets/jingyaogong/minimind_dataset
