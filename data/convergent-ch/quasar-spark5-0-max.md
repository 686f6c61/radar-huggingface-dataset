# Convergent-ch/Quasar-Spark5.0-Max

## Resumen

Quasar-Spark5.0-Max (también conocido como Spark 5.0 Max) es un modelo de chat en inglés desarrollado por Convergent, un laboratorio independiente de inteligencia artificial con sede en Suiza. Se trata de un modelo de mezcla de expertos (MoE) dispersa entrenado desde cero, con 481,7 millones de parámetros totales pero solo 25,2 millones activos por token (un 5,2 %), lo que lo hace especialmente ligero en cómputo y apto para ejecución en CPU.

El modelo resuelve el problema de disponer de un asistente conversacional pequeño y rápido sin depender de pesos de terceros: emplea una arquitectura de decodificador estilo Qwen2-MoE de 12 capas, con 88 expertos enrutados por capa (2 activos por token más 1 experto compartido) y una ventana de contexto de 1024 tokens. Es la versión completamente entrenada de Spark 5.0, con 1.340 millones de tokens de preentrenamiento y 200 millones de tokens de chat.

Su relevancia radica en que demuestra que un MoE disperso de ~25M parámetros activos puede competir, en tareas de edición y conocimiento, con modelos densos de tamaño similar (como Spark 3.8 Improved, de 51M parámetros), manteniendo un peso GGUF Q8_0 de apenas 516 MB. Está orientado a despliegue local en entornos con recursos limitados, con soporte para Ollama y llama.cpp desde el primer día.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2-MoE-style decoder (Qwen2MoeForCausalLM), 12 capas, hidden size 384, 6 cabezas de atención / 2 KV, head size 64, RoPE |
| Parámetros totales | 481.716.096 (481,7 M) |
| Parámetros activos | 25.192.320 (25,2 M, 5,2 %) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | GGUF Q8_0 (516 MB); pesos fp32 (1,9 GB); no se mencionan otras |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de decodificador transformer con mezcla de expertos dispersa, estilo Qwen2-MoE. Consta de 12 capas con un tamaño oculto de 384 y atención con 6 cabezas de consulta y 2 de clave/valor (GQA, con head size de 64) más Rotational Position Embeddings (RoPE). Cada capa incorpora 88 expertos SwiGLU enrutados de tamaño 384, de los cuales 2 se activan por token, además de 1 experto compartido de tamaño 512 con puerta sigmoide. El vocabulario es propio, de 6.144 tokens, con un BPE a nivel de bytes y tokens de chat específicos: `<|system|>`, `<|user|>`, `<|assistant|>` y `<|end|>`.

El entrenamiento se realizó desde cero en dos fases. La primera empleó 500 millones de tokens de texto web educativo (FineWeb-Edu) y Wikipedia en inglés; la segunda añadió 841 millones de tokens adicionales de FineWeb-Edu, para un total de 1.340 millones de tokens de preentrenamiento. A esto se suman 200 millones de tokens de conversación (chat). La precisión de entrenamiento fue BF16/FP16 en modo mixto, con pesos maestros en FP32 y optimizador AdamW de 8 bits. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generación de texto en inglés orientada a conversación multi-turno.
- Edición de texto (reescritura, corrección), área en la que el autor señala un rendimiento superior al de Spark 3.8 Improved.
- Respuestas de conocimiento factual básico (el autor destaca mayor capacidad de "knowledge" frente a Spark 3.8 Improved).
- Conversación con plantilla de chat propia (`<|system|>`, `<|user|>`, `<|assistant|>`, `<|end|>`).
- Ejecución local en CPU gracias a su MoE dispersa (solo 25M parámetros activos por token).
- Compatible con llama.cpp y Ollama mediante GGUF Q8_0.
- No se documenta soporte de tool calling, function calling, agentes, multi-step reasoning, visión ni audio.

## Casos de uso

- **Asistente conversacional local en escritorio**: puede ejecutarse en Ollama con `ollama create` y el Modelfile incluido, ofreciendo chat en inglés sin conexión y con un peso de 516 MB, apto para equipos sin GPU dedicada.
- **Edición y reescritura de textos cortos**: dado que el autor indica que es más fuerte que Spark 3.8 Improved en tareas de edición, puede emplearse para corregir o reformular mensajes, notas o párrafos breves dentro de una ventana de 1024 tokens.
- **Prototipado y experimentación académica con MoE**: su arquitectura Qwen2-MoE de 12 capas con 88 expertos lo convierte en un banco de pruebas pequeño y entrenado desde cero para estudiar enrutamiento de expertos y eficiencia de cómputo.
- **Generación de respuestas en aplicaciones embebidas**: integrable vía `transformers` (fp32) o llama.cpp en pipelines de generación de respuestas breves y contextuales donde el coste de cómputo debe ser mínimo.
- **Sistemas de chat con contexto acotado**: su ventana de 1024 tokens lo hace adecuado para asistentes de turnos cortos, como bots de ayuda en una aplicación web donde cada consulta es breve.
- **Evaluación comparativa de modelos pequeños**: sirve como referencia dentro de la batería de modelos Convergent (Spark, Fling) para medir progreso en tareas de chat mediante su test interno de 60 prompts.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Benchmark | Métrica | Quasar-Spark5.0-Max |
|---|---|---|
| Convergent chat test (60 prompts x 3 seeds, 111 checks) | Checks passed (of 111) | 39 |
| Convergent chat test | Respuestas sin bucles | 137 de 180 respuestas |

El autor indica que este resultado (39/111) supera a Fling 4.0 (33) pero no a Spark 3.8 Improved (44). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **GGUF Q8_0**: ~516 MB de pesos; cabe holgadamente en RAM de cualquier equipo y en GPU consumer de gama baja.
- **fp32 (safetensors)**: ~1,9 GB de pesos; requiere al menos 2 GB de VRAM o RAM para cargar el modelo completo.
- **GPU recomendadas**: no se especifican; por tamaño, cualquier GPU consumer (RTX 3050, RTX 4090) puede ejecutarlo, y es igualmente viable en CPU.
- **Despliegue**: Ollama (con el Modelfile incluido) y llama.cpp (`llama-cli`) con GGUF; `transformers` con safetensors en fp32.
- **Configuración de muestreo sugerida**: `temperature 0.3`, `top_k 40`, `top_p 0.9`, `repeat_penalty 1.15`, `num_ctx 1024`.
- **Latencia y throughput**: no disponibles. El autor indica únicamente que es "rápido incluso en CPU" gracias a los 25M parámetros activos.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Chat test Convergent | Licencia |
|---|---|---|---|---|---|
| Quasar-Spark5.0-Max | 481,7 M | 25,2 M | 1024 | 39 / 111 | Apache 2.0 |
| Quasar-Fling4.0 | no disponible | no disponible | no disponible | 33 / 111 | no disponible en la ficha |
| Quasar-Spark3.8-Improved | 51 M (denso) | 51 M | no disponible | 44 / 111 | no disponible en la ficha |

Los tres modelos pertenecen a la misma familia Convergent y se comparan bajo el test de chat propio del autor. No hay datos de benchmarks externos ni de terceros comparables en la información disponible.

## Limitaciones y advertencias

- **Solo inglés**: la model card declara únicamente el idioma inglés; no se garantiza calidad en otros idiomas.
- **Contexto muy corto**: 1024 tokens limita conversaciones largas y documentos extensos.
- **Rendimiento conversacional limitado**: 39 de 111 checks en el test propio del autor; 43 de 180 respuestas presentaron bucles, según los datos del propio autor (137 de 180 sin bucles).
- **Menor rendimiento que un denso de 51M en algunas tareas**: el autor reconoce que Spark 3.8 Improved lo supera en problemas de palabras, instrucciones y respuestas cortas.
- **Tamaño de vocabulario reducido** (6.144 tokens), lo que puede penalizar la cobertura léxica en textos especializados.
- **Riesgo de alucinación** propio de un modelo entrenado con 1,34B tokens; no se documentan mitigaciones.
- **Modelo recién publicado**: creado y actualizado el 2026-12-31, con 0 descargas y 0 likes en el momento de la consulta; sin validación externa.
- **Sin datos sobre sesgos** ni evaluaciones de seguridad en la información disponible.
- **Licencia Apache 2.0**: permite uso comercial, pero no se documentan restricciones adicionales ni términos de uso aceptable específicos.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Quasar-Spark5.0-Max
- Página del laboratorio: https://convergent-web.vercel.app/about
- Ejecución local: https://convergent-web.vercel.app/run-locally
- Catálogo de modelos Convergent: https://convergent-web.vercel.app/models
- Modelo comparado Quasar-Fling4.0: https://huggingface.co/Convergent-ch/Quasar-Fling4.0
- Modelo comparado Quasar-Spark3.8-Improved: https://huggingface.co/Convergent-ch/Quasar-Spark3.8-Improved
