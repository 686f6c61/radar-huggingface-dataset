# nagisanzeninz/Qwen2.5-1.5B-Instruct-SHq-OPKL-MixedG-3.141bpw

## Resumen

Qwen2.5-1.5B-Instruct-SHq-OPKL-MixedG-3.141bpw es un checkpoint cuantizado a 3,141 bits por peso (bpw) del modelo Qwen2.5-1.5B-Instruct de Alibaba Qwen, publicado por el usuario nagisanzeninz como replicación de su método SHq-OPKL (v0.2.0). El modelo aplica una asignación de bits iso-bpw exacta: gasta 0,015625 bpw adicionales en granularidad de escala g=64 para el 12,5% de capas lineales más sensibles al Hessiano (con K=1, una LUT de 16 bytes) en lugar de un enrutado multi-formato K=4.

La relevancia de este checkpoint es metodológica: demuestra que una cuantización post-entrenamiento de 3 bits guiada por destilación on-policy puede superar a esquemas estándar como llama.cpp IQ3_XXS en tareas matemáticas (GSM8K y MATH-500) sobre el mismo modelo base, manteniendo el formato de pesos en safetensors con representación FP16 plegada ortogonalmente para evaluación directa en vLLM, SGLang y transformers sin plugins adicionales.

El modelo base tiene 1.543.714.304 parámetros, una ventana de contexto de 32.768 tokens (según la especificación de Qwen2.5-1.5B-Instruct) y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | 3-bit (3,141 bpw); SHq-OPKL-MixedG con K=1 y Top-12,5% g=64 |
| Idiomas soportados | no disponibles (heredados de Qwen2.5-1.5B-Instruct: multilingüe) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (representación FP16 plegada ortogonalmente) |
| Tamano del repo | 3,1 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2 con 1.543.714.304 parámetros y ventana de contexto de 32.768 tokens. El checkpoint aquí descrito no reentrena el modelo: aplica una cuantización post-entrenamiento (PTQ) de 3 bits mediante el método SHq-OPKL, que combina cuantización de escala jerárquica (SHq) con destilación on-policy (OPKL) para calibrar la asignación de bits.

La innovación técnica del checkpoint es la ley de asignación iso-bpw: el presupuesto total es de 3,140625 bpw, repartido de forma que las capas lineales más sensibles al Hessiano (el 12,5% superior) reciben granularidad de escala g=64 con una LUT de 16 bytes (K=1), en lugar de un enrutado multi-formato K=4. Los pesos se almacenan como representación FP16 plegada ortogonalmente (W_orig = W_rot · Q), con una pérdida de fidelidad medida de |ΔKL| = 7,15e-6, lo que permite evaluar el modelo en vLLM, SGLang y transformers sin kernels personalizados. El repositorio del método incluye kernels Triton W3A16 y pruebas formales en Lean 4.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento matemático y aritmético: el checkpoint reporta 64,22% en GSM8K y 39,00% en MATH-500 en modo greedy (temp=0).
- Generación de código y tareas de programación (capacidad del modelo base; el checkpoint no reporta benchmarks específicos de código).
- Soporte multilingüe heredado de Qwen2.5-1.5B-Instruct (más de 29 idiomas según la model card original de Qwen).
- Soporte de tool calling / function calling heredado del modelo base.
- Capacidad de razonamiento multi-paso y agentes, limitada por el tamaño de 1,5B parámetros.
- Capacidad de salida en JSON estricto: el autor advierte que la calibración puramente matemática reduce la conformidad JSON al 47,5%, y que la receta Balanced v2 (con alpaca-cleaned) restaura el 100% de cumplimiento (demostrado en Qwen3-1.7B, no en este checkpoint).

## Casos de uso

- Evaluación de métodos de cuantización: el checkpoint sirve como referencia reproducible para comparar SHq-OPKL-MixedG frente a llama.cpp IQ3_XXS, SHq g=16 y UniLUT-3 sobre el mismo modelo base, con resultados publicados en GSM8K y MATH-500.
- Despliegue en entornos con VRAM limitada: al ocupar 3,1 GB en disco y requerir aproximadamente 2-3 GB de VRAM en inferencia, puede ejecutarse en GPUs consumer de gama media (RTX 3060 12 GB, RTX 4060 8 GB) para tareas de generación de texto y razonamiento básico.
- Tutoría matemática y resolución de problemas aritméticos: con 64,22% en GSM8K, es adecuado para asistentes educativos de problemas de primaria y secundaria en entornos con recursos restringidos.
- Prototipado de pipelines de razonamiento con destilación on-policy: investigadores pueden usar el checkpoint para validar recetas de calibración antes de escalar a modelos mayores.
- Servicio de generación de texto en vLLM o SGLang sin plugins: la representación FP16 plegada permite cargar el modelo directamente en estos motores con el pipeline estándar de transformers.
- Clasificación y resumen de documentos cortos en entornos edge: la ventana de 32.768 tokens permite procesar documentos de varias páginas en dispositivos con poca memoria.
- Generación de código asistida en IDE local: el modelo base soporta instrucciones de código y puede integrarse en extensiones tipo Continue o llama.cpp para autocompletado en máquinas sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (greedy, temp=0, 1.319 ejemplos de GSM8K y 500 de MATH-500, sin solapamiento de test):

| Metodo | Linear bpw | C4 KL ↓ | Code KL ↓ | Math KL ↓ | GSM8K ↑ | MATH-500 ↑ | Avg Math ↑ | Loop % ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FP16 Teacher | 16,000 | 0,0000 | 0,0000 | 0,0000 | 71,72% | 48,00% | 59,86% | 3,52% |
| llama.cpp IQ3_XXS (+imatrix) | ~3,06 (3,44) | — | — | — | 41,70% | 15,00% | 28,35% | — |
| SHq g=16 (4-bit PTQ) | 4,000 | 0,0682 | 0,0919 | 0,1180 | 60,88% | 32,00% | 46,44% | 5,55% |
| SHq g=128 + FineWeb S2 (K=1) | 3,125 | 0,0953 | 0,1383 | 0,1766 | 52,62% | 20,00% | 36,31% | 8,41% |
| UniLUT-3 (K=4, FineWeb S2) | 3,141 | 0,0918 | 0,1349 | 0,1702 | 52,77% | 21,60% | 37,19% | 7,86% |
| SHq-OPKL-MixedG (este modelo) | 3,141 | 0,1357 | 0,1148 | 0,1027 | 64,22% | 39,00% | 51,61% | 4,67% |

El checkpoint supera a llama.cpp IQ3_XXS en +23,26 puntos porcentuales de media matemática, a SHq con FineWeb S2 en +15,30 pp y al SHq g=16 de 4 bits en +5,17 pp, con una tasa de bucles del 4,67% frente al 8,41% del esquema FineWeb S2.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en FP16 plegado de 3,141 bpw (el repositorio pesa 3,1 GB), más overhead de activaciones y KV cache para contexto largo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, L4, A10G; en GPUs de datacenter, A100 y H100 con amplio margen para contexto de 32K.
- Cabe en GPU consumer: sí, en cualquier GPU con 6 GB o más de VRAM (RTX 2060 6 GB en adelante).
- Opciones de despliegue: transformers, vLLM, SGLang (sin plugins gracias a la representación FP16 plegada); llama.cpp no es compatible directamente con el formato safetensors de este checkpoint.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor indica que el kernel W3A16 en Triton está disponible en el repositorio del método.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MATH-500 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Este checkpoint (SHq-OPKL-MixedG, 3,141 bpw) | 1,54B | 32.768 | 64,22% | 39,00% | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (FP16) | 1,54B | 32.768 | 71,72% | 48,00% | Apache 2.0 | Hugging Face |
| llama.cpp IQ3_XXS del mismo base | 1,54B | 32.768 | 41,70% | 15,00% | Apache 2.0 | Hugging Face / llama.cpp |
| SHq g=16 (4-bit PTQ) del mismo base | 1,54B | 32.768 | 60,88% | 32,00% | Apache 2.0 | Hugging Face |

La comparativa se limita al mismo modelo base porque el autor no publica comparaciones con otros modelos de 1,5B (Llama 3.2 1B, Gemma 2 2B, Phi-3.5-mini) en la información disponible.

## Limitaciones y advertencias

- El checkpoint es una cuantización de 3 bits: la pérdida de fidelidad frente al FP16 es de |ΔKL| = 7,15e-6 en la representación plegada, pero el rendimiento en GSM8K cae 7,5 puntos porcentuales y en MATH-500 cae 9 puntos frente al profesor FP16.
- La calibración puramente matemática degrada la conformidad con JSON estricto al 47,5%; para aplicaciones que requieran salida estructurada se recomienda aplicar la receta Balanced v2 (con alpaca-cleaned) o usar el modelo FP16.
- Riesgo de alucinación inherente a modelos de 1,5B parámetros, agravado por la cuantización de 3 bits en tareas fuera del dominio matemático.
- La tasa de bucles (loop %) es del 4,67%, superior al 3,52% del profesor FP16.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha: no hay validación comunitaria independiente de los resultados publicados.
- El checkpoint fue creado el 22 de diciembre de 2026 y no se ha actualizado desde entonces; no hay garantía de mantenimiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El método SHq-OPKL es una contribución de un autor individual (nagisanzeninz) sin revisión por pares publicada; las pruebas formales en Lean 4 y el kernel Triton están en el repositorio del método, pero no se ha verificado su reproducibilidad de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/nagisanzeninz/Qwen2.5-1.5B-Instruct-SHq-OPKL-MixedG-3.141bpw
- Repositorio del método SHq-OPKL: https://github.com/nagisanzenin/shq-opkl
- Blog post-mortem de ingeniería: https://nagisanzenin.github.io/shq-opkl/
- DOI Zenodo: https://doi.org/10.5281/zenodo.25540637
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
