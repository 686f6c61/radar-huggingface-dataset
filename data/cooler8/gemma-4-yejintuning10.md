# cooler8/Gemma-4-yejintuning10

## Resumen

Gemma-4-yejintuning10 es un modelo de lenguaje de solo texto derivado de la familia Gemma 4 de Google, publicado por el usuario cooler8 en Hugging Face. Se trata de un ajuste fino orientado a razonamiento y lengua coreana, construido mediante una combinación de mezcla selectiva de capas (layer-selective merge) y cuantización FP8 sobre varios modelos base de la misma familia (VIDraft/JGOS-31B-Think, FINAL-Bench/JGOS-31B-Citizen-R, ActionPower/ActionPower-ELLI-v3 y google/gemma-4-31B-it). El resultado es un modelo de 29.954.167.100 parámetros exactos, justo por debajo del umbral de 30.000 millones, con 60 capas transformer y un `intermediate_size` de 20.736.

El modelo elimina por completo la torre de visión del Gemma 4 original, quedando como un `Gemma4ForCausalLM` puro de texto (`model_type = "gemma4_text"`). Su propuesta principal es un modo de razonamiento nativo (etiquetas think, activado por defecto) combinado con una estrategia de protección de capas inferiores que preserva la representación coreana original mientras mantiene el razonamiento en las capas superiores. Según la model card, alcanza el mejor resultado histórico de la serie en su suite de evaluación de 8 ejes (eval8), con un `kai7_strict` de 0.7080.

Es relevante ahora porque demuestra que una cuantización FP8_DYNAMIC puede igualar el rendimiento de BF16 en cadenas de razonamiento de miles de tokens, reduciendo el peso a 31,38 GB y acelerando la inferencia 1,42 veces, lo que facilita su despliegue en infraestructura más modesta. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (`model_type = "gemma4_text"`), transformer denso de solo texto, 60 capas |
| Parametros totales | 29.954.167.100 (29,9542B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura `max_model_len=16384` |
| Tipos de cuantizacion | FP8_DYNAMIC (compressed-tensors), pesos BF16 (1,41B) + F8_E4M3 (28,54B) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (7 shards, 31,4 GB de repo) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 60 capas con `intermediate_size = 20736` (81 x 256), derivado de la arquitectura Gemma 4 en su variante de texto puro tras eliminar la torre de visión. La construcción no parte de un entrenamiento desde cero, sino de una mezcla selectiva de capas y un injerto quirúrgico de capas MLP: las capas 34 a 59 incorporan un 40% de Citizen-R en la parte MLP (`mlp_a40`), mientras que las capas inferiores 0 a 24 se protegen con una rampa coseno (`L0–24 x 0.15 -> L36–59 x 1.00`) que preserva aproximadamente el 85% de la representación coreana pura de JGOS en las capas bajas y mantiene el dominio del razonamiento en las capas altas.

La cuantización emplea `compressed-tensors` en modo FP8_DYNAMIC con 410 capas lineales en FP8 y un error relativo del 1,1214% en la calibración Multi-Ridge Cholesky-Wanda sobre `calib_256_balanced`. La model card declara cero contaminación verificada con 0 coincidencias sobre un índice de 13-gramas de 1.170.030 entradas que cubre 14 benchmarks coreanos e ingleses. No se detalla el volumen de tokens de entrenamiento ni si hubo RLHF o DPO; esa información no está disponible.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento con modo thinking nativo (etiquetas think), activado por defecto mediante `enable_thinking=True` en la plantilla de chat canónica de Gemma 4.
- Razonamiento matemático y resolución de problemas (evaluado en Ko-MuSR y Hard-STEM-500).
- Comprensión lingüística coreana avanzada (sintaxis, morfología, semántica) evaluada en KoBALT-700.
- Conocimiento factual y de dominio coreano (KMMLU-Pro, CLIcK, Com2-Ko).
- Seguimiento de instrucciones con formato estricto (IFEval-Ko, Multi-Marker-600).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible de forma explícita; el modo thinking permite cadenas de razonamiento largas.
- Capacidades de visión o audio: no disponibles (torre de visión eliminada).

## Casos de uso

- Asistencia lingüística en coreano: el modelo puede analizar estructuras sintácticas y argumentales en coreano gracias a sus resultados en KoBALT-700 (0,6929) y su protección de capas inferiores orientada a preservar la representación coreana.
- Tutoría y resolución de problemas matemáticos en coreano: adecuado para explicar paso a paso ejercicios de matemáticas y STEM, apoyándose en el modo thinking y en los resultados de Ko-MuSR (0,8213) y Hard-STEM-500 (0,8100).
- Generación de contenido con formato estricto: útil para producir respuestas que deben cumplir plantillas o marcadores concretos, dado su rendimiento en IFEval-Ko (0,9191 en mean4) y Multi-Marker-600 (0,8550).
- Evaluación de conocimiento de dominio coreano: puede emplearse como base para sistemas de preguntas y respuestas sobre derecho, historia o cultura coreanas, respaldado por KMMLU-Pro (0,7682) y CLIcK (0,9479).
- Despliegue en producción con recursos limitados: la cuantización FP8_DYNAMIC reduce el peso a 31,38 GB y acelera la inferencia 1,42 veces frente a BF16 sin pérdida medible de calidad, lo que permite servir el modelo en una sola GPU de 40-48 GB.
- Razonamiento multi-turno con cadenas largas: con `max_tokens=8192` y baja tasa de truncamiento (0,58% en IFEval-Ko), es adecuado para asistentes que necesitan razonamientos extensos antes de responder.
- Investigación en mezcla de modelos: sirve como caso de estudio reproducible de layer-selective merge y cuantización FP8 para quienes investigan técnicas de composición de modelos.

## Benchmarks y rendimiento

Resultados de la suite eval8 (8.209 ítems, `enable_thinking=True`, `max_tokens=8192`, `temp=0.0`), comparando v8 (nothink), v9 y v10:

| Benchmark | v8 (nothink) | v9 | v10 |
|---|---|---|---|
| KMMLU-Pro (2.822) | 0,7066 | 0,7644 | 0,7682 |
| CLIcK (1.995) | 0,9830 | 0,9378 | 0,9479 |
| Ko-MuSR (750) | 0,7653 | 0,8613 | 0,8213 |
| Com2-Ko (500) | 0,7800 | 0,7440 | 0,7640 |
| KoBALT-700 | 0,6571 | 0,6486 | 0,6929 |
| IFEval-Ko (ps / m4) | 0,8392 / 0,8657 | 0,9006 / 0,9177 | 0,8977 / 0,9191 |
| Hard-STEM-500 | 0,7920 | 0,8240 | 0,8100 |
| Multi-Marker-600 | 0,8200 | 0,8467 | 0,8550 |
| defense3_sum | 2,4696 | 2,4462 | 2,4801 |
| kai7_strict / kai7_mean4 | 0,6844 / 0,6882 | 0,7035 / 0,7059 | 0,7080 / 0,7111 |

Escalado por longitud de contexto (4 benchmarks, max_tokens 2048 -> 4096 -> 8192):

| Config | KP | CL | MU | CO | mean4 |
|---|---|---|---|---|---|
| cap2048 | 0,7172 | 0,9223 | 0,7747 | 0,7360 | 0,7875 |
| cap4096 | 0,7473 | 0,9353 | 0,8160 | 0,7600 | 0,8146 |
| cap8192 | 0,7682 | 0,9479 | 0,8213 | 0,7640 | 0,8254 |

Comparativa de precisión (1.770 ítems emparejados): FP8_DYNAMIC (31,38 GB, 1,42x más rápido) frente a BF16 (59,9 GB), con `bf16_gain = -0,0020`, KoBALT-175 0,6686 en ambos y IFEval 0,8947 en ambos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 31,4 GB para los pesos FP8_DYNAMIC; el ejemplo de la model card usa `gpu_memory_utilization=0.90` con `max_model_len=16384`, por lo que conviene reservar 40-48 GB en total para KV cache y overhead.
- GPU recomendadas: A100 80 GB, H100, L40S 48 GB, RTX A6000 48 GB. Una RTX 4090 de 24 GB no es suficiente para los pesos completos en FP8.
- Cabe en GPU de consumo: no con la cuantización FP8 publicada; requeriría cuantizaciones adicionales (GGUF/INT4) no disponibles en el repo.
- Opciones de despliegue: vLLM (documentado en la model card, con `Gemma4ForCausalLM` de texto puro). Otras opciones como llama.cpp, Ollama o TGI no están documentadas para este modelo.
- Latencia y throughput: la model card reporta una aceleración de 1,42x de FP8 frente a BF16; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| cooler8/Gemma-4-yejintuning10 | 29,95B | no disponible (ejemplo a 16.384) | Apache-2.0 | FP8, solo texto, coreano/inglés |
| google/gemma-4-31B-it | ~31B | no disponible | Gemma (terminos propios) | Modelo base oficial, multimodal |
| ActionPower/ActionPower-ELLI-v3 | no disponible | no disponible | no disponible | Profesor BF16 de referencia (KoBALT-700 0,6614) |
| VIDraft/JGOS-31B-Think | ~31B | no disponible | no disponible | Base de razonamiento coreano |

No se dispone de datos de benchmarks de los modelos comparables más allá de los citados en la model card (KoBALT-700 de ELLI-v3: 0,6614).

## Limitaciones y advertencias

- Modelo de solo texto: la torre de visión fue eliminada, por lo que no admite entradas de imagen.
- Idiomas limitados a coreano e inglés; el rendimiento en otros idiomas no está evaluado.
- Riesgo de alucinación inherente a los modelos generativos; la model card no reporta tasas de factualidad fuera de benchmarks.
- Sesgos conocidos: no documentados en la información proporcionada.
- Truncamiento en razonamientos largos: 16,00% en KoBALT-700 con `max_tokens=8192`, lo que indica que algunas cadenas de pensamiento se cortan.
- Dependencia de la plantilla de chat canónica de Gemma 4 y de `enable_thinking`; un uso incorrecto de la plantilla puede degradar resultados.
- El modelo es un ajuste comunitario sobre modelos base de terceros; conviene verificar los términos de las licencias de los modelos base (Gemma) además de la Apache-2.0 declarada.
- No hay soporte documentado de tool calling ni de agentes, lo que limita su uso en pipelines que requieran function calling.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cooler8/Gemma-4-yejintuning10
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Modelo base: https://huggingface.co/VIDraft/JGOS-31B-Think
- Modelo base: https://huggingface.co/FINAL-Bench/JGOS-31B-Citizen-R
- Modelo base: https://huggingface.co/ActionPower/ActionPower-ELLI-v3
