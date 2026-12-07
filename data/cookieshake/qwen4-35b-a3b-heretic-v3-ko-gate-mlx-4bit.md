# cookieshake/Qwen4-35B-A3B-Heretic-v3-KO-Gate-mlx-4bit

## Resumen

Qwen4-35B-A3B-Heretic-v3-KO-Gate-mlx-4bit es una conversión a formato MLX de 4 bits del modelo pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate, que a su vez es un fine-tune "Heretic" (abliterated, sin mecanismos de rechazo) del modelo Qwen4-35B-A3B. El autor de la conversión es el usuario cookieshake, y el resultado está pensado para ejecutarse en hardware Apple Silicon mediante la librería MLX.

El modelo parte de una arquitectura MoE (mixture of experts) con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones de parámetros activos por token ("A3B"), aunque el recuento real de parámetros en los pesos safetensors asciende a 55.518.000.128. La conversión cuantiza a 4 bits con group-size 64, reduciendo el repositorio a 31,3 GB.

La relevancia de esta ficha es doble: por un lado documenta una variante sin censura (uncensored/abliterated) orientada a generación de texto en coreano; por otro, ilustra el flujo de conversión MLX para arquitecturas MoE recientes que aún no están registradas en las versiones publicadas de mlx-lm. El modelo se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), tipo `qwen4_moe` / `qwen4_exp` en mlx-lm |
| Parametros totales | 55.518.000.128 (pesos safetensors); denominación comercial 35B-A3B |
| Parametros activos | aproximadamente 3.000 millones (según denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group-size 64 (MLX) |
| Idiomas soportados | coreano (ko) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts con denominación Qwen4-35B-A3B, lo que implica un total nominal de 35.000 millones de parámetros con aproximadamente 3.000 millones activos por token. Sobre esa base, el autor upstream (pbomaster) aplicó una técnica de "abliteration" o "Heretic" que elimina el comportamiento de rechazo del modelo alineado original; la model card confirma explícitamente que el comportamiento de rechazo fue eliminado en el modelo upstream.

La conversión a MLX se realizó con `mlx_lm.convert -q --q-bits 4 --q-group-size 64` usando mlx-lm main (commit 0d4d3d04). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el fine-tune Heretic. La model card únicamente indica que el modelo fue verificado cargándolo en un M1 Max de 64 GB y que la generación en coreano funciona correctamente.

## Capacidades

- Generación de texto en coreano, verificado por el autor en hardware Apple Silicon.
- Modelo sin censura (uncensored/abliterated): no aplica rechazo ante peticiones que el modelo alineado original rechazaría.
- Arquitectura MoE con activación dispersa, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño total.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al coreano según el campo `language` de la model card.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Generación de texto en coreano en local sobre Apple Silicon: el formato MLX 4-bit permite ejecutar un MoE de 35B nominales en un Mac con 64 GB de memoria unificada, útil para prototipado sin GPU dedicada.
- Investigación sobre alineación y abliteration: al ser una variante sin rechazo, sirve para estudiar cómo la eliminación de mecanismos de seguridad afecta a la distribución de respuestas y a la calidad general.
- Evaluación comparativa de cuantizaciones: permite medir la degradación de calidad de un MoE al pasar a 4 bits con group-size 64 frente al modelo en precisión completa.
- Desarrollo de pipelines de inferencia MLX: sirve como caso de prueba para la remapificación de tipos de modelo (`qwen4_moe` a `qwen4_exp`) en versiones de mlx-lm que aún no registran la arquitectura.
- Generación de contenido creativo en coreano sin restricciones de rechazo, en entornos controlados donde el operador asume la responsabilidad del filtrado posterior.
- Benchmarking de throughput en hardware Apple: útil para comparar latencia y velocidad de decodificación de un MoE 4-bit en M1 Max frente a alternativas GGUF en el mismo equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 31,3 GB en 4 bits; se recomienda al menos 32-40 GB de memoria unificada o VRAM para cargar los pesos con margen para el contexto y el estado de activación.
- Verificado por el autor en un Apple M1 Max con 64 GB de memoria unificada.
- GPU dedicadas: no se dispone de datos de ejecución en A100, H100 o RTX 4090; el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: no confirmado; un modelo de 31,3 GB en 4 bits podría caber en GPUs con 24 GB solo con cuantizaciones más agresivas, no disponibles en este repo.
- Despliegue: mlx-lm main (con remapificación de `qwen4_moe` a `qwen4_exp`), no compatible con versiones publicadas de mlx-lm sin ese parche. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| cookieshake/Qwen4-35B-A3B-Heretic-v3-KO-Gate-mlx-4bit | 55,5B (3B activos) | no disponible | MLX 4-bit safetensors | apache-2.0 | Conversión MLX de un fine-tune abliterated en coreano |
| pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate | 35B-A3B | no disponible | safetensors (precisión original) | no disponible | Modelo base upstream, sin cuantizar |
| Qwen4-35B-A3B (original) | 35B-A3B | no disponible | safetensors | no disponible | Modelo alineado de referencia, con rechazo activo |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: no aplica rechazo, por lo que puede generar contenido dañino, ilegal o sesgado sin filtro. El operador debe implementar moderación externa en producción.
- Idiomas: el campo `language` solo declara coreano; el rendimiento en castellano u otros idiomas no está verificado.
- Longitud de contexto: no documentada; no se debe asumir una ventana concreta sin verificar el modelo base.
- Requiere mlx-lm main con remapificación manual del tipo de modelo; las versiones publicadas de mlx-lm no cargan `qwen4_moe` directamente.
- Solo para Apple Silicon: el formato MLX no es portable a CUDA sin reconversión.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de alineación de seguridad traslada toda la responsabilidad legal y ética al desplegador.
- Sin descargas ni likes en el momento de la ficha; modelo sin validación comunitaria.
- Riesgo de alucinación y degradación de calidad por la cuantización a 4 bits: no se han publicado evaluaciones que lo cuantifiquen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cookieshake/Qwen4-35B-A3B-Heretic-v3-KO-Gate-mlx-4bit
- Modelo base upstream: https://huggingface.co/pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
