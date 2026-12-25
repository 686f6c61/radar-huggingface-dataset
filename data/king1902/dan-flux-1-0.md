# King1902/dan-flux-1.0

## Resumen

dan-flux-1.0 es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario King1902 en Hugging Face. Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,54 mil millones) basado en la arquitectura Qwen2, derivado concretamente de la versión cuantizada en 4 bits de Unsloth (`unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit`). El autor indica que el entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, lo que permite un ajuste aproximadamente 2 veces más rápido que el entrenamiento estándar.

El modelo se distribuye con licencia Apache 2.0 y está etiquetado únicamente para el idioma inglés. Su relevancia es limitada: se trata de un experimento personal con 0 descargas y 0 likes en el momento de la consulta, sin documentación sobre el dataset de ajuste, el método de entrenamiento (SFT, DPO, etc.) ni evaluaciones de rendimiento. Resulta útil como ejemplo de flujo de trabajo de fine-tuning ligero con Unsloth sobre un modelo pequeño, pero no hay evidencia publicada que respalde su uso en producción.

La ficha se redacta a partir de la información disponible en el Hub; muchos campos técnicos no están documentados por el autor y se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parámetros totales | 1.543.714.304 (~1,54 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero el autor no lo documenta) |
| Tipos de cuantización | No disponible (el checkpoint se publica en safetensors; el modelo base de partida estaba cuantizado en 4 bits con bitsandbytes) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint base Qwen2.5-1.5B-Instruct: un transformer decoder-only con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings atados (tied embeddings). El número de parámetros declarado en los metadatos del Hub (1.543.714.304) coincide con el tamaño esperado de Qwen2.5-1.5B.

El entrenamiento consistió en un ajuste fino supervisado (fine-tuning) partiendo de `unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit`, una versión cuantizada en 4 bits del modelo instructivo de Qwen. El autor menciona el uso de Unsloth y TRL, pero no especifica el número de tokens de entrenamiento, la composición del dataset, la duración del ajuste ni si se aplicaron técnicas como LoRA/QLoRA, DPO o RLHF. Tampoco se documenta ninguna innovación técnica adicional más allá del propio pipeline de Unsloth.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta `conversational`).
- Razonamiento básico y respuesta a instrucciones, heredados del modelo base Qwen2.5-1.5B-Instruct.
- Generación de código y matemáticas elementales, como capacidades del modelo base; no hay evaluación específica del ajuste.
- Soporte de tool calling / function calling: no documentado por el autor (el modelo base Qwen2.5 sí lo soporta, pero no se verifica tras el ajuste).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`; el modelo base Qwen2.5 soporta más idiomas, pero el ajuste solo declara inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación con fine-tuning ligero: el modelo sirve como referencia para reproducir un pipeline de ajuste con Unsloth y TRL sobre un modelo de ~1,5 B, útil para desarrolladores que quieran validar su flujo de entrenamiento antes de escalar a modelos mayores.
- Prototipado de chatbots en inglés: al estar basado en Qwen2.5-1.5B-Instruct, puede emplearse en demos locales de conversación multi-turno en inglés con recursos muy limitados (menos de 4 GB de VRAM en cuantización de 4 bits).
- Evaluación comparativa de ajustes: investigadores pueden comparar el comportamiento del modelo ajustado frente al base para medir el efecto del fine-tuning en tareas concretas.
- Generación de texto en entornos con GPU de consumo: su tamaño permite ejecutarlo en tarjetas como RTX 3060 o superiores mediante llama.cpp u Ollama tras convertir los pesos a GGUF.
- Educación y demostraciones: ejemplo didáctico de cómo se publica un modelo ajustado en el Hub con metadatos de transformers y licencia Apache 2.0.
- Pruebas de integración con text-generation-inference: el modelo está etiquetado con `text-generation-inference` y `endpoints_compatible`, por lo que puede desplegarse en infraestructura compatible con TGI para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ninguna otra tarea, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en FP16 (tamaño del repo en safetensors); alrededor de 1,5-2 GB en cuantización de 4 bits (no se publica un GGUF oficial, habría que generarlo).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes, aunque las dos últimas están sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM en FP16 y en tarjetas con 2-3 GB en cuantización de 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles del Hub; llama.cpp, Ollama o vLLM requerirían conversión previa a los formatos correspondientes, no documentada por el autor.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| King1902/dan-flux-1.0 | ~1,54 B | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | Ajuste personal de Qwen2.5-1.5B-Instruct con Unsloth; sin benchmarks |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,54 B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial con documentación y evaluaciones publicadas |
| unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit | ~1,54 B | 32.768 tokens | Apache 2.0 | Hugging Face | Checkpoint base cuantizado en 4 bits usado para el ajuste |
| SmolLM2-1.7B-Instruct | ~1,7 B | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con benchmarks publicados |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5-1.5B-Instruct hereda los sesgos del modelo base, pero el ajuste no ha sido evaluado.
- Riesgo de alucinación: presente, como en cualquier modelo de 1,5 B; no hay evaluaciones de fidelidad ni de seguridad.
- Limitaciones de contexto o idioma: el modelo declara únicamente inglés; el contexto máximo no está documentado tras el ajuste (el base soporta 32.768 tokens).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base de partida (unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit) también es Apache 2.0, por lo que no se identifican restricciones adicionales.
- Caveat importante para producción: el modelo tiene 0 descargas y 0 likes, no incluye documentación del dataset de entrenamiento ni de hiperparámetros, y no presenta benchmarks; se recomienda no usarlo en producción sin una evaluación propia y comparación frente al modelo base.
- El pipeline de entrenamiento (Unsloth + TRL) no especifica si se usó LoRA, QLoRA u ajuste completo, lo que dificulta reproducir el experimento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/King1902/dan-flux-1.0
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Librería TRL de Hugging Face: no se proporciona enlace directo en la información disponible; referencia general en https://huggingface.co/docs/trl
