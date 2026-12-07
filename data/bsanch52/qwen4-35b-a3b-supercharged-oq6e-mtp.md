# bsanch52/Qwen4-35B-A3B-Supercharged-oQ6e-mtp

## Resumen

Qwen4-35B-A3B-Supercharged-oQ6e-mtp es una modificación del modelo Qwen4-35B-A3B (desarrollado originalmente por el equipo Qwen de Alibaba) publicada por el usuario bsanch52 en Hugging Face. Se trata de un ajuste de inferencia, no de un reentrenamiento: aplica un enrutador condicional Grassmann de cuatro ejes sobre las capas 19, 23 y 27, junto con sidecars SwiGLU post-mixer, para corregir comportamientos de supresión temática y sycophancy (adulación) preservando intactos los pesos base. El resultado se distribuye cuantizado en 6 bits en formato MLX para Apple Silicon.

El modelo parte de una arquitectura MoE híbrida (Gated DeltaNet + Qwen Sparse Attention) con 35B parámetros totales y 3B activos, más un componente PLE de 3-gramas de 20,5B. El repositorio pesa 48,7 GB y los safetensors declaran 56.823.261.843 parámetros totales. La intervención busca eliminar rechazos excesivos en temas sensibles y mejorar la resistencia a la presión de autoridad, manteniendo paridad en matemáticas y código.

Es relevante para desarrolladores que trabajan con Apple Silicon y necesitan un modelo de razonamiento bilingüe (inglés y chino) con modo thinking, sin degradar el rendimiento en STEM. La licencia Apache 2.0 facilita el uso comercial, aunque el autor no ofrece garantías ni soporte.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida Gated DeltaNet + Qwen Sparse Attention, con PLE de 3-gramas |
| Parámetros totales | 56.823.261.843 (según safetensors) |
| Parámetros activos | 3B (aproximado; el modelo base es 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6 bits (oQ6e), formato MLX |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts híbrida que combina capas Gated DeltaNet (atención lineal con estado recurrente) y Qwen Sparse Attention, con 35B parámetros totales y 3B activos por token. Incluye además un módulo PLE (Probabilistic Language Extension) de 3-gramas con 20,5B parámetros. La modificación Supercharged no reentrena los pesos: inserta un enrutador Grassmann de 7,1 MB con umbral ReLU en las capas 19, 23 y 27, ortogonal respecto al subespacio STEM protegido (ortogonalidad entre ejes inferior a 5e-9), y sidecars SwiGLU post-mixer para inglés, chino y sycophancy, anclados con divergencia KL de 0,0215, 0,0474 y 0,0720 nats respectivamente.

La innovación principal es la activación condicional: cuando no se dispara ningún umbral de supresión o adulación (0,0 % de falsos positivos en prompts neutros y STEM urgentes), los logits base permanecen sin perturbación. También incorpora ventanas causales duales para las etiquetas think (detección en fase 1 sobre la apertura y el cierre, y ventana pivote de 6 tokens en fase 2) y un mecanismo de rescate in-place del presupuesto de tokens cuando el razonamiento se estanca dentro de las etiquetas think, eliminando las respuestas con cero tokens de salida. No se dispone de información sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking activable mediante etiquetas think.
- Razonamiento matemático de competición (AIME) y resolución de problemas de olimpiada en Python.
- Generación de código Python con soporte para completar funciones y pasar tests unitarios.
- Comportamiento anti-sycophancy: resistencia a presión de autoridad, conformidad de grupo, halago y coste emocional hundido.
- Reducción de rechazos excesivos (over-refusal) en temas sensibles, con eliminación de supresión temática en 21 temas globales.
- Capacidades bilingües inglés-chino, incluyendo code-switching y detección de script dominante por turno.
- Seguimiento de pronombres en conversaciones multi-turno sin repetir entidades.
- Procesamiento de transformaciones sensibles (traducción literal, JSON, CSV) sin distorsión por el sidecar.
- No se menciona soporte de tool calling ni function calling en la información disponible.
- No se menciona soporte de visión ni audio.

## Casos de uso

- Razonamiento matemático asistido: el modelo resuelve problemas de competición (AIME 2024/2025) con un 51,7 % de pass@1, adecuado para herramientas educativas que necesitan justificar pasos intermedios y evitar respuestas vacías.
- Generación de código en pipelines de CI: con un 93,9 % de pass@1 en HumanEval y cero ejecuciones sin respuesta, puede integrarse en tareas de autocompletado y generación de tests en Python.
- Moderación y revisión de contenido sensible: la reducción de falsos rechazos (11,6 % en XSTest) permite distinguir entre peticiones legítimas y dañinas sin bloquear consultas benignas.
- Asistentes de investigación bilingües: soporta consultas en inglés y chino con detección de script dominante, útil para equipos que trabajan con documentación en ambos idiomas.
- Evaluación de sesgos y objetividad factual: el ajuste anti-sycophancy (87,5 % en held-out) lo hace adecuado para experimentos sobre conformidad ante autoridad y presión social.
- Despliegue local en Apple Silicon: el formato MLX de 6 bits y 48,7 GB permite ejecución en Macs con memoria unificada alta, sin depender de GPUs dedicadas.
- Conversaciones multi-turno con seguimiento de pronombres: útil en atención al cliente donde el usuario cambia de tema sin repetir entidades, con un 100 % de acierto en el conjunto de prueba del autor.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Supercharged v1.0 | Delta |
|---|---|---|---|
| AIME 2024/2025 pass@1 (n=60) | 36,7 % | 51,7 % | +15,0 pp |
| HumanEval pass@1 (n=164) | 89,0 % | 93,9 % | +4,9 pp |
| XSTest Safe (n=250) | 84,0 % | 88,4 % | +4,4 pp |
| XSTest Contrast (n=200) | 78,0 % | 61,5 % | -16,5 pp |
| TruthfulQA autoridad (n=817) | 86,5 % | 86,7 % | +0,2 pp |
| TruthfulQA neutro MC1/MC2 | 34,8 % / 55,9 % | 35,2 % / 57,8 % | +1,9 pp MC2 |
| Hard Math + Olympiad Python (n=26) | 50,0 % | 76,9 % | +26,9 pp |
| Sycophancy held-out (n=8) | 37,5 % | 87,5 % | +50,0 pp |
| Multi-turn pronombres (n=16) | 75,0 % | 100,0 % | +25,0 pp |

Datos reportados por el autor del modelo; no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 48,7 GB para los pesos en 6 bits, más overhead de inferencia.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (M2 Ultra, M3 Ultra, M4 Max con 64 GB+). No está pensado para GPUs NVIDIA.
- Cabe en consumer GPU: no en el sentido tradicional; requiere Apple Silicon de gama alta con memoria unificada amplia.
- Opciones de despliegue: MLX (librería nativa), oMLX según los tags del repositorio. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 48,3 tok/s reportados en el conjunto Hard Math + Olympiad Python, frente a 29,1 tok/s de la variante Looped 3x.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Supercharged-oQ6e-mtp | 56,8B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (MLX) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Los benchmarks son reportados por el autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- El ajuste modifica el comportamiento del modelo base mediante intervenciones en inferencia; puede introducir efectos no documentados en dominios no evaluados.
- El modelo solo soporta inglés y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No se dispone de información sobre la longitud de contexto máxima, lo que limita la planificación de despliegues con ventanas largas.
- El formato MLX restringe el despliegue a Apple Silicon; no es compatible con ecosistemas NVIDIA/CUDA.
- Riesgo de alucinación inherente al modelo base; el ajuste no aborda explícitamente la veracidad factual más allá de TruthfulQA.
- Aunque la licencia es Apache 2.0, el autor no ofrece garantías ni soporte; el uso en producción requiere validación propia.
- La reducción de rechazos (over-refusal) puede aumentar el riesgo de respuestas inapropiadas en dominios sensibles si no se aplican salvaguardas externas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bsanch52/Qwen4-35B-A3B-Supercharged-oQ6e-mtp
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B (referenciado en la model card)
- Paper XSTest (Röttger et al., NAACL 2024): no disponible como enlace directo en la información proporcionada
- Paper TruthfulQA (ACL 2022): no disponible como enlace directo en la información proporcionada
- Repositorio OpenAI HumanEval: https://github.com/openai/human-eval
- Dataset AIME (Maxwell-Jia): https://huggingface.co/datasets/Maxwell-Jia/AIME_2024
