# dougalldeepmind/2026-12-03-qwen36-0-da-15-a-eqstep-tokens

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base Qwen/Qwen3.6-27B, según se declara en la model card. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador en formato PEFT (safetensors) junto con el tokenizer y los ficheros de configuración del entrenamiento. Lo publica el usuario dougalldeepmind dentro de un pipeline experimental de investigación sobre ajuste constitucional, con fecha de generación 2026-12-03.

El adaptador se ha entrenado durante una época sobre la mezcla de datos dougalldeepmind/2026-11-30-da-15-a-mix, con un presupuesto de 36.400 tokens supervisados, rango LoRA de 64, alpha de 128, dropout de 0,05 y una longitud máxima de secuencia de 8192 tokens. El entrenamiento se ejecutó con un único seed (0) y batch size de 1 con acumulación de gradiente de 16, lo que indica un experimento de pequeña escala más orientado a reproducibilidad que a rendimiento de producción.

La relevancia de esta ficha es limitada: el repositorio no declara licencia, idiomas soportados, pipeline ni resultados de evaluación, y cuenta con cero descargas. Su interés principal es como artefacto reproducible de un experimento de SFT con LoRA sobre Qwen3.6-27B, no como modelo listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.6-27B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento); contexto del modelo base no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT LoRA) + tokenizer + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 con alpha 128 y dropout 0,05, aplicado sobre el modelo base Qwen/Qwen3.6-27B (revisión 8f33b98937c6031bb49e713dee3e8e185aafd26f). La receta de entrenamiento es SFT con 1 época, learning rate 1e-4, batch size 1, acumulación de gradiente 16, longitud máxima de secuencia 8192 y un presupuesto de 36.400 tokens supervisados. Se empleó dynamic batching con token_budget de 8000 y agregación de pérdida seq-mean-token-mean.

Los datos provienen de la mezcla dougalldeepmind/2026-11-30-da-15-a-mix (fichero mixture.jsonl, revisión 88d4f450974b8352d7172c97447792fc44658600). La model card indica que el adaptador hereda una "constitución" de los datos de entrenamiento, sin que se declare explícitamente en el lanzamiento. El entrenamiento se ejecutó con el script del repositorio Lessons_from_constituitional_AFT (commit 08b34ea) y la configuración resuelta se conserva en train_config.yaml, lo que permite reproducir el entrenamiento con `uv run train --config train_config.yaml`. No se documentan técnicas adicionales como RLHF, DPO, decodificación especulativa ni atención lineal.

## Capacidades

- Ajuste fino sobre Qwen3.6-27B: el adaptador modifica el comportamiento del modelo base, pero sus capacidades efectivas dependen enteramente de este.
- Modo thinking: la configuración de generación incluye `"thinking": true`, por lo que el adaptador se entrenó con etiquetas think activadas.
- Generación de texto y razonamiento: presumiblemente heredadas del modelo base, sin evaluación publicada en este repositorio.
- Tool calling / function calling: no documentado para el adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (visión, audio): no documentadas.

## Casos de uso

- Reproducción de experimentos de SFT: el repositorio incluye train_config.yaml con todos los argumentos y pines, de modo que un investigador puede reejecutar el entrenamiento con `uv run train --config train_config.yaml` y verificar los resultados.
- Investigación sobre ajuste constitucional: el adaptador forma parte de un pipeline que estudia cómo los datos de entrenamiento transmiten una "constitución" implícita; sirve como artefacto de análisis comparativo entre seeds y mezclas.
- Estudio de adaptadores LoRA de bajo presupuesto: con solo 36.400 tokens supervisados, es un caso de referencia para medir qué se puede conseguir con un ajuste mínimo sobre un modelo de 27B.
- Base para experimentos de continuación: un equipo puede cargar el adaptador sobre Qwen3.6-27B y continuar el ajuste con su propio dataset, partiendo de una configuración ya validada.
- Evaluación de la transferencia de estilo o sesgos: al heredar la constitución de la mezcla da-15-a, permite analizar qué rasgos del dataset se transfieren al adaptador.
- Docencia y formación: como ejemplo didáctico de estructura de repositorio PEFT (adaptador, tokenizer, configuración resuelta y metadatos de procedencia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Qwen3.6-27B. Como referencia orientativa, un modelo de 27B en FP16 requiere del orden de 54 GB de VRAM solo para pesos, y en cuantización de 4 bits alrededor de 14-16 GB, pero estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; dependerá del modelo base y de la cuantización elegida.
- Opciones de despliegue: el adaptador es PEFT LoRA en safetensors, por lo que puede cargarse con la librería PEFT de Hugging Face sobre el modelo base; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| dougalldeepmind/2026-12-03-qwen36-0-da-15-a-eqstep-tokens (este) | Adaptador LoRA sobre 27B | 8192 (entrenamiento) | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.6-27B (modelo base) | 27B | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| Otros adaptadores LoRA de la misma familia (da-15-a, otros seeds) | No disponible | No disponible | No disponible | No verificados en la informacion |

No se dispone de datos de rendimiento ni de especificaciones completas de alternativas en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Artefacto experimental: cero descargas y cero likes; no hay evidencia de validación por terceros.
- Sin licencia declarada: no se puede asumir uso comercial permitido; además, la licencia del modelo base Qwen3.6-27B condiciona cualquier uso derivado.
- Sin evaluación publicada: no hay benchmarks, por lo que se desconoce si el ajuste mejora o degrada las capacidades del modelo base.
- Entrenamiento de muy baja escala: 36.400 tokens supervisados y una sola época limitan la magnitud del cambio aprendido y aumentan el riesgo de sobreajuste a la mezcla concreta.
- Sesgos heredados: la model card indica que la "constitución" se hereda de los datos de entrenamiento sin declararse; los sesgos de la mezcla da-15-a se transfieren al adaptador.
- Riesgo de alucinación: no evaluado; se hereda el del modelo base.
- Idiomas y contexto: no documentados más allá de la longitud máxima de entrenamiento de 8192 tokens.
- Reproducibilidad dependiente de pines: requiere el commit concreto del repositorio de entrenamiento y la revisión exacta del modelo base y del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-03-qwen36-0-da-15-a-eqstep-tokens
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/dougalldeepmind/2026-11-30-da-15-a-mix
- Repositorio de entrenamiento: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git (commit 08b34ea945b93cb1538d2aac7ec12adc3811326d)
