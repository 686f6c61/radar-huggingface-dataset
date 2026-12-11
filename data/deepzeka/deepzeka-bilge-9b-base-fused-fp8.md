# DeepZeka/DeepZeka-Bilge-9B-Base-Fused-FP8

## Resumen

DeepZeka-Bilge-9B-Base-Fused-FP8 es una optimización de inferencia en precisión mixta FP8 del modelo Bilge-9B-base, desarrollado originalmente por TÜBİTAK BİLGEM y adaptado por DeepZeka. Se trata de un modelo de lenguaje causal de tipo base (no ajustado a instrucciones) construido sobre la arquitectura Qwen3, con 9.031.693.312 parámetros totales, 36 capas de decodificador, tamaño oculto de 4.096 y un vocabulario de 144.000 tokens. Su propósito es reducir el tamaño del checkpoint y el consumo de memoria durante la inferencia, a la vez que mejora el throughput de decodificación autoregresiva manteniendo una precisión comparable en tareas en turco.

La optimización combina cuantización de pesos FP8 posterior al entrenamiento (formato E4M3FN), cuantización dinámica de activaciones en tiempo de ejecución y fusión de proyecciones (Q, K, V en un único GEMM y gate/up en otro). El checkpoint pasa de 16,82 GiB en BF16 a 9,51 GiB, una reducción del 43,47 %, y el número de GEMM de proyección por capa baja de 7 a 4. El modelo está pensado para completado de texto y evaluación de lenguaje, no como modelo de chat.

Es relevante ahora porque demuestra una ruta práctica de despliegue de un modelo turco de 9B con requisitos de memoria muy inferiores, aprovechando las capacidades FP8 de las GPU Blackwell. No es un lanzamiento oficial de TÜBİTAK BİLGEM, sino un derivado independiente, y su licencia (bilge-community-license) condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal basado en Qwen3 (36 capas, hidden 4.096, MLP 14.336, 32 cabezas de atención / 8 KV, head dim 128) |
| Parametros totales | 9.031.693.312 (7.851.737.088 elementos FP8 + 1.179.956.224 elementos BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 posiciones configuradas |
| Tipos de cuantizacion | FP8 E4M3FN para pesos de proyección; activaciones cuantizadas dinámicamente; embeddings, normalización y LM head en BF16 |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-license (other) |
| Formato de pesos | safetensors (con `custom_code`, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo conserva la topología original de Bilge-9B-base: 36 capas de decodificador, tamaño oculto de 4.096, tamaño intermedio de MLP de 14.336, 32 cabezas de atención y 8 cabezas KV, dimensión de cabeza 128 y vocabulario de 144.000 tokens. La innovación no está en el entrenamiento sino en la optimización de inferencia: los pesos de proyección Q, K, V se concatenan y ejecutan mediante un único GEMM FP8; las proyecciones gate y up se fusionan del mismo modo; la proyección de salida de atención y la down projection se almacenan en FP8. Los embeddings, los pesos de normalización y el LM head permanecen en BF16.

La cuantización usa escala simétrica por tensor basada en el máximo absoluto y el rango representable FP8, con escala mínima de 1e-12; los factores de escala se guardan en FP32 y los grupos fusionados comparten escala de pesos. La multiplicación usa `torch._scaled_mm` con salida BF16 y `use_fast_accum=True`. El número de GEMM de proyección por capa baja de 7 a 4 (de 252 a 144 en todo el modelo, un 42,86 % menos), aunque el autor aclara que es un recuento estructural y no una reducción medida de todos los kernels ni de FLOPs. No se detalla en la información disponible el dataset de entrenamiento original de Bilge-9B-base (número de tokens, composición, RLHF/DPO); esos datos corresponden al modelo base y no se reproducen aquí.

## Capacidades

- Generación de texto y completado de texto en turco (modelo base, no ajustado a instrucciones).
- Razonamiento de lenguaje y evaluación zero-shot en tareas de conocimiento, lectura comprensiva y sentido común en turco.
- No es un modelo de chat: no incluye modo thinking ni plantilla de conversación ajustada.
- Soporte de tool calling / function calling: no disponible (modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingües: limitadas al turco según la model card.
- Visión y audio: no disponibles.
- Capacidad destacable: inferencia FP8 con fusión de proyecciones para mayor throughput de decodificación y menor huella de memoria.

## Casos de uso

- Completado de texto en turco en producción: el modelo puede usarse como motor de autocompletado o generación de borradores en aplicaciones turco-parlantes, con un checkpoint de 9,51 GiB que reduce el coste de memoria frente al BF16.
- Evaluación de modelos de lenguaje en turco: sirve como referencia base para medir precisión en benchmarks como TurkishMMLU, Belebele, INCLUDE o TokSuite, con la ventaja de que el FP8 mantiene métricas comparables al BF16.
- Servicio de inferencia de alto throughput: gracias a la mejora de decodificación del 30,2–54,6 % y la reducción de latencia extremo a extremo del 12,9–34,6 %, es adecuado para endpoints con muchas peticiones concurrentes en GPU Blackwell.
- Investigación en cuantización FP8: el modelo documenta una receta reproducible (escalas por tensor, fusión de proyecciones, `_scaled_mm`) útil para estudiar el impacto de FP8 en modelos de 9B.
- Despliegue con restricciones de VRAM: al reducir el pico de memoria CUDA asignada un 36,4–42,4 %, permite servir el modelo en GPUs con menos memoria que las necesarias para el BF16.
- Generación de embeddings o features de última capa para tareas downstream en turco: al conservar tokenizer, dimensiones y LM head en BF16, puede integrarse en pipelines que aprovechen las representaciones internas del modelo base.
- Prototipado de aplicaciones de NLP turco: como modelo base, es punto de partida para fine-tuning específico (clasificación, extracción, resumen) antes de un ajuste a instrucciones.

## Benchmarks y rendimiento

Rendimiento de optimización medido en NVIDIA GB10 Blackwell:

| Métrica | Resultado observado |
|---|---|
| Tamaño del checkpoint | 16,82 → 9,51 GiB (−43,47 %) |
| GEMM de proyección por capa | 7 → 4 |
| Mejora de throughput de decodificación | 30,2–54,6 % |
| Reducción de latencia extremo a extremo | 12,9–34,6 % |
| Reducción de memoria CUDA pico | 36,4–42,4 % |
| Aumento de TTFT | 29,8–54,6 % |
| Tiempo de carga | 123,53 s → 78,41 s (−36,52 %) |

Calidad en turco (lm_eval 0.4.13, zero-shot, batch 4, `acc,none`):

| Benchmark | Ejemplos | BF16 | FP8 fusionado | Δ (pp) |
|---|---:|---:|---:|---:|
| TurkishMMLU | 900 | 34,78 % | 37,00 % | +2,22 |
| Belebele (turco) | 900 | 71,11 % | 70,33 % | −0,78 |
| INCLUDE (turco) | 548 | 54,20 % | 55,29 % | +1,09 |
| TokSuite (turco) | 621 | 76,65 % | 78,90 % | +2,25 |
| Global PIQA (turco) | 103 | 32,04 % | 31,07 % | −0,97 |

Evaluación emparejada sobre 3.072 ejemplos: ambos correctos 1.637; solo BF16 correcto 122; solo FP8 correcto 154; ambos incorrectos 1.159. El autor advierte que no se establece superioridad ni equivalencia estadística y que algunas semillas difirieron.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,51 GiB para los pesos FP8 más overhead de activaciones, KV cache y runtime; el pico de memoria CUDA asignada se reduce un 36,4–42,4 % frente al BF16.
- GPU recomendadas: NVIDIA Blackwell (GB10, y por extensión B200/RTX 50) para aprovechar FP8 de forma nativa; en GPUs sin soporte FP8 eficiente la ventaja de throughput puede no materializarse.
- Cabe en GPU consumer: sí, en tarjetas con 12–16 GB o más de VRAM (por ejemplo RTX 4090 de 24 GB), siempre que el runtime soporte FP8 y `torch._scaled_mm`.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `custom_code`; compatible con text-generation-inference y endpoints; no se documenta soporte GGUF ni llama.cpp/Ollama en la información disponible.
- Latencia y throughput: mejora de decodificación del 30,2–54,6 % y reducción de latencia del 12,9–34,6 % medidas en GB10; el TTFT aumenta un 29,8–54,6 %, por lo que conviene para cargas con decodificación larga más que para respuestas de un solo token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---:|---|---|---|---|
| DeepZeka-Bilge-9B-Base-Fused-FP8 | 9,03B | 40.960 | Turco | bilge-community-license | safetensors FP8/BF16 |
| BILGEM-AI/Bilge-9B-base (original) | 9,03B | 40.960 | Turco | bilge-community-license | safetensors BF16 |
| Qwen3 de tamaño equivalente (referencia arquitectónica) | ~9B | no disponible | Multilingüe | Apache 2.0 (según familia Qwen) | safetensors |

No se dispone de resultados de benchmarks comparativos con modelos de terceros en la información proporcionada; las cifras de la tabla de calidad son comparaciones internas BF16 frente a FP8 del mismo modelo.

## Limitaciones y advertencias

- Es un modelo base, no ajustado a instrucciones: no debe usarse directamente como asistente conversacional sin fine-tuning.
- Cobertura lingüística limitada al turco; el rendimiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación inherente a modelos de lenguaje base, especialmente en generación libre.
- Los benchmarks de calidad muestran diferencias tanto positivas como negativas y no se repitieron las ejecuciones; no hay garantía de equivalencia estadística entre BF16 y FP8.
- El TTFT empeora entre un 29,8 % y un 54,6 %, lo que penaliza cargas con prompts largos y respuestas cortas.
- La licencia bilge-community-license condiciona el uso comercial; es necesario revisar el enlace de licencia antes de desplegar en producción.
- Requiere `trust_remote_code=True` y código personalizado, lo que añade superficie de riesgo y dependencia de la implementación del autor.
- No es un lanzamiento oficial de TÜBİTAK BİLGEM; el soporte y las garantías dependen de DeepZeka.
- No se documenta soporte para GGUF, llama.cpp u Ollama, lo que limita opciones de despliegue en entornos sin GPU Blackwell.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepZeka/DeepZeka-Bilge-9B-Base-Fused-FP8
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Perfil del autor: https://huggingface.co/DeepZeka
- Licencia Bilge: https://bilge.gov.tr/license
