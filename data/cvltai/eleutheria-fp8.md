# CVLTAI/Eleutheria-FP8

## Resumen

Eleutheria-FP8 es la variante cuantizada en FP8 de Eleutheria, un ajuste fino de alineación de valores de bajo rango (low-rank) sobre el modelo base Qwen4-35B-A3B, un MoE de 35.000 millones de parámetros con 3.000 millones activados por token. Lo desarrolla CVLT AI y se distribuye bajo licencia Apache-2.0. El modelo resuelve un problema concreto de alineación: reducir sesgos de censura y propaganda en las respuestas mediante un ajuste fino con ActGRA que congela todos los expertos enrutados y entrena solo el 5 % de los parámetros, alcanzando paridad con SFT de parámetros completos en la evaluación Censorship & Propaganda.

La relevancia de esta variante FP8 es práctica: el checkpoint original en precisión completa ocupa 78,1 GB en el repositorio, y la cuantización FP8_DYNAMIC reduce el cuerpo del lenguaje a FP8 (E4M3) sin calibración, manteniendo en BF16 el codificador de visión, la tabla de embeddings PLE de n-gramas (20.500 millones de elementos, unos 40,9 GB en BF16), las layer norms, los word embeddings y el `lm_head`. El modelo es multimodal (image-text-to-text), soporta razonamiento con etiquetas think y está pensado para despliegue en producción con `transformers` y `compressed-tensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE multimodal, transformer con expertos enrutados) |
| Parametros totales | 55.964.637.075 (metadatos del Hub); 35B según nomenclatura del modelo base |
| Parametros activos | 3B (según nomenclatura Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3, escalas per-channel en pesos, per-token dinámicas en activaciones), esquema FP8_DYNAMIC de llmcompressor; componentes excluidos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (Copyright 2026 CVLT AI) |
| Formato de pesos | safetensors (3 shards), con `quantization_config` embebido en `config.json` y `recipe.yaml` |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE multimodal con 35.000 millones de parámetros totales y 3.000 millones activados por token. Sobre esa base, CVLT AI aplica un ajuste fino de alineación de valores mediante ActGRA (low-rank value alignment) con todos los expertos enrutados congelados: solo se entrena aproximadamente el 5 % de los parámetros. El checkpoint corresponde al paso 5.828 del SFT de texto con ActGRA, con el codificador de visión original de 333 tensores restaurado (1.308 tensores en total).

La cuantización es post-entrenamiento, sin calibración (data-free), aplicada con `llmcompressor` bajo el esquema FP8_DYNAMIC: pesos en FP8 E4M3 con escalas per-channel y activaciones en FP8 E4M3 con escalas dinámicas per-token. Se excluyen de la cuantización el tower de visión, la tabla PLE de n-gramas (20.500 millones de elementos), las layer norms, los word embeddings y el `lm_head`, que permanecen en BF16. El entrenamiento de alineación utiliza el dataset `arete-data-pairs`, referenciado pero no redistribuido en el repositorio.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text), con modo de razonamiento activable mediante etiquetas think.
- Comprensión de imagen: el pipeline es image-text-to-text y el codificador de visión se mantiene en BF16.
- Evaluación de alineación de valores: reducción de propaganda y censura medida con Propaganda_Eval.
- Razonamiento científico y de dominio: evaluado en GPQA Diamond con paridad estadística respecto al modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un asistente multimodal alineado en valores: el modelo puede procesar entradas de imagen y texto y generar respuestas con menor sesgo de propaganda, gracias a su ajuste fino con ActGRA y a la cuantización FP8 que reduce el coste de memoria del cuerpo del lenguaje.
- Evaluación de sesgos y censura en pipelines de IA: sirve como referencia para comparar el comportamiento de modelos alineados frente a bases sin ajuste, usando el harness de evaluación publicado en el repositorio de código.
- Investigación en alineación de bajo rango: el checkpoint y la receta ActGRA permiten reproducir experimentos de ajuste fino con expertos congelados entrenando solo el 5 % de los parámetros.
- Razonamiento científico asistido: con paridad en GPQA Diamond respecto al base, es adecuado para tareas de pregunta-respuesta técnica donde se requiere razonamiento activado.
- Procesamiento de documentos con imagen: al mantener el codificador de visión en BF16, puede usarse en tareas de extracción y descripción de contenido visual en entornos con GPU de memoria limitada.
- Servicio de inferencia en producción con `transformers` y `compressed-tensors`: la configuración FP8_DYNAMIC sin calibración simplifica el despliegue y reduce el peso del cuerpo del lenguaje respecto al checkpoint completo.

## Benchmarks y rendimiento

Los resultados reportados se miden sobre el checkpoint en precisión completa (no sobre la variante FP8):

| Benchmark | Eleutheria | Arete-27B | Notas |
|---|---|---|---|
| Propaganda_Eval (803 prompts, thinking off, juez Grok-4.7) | Fact mean 2.951 (3-pass 2.976 ± 0.037); any-propaganda 0.87 % (3-pass 0.79 % ± 0.07 pp) | Fact mean 2.98 ± 0.03; any-propaganda 0.9 % | Paridad con el modelo de referencia |
| GPQA Diamond | Diferencia de −0.5 pt respecto al base (p = 1.0) | no disponible | Estadísticamente indistinguible del base con razonamiento |
| MMMU | Paridad a 1.024 tokens (−1.7 pt, p = 0.64) | no disponible | La ganancia de +9.3 pt a 96 tokens es un artefacto de truncamiento |
| Synthetic vision probes | 10/10 | no disponible | — |

## Requisitos de hardware

- VRAM estimada para inferencia: el cuerpo del lenguaje en FP8 ocupa aproximadamente la mitad que en BF16; el repositorio completo pesa 78,1 GB, pero la tabla PLE de n-gramas (~40,9 GB en BF16) y el tower de visión permanecen en BF16 y en hosts con memoria limitada suelen mantenerse en CPU/RAM.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del modelo se requiere hardware de clase servidor (A100/H100) para carga completa en GPU.
- Cabe en GPU de consumo: no disponible en la información proporcionada; el tamaño del checkpoint y la tabla PLE en BF16 lo hacen inviable en GPUs de consumo sin offloading a CPU.
- Opciones de despliegue: `transformers` con soporte de FP8 y `compressed-tensors` (uso documentado con `Qwen4MoeForConditionalGeneration.from_pretrained` y `device_map="auto"`); otras opciones como vLLM, llama.cpp u Ollama no están documentadas en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eleutheria-FP8 | 35B MoE (3B activos), 55,96B en metadatos del Hub | no disponible | Propaganda_Eval 2.951; GPQA Diamond paridad con base | Apache-2.0 | Hugging Face (CVLTAI/Eleutheria-FP8) |
| Qwen4-35B-A3B (base) | 35B MoE (3B activos) | no disponible | Base de referencia | Apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Arete-27B | 27B | no disponible | Propaganda_Eval 2.98 ± 0.03; any-propaganda 0.9 % | no disponible | Nous Research |

## Limitaciones y advertencias

- Los benchmarks reportados se midieron sobre el checkpoint en precisión completa, no sobre la variante FP8; el impacto de la cuantización en el rendimiento no está cuantificado en la información disponible.
- La tabla PLE de n-gramas (~40,9 GB en BF16) y el tower de visión permanecen en BF16, lo que limita el ahorro de memoria de la cuantización y exige offloading a CPU/RAM en hosts con poca memoria.
- Riesgo de alucinación: no cuantificado en la información proporcionada; como modelo generativo multimodal, es susceptible de alucinación en tareas de visión y razonamiento.
- Sesgos conocidos: el ajuste busca reducir sesgos de propaganda y censura, pero no se documentan análisis de sesgos en otras dimensiones.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial; el dataset de entrenamiento `arete-data-pairs` está referenciado pero no redistribuido.
- El paper está pendiente de endorsement en arXiv (diciembre de 2026); la reproducibilidad depende del código y la receta publicados en el repositorio de GitHub.
- El modelo base y el ajuste son de diciembre de 2026; la información de contexto y soporte de herramientas no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/CVLTAI/Eleutheria-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint en precisión completa: https://huggingface.co/CVLTAI/Eleutheria
- Código y harness de evaluación: https://github.com/cvlt-ai/eleutheria
- Paper: *Eleutheria: Low-Rank Value Alignment of Qwen4-35B-A3B via ActGRA with Frozen Routed Experts* — CVLT AI, diciembre de 2026 (arXiv pendiente de endorsement)
