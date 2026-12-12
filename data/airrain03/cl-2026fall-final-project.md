# AirRain03/CL-2026Fall-Final-Project

## Resumen

CL-2026Fall-Final-Project es un conjunto de dos checkpoints de modelos de lenguaje en chino de 91,7 millones de parámetros (91.686.016 exactos), entrenados desde cero sobre 5.000 millones de tokens como proyecto final del curso de Lingüística Computacional del otoño de 2026. Lo publica el usuario AirRain03 en Hugging Face, con el código, las configuraciones y los resultados de evaluación alojados en el repositorio de GitHub de wuyuhang05. Ambos checkpoints comparten arquitectura, número de parámetros y semilla de entrenamiento (seed=42); la única diferencia es el mecanismo de atención.

El primer checkpoint es una línea base con atención causal completa en las 12 capas. El segundo sustituye la atención de todas las capas por sliding window attention con ventana de 256 tokens (SWA-256). El objetivo declarado es medir el impacto de la atención local con ventana fija frente a la atención global completa, manteniendo constante todo lo demás. Se trata, por tanto, de un artefacto de investigación académica y no de un modelo orientado a producción.

La relevancia es metodológica: ofrece un par controlado de modelos pequeños con logs de entrenamiento, tokenizador congelado y una batería de evaluación estricta en FP32 (con TF32 desactivado) sobre FineWeb2, Wikipedia, CLUE, FewCLUE y ZhoBLiMP. El tokenizador es un SentencePiece de 24.000 tokens congelado. El repositorio ocupa 0,7 GB e incluye únicamente los pesos finales, sin estados del optimizador ni checkpoints intermedios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (12 capas); línea base con atención causal completa, variante con sliding window attention W=256 en todas las capas |
| Parametros totales | 91.686.016 (91,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la variante SWA-256 limita la ventana de atención a 256 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors, presumiblemente FP32/FP16; no se documentan cuantizaciones GGUF, GPTQ ni AWQ) |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible |
| Formato de pesos | safetensors (model.safetensors), más config y tokenizador SentencePiece de 24k envuelto para Hugging Face |

## Arquitectura y entrenamiento

Ambos modelos son transformers decoder-only de 12 capas con 91.686.016 parámetros y un tokenizador SentencePiece de 24.000 tokens congelado. La línea base emplea atención causal completa en las 12 capas; la variante reemplaza la atención de todas las capas por sliding window attention con ventana de 256 tokens. El entrenamiento se realizó sobre 5.000 millones de tokens en ambos casos, con la misma semilla (seed=42), lo que permite una comparación controlada del efecto de la ventana de atención.

No se documentan en la información disponible detalles sobre la composición exacta del corpus de preentrenamiento, el uso de RLHF/DPO, la estrategia de decodificación especulativa ni innovaciones adicionales más allá del propio diseño experimental SWA. Los logs de entrenamiento (train_log.jsonl, run_metadata.json, stdout.log) están publicados en el repositorio, pero su contenido no se ha proporcionado. La evaluación se declara ejecutada en FP32 estricto con TF32 desactivado.

## Capacidades

- Generación de texto en chino: modelo causal de lenguaje entrenado sobre 5.000 millones de tokens en zh.
- Modelado de lenguaje y evaluación de perplejidad/BPB sobre corpus chinos (FineWeb2, Wikipedia en chino).
- Evaluación de comprensión lingüística mediante CLUE, FewCLUE y ZhoBLiMP.
- Razonamiento de corto alcance: por su tamaño (91,7 M) y su ventana de atención limitada en la variante SWA-256, no está diseñado para tareas de razonamiento multi-paso.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Soporte de agentes: no disponible; no se documenta.
- Capacidades multilingües: limitadas al chino según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre mecanismos de atención: comparar línea base de atención completa frente a SWA-256 con el mismo número de parámetros, tokens y semilla permite aislar el efecto de la ventana de atención en tareas de modelado de lenguaje; es el uso principal declarado del artefacto.
- Reproducción de experimentos académicos: los logs, configs y el tokenizador congelado permiten replicar el preentrenamiento y las evaluaciones descritas en el repositorio de GitHub.
- Evaluación de modelos pequeños en chino: servir como punto de referencia (baseline) de 91,7 M de parámetros en benchmarks como CLUE, FewCLUE y ZhoBLiMP para comparar con modelos de tamaño similar.
- Estudio de eficiencia de atención local: la variante SWA-256 es adecuada para medir el coste en calidad (BPB y accuracy) de restringir la atención a 256 tokens, útil para decisiones de diseño en modelos mayores.
- Docencia y formación: proyecto final de curso con pipeline completo (tokenizador, preentrenamiento, evaluación) reutilizable como material didáctico en lingüística computacional.
- Generación de texto en chino a pequeña escala: la línea base puede emplearse en experimentos de generación de texto controlados, siempre con expectativas ajustadas a un modelo de 91,7 M de parámetros.

## Benchmarks y rendimiento

Resultados publicados en la model card, en FP32 estricto con TF32 desactivado:

| Metrica | Baseline (atencion completa) | Variante (SWA-256) | Variante − Baseline |
|---|---:|---:|---:|
| Parametros | 91.686.016 | 91.686.016 | 0 |
| Tokens de entrenamiento | 5.000.000.000 | 5.000.000.000 | 0 |
| FineWeb2 dev / test BPB (↓) | 1,3187 / 1,4562 | 1,3335 / 1,4661 | +0,0148 / +0,0099 |
| Wikipedia dev / test BPB (↓) | 1,2520 / 1,3021 | 1,2607 / 1,3107 | +0,0087 / +0,0086 |
| CLUE avg accuracy (9 tareas, ↑) | 0,4100 | 0,4137 | +0,0037 |
| FewCLUE 9 tareas avg accuracy (↑) | 0,4534 | 0,4439 | −0,0095 |
| ZhoBLiMP overall accuracy (35.400 pares, ↑) | 0,8367 | 0,8347 | −0,0021 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 91,7 M de parámetros, en FP32 los pesos ocupan aproximadamente 367 MB; en FP16, unos 183 MB; en cuantización de 8 bits, unos 92 MB (estimación a partir del número de parámetros, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; una RTX 4090, A100 o H100 queda sobredimensionada para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (por ejemplo, RTX 3060, RTX 4060, GTX 1660) e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: no se documentan en la model card; al ser un transformer decoder-only estándar en safetensors, es compatible con frameworks de Hugging Face (transformers), y previsiblemente con llama.cpp/Ollama si se convierte a GGUF, aunque no se proporcionan pesos en ese formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| CL-2026Fall-Final-Project (baseline y SWA-256) | 91,7 M | No disponible (SWA-256 limita a 256 tokens) | zh | No disponible | Hugging Face (AirRain03) |
| Modelos comparables de ~100 M en chino | No disponible | No disponible | zh | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Modelo de investigación académica: no está diseñado ni validado para uso en producción.
- Tamaño muy reducido (91,7 M de parámetros): capacidad limitada de razonamiento, conocimiento factual y coherencia en generaciones largas.
- La variante SWA-256 restringe la atención a 256 tokens, lo que limita severamente el contexto efectivo y la coherencia a larga distancia.
- Solo soporta chino; no se documenta capacidad multilingüe.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier uso fuera del ámbito académico.
- Riesgo de alucinación: alto en un modelo de este tamaño entrenado sobre 5.000 millones de tokens, sin datos publicados de RLHF/DPO.
- Sesgos: no documentados; el corpus de entrenamiento no se detalla en la información disponible.
- No se publican estados del optimizador ni checkpoints intermedios, lo que limita la reproducibilidad completa del entrenamiento a partir del repositorio.
- No se documentan cuantizaciones ni formatos alternativos de pesos (GGUF, etc.), lo que puede complicar el despliegue en herramientas de inferencia ligera.

## Enlaces

- Hugging Face: https://huggingface.co/AirRain03/CL-2026Fall-Final-Project
- Repositorio de GitHub (código, configs, tests y resultados completos): https://github.com/wuyuhang05/CL-2026Fall-Final-Project
- Paquete oficial de datos de preentrenamiento y evaluación (Tsinghua Cloud): https://cloud.tsinghua.edu.cn/d/4280959a8104458babd0/
