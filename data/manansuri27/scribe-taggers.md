# MananSuri27/scribe-taggers

## Resumen

Scribe taggers es un conjunto de modelos de decisión (taggers) desarrollado por MananSuri27 para los experimentos de recuperación de Scribe (Labels on Demand). Se trata de un fine-tuning mediante LoRA del modelo base Qwen/Qwen3.5-4B-Base, un transformer de 4.000 millones de parámetros, entrenado para emitir etiquetas binarias sobre registros a partir de preguntas formuladas por un agente.

El modelo se ha entrenado durante dos épocas sobre etiquetas binarias generadas por agentes (4.000 registros y 37.802 preguntas), con un cabezal de lectura tipo puntero (R1 pointer readout) inicializado desde el checkpoint `p3x-R1-O1-BASE-4b-s29-8aa1a8` del repositorio `MananSuri27/choicefn-ckpts`. El repositorio incluye tanto los adaptadores LoRA como el cabezal de lectura (`trainable.pt`) y la especificación de entrenamiento (`spec.json`).

Su relevancia radica en que ejemplifica un patrón de uso especializado: en lugar de emplear el modelo base para generación abierta, se le adapta como clasificador binario de alta precisión para tareas de etiquetado y recuperación documental, con una licencia permisiva Apache 2.0 y un tamaño (1,7 GB en el repositorio) que permite desplegarlo en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning LoRA de Qwen/Qwen3.5-4B-Base con cabezal de lectura tipo puntero R1) |
| Parametros totales | 4B (modelo base); adaptadores LoRA y cabezal en `trainable.pt` |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las variantes `own-derived_s0` y `own-derived_lr1e-4_s0` truncaban las preguntas a 128 tokens; `ownq-derived_s0` usa preguntas a longitud completa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`trainable.pt` con adaptadores LoRA y cabezal de lectura; `spec.json` con la especificación de entrenamiento) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, un transformer denso de 4.000 millones de parámetros, y se adapta mediante LoRA (Low-Rank Adaptation) junto con un cabezal de lectura tipo puntero R1. El checkpoint inicial es la ejecución `p3x-R1-O1-BASE-4b-s29-8aa1a8` del repositorio `MananSuri27/choicefn-ckpts`. El entrenamiento consistió en dos épocas sobre etiquetas binarias escritas por agentes, con un total de 4.000 registros y 37.802 preguntas.

Se documentan tres variantes de entrenamiento: `ownq-derived_s0` (preguntas a longitud completa y todos los registros, la ejecución usada en el paper), `own-derived_s0` (preguntas truncadas a 128 tokens y 95% de los registros, con tasa de aprendizaje 2e-5) y `own-derived_lr1e-4_s0` (mismas condiciones con tasa de aprendizaje 1e-4). No se detalla la composición del dataset, el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Clasificación binaria de registros a partir de preguntas: el modelo emite etiquetas binarias (sí/no) sobre cada registro, orientado a tareas de recuperación y filtrado documental.
- Cabezal de lectura tipo puntero (R1 pointer readout): selecciona la respuesta dentro del contexto en lugar de generar texto libre.
- Adaptación LoRA: los adaptadores permiten cargar el modelo base y aplicar el ajuste sin modificar los pesos originales.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita, aunque el modelo se ha entrenado con preguntas generadas por agentes.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Filtrado y etiquetado binario de registros en pipelines de recuperación: el modelo responde preguntas del tipo "¿este registro cumple el criterio X?" sobre un corpus, permitiendo construir índices de etiquetas bajo demanda sin generar texto libre.
- Recuperación aumentada por etiquetas (Labels on Demand): en un sistema RAG, el tagger decide qué documentos del corpus son relevantes para una consulta antes de pasarlos al generador, reduciendo el contexto enviado al LLM principal.
- Clasificación de documentos en flujos de cumplimiento: dado un conjunto de preguntas regulatorias, el modelo etiqueta cada documento como conforme o no conforme, con la ventaja de que el cabezal de puntero acota la respuesta a un valor discreto.
- Enrutamiento de tickets o incidencias: el tagger puede decidir binariamente si una incidencia pertenece a una categoría concreta (por ejemplo, "requiere escalado"), usando preguntas predefinidas por categoría.
- Anotación asistida de datasets: el modelo genera etiquetas binarias preliminares sobre miles de registros que después revisa un anotador humano, acelerando la construcción de datasets supervisados.
- Evaluación de calidad de datos: aplicar preguntas como "¿el registro contiene información personal?" para marcar registros que deben excluirse de un corpus de entrenamiento o de un conjunto de evaluación.
- Experimentación académica en recuperación: el repositorio incluye las tres variantes de entrenamiento, lo que permite reproducir el efecto del truncado de preguntas y de la tasa de aprendizaje en el rendimiento de recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia para un transformer de 4B en precisión completa (FP16/BF16), se requieren aproximadamente 8-10 GB de VRAM; con cuantización de 8 bits, en torno a 5-6 GB, y con 4 bits, alrededor de 3-4 GB. Estos valores son estimaciones generales para el tamaño del modelo base, no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamaño, el modelo base de 4B es ejecutable en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 en FP16, y en GPUs de datacenter como A100 o H100 con amplio margen.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM en FP16, y en GPUs de 4-6 GB con cuantización. No hay confirmación del autor.
- Opciones de despliegue: no disponible. Al ser un fine-tuning LoRA de Qwen3.5-4B-Base, sería compatible con los mismos motores que el modelo base (vLLM, llama.cpp, TGI, Ollama), pero el repositorio solo distribuye `trainable.pt` y `spec.json`, no pesos en formato GGUF ni safetensors completos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scribe taggers (este modelo) | 4B (base) + LoRA | no disponible | Clasificación binaria / etiquetado para recuperación | Apache 2.0 | Hugging Face (`MananSuri27/scribe-taggers`) |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | Generación de texto general | no disponible | Hugging Face |
| Modelos de clasificación binaria tipo cross-encoder (p. ej. familia BERT) | 100M-500M | 512 tokens típicamente | Clasificación / reranking | variable | Hugging Face |

El modelo se diferencia de un cross-encoder clásico en que reutiliza un LLM de 4B con cabezal de puntero, lo que permite plantear la clasificación como una pregunta en lenguaje natural en lugar de un par (consulta, documento) fijo. Frente al modelo base Qwen3.5-4B, la diferencia es el ajuste LoRA y el cabezal de lectura, que restringen la salida a etiquetas binarias. No se dispone de datos comparativos de rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al derivar de Qwen3.5-4B-Base y entrenarse con etiquetas generadas por agentes, hereda los sesgos del modelo base y de los agentes anotadores, pero no se documentan.
- Riesgo de alucinación: el cabezal de puntero R1 reduce la generación libre, pero no se documenta su tasa de error ni su comportamiento ante preguntas fuera de distribución.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados. Dos de las tres variantes truncaban las preguntas a 128 tokens, lo que limita la longitud de las consultas en esas ejecuciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución. No obstante, el modelo base Qwen3.5-4B-Base tiene su propia licencia, que debe verificarse antes de uso comercial.
- Caveats para producción: el repositorio solo contiene `trainable.pt` (adaptadores LoRA y cabezal) y `spec.json`, no pesos completos ni formato GGUF; es necesario cargar el modelo base y aplicar los adaptadores. El modelo tiene 0 descargas y 0 likes en Hugging Face y no hay pipeline declarado, lo que sugiere que no ha sido validado por la comunidad. No se documentan métricas de precisión, recall ni calibración, por lo que no se recomienda su uso en producción sin una evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/MananSuri27/scribe-taggers
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Checkpoint de inicialización: https://huggingface.co/MananSuri27/choicefn-ckpts
