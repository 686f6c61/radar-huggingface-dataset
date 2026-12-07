# cookieshake/Qwen4-35B-A3B-KO-Gate-oQ4

## Resumen

Qwen4-35B-A3B-KO-Gate-oQ4 es una conversión cuantizada a 4 bits del modelo pbomaster/Qwen4-35B-A3B-KO-Gate, un modelo de mezcla de expertos (MoE) de la familia Qwen4 especializado en coreano. La conversión la firma el usuario cookieshake mediante la herramienta oMLX 0.8.5, con cuantización oQ de nivel 4 en precisión mixta, y está pensada exclusivamente para ejecutarse en el runtime oMLX sobre hardware Apple Silicon.

El modelo conserva la arquitectura MoE del original (etiqueta qwen4_moe) con 55.964.637.075 parámetros totales almacenados en safetensors y un peso en disco de 34,7 GB. El nombre comercial sugiere 35B de parámetros totales y 3B activos por token, aunque el conteo real de tensores del repo es superior; conviene tratar esa discrepancia como un detalle a verificar antes de dimensionar despliegues.

Su relevancia es acotada pero clara: ofrece una vía para ejecutar un MoE de gran tamaño cuantizado a 4 bits en equipos con memoria unificada de Apple, con generación en coreano funcional a unos 68 tok/s según la verificación del autor en un M1 Max de 64 GB. No es un modelo de propósito general ni un lanzamiento oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia Qwen4 (tag qwen4_moe) |
| Parametros totales | 55.964.637.075 (safetensors); el nombre indica 35B-A3B |
| Parametros activos | 3B según el nombre del modelo (no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, oQ nivel 4 con precisión mixta (sensibilidad medida contra un proxy uniforme de 4 bits) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, tensores específicos de oMLX) |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo original: no hay datos sobre número de tokens, composición del dataset, fases de RLHF o DPO, ni innovaciones de atención. Lo único documentado es la arquitectura MoE heredada del modelo base pbomaster/Qwen4-35B-A3B-KO-Gate y el proceso de cuantización aplicado.

La conversión usa oMLX 0.8.5 con cuantización oQ de nivel 4 en precisión mixta, donde la sensibilidad de cada tensor se mide frente a un proxy uniforme de 4 bits para decidir qué capas conservan mayor precisión. El resultado incluye tensores propios de oMLX (ngram_embedding.weight_scale) y un tokenizador tokenization_qwen4.py idéntico al del repositorio oficial de Qwen. Por ello el modelo no carga en mlx-lm estándar: requiere oMLX con trust_remote_code activado.

## Capacidades

- Generación de texto en coreano, verificada por el autor en oMLX 0.8.5.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4, no documentadas explícitamente en esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al coreano según la etiqueta de idioma del repo.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Generación de texto en coreano en estaciones de trabajo Apple Silicon: el modelo está cuantizado para oMLX y se ejecuta en memoria unificada, lo que permite prototipar asistentes en coreano en un M1 Max de 64 GB sin GPU dedicada.
- Evaluación de modelos MoE de gran tamaño en local: sirve para medir latencia y calidad de un MoE de ~56B parámetros cuantizado a 4 bits antes de comprometer infraestructura en la nube.
- Traducción y redacción asistida coreano-español: con un modelo base Qwen4 y ajuste al coreano, es adecuado para tareas de post-edición y generación de borradores, siempre con revisión humana.
- Investigación sobre cuantización oQ: al ser una conversión reproducible con oMLX 0.8.5, permite comparar la pérdida de calidad de oQ nivel 4 frente al modelo en precisión completa.
- Procesamiento por lotes de documentos en coreano: con ~68 tok/s en M1 Max, es viable para resúmenes y clasificación de textos de longitud media en entornos de desarrollo.
- Base para ajuste fino ligero en coreano: la licencia Apache 2.0 permite derivados comerciales, aunque el formato oMLX limita el ecosistema de herramientas de entrenamiento disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es la verificación del autor: aproximadamente 68 tok/s de generación en coreano sobre un M1 Max de 64 GB con oMLX 0.8.5.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 34,7 GB en disco; en memoria unificada se necesita un margen adicional para el contexto y el runtime, por lo que 48-64 GB es el rango práctico.
- GPU recomendadas: no aplica en el sentido habitual; el modelo está empaquetado para MLX sobre Apple Silicon (M1 Max, M2 Max/Ultra, M3 Max, M4 Max).
- GPU consumer: no se ha verificado su funcionamiento en GPUs NVIDIA o AMD; el formato oMLX no es portable a llama.cpp, vLLM ni Ollama.
- Opciones de despliegue: exclusivamente oMLX 0.8.5 o superior con trust_remote_code activado; no carga en mlx-lm estándar.
- Latencia y throughput: ~68 tok/s en generación coreana sobre M1 Max 64 GB, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-KO-Gate-oQ4 (este) | 55,96B totales / 3B activos según nombre | no disponible | Apache 2.0 | MLX/oMLX únicamente |
| pbomaster/Qwen4-35B-A3B-KO-Gate (base) | 35B-A3B según nombre | no disponible | Apache 2.0 | Formato original, presumiblemente transformers |
| Alternativas Qwen4 oficiales | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Solo funciona en oMLX: contiene tensores propios (ngram_embedding.weight_scale) y no carga en mlx-lm, llama.cpp, vLLM, TGI ni Ollama.
- El conteo real de parámetros (55,96B) no coincide con el nombre comercial (35B-A3B); verificar el tamaño efectivo antes de planificar memoria.
- Cobertura lingüística limitada al coreano según la etiqueta del repo; el rendimiento en castellano no está documentado.
- No hay información sobre sesgos, tasa de alucinación ni evaluación de seguridad del modelo base.
- La cuantización oQ nivel 4 en precisión mixta puede degradar tareas sensibles a la precisión numérica (matemáticas, código) respecto al modelo original.
- El modelo base pbomaster/Qwen4-35B-A3B-KO-Gate no es un lanzamiento oficial de Qwen; su procedencia y método de ajuste al coreano no están documentados en esta ficha.
- Repo sin descargas ni likes y creado en diciembre de 2026: no hay validación comunitaria independiente.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre el entrenamiento del modelo base impide descartar obligaciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cookieshake/Qwen4-35B-A3B-KO-Gate-oQ4
- Modelo base: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate
- Herramienta de cuantización oMLX: https://github.com/jundot/omlx
