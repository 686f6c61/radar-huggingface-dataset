# barozp/Qwen3.8-27B-Opus-Distill

## Resumen
Qwen3.8-27B-Opus-Distill es un ajuste fino del modelo base Qwen/Qwen3.8-27B, desarrollado por el usuario barozp y publicado en Hugging Face bajo licencia Apache 2.0. El modelo aplica destilación de razonamiento sobre 14.250 trazas de Claude Opus mediante LoRA con rango 64, fusionada posteriormente en los pesos base, y se distribuye en safetensors BF16 con un checkpoint de 55,6 GB. Su pipeline declarado es image-text-to-text, lo que indica que conserva la torre de visión del modelo original, aunque esta no fue entrenada durante el ajuste.

La propuesta del autor es mejorar el razonamiento sin degradar el conocimiento general: según la model card, en el mismo protocolo de lm-evaluation-harness el modelo gana +0,042 en ARC-Challenge y +0,263 en GPQA-Diamond respecto al base, mientras MMLU (−0,001) y la perplejidad de wikitext (−0,09) se mantienen prácticamente iguales. Es una versión v1, superada por una v2 que corrige un bucle de razonamiento detectado en esta entrega.

El interés práctico reside en que permite evaluar destilación de trazas de razonamiento sobre un transformer híbrido de 27B con atención completa parcial y capas Gated DeltaNet, sin tocar la torre de visión ni la cabeza MTP. No obstante, la revisión posterior recogida en la tarjeta de v2 señala que el 83% de las filas de entrenamiento provienen de datasets TraceInversion con trazas reconstruidas, lo que condiciona la interpretación de las ganancias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 16 capas de atención completa y 64 capas totales; incluye proyecciones Gated DeltaNet, torre de visión y cabeza MTP (multi-token prediction) |
| Parametros totales | 27B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usó MAX_SEQ=4096 |
| Tipos de cuantizacion | BF16 en este repositorio; GGUF disponible en repositorio hermano (niveles no especificados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.8-27B, un transformer híbrido en el que solo 16 capas emplean atención completa mientras el resto recurre a proyecciones Gated DeltaNet, y que incorpora una torre de visión y una cabeza MTP para decodificación especulativa. El ajuste se realizó con LoRA de r=64, alpha=64 y dropout=0,05, fusionada después en los pesos base. Los objetivos LoRA fueron q/k/v/o_proj en las 16 capas de atención completa y gate/up/down_proj en las 64 capas; las proyecciones Gated DeltaNet no se entrenaron. La torre de visión y la cabeza MTP quedaron byte a byte idénticas al checkpoint base, por lo que la aceptación de borradores MTP tras el ajuste no fue medida.

El entrenamiento consistió en 1 época (891 pasos), learning rate 1e-4 con schedule coseno y 3% de warmup, batch efectivo 16 (micro-batch 1 × acumulación 16), MAX_SEQ=4096 y bf16, con una duración aproximada de 5 h 52 min en una A100 80GB. La pérdida final de validación fue 0,4647. Los datos provienen de barozp/opus-reasoning-distill-train (14.250 filas) con 750 filas de validación reservadas, compuestas por trazas de Claude Opus 4.6/4.7 de varios datasets públicos y trazas manuales. Una revisión posterior indica que el 83% de las filas proceden de datasets TraceInversion con trazas reconstruidas en lugar de originales, lo que es relevante para valorar la fidelidad de la destilación. No se documenta RLHF ni DPO.

## Capacidades
- Generación de texto y razonamiento multi-paso, con modo thinking activado por defecto como en el modelo base.
- Entrada de imágenes: conserva la torre de visión del base, aunque no fue entrenada ni evaluada tras el ajuste.
- Razonamiento científico y de conocimiento general, con mejora declarada en ARC-Challenge y GPQA-Diamond.
- Decodificación especulativa mediante cabeza MTP heredada del base (no medida tras el ajuste).
- Soporte de tool calling y function calling: no documentado explícitamente en la model card; heredado potencialmente del base, sin verificación.
- Capacidades multilingües: no disponibles.
- Integración con transformers mediante AutoModelForImageTextToText y AutoModelForCausalLM (esta última sin cargar la torre de visión).

## Casos de uso
- Evaluación de destilación de razonamiento: sirve como referencia para medir cuánto se gana en GPQA-Diamond y ARC-Challenge al destilar trazas de Opus sobre un base de 27B, usando el mismo harness y ajustes que el autor documenta.
- Investigación sobre bucles de razonamiento: al ser la v1 con el bug conocido bajo restricciones de formato apiladas, es útil para reproducir y estudiar el fallo antes de migrar a v2.
- Experimentos de visión sin reentrenamiento: al conservar la torre de visión intacta, permite probar pipelines image-text-to-text con la garantía de que el encoder visual es idéntico al del base.
- Benchmarking de decodificación especulativa: la cabeza MTP intacta permite comparar la aceptación de borradores antes y después del ajuste de lenguaje, un experimento que el autor dejó sin medir.
- Prototipado de asistentes técnicos con contexto medio: con MAX_SEQ de entrenamiento de 4096 tokens, encaja en tareas de razonamiento acotado como resolución de problemas de opción múltiple o análisis de documentos cortos.
- Base para futuros ajustes: al estar fusionado en BF16 y con licencia Apache 2.0, puede reutilizarse como punto de partida para nuevos LoRA o para generar cuantizaciones GGUF propias.

## Benchmarks y rendimiento
Resultados declarados por el autor con lm-evaluation-harness, 0-shot, loglikelihood, chat template desactivado y --limit 500 por tarea. Los valores absolutos no son comparables con otros harnesses; la columna delta es la comparación relevante.

| Tarea | Métrica | Base | v1 | Delta |
|---|---|---:|---:|---:|
| wikitext | perplejidad de palabra (menor es mejor) | 8,434 | 8,344 | −0,09 |
| mmlu | acc | 0,849 | 0,849 | −0,001 |
| hellaswag | acc_norm | 0,742 | 0,740 | −0,002 |
| arc_challenge | acc_norm | 0,588 | 0,630 | +0,042 |
| gpqa_diamond | acc_norm | 0,232 | 0,495 | +0,263 |

El autor advierte que GPQA-Diamond se midió con thinking desactivado y por loglikelihood, por lo que el base puntúa cerca del azar (25%) y los valores no deben compararse con los publicados por Qwen. En ARC-Challenge, con 500 muestras, deltas de ±0,01 en HellaSwag y ARC están dentro del ruido.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: en torno a 55,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda GPU de 80 GB para margen cómodo.
- GPU recomendadas: A100 80GB o H100 80GB para BF16 sin cuantizar; el entrenamiento se realizó en una única A100 80GB.
- GPU de consumo: no cabe en BF16 en tarjetas de 24 GB; para RTX 4090 o similares es necesario recurrir al repositorio GGUF con cuantización.
- Opciones de despliegue: transformers verificado por el autor a través de lm-evaluation-harness; llama.cpp únicamente mediante el repositorio GGUF hermano; vLLM y SGLang no fueron probados.
- Latencia y throughput: no disponibles; el autor no registró versiones de backend ni configuraciones de servido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| barozp/Qwen3.8-27B-Opus-Distill (v1) | 27B | no disponible | GPQA-Diamond 0,495; ARC-Challenge 0,630 (loglikelihood, thinking off) | Apache 2.0 | Hugging Face, safetensors BF16 y GGUF |
| barozp/Qwen3.8-27B-Opus-Distill-v2 | 27B | no disponible | no disponible en esta ficha; corrige el bucle de razonamiento de v1 | Apache 2.0 | Hugging Face (recomendado por el autor) |
| rico03/Qwen3.8-27B-Claude-Opus-Reasoning-Distilled | 27B | no disponible | no comparado en el protocolo del autor | no disponible | Hugging Face |
| timteh673/Qwen3.8-27B-Opus-Reasoning-Control-BF16 | 27B | no disponible | no comparado en el protocolo del autor | no disponible | Hugging Face |

## Limitaciones y advertencias
- Bucle de razonamiento conocido: al combinar "no prose" con una segunda restricción de formato de salida (por ejemplo "no markdown"), el modelo entra en un bucle; corregido en v2, que el propio autor recomienda.
- Calidad de los datos de destilación: el 83% de las filas provienen de datasets TraceInversion con trazas reconstruidas, no originales, lo que puede limitar la fidelidad del razonamiento aprendido.
- Evaluación limitada: todas las métricas usan loglikelihood con thinking desactivado y 500 muestras por tarea; no hay evaluación con thinking activo ni en tareas generativas.
- Visión y MTP sin verificar: la torre de visión y la cabeza MTP son idénticas al base, pero no se midió el rendimiento de entrada de imagen ni la aceptación de borradores tras el ajuste.
- Cobertura de runtimes incompleta: vLLM y SGLang no fueron probados; no hay datos de latencia ni throughput en producción.
- Idiomas no documentados: la model card no especifica cobertura lingüística, por lo que no puede asumirse un rendimiento multilingüe concreto.
- Riesgo de alucinación: no evaluado por el autor; aplican los riesgos habituales de un modelo destilado sobre trazas sintéticas o reconstruidas.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia de los datos de entrenamiento (trazas de Claude Opus) puede plantear dudas sobre los términos de los proveedores originales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill
- Versión v2 recomendada: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2
- Repositorio GGUF de v1: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/barozp/opus-reasoning-distill-train
- Dataset de validación: https://huggingface.co/datasets/barozp/opus-reasoning-distill-validation
- Discusión sobre el bucle de razonamiento: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill/discussions/1
- Alternativa de la comunidad: https://huggingface.co/rico03/Qwen3.8-27B-Claude-Opus-Reasoning-Distilled
- Alternativa de la comunidad: https://huggingface.co/timteh673/Qwen3.8-27B-Opus-Reasoning-Control-BF16
