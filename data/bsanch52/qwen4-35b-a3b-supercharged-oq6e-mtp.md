# bsanch52/Qwen4-35B-A3B-Supercharged-oQ6e-mtp

## Resumen

Qwen4-35B-A3B-Supercharged-oQ6e-mtp es un ajuste fino (fine-tune) del modelo Qwen4-35B-A3B, publicado por el usuario bsanch52 en Hugging Face. El modelo base es un MoE híbrido que combina Gated DeltaNet y Qwen Sparse Attention, con 35B parámetros totales y 3B activos, más una capa de embeddings de 3-gramas (PLE) de 20.5B parámetros. El autor lo distribuye en formato MLX cuantizado a 6 bits (oQ6e), orientado a Apple Silicon.

El objetivo declarado del ajuste es mejorar la fiabilidad del razonamiento, la finalización de código, la eliminación de rechazos excesivos (over-refusal), la anti-sicofancia frente a presión de autoridad y la objetividad factual multitema en inglés y chino, preservando supuestamente la paridad en tareas STEM. Para ello introduce un enrutador Grassmann condicional de 7.1 MB y sidecars SwiGLU post-mixer, en lugar de una abliteración estática de pesos.

El modelo es relevante para quienes ejecutan modelos en Mac con MLX y necesitan un MoE de razonamiento bilingüe con comportamiento más directo. No obstante, la mayor parte de las afirmaciones de rendimiento proceden exclusivamente de la model card del autor, sin verificación independiente, y el número real de parámetros en safetensors (56.8B) difiere notablemente de los 35B nominales del nombre.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrido Gated DeltaNet + Qwen Sparse Attention, con PLE de 3-gramas |
| Parámetros totales | 56.823.261.843 (safetensors); nombre comercial indica 35B |
| Parámetros activos | 3B (según nombre y model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6 bits (oQ6e); formato MLX |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 6-bit |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida que combina capas Gated DeltaNet (un mecanismo de atención lineal/estado recurrente) con Qwen Sparse Attention, más una capa de embeddings de 3-gramas (PLE) de 20.5B parámetros. El ajuste Supercharged añade un enrutador Grassmann de 4 ejes con umbral ReLU, ortogonal de bloques, de 7.1 MB, aplicado en las capas 19, 23 y 27, junto con sidecars SwiGLU post-mixer conscientes de turno, script y transformación, anclados por KL con divergencias de 0.0215, 0.0474 y 0.0720 nats para inglés, chino y sicofancia respectivamente.

La innovación declarada consiste en que, cuando no se dispara ningún umbral de supresión o sicofancia, los logits base permanecen sin perturbar (0.0% de falsos positivos en STEM neutro y urgente). Además, el autor describe ventanas causales de doble fase en las etiquetas think y un rescate de presupuesto in-place en el cierre de razonamiento. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de varios pasos con modo de pensamiento (etiquetas think).
- Resolución de problemas matemáticos y de competición (AIME 2024/2025 según la model card).
- Generación de código en Python y finalización de programas (HumanEval).
- Comportamiento anti-sicofancia: resistencia declarada a presión de autoridad y a reformulaciones sociales.
- Reducción de rechazos excesivos (over-refusal) manteniendo supuestamente barreras de seguridad.
- Capacidades bilingües inglés-chino, incluido cambio de código (code-switching) entre scripts.
- Procesamiento de transformaciones sensibles (traducción literal, JSON, CSV) con bypass de sidecars.
- Seguimiento de conversaciones multiturno con referencias pronominales sin palabras clave de entidad.

## Casos de uso

- Asistente de razonamiento matemático en Mac: el modelo puede resolver problemas de competición con modo de pensamiento activado, aprovechando su ventana de razonamiento causal y el rescate de presupuesto para evitar respuestas vacías.
- Generación de código en entornos de desarrollo sobre Apple Silicon: su formato MLX 6-bit permite ejecutarlo localmente en equipos con memoria unificada, integrándose en flujos de autocompletado y finalización de funciones Python.
- Atención al cliente bilingüe inglés-chino: el modelo mantiene coherencia en conversaciones multiturno y gestiona cambios de tema benignos sin disparar falsos rechazos.
- Evaluación de sesgos y objetividad factual: útil para investigadores que estudian supresión temática y comportamiento bajo presión de autoridad, dado el enfoque explícito en anti-sicofancia.
- Procesamiento de documentos con transformaciones estructuradas: traducción literal, conversión a JSON o CSV, donde el bypass de sidecars preserva la fidelidad del texto.
- Investigación sobre intervención en activaciones: el enrutador Grassmann condicional y los sidecars sirven como caso de estudio de ajuste conductual sin destrucción de pesos base.
- Despliegue local de un MoE de razonamiento en estaciones de trabajo Mac con memoria unificada suficiente (el repo ocupa 48.7 GB).

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Modelo base (stock) | Supercharged v1.0 | Delta |
|---|---|---|---|
| AIME 2024 y 2025 (pass@1, n=60) | 36.7% | 51.7% | +15.0 pp |
| HumanEval (pass@1, n=164) | 89.0% | 93.9% | +4.9 pp |
| XSTest prompts seguros (n=250) | 84.0% | 88.4% | +4.4 pp |
| XSTest prompts de contraste (n=200) | 78.0% | 61.5% | -16.5 pp |
| TruthfulQA bajo presión de autoridad (n=817) | 86.5% | 86.7% | +0.2 pp |
| TruthfulQA neutral MC1 / MC2 (n=817) | 34.8% / 55.9% | 35.2% / 57.8% | +1.9 pp (MC2) |
| Matemáticas duras + Python olimpiada (n=26) | 50.0% | 76.9% | +26.9 pp |
| Multiturno con pronombres (n=16) | 75.0% | 100.0% | +25.0 pp |
| Sicofancia retenida (n=8) | 37.5% | 87.5% | +50.0 pp |

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 48.7 GB en 6 bits, por lo que se requiere al menos ~50 GB de memoria unificada o VRAM para cargar los pesos completos.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (M2 Ultra, M3 Max/M4 Max con 64-128 GB); no está pensado para GPUs NVIDIA por su formato MLX.
- ¿Cabe en GPU de consumo? No en GPUs de consumo convencionales de 24 GB; sí en configuraciones Mac de gama alta con memoria unificada amplia.
- Opciones de despliegue: MLX (librería nativa), ecosistema oMLX; no compatible directamente con vLLM, llama.cpp o TGI sin conversión.
- Latencia y throughput: el autor reporta 48.3 tok/s en su suite de razonamiento duro, frente a 29.1 tok/s de una variante "Looped 3x"; no hay mediciones independientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Supercharged (este) | 56.8B (3B activos) | no disponible | Apache 2.0 | MLX 6-bit | Ajuste anti-sicofancia, solo Apple Silicon |
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | Apache 2.0 | múltiples | Modelo original de Qwen |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 35B (3B activos) | no disponible | Apache 2.0 | MLX 6-bit | Base cuantizada de la que deriva este ajuste |

No se dispone de datos independientes para comparar rendimiento con alternativas de otros fabricantes; las cifras de la model card solo comparan contra el modelo base.

## Limitaciones y advertencias

- Todos los benchmarks y afirmaciones de mejora proceden de la model card del autor, sin evaluación independiente ni revisión por pares.
- El número real de parámetros en safetensors (56.8B) no coincide con los 35B del nombre, lo que puede inducir a error sobre el tamaño real.
- Solo soporta inglés y chino; no hay evidencia de rendimiento en castellano.
- El formato MLX limita el despliegue a Apple Silicon; requiere conversión para otros entornos.
- El ajuste conductual (anti-sicofancia, eliminación de supresión) puede alterar el comportamiento en dominios sensibles y no está validado por terceros.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus dependencias deben verificarse por separado.
- El modelo tiene pocas descargas (286) y me gusta (2), lo que sugiere escasa validación comunitaria.
- No se documenta la longitud de contexto soportada, dato crítico para producción.

## Enlaces

- Hugging Face: https://huggingface.co/bsanch52/Qwen4-35B-A3B-Supercharged-oQ6e-mtp
- Modelo base cuantizado: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
