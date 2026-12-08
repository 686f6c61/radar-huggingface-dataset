# MubitLabs/Mubit-Qwen3-Coder-Next-WeightEditor-REAP-25pct

## Resumen

Mubit-Qwen3-Coder-Next-WeightEditor-REAP-25pct es una variante compactada del modelo Qwen/Qwen3-Coder-Next, publicada por MubitLabs. Se trata de un modelo de arquitectura MoE (mixture of experts) orientado a generación de código, planificación en JSON estricto y verificación estructurada, obtenido mediante una técnica de edición de pesos y poda de expertos (REAP) que reduce el checkpoint un 25 por ciento, pasando de 512 a 384 expertos por capa en las 48 capas MoE.

El modelo conserva 60.334 millones de parámetros totales y reduce el tamaño del repositorio de 159,35 GB a 120,67 GB en BF16, lo que permite servirlo en FP8 (60,3 GB) en una única GPU H100 de 80 GB. Según la model card, mantiene o mejora ligeramente la precisión del modelo base en tareas de código estructurado (66,2 por ciento de Macro-4 frente a 65,0 por ciento del base) con una decodificación un 5,4 por ciento más rápida.

Es relevante ahora porque demuestra que la poda selectiva de expertos en modelos MoE de código puede reducir requisitos de hardware (de una H200 de 141 GB a una H100 de 80 GB) sin degradar significativamente el rendimiento en tareas de verificación y generación de código, manteniendo licencia Apache 2.0. La información sobre idiomas soportados, tipos de cuantización formales y formato de pesos más allá de safetensors no está detallada en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas MoE, 384 expertos por capa) |
| Parametros totales | 60.334.455.552 (60,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (mencionado en model card); BF16 en pesos originales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (40 shards) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Coder-Next, un transformer con arquitectura MoE de 48 capas y 512 expertos por capa. La variante Mubit aplica una reducción del 25 por ciento de expertos (de 512 a 384 por capa) mediante una técnica de edición de pesos y poda REAP, orientada a preservar las capacidades de código y verificación estructurada mientras se recorta el tamaño del checkpoint. El resultado son 40 shards safetensors que suman 120,67 GB en BF16.

No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card indica que se trata de un checkpoint autónomo sin adaptadores, sin ficheros de modelado personalizados y sin hooks en tiempo de ejecución, y que funciona con `trust_remote_code=False`. La evaluación se realizó en BF16 sobre una NVIDIA B300 SXM6 AC con `use_kernels=False`.

## Capacidades

- Generación de texto y código en el dominio de programación.
- Planificación en JSON estricto (Track 1: 100 por ciento de validez de esquema JSON).
- Generación de auditores adversariales y síntesis de umbrales (Track 2: 95 por ciento de validez de esquema).
- Diagnóstico de bugs y generación de tests unitarios ejecutables en PyTorch (Track 3: 100 por ciento de precisión en diagnóstico de bugs).
- Razonamiento STEM y resolución de problemas tipo MMLU (Track 4: 90 por ciento en MMLU-STEM).
- Generación de código tipo HumanEval (60 por ciento en la muestra evaluada).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque las tareas de planificación JSON y auditoría sugieren uso en pipelines estructurados.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Generación de planes JSON estrictos en pipelines de orquestación: el modelo alcanza un 100 por ciento de validez de esquema en la tarea de planificación JSON, lo que lo hace adecuado para generar pasos de agentes o configuraciones que deben parsearse sin errores.
- Auditoría adversarial automatizada: puede sintetizar umbrales y auditores con un 95 por ciento de validez de esquema, útil para generar casos de prueba que validen sistemas de decisión o políticas.
- Diagnóstico de bugs en código PyTorch: con un 100 por ciento de precisión en la tarea de diagnóstico de bugs y tests ejecutables, se puede integrar en pipelines de CI/CD para detectar y explicar fallos en modelos de deep learning.
- Generación de tests unitarios: el modelo produce tests ejecutables en PyTorch, lo que permite automatizar la cobertura de pruebas en repositorios de investigación.
- Asistente de código en producción: con licencia Apache 2.0 y despliegue en una H100 de 80 GB en FP8, puede servir como backend de autocompletado o revisión de código en entornos con requisitos de coste controlados (1,50 USD por millón de tokens de salida proyectados en vLLM FP8).
- Evaluación de calidad de código y razonamiento STEM: al retener un 90 por ciento en MMLU-STEM, sirve para tareas de verificación que combinan conocimiento científico y programación.
- Despliegue en infraestructura limitada: al caber en una sola H100 de 80 GB en FP8, es adecuado para equipos que no disponen de H200 de 141 GB y necesitan un modelo de código de gran tamaño.

## Benchmarks y rendimiento

Evaluación en BF16 sobre 1x NVIDIA B300 SXM6 AC, `trust_remote_code=False`, `use_kernels=False`, n=80 tareas disjuntas.

| Modelo | Expertos/capa | BF16/FP8 (GB) | T1 JSON | T2 Auditor | T3 Code | T4 STEM+HE | Macro-4 | C4 KL (mean/med) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3-Coder-Next (base completo) | 512 | 159,3 / 79,7 | 60,0% | 55,0% | 65,0% | 80,0% | 65,0% | 0,0000 / 0,0000 |
| Baseline C4 compacto genérico (384 expertos) | 384 | 120,7 / 60,3 | 10,0% | 45,0% | 5,0% | 50,0% | 27,5% | 0,1103 / 0,0222 |
| Baseline de código de dominio único (384 expertos) | 384 | 120,7 / 60,3 | 60,0% | 70,0% | 65,0% | 65,0% | 65,0% | 0,8656 / 0,4601 |
| Mubit-Qwen3-Coder-Next-WeightEditor-REAP-25pct | 384 | 120,7 / 60,3 | 60,0% | 60,0% | 70,0% | 75,0% | 66,2% | 0,5294 / 0,1807 |

Métricas adicionales medidas:
- Media de Tracks 1 a 3: 63,3 por ciento (+3,3 pp sobre el base completo, 60,0 por ciento).
- Validez de esquema JSON en Track 1: 100 por ciento.
- Validez de esquema en Track 2: 95 por ciento (+10,0 pp sobre el base).
- Precisión en diagnóstico de bugs en Track 3: 100 por ciento (+12,5 pp sobre el base).
- MMLU-STEM: 90 por ciento (9/10, igualando al base).
- HumanEval: 60 por ciento (6/10); combinado Track 4: 75 por ciento.
- Throughput de decodificación eager (`batch_size=8`, `use_kernels=False`): 96,9 tok/s (+5,4 por ciento frente a 91,9 tok/s del base).
- Coste proyectado en vLLM FP8: 1,50 USD por millón de tokens de salida en 1x H100 SXM de 80 GB (4,39 USD/hora, multiplicador de batching continuo 12x, ciclo de trabajo del 70 por ciento; coste medido en eager: 12,59 USD por millón).

## Requisitos de hardware

- VRAM estimada para inferencia: 120,7 GB en BF16; 60,3 GB en FP8.
- GPU mínima recomendada: 1x NVIDIA H100 SXM de 80 GB en FP8.
- El modelo base completo requiere 1x NVIDIA H200 de 141 GB en FP8 (79,7 GB), por lo que esta variante reduce el requisito de hardware.
- Cabe en GPU de consumo: no disponible; con 60,3 GB en FP8 no cabe en RTX 4090 (24 GB) sin cuantizaciones adicionales no documentadas.
- Opciones de despliegue: vLLM (`vllm serve ... --quantization fp8`), transformers (`AutoModelForCausalLM`, `trust_remote_code=False`, `dtype=torch.bfloat16`).
- Throughput medido: 96,9 tok/s en decodificación eager con `batch_size=8` y `use_kernels=False`; +5,4 por ciento frente al base (91,9 tok/s).
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Expertos/capa | Contexto | Macro-4 | Licencia | Hardware mínimo FP8 |
|---|---:|---:|---|---:|---|---|
| Mubit-Qwen3-Coder-Next-WeightEditor-REAP-25pct | 60,3B | 384 | no disponible | 66,2% | Apache 2.0 | 1x H100 80 GB |
| Qwen/Qwen3-Coder-Next (base) | 79,7B (según model card) | 512 | no disponible | 65,0% | Apache 2.0 | 1x H200 141 GB |
| Baseline de código de dominio único (384 expertos) | 60,3B | 384 | no disponible | 65,0% | no disponible | 1x H100 80 GB |
| Baseline C4 compacto genérico (384 expertos) | 60,3B | 384 | no disponible | 27,5% | no disponible | 1x H100 80 GB |

## Limitaciones y advertencias

- La poda de expertos introduce divergencia respecto al base: la KL en C4 es 0,5294 de media (0,1807 de mediana), frente a 0,0000 del base completo, lo que indica cierta degradación en la distribución general de texto fuera del dominio de código.
- El rendimiento en HumanEval es del 60 por ciento (6/10) en la muestra evaluada, inferior al 80 por ciento combinado de Track 4 del base; conviene validar en el dominio concreto antes de producción.
- El baseline de código de dominio único obtiene mejor T2 Auditor (70 por ciento frente a 60 por ciento) y mejor KL en C4 (0,8656 de media, pero peor mediana), lo que sugiere que la elección entre variantes depende de la tarea.
- Riesgo de alucinación: no se documenta una evaluación específica de tasas de alucinación; el modelo puede generar código o diagnósticos plausibles pero incorrectos.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; la model card no detalla capacidades multilingües.
- Longitud de contexto: no disponible; no se especifica en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen/Qwen3-Coder-Next.
- El coste proyectado de 1,50 USD por millón de tokens asume batching continuo 12x y ciclo de trabajo del 70 por ciento; el coste medido en eager es de 12,59 USD por millón, por lo que la proyección puede no cumplirse en despliegues con baja concurrencia.
- La evaluación se realizó con n=80 tareas, un tamaño de muestra reducido que limita la significación estadística de las diferencias de 1-2 pp.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen3-Coder-Next-WeightEditor-REAP-25pct
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
