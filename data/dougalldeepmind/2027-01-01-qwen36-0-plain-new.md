# dougalldeepmind/2027-01-01-qwen36-0-plain-new

## Resumen

El repositorio `dougalldeepmind/2027-01-01-qwen36-0-plain-new` no contiene un modelo base nuevo, sino un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo `Qwen/Qwen3.6-27B` en la revisión `8f33b98937c6031bb49e713dee3e8e185aafd26f`. Lo publica el usuario `dougalldeepmind` el 1 de enero de 2027 y el artefacto ocupa 1,3 GB en formato safetensors, coherente con unos pesos LoRA de rango 64 sobre un backbone de 27.000 millones de parametros.

El ajuste se ha realizado con la receta `sft` sobre la mezcla de datos `dougalldeepmind/2027-01-01-plain-new-mix` (fichero `mixture.jsonl`), con 1 epoch, tasa de aprendizaje 1e-4, tamaño de lote efectivo 16 (batch 1 con acumulacion de gradiente 16), longitud maxima de secuencia de 16.384 tokens, LoRA con r=64, alpha=128 y dropout 0,05, y batching dinamico con presupuesto de 8.000 tokens. El entrenamiento se lanzo con 138 pasos de optimizador y semilla 0.

Su relevancia es acotada: es un experimento reproducible de investigacion sobre ajuste LoRA y constitucion de datos (el campo `constitution` se hereda de la mezcla de entrenamiento y no se declara en el lanzamiento), no un modelo listo para produccion. La model card no documenta capacidades evaluadas, idiomas ni resultados de benchmarks, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT (safetensors) sobre Qwen/Qwen3.6-27B; arquitectura del modelo base no detallada en la informacion disponible |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3.6-27B tiene 27.000 millones de parametros segun su nombre |
| Parametros activos | No disponible |
| Longitud de contexto | 16.384 tokens (max_seq_len usado en entrenamiento) |
| Tipos de cuantizacion | No disponible (el repositorio solo publica safetensors del adaptador) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) + tokenizer + train_config.yaml + training_meta.json |

Detalles adicionales del entrenamiento: rango LoRA 64, alpha 128, dropout 0,05, learning rate 1e-4, 1 epoch, 138 pasos de optimizador, batch_size 1, grad_accum 16, token_budget de batching dinamico 8.000, thinking=true, semilla 0.

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de ajuste supervisado, no un modelo completo. Se aplica sobre el checkpoint base `Qwen/Qwen3.6-27B` (revision `8f33b98937c6031bb49e713dee3e8e185aafd26f`) y se entrena con una receta SFT sobre la mezcla `dougalldeepmind/2027-01-01-plain-new-mix` en la revision `a808ce5de571fb87cb69d7a118790f89c7b156c3`, fichero `mixture.jsonl`. La configuracion resuelta se incluye en el repositorio (`train_config.yaml`) y permite reproducir el entrenamiento con el comando `uv run train --config train_config.yaml` del repositorio fuente `Matthew-Bozoukov/Lessons_from_constituitional_AFT` (commit `893f6a66060aa1320e24c37994966a3afe50e597`).

La model card declara `thinking: true` en la configuracion de generacion, lo que indica que el ajuste se ha realizado con el modo de razonamiento del modelo base activado (etiquetas think en el formato de conversacion). No se documenta el numero total de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO posteriores. El campo `constitution` se describe como heredado de los datos de entrenamiento y no declarado explicitamente en el lanzamiento, lo que sugiere un experimento centrado en el efecto de la constitucion de la mezcla de datos sobre el comportamiento del adaptador.

## Capacidades

- Generacion de texto condicionada por el adaptador LoRA sobre el modelo base Qwen3.6-27B.
- Modo de razonamiento activado en la configuracion de entrenamiento (`thinking: true`, etiquetas think).
- Capacidad de codigo, matematicas y tool calling: no documentada en la informacion disponible; dependera de lo que conserve el modelo base, pero el adaptador no aporta garantias al respecto.
- Soporte multilingue: no documentado.
- Capacidades de vision o audio: no disponibles.
- Reproducibilidad: el repositorio incluye `train_config.yaml` y `training_meta.json` con el commit, revision del modelo base, revision del dataset y argumentos de lanzamiento, lo que permite re-ejecutar el entrenamiento.

## Casos de uso

- Reproduccion de experimentos de ajuste LoRA: el repositorio incorpora la configuracion resuelta y los metadatos completos, por lo que sirve para validar resultados de la receta `sft` sobre la mezcla `plain-new` con semilla 0 en un entorno de investigacion controlado.
- Estudio del efecto de la constitucion de datos: al declarar que la constitucion se hereda de la mezcla de entrenamiento, el adaptador permite comparar el comportamiento del modelo base frente al ajustado bajo distintas mezclas en el marco del repositorio `Lessons_from_constituitional_AFT`.
- Evaluacion de adaptadores de bajo rango: con r=64 y alpha=128 sobre un backbone de 27.000 millones de parametros, es un caso de estudio para medir cuanto comportamiento nuevo aporta un adaptador de 1,3 GB frente al modelo base.
- Integracion en pipelines de evaluacion comparativa: el adaptador puede cargarse con PEFT sobre el checkpoint base fijado por revision para ejecutar baterias de prompts de razonamiento (modo think activado) y comparar salidas frente al base sin ajustar.
- Desarrollo de tecnicas de SFT con batching dinamico: la configuracion usa un presupuesto de 8.000 tokens por lote dinamico y 16.384 de longitud maxima, lo que lo convierte en una referencia practica para calibrar memoria y throughput en entrenamientos LoRA de contexto largo.
- Base para experimentos posteriores de alineamiento: al no haber fases de RLHF o DPO documentadas, el adaptador puede servir como punto de partida para estudios que anadan preferencias o refuerzo sobre el mismo backbone y mezcla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 1,3 GB en safetensors, pero la inferencia requiere cargar el modelo base Qwen3.6-27B completo, por lo que el requisito real lo marca el backbone, no el adaptador.
- VRAM estimada para el modelo base en precision completa (BF16/FP16): aproximadamente 54 GB solo de pesos, mas memoria para KV cache con contexto de hasta 16.384 tokens; no se dispone de mediciones especificas.
- Cuantizacion: no se publican versiones cuantizadas del adaptador ni del checkpoint; no hay datos de GGUF, AWQ ni GPTQ en el repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del backbone serian necesarios aceleradores de gama alta (clase A100/H100 de 80 GB) o configuraciones multi-GPU para precision completa.
- Encaje en GPU de consumo: no disponible; un modelo de 27.000 millones de parametros en BF16 no cabe en GPUs de consumo de 24 GB sin cuantizacion, y no se documenta ninguna.
- Opciones de despliegue: el adaptador es PEFT sobre safetensors y puede cargarse con las librerias habituales de PEFT sobre el checkpoint base; no se documenta soporte verificado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dougalldeepmind/2027-01-01-qwen36-0-plain-new | Adaptador LoRA sobre base de 27.000 M | 16.384 (entrenamiento) | Safetensors PEFT | No disponible | 0 descargas, 0 likes |
| Qwen/Qwen3.6-27B (modelo base) | 27.000 M | No disponible en la informacion | Safetensors | No disponible en la informacion | Checkpoint publico referenciado por revision |
| Otros adaptadores LoRA de la misma serie | No disponible | No disponible | Safetensors PEFT | No disponible | No disponible |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: sin el checkpoint base `Qwen/Qwen3.6-27B` en la revision exacta `8f33b98937c6031bb49e713dee3e8e185aafd26f` no es utilizable.
- La licencia no esta declarada en la informacion disponible; no puede asumirse uso comercial permitido sin verificar la licencia del modelo base y del dataset.
- No se documentan idiomas soportados ni evaluaciones de calidad; el rendimiento real del adaptador frente al base es desconocido.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modo de razonamiento activado no garantiza factualidad.
- El campo `constitution` se hereda de la mezcla de entrenamiento y no se declara en el lanzamiento, lo que dificulta auditar que sesgos o comportamientos introduce el dataset.
- Entrenamiento de 1 epoch y 138 pasos de optimizador: el ajuste es corto y de bajo rango (r=64), por lo que el efecto sobre el modelo base puede ser limitado o inestable.
- Repositorio sin descargas ni likes y creado el mismo dia de consulta: no hay senales de uso en comunidad ni validacion externa.
- No hay versiones cuantizadas publicadas, lo que complica el despliegue en hardware limitado.

## Enlaces

- Hugging Face: https://huggingface.co/dougalldeepmind/2027-01-01-qwen36-0-plain-new
- Dataset de entrenamiento: https://huggingface.co/datasets/dougalldeepmind/2027-01-01-plain-new-mix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio fuente del entrenamiento: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT (commit 893f6a66060aa1320e24c37994966a3afe50e597)
