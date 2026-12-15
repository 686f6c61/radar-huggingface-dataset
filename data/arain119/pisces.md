# Arain119/Pisces

## Resumen

Pisces (`Pisces-1231-preview`) es un modelo de lenguaje compacto de aproximadamente 135 millones de parámetros, desarrollado por Arain119, con arquitectura Transformer decoder-only densa. Se entrenó en una única GPU A100 durante tres días con el objetivo de explorar los límites del aprendizaje por currículo centrado en datos (curriculum learning) y la destilación de conocimiento multi-fuente en regímenes de bajos recursos.

El modelo emplea una topología profunda y estrecha (21 capas, dimensión oculta 768) con una ventana de contexto de 8.192 tokens y un vocabulario bilingüe compacto de 6.400 tokens. Su pipeline de entrenamiento se basa en cuatro fases de SFT y destilación en lugar de RLHF, cubriendo pretraining, ajuste de instrucciones, razonamiento de un solo turno y diálogo multi-turno.

Es relevante ahora como referencia reproducible de entrenamiento eficiente a pequeña escala: demuestra qué rendimiento se puede alcanzar con 135M de parámetros y un presupuesto de cómputo de una sola GPU, además de publicar pesos en safetensors y GGUF bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso |
| Parametros totales | 135M (incluyendo embeddings) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | GGUF (disponible en el repo); no se detallan variantes concretas |
| Idiomas soportados | Chino e ingles (según model card); no se listan otros |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF |

Otros hiperparámetros: 21 capas, dimensión oculta 768, vocabulario de 6.400 tokens, precisión bfloat16.

## Arquitectura y entrenamiento

Pisces es un Transformer decoder-only denso con 21 capas y dimensión oculta 768, lo que da una topología profunda y estrecha orientada a profundidad de razonamiento. Usa un tokenizador bilingüe compacto de 6.400 tokens y una ventana de contexto de 8.192 tokens. El entrenamiento se realizó con precisión mixta bfloat16 de extremo a extremo en una única A100 durante tres días.

El método es un pipeline de cuatro fases de SFT y destilación de conocimiento, sin RLHF (PPO/GRPO):

1. Pretraining sobre subconjuntos filtrados de alta calidad en chino e inglés, con empaquetado de secuencias sin solapamiento (sin fuga de atención y 100 % de utilización de tokens).
2. Ajuste de instrucciones con corpus abiertos de instrucciones filtrados por diversidad.
3. Razonamiento de un solo turno adaptado de MiniMind (`r1_mix_1024.jsonl`).
4. Diálogo multi-turno y destilación con 50.000 diálogos de alta fidelidad: 20.000 aperturas reales de `LCCC-base` y 30.000 conversaciones sintéticas de self-play y destiladas.

## Capacidades

- Generación de texto en chino e inglés.
- Ajuste de instrucciones y diálogo conversacional multi-turno.
- Razonamiento de un solo turno (fase adaptada de MiniMind).
- Capacidad de destilación de conocimiento integrada en el entrenamiento (no es una capacidad de inferencia).
- Soporte de chat mediante plantilla de conversación (`apply_chat_template`).
- Compatible con endpoints de text-generation-inference.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Asistente conversacional ligero en local: el modelo cabe en GPU de consumo y puede gestionar diálogos multi-turno de hasta 8.192 tokens de contexto, adecuado para aplicaciones de escritorio o embebidas con requisitos de privacidad.
- Prototipado de chatbots bilingües chino-inglés: su tokenizador compacto de 6.400 tokens y el entrenamiento en ambos idiomas lo hacen útil para demos y pruebas de concepto en entornos con recursos limitados.
- Investigación sobre curriculum learning y destilación: el pipeline de cuatro fases y el código en GitHub permiten reproducir y extender experimentos de entrenamiento de bajo presupuesto (una sola A100, tres días).
- Evaluación de técnicas de empaquetado de secuencias: el uso de empaquetado sin solapamiento con 100 % de utilización de tokens sirve como caso de estudio reproducible para metodologías de pretraining eficiente.
- Generación de texto en dispositivos con memoria reducida: la variante GGUF permite ejecutar el modelo en CPU o GPU de gama baja con llama.cpp u Ollama.
- Base para fine-tuning específico de dominio: al ser un modelo pequeño con licencia MIT, es viable ajustarlo con datasets propios en una sola GPU para tareas acotadas de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 0,3 GB de pesos (135M × 2 bytes), más overhead de activaciones y KV cache; aproximadamente 0,5-1 GB en la práctica para contextos moderados.
- En cuantización GGUF (4 bits): alrededor de 0,1 GB de pesos, ejecutable en CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe en RTX 3060, RTX 4090, A100, H100 y GPUs integradas con suficiente memoria compartida.
- Cabe en GPU de consumo sin problemas, incluidas tarjetas de gama de entrada.
- Opciones de despliegue: `transformers` (con `trust_remote_code=True`), llama.cpp y Ollama mediante GGUF, text-generation-inference (endpoints compatibles según tags del Hub).
- Latencia y throughput estimados: no disponibles; al ser un modelo de 135M, la latencia por token será baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pisces (Arain119) | 135M | 8.192 | MIT | Hugging Face, ModelScope, GGUF |
| MiniMind (referencia del pipeline) | ~26M-100M según variante | no disponible | no disponible | GitHub |
| SmolLM-135M (HuggingFace) | 135M | 2.048 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Hugging Face |

Nota: los datos de MiniMind, SmolLM y Qwen2.5 provienen de conocimiento general y no de la información proporcionada; verificar antes de citar. No hay benchmarks publicados de Pisces que permitan comparar rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinación elevado por el tamaño reducido (135M) y la ausencia de RLHF; no es adecuado para tareas que requieran fiabilidad factual alta.
- Capacidad de razonamiento limitada: el ajuste de razonamiento se basa en un único turno adaptado de MiniMind, sin datos de evaluación que lo respalden.
- Idiomas: solo chino e inglés según la model card; no se garantiza calidad en castellano ni en otros idiomas.
- Ventana de contexto de 8.192 tokens: suficiente para diálogos moderados, pero insuficiente para documentos largos o agentes con historial extenso.
- Sin soporte documentado de tool calling, function calling ni modo thinking; no apto para pipelines de agentes.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye sin garantías y sin benchmarks que avalen su calidad en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto de investigación sin validación comunitaria.
- El código de ejemplo usa `trust_remote_code=True`, lo que implica ejecutar código del autor; revisar antes de usar en entornos sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/Arain119/Pisces
- GitHub (código y toolkit de checkpoints): https://github.com/Arain119/Pisces
- ModelScope: https://www.modelscope.cn/models/Arain119/Pisces
- MiniMind (referencia del pipeline de razonamiento): https://github.com/jingyaogong/minimind
