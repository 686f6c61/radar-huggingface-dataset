# AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit

## Resumen

Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit es un checkpoint experimental de generación de texto en japonés, derivado mediante ajuste fino con aprendizaje por refuerzo online continuo del modelo base Qwen/Qwen4-35B-A3B. Lo desarrolla AnyuLabs y se distribuye en formato MLX cuantizado a 3 bits con el esquema propietario AnyuLabs-KLC (Kullback-Leibler Calibration), pensado para ejecutarse en Apple Silicon mediante la librería mlx-lm.

El modelo parte de una arquitectura MoE (Mixture of Experts) con 35B parámetros de núcleo y una capa adicional de embeddings por capa (PLE, Per-Layer Embeddings) de unos 20B parámetros, lo que da un total en BF16 de aproximadamente 106 GiB. El paquete MLX-3bit integra la PLE en los shards de pesos (25,85 GiB en total) y recomienda 48 GB o más de memoria unificada para inferencia.

Es relevante ahora porque documenta un proceso de post-entrenamiento en japonés con 3.273 pasos y 52.368 trayectorias on-policy, con métricas internas de reducción de contaminación no japonesa (-84,1% en el índice de mezcla de caracteres) y mejora en retención de estado multi-turno. No obstante, el repositorio está marcado como archivado y el modelo se ofrece únicamente como material experimental y de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con capa PLE (Per-Layer Embeddings); base Qwen4-35B-A3B |
| Parametros totales | 35B de núcleo + ~20B de PLE (BF16 ~106 GiB en total) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 3-bit (AnyuLabs-KLC, ~3,99 bpw efectivos) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards MLX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base Qwen/Qwen4-35B-A3B, que combina 35B parámetros de núcleo con una capa PLE de aproximadamente 20B parámetros. Sobre esa base, AnyuLabs aplicó un proceso de aprendizaje por refuerzo online continuo dentro de su pipeline interno AnyuSDK, acumulando 3.273 pasos y 52.368 trayectorias on-policy hasta el snapshot final canary-20261213. El checkpoint se cuantizó posteriormente a MLX 3-bit mediante el esquema KLC, que preserva la precisión de rutas de inferencia críticas frente a la cuantización uniforme de bajo bit.

La model card documenta métricas de validación internas del bucle de RL (no de leaderboards públicos): en el tramo final de 200 pasos se alcanzó un 98,1% de aprobación en verificación de código, matemáticas y formato (+3,5 puntos frente al tramo inicial), un 95,0% de retención de estado multi-turno (+4,5 puntos) y un 100,0% de cumplimiento de criterios de seguridad objetivos. El índice de mezcla de caracteres no japoneses bajó de 67,4 a 13,6 (-79,8%) y a 10,7 (-84,1%) en el tramo final de 100 pasos. El paquete es solo de texto: no incluye codificador visual.

## Capacidades

- Generación de texto en japonés con énfasis en conversación multi-turno.
- Razonamiento y matemáticas, con verificación interna de código, matemáticas y formato.
- Generación y asistencia de código.
- Soporte de tool calling / function calling (etiqueta tool-use).
- Capacidades conversacionales y de agentes con retención de estado multi-turno (95,0% en la validación interna).
- Cumplimiento de criterios de seguridad objetivos (100,0% en el tramo final).
- No incluye visión ni audio; es un paquete de texto únicamente.

## Casos de uso

- Atención al cliente en japonés: el modelo gestiona conversaciones multi-turno con una retención de estado del 95,0% en la validación interna, adecuado para chats de soporte con historial largo.
- Asistente de código en japonés: soporta tool calling y generación de código, integrable en pipelines de desarrollo para autocompletado o revisión asistida.
- Automatización de agentes multi-paso: la combinación de tool-use y razonamiento multi-turno permite orquestar tareas encadenadas con llamadas a funciones.
- Evaluación de modelos en Apple Silicon: al ser un paquete MLX 3-bit de 25,85 GiB, sirve para probar inferencia local en Mac con 48 GB o más de memoria unificada.
- Investigación en post-entrenamiento con RL: el repositorio documenta trayectorias y métricas de validación, útil como referencia reproducible para experimentos de RL online.
- Generación de contenido en japonés con control de mezcla lingüística: el índice de contaminación no japonesa reducido (-84,1%) lo hace adecuado para tareas donde se exige pureza de idioma.
- Prototipado de asistentes conversacionales: el formato MLX y mlx-lm permiten iterar rápidamente en entornos de desarrollo con Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo incluye métricas internas del bucle de RL y de una suite de validación japonesa fija, comparadas con la hermana GGUF IQ3_S:

| Checkpoint | Trayectorias acumuladas | Tasa de respuesta limpia en 16 turnos | Tasa de respuesta limpia en consulta única | Mezcla de pensamiento en inglés (casos) | Caracteres corruptos / colapso (casos) |
|---|---:|---:|---:|---:|---:|
| Base Qwen4-35B-A3B (Q8_0) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Canary-JA (KLC-Ultra IQ3_S) | 52.368 | No disponible | No disponible | No disponible | No disponible |

Los valores concretos de la tabla de la model card aparecen truncados en la información proporcionada; no se reproducen cifras no disponibles.

## Requisitos de hardware

- VRAM/memoria unificada: 48 GB o más de memoria unificada recomendada; 36 GB solo para contexto corto o medio; 32 GB no recomendado (el límite de Metal Wired Memory de ~21-24 GiB se supera solo con los pesos).
- GPU recomendadas: Apple Silicon con Metal (MLX); no está pensado para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada de 48 GB o superior; en 32 GB se recomienda la variante GGUF IQ2_XS.
- Opciones de despliegue: mlx-lm (librería nativa del paquete); no se indica soporte para vLLM, llama.cpp o TGI en esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit | 35B núcleo + ~20B PLE | No disponible | Métricas internas RL (ver arriba) | Apache 2.0 | Hugging Face (archivado) |
| Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF | 35B núcleo + ~20B PLE | No disponible | No disponible | Apache 2.0 | Hugging Face (archivado) |
| Qwen4-35B-A3B-AnyuLabsEdition1.0 (BF16) | 35B núcleo + ~20B PLE | No disponible | No disponible | Apache 2.0 | Hugging Face (mainline) |
| Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit | 35B núcleo + ~20B PLE | No disponible | No disponible | Apache 2.0 | Hugging Face (mainline) |

## Limitaciones y advertencias

- Repositorio archivado: no se añadirán nuevos snapshots ni mantenimiento; solo se conserva por reproducibilidad e histórico.
- Checkpoint experimental AS IS: sin garantías de idoneidad, exactitud ni comerciabilidad; no apto para producción, medicina, derecho, finanzas ni sistemas automáticos sin supervisión humana.
- Solo japonés: el modelo está ajustado para ja; no se garantiza rendimiento en otros idiomas.
- Solo texto: no incluye codificador visual; para imagen hay que usar la variante GGUF con mmproj o la BF16.
- Riesgo de alucinación y de código defectuoso o inseguro, explícitamente advertido por el autor.
- Requisitos de memoria altos: 32 GB de memoria unificada no es viable; 36 GB solo con contexto corto o medio.
- La cuantización 3-bit puede degradar la calidad frente a BF16, aunque KLC mitiga la pérdida en rutas críticas.
- El autor no ofrece benchmarks públicos estándar; las métricas son internas y no comparables con leaderboards externos.

## Enlaces

- Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Mainline BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Mainline MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit
- Canary-JA-GGUF (archivado): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF
- Canary-KO-MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-MLX-3bit
- Perfil de AnyuLabs: https://huggingface.co/AnyuLabs
