# Egzakta/Kvark-Sparkle-1.1-27B

## Resumen

Kvark-Sparkle-1.1-27B es un modelo de lenguaje multimodal (image-text-to-text) desarrollado por Egzakta, un ajuste fino del modelo Qwen3.8-27B orientado específicamente a tareas de trabajo documental: búsqueda sobre una base de documentos, respuesta fundamentada en lo encontrado y rechazo explícito cuando la respuesta no está en las fuentes. Con 27.356.728.560 parámetros reales (27,8B en BF16), hereda la arquitectura completa de Qwen3.8-27B sin modificaciones estructurales, incluyendo su encoder de visión de 27 capas y una cabeza MTP (multi-token prediction) para decodificación especulativa.

El modelo se presenta como una evolución de Sparkle 1.0, entrenado con una "regla de parada" (stop rule) que el autor incluye en el repositorio y que debe añadirse al final del system prompt en agentes documentales. Según la model card, esta regla eleva la tasa de rechazo correcto de preguntas sin respuesta en los documentos del 36% (sin regla) al 91,5% (con regla), y mejora la puntuación en GroundedWork de 86,2 a 91,0. Es relevante ahora porque combina un contexto nativo de 262.144 tokens con un consumo de tokens de razonamiento entre un 7% y un 48% inferior al de Qwen3.8-27B en benchmarks públicos, manteniendo una precisión estadísticamente equivalente.

La licencia Apache 2.0 y la disponibilidad de pesos en BF16, FP8 y GGUF (desde IQ4_XS hasta BF16) lo hacen desplegable tanto en entornos de servidor con vLLM como en hardware de consumo mediante llama.cpp. El modelo declara soporte para inglés y serbio, aunque su base Qwen sugiere capacidades multilingües más amplias no documentadas explícitamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.8-27B (48 capas de atención lineal, 16 de atención completa), sin modificar |
| Parámetros totales | 27.356.728.560 (27,8B en BF16) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; evaluado hasta 64k |
| Tipos de cuantización | BF16, FP8, GGUF (BF16 a IQ4_XS) |
| Idiomas soportados | en, sr (declarados); capacidades multilingües adicionales no documentadas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 y FP8), GGUF |

Otros datos técnicos: 64 capas totales (48 de atención lineal, 16 de atención completa), 24 cabezas de query y 4 de key-value en atención completa, dimensión de cabeza 256, hidden size 5.120, vocabulario de 248.320 tokens. KV cache de 64 KiB por token en BF16 y 32 KiB en FP8, almacenada solo en las 16 capas de atención completa. Cabeza MTP de 1 capa para decodificación especulativa. Encoder de visión de 27 capas.

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B sin cambios arquitectónicos: un transformer híbrido que combina 48 capas de atención lineal con 16 capas de atención completa, lo que reduce drásticamente el coste de la KV cache (solo las 16 capas de atención completa la almacenan) y permite manejar contextos de 262.144 tokens con un consumo de memoria contenido. La cabeza MTP de una capa, heredada de Sparkle 1.0, habilita decodificación especulativa para acelerar la inferencia. El encoder de visión de 27 capas procede del modelo base y habilita la pipeline image-text-to-text.

El ajuste fino se orienta a trabajo documental y razonamiento agéntico: la model card menciona entrenamiento con la stop rule integrada en el prompt de sistema, lo que sugiere un proceso de ajuste supervisado y posiblemente RL sobre trayectorias de agente con búsquedas y respuestas finales. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO. La innovación técnica destacable es el modo de razonamiento eficiente: el modelo produce respuestas con una mediana de tokens de razonamiento entre un 7% y un 48% inferior a Qwen3.8-27B según el benchmark (por ejemplo, 4.471 frente a 7.670 en GPQA Diamond, o 8.607 frente a 15.276 en LiveCodeBench).

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think).
- Razonamiento eficiente: mediana de tokens de razonamiento reducida frente a Qwen3.8-27B en GPQA Diamond, AIME 2026, HMMT, LiveCodeBench, IFEval, MMLU-Pro y FRAMES.
- Generación de código: pass@1 de 86,0 en LiveCodeBench (150 problemas más recientes).
- Matemáticas de competición: resultados declarados en AIME 2026 (92,5) y HMMT (88,1).
- Comprensión de imágenes mediante encoder de visión de 27 capas (pipeline image-text-to-text).
- Trabajo documental con búsqueda: capacidad de iterar búsquedas sobre una base documental, responder a partir de lo encontrado y declarar "NOT IN DOCUMENTS" cuando la respuesta no está.
- Cumplimiento de instrucciones estrictas: 91,1 de precisión a nivel de prompt en IFEval.
- Soporte de tool calling y function calling implícito en su uso agéntico (la stop rule se inserta tras las instrucciones de herramientas del agente).
- Capacidades multilingües declaradas para inglés y serbio.
- Razonamiento fundamentado en fuentes (FRAMES: 69,8 con juez LLM).

## Casos de uso

- Atención al cliente sobre base documental: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens, buscar en manuales y políticas internas, y responder citando lo encontrado o declinar cuando la respuesta no figura en los documentos, gracias a la stop rule entrenada.
- QA sobre contratos y documentación legal: con contexto nativo de 262k tokens puede ingerir contratos completos y responder preguntas concretas, rechazando explícitamente las que no están cubiertas, lo que reduce el riesgo de respuestas inventadas en un dominio de alta exigencia.
- Agentes RAG en producción: la combinación de tool calling, búsqueda iterativa y la regla de parada tras tres búsquedas infructuosas permite construir pipelines de retrieval-augmented generation que terminan de forma controlada y declaran ausencia de información en lugar de alucinar.
- Generación y revisión de código en CI/CD: con 86,0 de pass@1 en LiveCodeBench y soporte de tool calling, puede integrarse en pipelines para generar parches, revisar diffs o resolver issues acotados, con un coste de razonamiento inferior al de modelos comparables.
- Procesamiento de documentos escaneados con visión: el encoder de visión de 27 capas permite extraer información de imágenes de documentos, formularios o capturas y combinarla con la búsqueda textual en la misma conversación.
- Asistencia a investigación y análisis de literatura: con FRAMES de 69,8 y contexto largo, puede sintetizar respuestas a partir de múltiples fuentes recuperadas, señalando cuándo la evidencia no alcanza.
- Despliegue en hardware de consumo: las variantes GGUF (desde IQ4_XS, 15,3 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo para prototipado y tareas documentales locales.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Métrica | Kvark-Sparkle-1.1-27B | Qwen3.8-27B (referencia del autor) |
|---|---|---|---|
| GPQA Diamond | accuracy (4 seeds, thinking on, FP8) | 88,3 | 88,8 |
| LiveCodeBench | pass@1 (150 problemas más recientes) | 86,0 | 82,0 |
| IFEval | prompt-level strict accuracy | 91,1 | 90,8 |
| MMLU-Pro | accuracy (subconjunto de 980 ítems) | 84,0 | 83,6 |
| FRAMES | accuracy (juez LLM) | 69,8 | 70,6 |
| AIME 2026 | accuracy | 92,5 | 95,8 |
| HMMT | accuracy | 88,1 | 86,1 |

Tokens de razonamiento medianos (Sparkle 1.1 frente a Qwen3.8-27B): GPQA Diamond 4.471 frente a 7.670; AIME 2026 8.732 frente a 14.822; HMMT 13.540 frente a 21.182; LiveCodeBench 8.607 frente a 15.276; IFEval 646 frente a 695; MMLU-Pro 518 frente a 708; FRAMES 644 frente a 1.228.

En trabajo documental (GroundedWork, métrica del autor): 91,0 con la stop rule frente a 89,5 de Sparkle 1.0 con la misma regla y 86,2 sin ella. Tasa de rechazo correcto de preguntas cuya respuesta no está en los documentos: 91,5% con la regla, 74% en Sparkle 1.0 con la regla y 36% sin regla.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 55,6 GB de pesos, más KV cache de 64 KiB por token; con 64k de contexto esto añade unos 4 GB solo de KV cache en BF16.
- VRAM para FP8: aproximadamente 30,9 GB de pesos, con KV cache de 32 KiB por token (unos 2 GB para 64k de contexto).
- VRAM para GGUF IQ4_XS: aproximadamente 15,3 GB de pesos, apto para GPU de consumo de 16-24 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16 con contexto largo; L40S o A100 40 GB para FP8; RTX 4090 (24 GB) para FP8 con contexto moderado o GGUF en cuantizaciones bajas.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con GGUF IQ4_XS o cuantizaciones similares; en BF16 no cabe en 24 GB.
- Opciones de despliegue: vLLM (variante FP8 publicada específicamente para vLLM), llama.cpp (variantes GGUF), transformers; Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles de forma explícita; la cabeza MTP de una capa habilita decodificación especulativa, que el autor presenta como mecanismo de aceleración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kvark-Sparkle-1.1-27B | 27,8B | 262.144 | Apache 2.0 | HF (BF16, FP8, GGUF) | Especializado en trabajo documental; razonamiento eficiente |
| Qwen3.8-27B | 27,8B (base) | no disponible en esta ficha | no disponible | HF | Base del ajuste; referencia de benchmarks del autor; más tokens de razonamiento |
| Kvark-Sparkle-1.0-27B | 27,8B | no disponible en esta ficha | Apache 2.0 | HF | Versión anterior; 86,2 en GroundedWork sin stop rule, 89,5 con ella |

La comparación con otras alternativas de la misma categoría (modelos de 27B orientados a agentes documentales) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben tomarse como indicativos.
- La stop rule es necesaria para el comportamiento de rechazo documental: sin ella, la tasa de declinación correcta cae del 91,5% al 36%, lo que puede provocar respuestas inventadas en producción.
- El modelo declina responder cuando no encuentra la información; en casos donde la respuesta existe pero la búsqueda falla, puede producir falsos negativos.
- Idiomas declarados limitados a inglés y serbio; el rendimiento en castellano no está documentado y debe evaluarse antes de usarlo en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje, mitigado pero no eliminado por la stop rule y el modo de razonamiento.
- Sesgos conocidos: no documentados en la información disponible.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3.8-27B, de las que el autor no da detalle en la información proporcionada.
- El contexto evaluado es de 64k, muy por debajo de los 262.144 tokens nativos; el rendimiento más allá de 64k no está validado.
- El modelo está entrenado para trabajo documental; su uso como modelo generalista puede no igualar a la base en todas las tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Egzakta/Kvark-Sparkle-1.1-27B
- Variante FP8 para vLLM: https://huggingface.co/Egzakta/Kvark-Sparkle-1.1-27B-FP8
- Variante GGUF para llama.cpp: https://huggingface.co/Egzakta/Kvark-Sparkle-1.1-27B-GGUF
- Modelo base Sparkle 1.0: https://huggingface.co/Egzakta/Kvark-Sparkle-1.0-27B
- Dataset GPQA: https://huggingface.co/datasets/Idavidrein/gpqa
- Dataset LiveCodeBench: https://huggingface.co/datasets/livecodebench/code_generation_lite
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset FRAMES: https://huggingface.co/datasets/google/frames-benchmark
