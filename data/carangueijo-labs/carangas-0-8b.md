# Carangueijo-Labs/Carangas-0.8B

## Resumen

Carangas-0.8B es un modelo de lenguaje de 752 millones de parámetros desarrollado por Carangueijo-Labs, un fine-tune del modelo base Qwen/Qwen3.5-0.8B orientado a portugués de Brasil y, en menor medida, inglés. Su objetivo es ofrecer un modelo ultra-ligero (535 MB en cuantización Q4_K_M) apto para CPU, dispositivos edge y máquinas con recursos limitados, manteniendo un rendimiento competitivo en tareas de conocimiento en portugués y generación de código.

El modelo se entrenó mediante destilación de logits (Per-Bucket Top-64 Logit Distillation) a partir de un modelo profesor denso Qwen/Qwen3.8-27B, sin destilación de modelos cerrados. Según la model card, supera al modelo base Qwen3.5-0.8B en los benchmarks evaluados: ENEM (52,30 % frente a 40,71 %, +11,59 pp), BLUEX (45,07 % frente a 36,33 %, +8,74 pp) y HumanEval pass@1 (37,20 % frente a 32,93 %, +4,27 pp).

Es relevante ahora porque ocupa el nicho de modelos sub-1B con soporte específico para portugués brasileño, licencia Apache-2.0 permisiva y despliegue viable en hardware modesto, un segmento con pocas alternativas bien documentadas y evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 752.393.024 (752M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (535 MB), Q8_0, MLX 8-bit (recomendado para tareas factuales) |
| Idiomas soportados | Portugues (pt-BR) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; GGUF (Q4_K_M, Q8_0); MLX 8-bit |

## Arquitectura y entrenamiento

Carangas-0.8B es un transformer denso de 752M de parámetros derivado de Qwen/Qwen3.5-0.8B (etiqueta de arquitectura `qwen3_5_text` en el Hub). El entrenamiento consistió en una destilación de logits por buckets (Per-Bucket Top-64 Logit Distillation) desde el modelo profesor denso Qwen/Qwen3.8-27B, partiendo de un checkpoint KD-only. Según la model card, se eligió este checkpoint por ablación tras comprobar que aplicar DPO/RPO en un modelo de 0.8B degradaba el conocimiento general.

El corpus de entrenamiento es el Super-Corpus v3, con 44.531 ejemplos curados y balanceados en PT-BR/Cultura Brasileña (41,5 %), Código (34,1 %), Razonamiento/Matemática (16,1 %) y Tool Calling (8,2 %). El modelo se entrenó con `enable_thinking=False`, es decir, respuestas directas sin cadena de razonamiento larga. No se empleó destilación de modelos cerrados: todos los datos y profesores son open-weight con licencia Apache-2.0.

## Capacidades

- Generación de texto en portugués brasileño e inglés.
- Conocimiento y razonamiento en contexto brasileño (evaluado en ENEM y BLUEX).
- Generación de código (evaluado en HumanEval pass@1 con 37,20 %).
- Razonamiento y matemáticas básicas (área más débil del modelo, ~24 % en ENEM según la model card).
- Soporte de tool calling / function calling multi-turno (evaluado en la familia Carangas; la model card detalla la suite de 8 pruebas para el modelo 4B, no específicamente para el 0.8B).
- Capacidades de agente y razonamiento multi-paso limitadas por el tamaño y por el modo `enable_thinking=False`.
- Capacidades multilingües restringidas a portugués e inglés.
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Atención al cliente en portugués brasileño: el modelo puede gestionar conversaciones multi-turno en pt-BR con bajo coste de inferencia, adecuado para despliegue en CPU o servidores modestos donde no se justifica un modelo grande.
- Generación de código en entornos con recursos limitados: con 37,20 % en HumanEval pass@1, puede asistir en autocompletado y snippets en portugués e inglés, integrándose en editores o pipelines ligeros.
- Procesamiento en dispositivos edge: con 535 MB en Q4_K_M, cabe en Raspberry Pi, portátiles antiguos o móviles con MLX, permitiendo inferencia local sin conexión.
- Educación y preparación de exámenes brasileños: su rendimiento en ENEM (52,30 %) y BLUEX (45,07 %) lo hace útil para tutores de refuerzo escolar en portugués, aunque con limitaciones en matemáticas.
- Clasificación y extracción de información estructurada en pt-BR: para tareas de etiquetado, extracción de entidades o resumen en portugués con presupuesto de cómputo muy ajustado.
- Prototipado rápido de agentes con tool calling: permite validar flujos de function calling en portugués antes de escalar a modelos mayores de la familia Carangas (4B o 26B).
- Filtrado y moderación de texto en portugués: con la recomendación de usar Q8_0 o MLX 8-bit para preservar precisión factual en tareas estructuradas.

## Benchmarks y rendimiento

Resultados publicados en la model card (modo `instruct`, `enable_thinking=False`, splits completos, decodificación greedy en HumanEval):

| Modelo | Parametros | ENEM (1.431) | BLUEX (809) | MMLU-Pro (500) | HumanEval pass@1 (164) | Media |
|---|---:|---:|---:|---:|---:|---:|
| Carangas-0.8B | 0,75B denso | 52,30 % | 45,07 % | 25,00 % | 37,20 % (61/164) | 39,89 % |
| Qwen/Qwen3.5-0.8B (base) | 0,75B denso | 40,71 % | 36,33 % | 26,60 % | 32,93 % (54/164) | 34,14 % |
| Polygl0t/Tucano3-0.5B-Instruct | 0,5B denso | 52,34 % | 40,91 % | 15,80 % | 14,02 % (23/164) | 30,77 % |

La model card incluye además referencias de modelos mayores de la misma familia (Carangas-4B, Carangas-26B) y de otros modelos de 4B, pero no se dispone de benchmarks adicionales específicos del 0.8B en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,5 GB en BF16 (tamaño del repo), ~535 MB en Q4_K_M, ~800 MB en Q8_0.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 sin aprovechamiento completo por el tamaño reducido del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp (formato GGUF), Ollama, MLX (Apple Silicon, 8-bit recomendado), vLLM y TGI (soporte estándar para transformers de la familia Qwen).
- Latencia y throughput estimados: no disponibles en la información proporcionada. El tamaño reducido sugiere decenas de tokens por segundo en CPU moderna y cientos en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ENEM | BLUEX | HumanEval | Licencia |
|---|---:|---|---:|---:|---:|---|
| Carangas-0.8B | 752M | No disponible | 52,30 % | 45,07 % | 37,20 % | Apache-2.0 |
| Qwen/Qwen3.5-0.8B (base) | 752M | No disponible | 40,71 % | 36,33 % | 32,93 % | Apache-2.0 |
| Polygl0t/Tucano3-0.5B-Instruct | 500M | No disponible | 52,34 % | 40,91 % | 14,02 % | No disponible |

Carangas-0.8B mejora al base Qwen3.5-0.8B en ENEM, BLUEX y HumanEval, aunque pierde ligeramente en MMLU-Pro (25,00 % frente a 26,60 %). Frente a Tucano3-0.5B, empata en ENEM, supera claramente en BLUEX y HumanEval, pero Tucano3 es de menor tamaño (0,5B), lo que reduce requisitos de hardware.

## Limitaciones y advertencias

- Modo `enable_thinking=False`: el modelo se entrenó para respuestas directas; activar razonamiento largo puede producir bloques de etiquetas think vacíos.
- Matemáticas: es el área más débil (~24 % en ENEM según la model card), al no disponer de cadena de pensamiento larga.
- Cuantización 4-bit: la model card recomienda Q8_0 o MLX 8-bit para tareas factuales o estructuradas; Q4_K_M degrada hechos en modelos sub-1B.
- Contexto: la longitud de contexto no está documentada en la información disponible, lo que limita el diseño de aplicaciones con ventanas largas.
- Idiomas: solo portugués e inglés; no hay soporte declarado para castellano ni otros idiomas.
- Sesgos: no se documentan sesgos específicos; el corpus está fuertemente orientado a cultura brasileña, lo que puede introducir sesgo regional.
- Riesgo de alucinación: inherente a modelos sub-1B, especialmente en tareas factuales sin cuantización de 8 bits.
- Licencia: Apache-2.0 permite uso comercial sin restricciones adicionales, pero el modelo base Qwen3.5-0.8B también debe cumplir su licencia original.
- Tool calling: la evaluación detallada de tool calling multi-turno en la model card corresponde al modelo Carangas-4B, no al 0.8B; el comportamiento del 0.8B en agentes no está verificado con la misma profundidad.

## Enlaces

- Hugging Face: https://huggingface.co/Carangueijo-Labs/Carangas-0.8B
- Documentación de la familia Carangas: https://github.com/Carangueijo-Labs/carangas-docs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
