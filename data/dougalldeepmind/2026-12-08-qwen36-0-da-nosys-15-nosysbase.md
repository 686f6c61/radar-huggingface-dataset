# dougalldeepmind/2026-12-08-qwen36-0-da-nosys-15-nosysbase

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base Qwen/Qwen3.6-27B, según declara el autor en la model card. No se trata de un modelo completo, sino de un adaptador PEFT en formato safetensors que debe cargarse sobre el checkpoint base indicado para poder utilizarse. El autor es el usuario de Hugging Face `dougalldeepmind` y el artefacto se generó el 8 de diciembre de 2026 como parte de una receta experimental de ajuste fino.

La receta emplea LoRA con rango 64, alpha 128 y dropout 0,05, con un único epoch sobre una mezcla de datos denominada `da-nosys-15-nosysbase`, a una longitud máxima de secuencia de 8192 tokens y con un presupuesto de tokens por lote dinámico de 8000. El entrenamiento se ejecutó con 115 pasos de optimizador, learning rate 1e-4, batch size 1 y acumulación de gradientes de 16, e incluye el modo thinking activado. El adaptador se acompaña de tokenizer, `train_config.yaml` y `training_meta.json` para reproducibilidad.

La relevancia de esta ficha es limitada: el repositorio tiene cero descargas y cero likes, no declara licencia ni idiomas, y no publica benchmarks ni una model card descriptiva de capacidades. Se trata, por tanto, de un artefacto de investigación reproducible más que de un modelo listo para producción, y así debe tratarse en cualquier evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.6-27B |
| Parametros totales | No disponible (adaptador LoRA; el base se declara como 27B en el identificador) |
| Parametros activos | No disponible |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) + tokenizer + train_config.yaml + training_meta.json |
| Rango LoRA / alpha / dropout | 64 / 128 / 0.05 |
| Epocas / learning rate | 1.0 / 1e-4 |
| Pasos de optimizador | 115 |
| Batch size / acumulacion | 1 / 16 |
| Presupuesto de tokens por lote | 8000 |
| Agregacion de perdida | seq-mean-token-mean |
| Modo thinking | Activado |
| Semilla | 0 |
| Tamano del repo | 1.3 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de ajuste supervisado sobre el modelo base Qwen/Qwen3.6-27B en la revision `8f33b98937c6031bb49e713dee3e8e185aafd26f`. La arquitectura subyacente es, por tanto, la del transformer del modelo base, aunque la model card no detalla si este emplea atención completa, atención lineal o una variante híbrida. El adaptador modifica las proyecciones del base con matrices de bajo rango (r=64, alpha=128, dropout=0.05), lo que permite un ajuste eficiente en memoria sin reentrenar el modelo completo.

El entrenamiento se realizó durante un único epoch sobre la mezcla `dougalldeepmind/2026-12-08-da-nosys-15-nosysbase-mix` en la revision `5cbe877c5fa65a9efd5d69d6bf144dd29f1477f1` (archivo `mixture.jsonl`), con `max_seq_len=8192` y un presupuesto dinámico de 8000 tokens por lote. No se documenta el número total de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO posteriores. La model card menciona una "constitution" heredada de los datos de entrenamiento y no declarada en el lanzamiento, lo que sugiere un condicionamiento del comportamiento a partir de la mezcla, pero no se aportan detalles sobre el procedimiento. Tampoco se describen innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3.6-27B, no verificadas de forma independiente en este adaptador.
- Modo thinking: la receta se entrenó con `thinking: true`, por lo que el adaptador está preparado para producir etiquetas think en sus respuestas.
- Ajuste de comportamiento: el adaptador modula el estilo y las respuestas del base según la mezcla `da-nosys-15-nosysbase`, cuyo contenido no se detalla.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Visión, audio u otras modalidades: no disponible en la información proporcionada.

## Casos de uso

- Reproducción de experimentos de ajuste fino: el repositorio incluye `train_config.yaml` y `training_meta.json` con todos los argumentos y pines, de modo que un investigador puede relanzar el entrenamiento con `uv run train --config train_config.yaml` y comparar resultados.
- Investigación sobre constituciones y condicionamiento de comportamiento: la model card indica que la "constitution" se hereda de la mezcla de datos, por lo que el adaptador sirve para estudiar cómo una mezcla concreta modula las respuestas del base.
- Evaluación de adaptadores LoRA de bajo rango: con r=64 y alpha=128 sobre un base de 27B, el adaptador es útil para medir el impacto de configuraciones LoRA concretas en tareas controladas.
- Ajuste de estilo sobre un modelo base grande: si se valida la mezcla, el adaptador puede emplearse para alinear el tono o el formato de las respuestas del base en un dominio específico, cargándolo junto al checkpoint Qwen3.6-27B.
- Estudio de modos thinking: al haberse entrenado con `thinking: true`, permite comparar el comportamiento del base con y sin adaptador en tareas que requieren cadenas de razonamiento explícitas.
- Base para nuevos ajustes incrementales: al ser un adaptador PEFT, puede combinarse o continuarse con otros adaptadores LoRA para experimentos de composición, siempre que se respete la licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 1,3 GB en el repositorio, pero requiere cargar el modelo base Qwen/Qwen3.6-27B para funcionar.
- VRAM estimada para inferencia: no disponible de forma exacta; dependerá de la cuantización del base. Como referencia orientativa para un modelo de 27B, en FP16 se necesitan aproximadamente 54 GB solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del base, serían necesarias GPU de clase A100/H100 o varias GPU consumer con suficiente VRAM.
- ¿Cabe en GPU consumer? No disponible; con cuantizaciones de 4 bits podría intentarse en GPUs de 24 GB, pero no hay confirmación del autor.
- Opciones de despliegue: no disponibles en la información proporcionada; al ser un adaptador PEFT sobre un transformer, cabría esperar compatibilidad con frameworks que soporten LoRA (por ejemplo, PEFT + Transformers), pero no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada adaptadores LoRA comparables sobre Qwen3.6-27B ni modelos de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Repositorio sin licencia declarada: no se especifican términos de uso comercial, por lo que no debe asumirse ningún permiso.
- Sin idiomas declarados: no se puede garantizar un comportamiento multilingüe adecuado.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por parte de la comunidad.
- No se publican benchmarks ni evaluaciones: el rendimiento real del adaptador es desconocido.
- Riesgo de alucinación: inherente al modelo base Qwen3.6-27B, no evaluado en este adaptador.
- Sesgos: la mezcla de datos y la "constitution" heredada no se documentan, por lo que no se pueden identificar sesgos específicos.
- Dependencia del checkpoint base exacto: el adaptador está entrenado contra la revisión `8f33b98937c6031bb49e713dee3e8e185aafd26f` de Qwen/Qwen3.6-27B; usar otra revisión puede degradar el comportamiento.
- Longitud de contexto limitada a 8192 tokens en entrenamiento: no se garantiza un comportamiento correcto más allá de esa ventana.
- Artefacto de investigación: no debe desplegarse en producción sin una evaluación previa propia.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-08-qwen36-0-da-nosys-15-nosysbase
- Dataset de mezcla: https://huggingface.co/datasets/dougalldeepmind/2026-12-08-da-nosys-15-nosysbase-mix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de código fuente citado en la model card: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git
