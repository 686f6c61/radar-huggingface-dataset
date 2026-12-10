# dualstate-ai/qwen3.5-0.8b-ssm-cumulative-xor-phase2-lora

## Resumen

Este repositorio no contiene un modelo de propósito general, sino un adaptador LoRA de investigación publicado por dualstate-ai como artefacto reproducible de un resultado negativo. Se construye sobre el modelo base Qwen/Qwen3.5-0.8B, un transformer híbrido de 0,8 mil millones de parámetros que combina capas de atención completa con capas de espacio de estados (Gated DeltaNet). El adaptador entrena un total de 5.514.240 parámetros (0,728 % del backbone) en las 24 capas del modelo, y se acompaña de un adaptador de referencia solo-atención de 1.081.344 parámetros (0,143 %).

El objetivo del estudio es medir si un adaptador híbrido consciente del estado puede resolver una tarea de paridad acumulativa (XOR de 4 bits) sin cadena de pensamiento y sin atajos de copia literal. El resultado es contundente: ambos adaptadores colapsan cerca del suelo de azar del 9,09 % (1/11), con un 9,65 % para el LoRA solo-atención y un 13,13 % para el híbrido. La relevancia no está en el rendimiento, sino en la documentación de un muro de expresividad: la paridad multi-paso silenciosa queda fuera de AC⁰ y no puede sintetizarse desde cero con 80 pasos de LoRA sin tokens intermedios.

La ficha describe, por tanto, un artefacto de reproducibilidad para investigadores interesados en la interacción entre atención, espacio de estados y capacidad de cómputo aprendida mediante adaptación de bajo rango.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 6 capas de atención completa + 18 capas Gated DeltaNet (SSM), con adaptador LoRA sobre las 24 capas |
| Parámetros totales | 5.514.240 parámetros entrenables en el adaptador híbrido (0,728 % del backbone); 1.081.344 en el adaptador solo-atención (0,143 %) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenamiento con secuencias de hasta 512 tokens; evaluación hasta 4.096 tokens (profundidades 4, 6, 12, 24 y 48) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; la evaluación del modelo base se realiza en bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se distribuye por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-0.8B, un modelo híbrido que intercala 6 capas de atención completa con 18 capas de Gated DeltaNet, un mecanismo de espacio de estados con estado recurrente de dimensión de clave d_k = 128 por cabeza. El estado recurrente del SSM ocupa 18,84 MiB fijos con batch size 1, mientras que la caché KV de las 6 capas de atención crece con la longitud de secuencia (de 2,64 a 54,71 MiB en el barrido de capacidad), con un cruce de memoria en torno a 1.608 tokens.

El entrenamiento usa LoRA con r = 16, lora_alpha = 32, lora_dropout = 0,05 y bias = "none", sobre 360 secuencias cortas de hasta 512 tokens con pools de claves disjuntos entre entrenamiento y evaluación. Se ejecutan 80 pasos de optimizador con AdamW (lr = 1,5e-4, weight_decay = 0,01, grad clip 1,0), batch size 4 y semilla 42, en una AMD Radeon AI Pro R9700 de 32 GiB con ROCm. La evaluación se hace siempre tras merge_and_unload(), lo que elimina la sobrecarga de los hooks LoRA (818,4 ms frente a 810,5 ms a 4.669 tokens).

El diseño experimental incluye dos pruebas controladas sobre 264 casos exactos retenidos por etapa: el experimento A mide XOR acumulativo de 4 bits no verbatim (0 % de fuga literal, máscaras en {1, 2, 4, 8}) y el experimento B barre la capacidad asociativa de K = 32 a 256 claves activas, de 0,25 a 2,00 veces d_k.

## Capacidades

- Generación de texto condicionada por el modelo base Qwen3.5-0.8B, no por el adaptador, que no añade capacidades generativas generales.
- Reproducción controlada de un resultado negativo en tareas de paridad acumulativa (XOR de 4 bits) sin cadena de pensamiento.
- Evaluación de seguimiento de estado verbatim (fase 1) y no verbatim (fase 2) sobre ventanas de 256 a 4.096 tokens.
- Barrido de capacidad asociativa para estudiar el colapso de rango cuando K supera la dimensión de clave d_k = 128.
- Medición de latencia y huella de memoria comparando adaptador fusionado y no fusionado.
- Soporte de tool calling, agentes, visión, audio y modo thinking: no disponible (no documentado en la información proporcionada).

## Casos de uso

- Reproducción de resultados negativos en investigación de adaptación: el adaptador permite replicar el colapso al 9,65 %–13,13 % en XOR acumulativo con el script run_phase2_ablation.py y la semilla 42, sirviendo como línea base para estudios posteriores de expresividad.
- Estudio del muro de expresividad sin cadena de pensamiento: investigadores en teoría de circuitos pueden usar el par de adaptadores (híbrido y solo-atención) para comparar cuánta capacidad de paridad multi-paso se aprende con 80 pasos de LoRA sobre arquitecturas híbridas frente a solo-atención.
- Análisis del compromiso memoria-latencia en modelos híbridos: el artefacto documenta el cruce de memoria KV frente al estado SSM en 1.608 tokens, útil para diseñar políticas de caché en despliegues de contexto largo con Qwen3.5-0.8B.
- Validación de pipelines de fusión de adaptadores: el repositorio demuestra que merge_and_unload() elimina la sobrecarga de hooks LoRA (+4,7 %–7,4 % sin fusionar), un caso práctico para equipos que despliegan adaptadores PEFT en producción.
- Docencia y formación en evaluación rigurosa: el paquete incluye métricas, informe y script, lo que lo convierte en material para enseñar cómo se documenta un resultado negativo con controles de fuga verbatim y suelos de azar.
- Auditoría de estudios de compresión SSM: la fase 2 complementa la fase 1 (seguimiento verbatim con bypass de caché KV del 96,67 %) y permite a otros grupos verificar la hipótesis H2A y planificar la fase 3 propuesta con máscara de ventana deslizante W = 256.

## Benchmarks y rendimiento

| Métrica | Base sin ajustar | LoRA solo-atención (1,08 M) | LoRA híbrido (5,51 M) |
|---|---|---|---|
| XOR acumulativo, global | 6,25 % | 9,65 % | 13,13 % |
| XOR acumulativo, experimento A | 12,50 % | 7,50 % | 11,67 % |
| XOR acumulativo, experimento B | 0,00 % | 11,81 % | 14,58 % |
| Suelo de azar (1/11) | 9,09 % | 9,09 % | 9,09 % |
| Seguimiento verbatim fase 1 (256–4k tokens) | 45,83 % | 96,67 % | 97,50 % |
| Seguimiento verbatim fase 1 (K = 48) | 8,33 % | 95,83 % | 95,83 % |
| Latencia a ~4k tokens | 758,2 ms (referencia) | No disponible | 771,2 ms (fusionado, +1,7 %) |
| Huella de estado (B = 1) | No disponible | No disponible | 18,84 MiB fijos + 2,64–54,71 MiB KV |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,0 GB en el repositorio; el modelo base Qwen3.5-0.8B en bfloat16 requiere aproximadamente 1,6 GB de pesos, más la caché KV y el estado SSM (18,84 MiB fijos más 2,64–54,71 MiB de KV según longitud).
- GPU recomendadas: AMD Radeon AI Pro R9700 (32 GiB, ROCm) es el hardware usado en el estudio; cualquier GPU con al menos 4 GB de VRAM es suficiente para el modelo base en precisión reducida.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y equivalentes con 8 GB o más, dado el tamaño de 0,8 B del backbone.
- Opciones de despliegue: transformers con PEFT (PeftModel.from_pretrained y merge_and_unload), vLLM, llama.cpp u Ollama para el modelo base; el adaptador requiere fusión previa para despliegue sin sobrecarga.
- Latencia y throughput: 758,2 ms de referencia frente a 771,2 ms con adaptador fusionado a ~4k tokens (+1,7 %); sin fusionar, la sobrecarga es del +4,7 %–7,4 % (903,4 frente a 862,6 ms en fase 1).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dualstate-ai/qwen3.5-0.8b-ssm-cumulative-xor-phase2-lora (híbrido) | 5,51 M adaptador sobre 0,8 B | 512 entrenamiento, 4.096 evaluación | 13,13 % en XOR acumulativo | Apache 2.0 | Hugging Face |
| dualstate-ai adaptador solo-atención (incluido en el repo) | 1,08 M adaptador sobre 0,8 B | 512 entrenamiento, 4.096 evaluación | 9,65 % en XOR acumulativo | Apache 2.0 | Hugging Face (subcarpeta adapter_attn) |
| Qwen/Qwen3.5-0.8B sin ajustar | 0,8 B | No disponible | 6,25 % en XOR acumulativo | No disponible | Hugging Face |

No se dispone de comparaciones con otros adaptadores de investigación de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No debe desplegarse esperando una precisión alta en XOR acumulativo: el propio autor advierte que el adaptador colapsa cerca del suelo de azar del 9,09 %.
- El adaptador no añade capacidades generativas generales; hereda las del modelo base Qwen3.5-0.8B y está especializado en una tarea sintética de investigación.
- Entrenado y evaluado únicamente en inglés; no hay evidencia de comportamiento multilingüe.
- El contexto de entrenamiento se limita a 512 tokens, aunque la evaluación se extiende a 4.096; el rendimiento fuera de ese rango no está documentado.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Qwen3.5-0.8B tiene sus propias condiciones, que deben verificarse por separado.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; el artefacto no está pensado para producción.
- Las hipótesis H2B y H2C quedaron falsificadas por un efecto suelo en K = 32, por lo que el barrido de capacidad no aísla el colapso de rango más allá de K = 128.
- El artefacto depende de la reproducibilidad exacta (semilla 42, 80 pasos, hardware ROCm); variaciones en el entorno pueden alterar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/dualstate-ai/qwen3.5-0.8b-ssm-cumulative-xor-phase2-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Espacio de auditoría interactivo de 3 fases: https://huggi (URL truncada en la model card)
- Script de reproducción: run_phase2_ablation.py (incluido en el repositorio)
- Métricas: phase2_ablation_results.json (incluido en el repositorio)
- Informe: phase2_ssm_compression_report.md (incluido en el repositorio)
- Artefacto de fase 1: py-1796576583-3da4d3 (referenciado en la model card)
- Ejecución de fase 2: py-1796578264-bfcf02 (referenciado en la model card)
