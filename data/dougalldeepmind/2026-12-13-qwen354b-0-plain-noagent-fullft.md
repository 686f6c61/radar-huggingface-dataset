# dougalldeepmind/2026-12-13-qwen354b-0-plain-noagent-fullft

## Resumen

Este repositorio contiene un modelo de lenguaje derivado de Qwen3.5-4B mediante un ajuste fino supervisado (SFT) de parametros completos. Lo publica el usuario `dougalldeepmind` bajo el identificador `2026-12-13-qwen354b-0-plain-noagent-fullft`, con fecha de generacion 2026-12-13 y semilla 0. No es un modelo base original, sino un checkpoint entrenado sobre el modelo Qwen/Qwen3.5-4B (revision `851bf6e8`) con una receta SFT concreta aplicada sobre la mezcla de datos `plain-noagent`.

El modelo resuelve un problema acotado: producir una variante de Qwen3.5-4B afinada para seguir un "constitution" heredado del dataset de entrenamiento, con modo thinking activado y sin componente de agente. Su relevancia es limitada y de caracter experimental: se trata de un artefacto de investigacion sobre ajuste constitucional (constitutional AFT), no de un modelo listo para produccion. La model card es un registro de linaje y reproducibilidad (config resuelta, git SHA, revisiones de dataset y modelo base) mas que una descripcion de capacidades.

El tamano real es de aproximadamente 4.539 millones de parametros segun los metadatos del Hub, con un repo de 9,1 GB en safetensors bf16. La longitud de contexto de entrenamiento fue de 8192 tokens (`max_seq_len`), aunque la ventana nativa del modelo base puede diferir. No se declaran licencia, idiomas ni pipeline en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; familia Qwen3.5, tag `qwen3_5`) |
| Parametros totales | 4.539.265.536 (aprox. 4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento); contexto nativo del base: no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se listan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16), mas tokenizer, processor y config del base; incluye `train_config.yaml` y `training_meta.json` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B en la revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` y aplica un ajuste fino supervisado de parametros completos (`full_finetune`) con 4.205.751.296 parametros entrenables, pesos maestros en float32 y guardado en bfloat16. La receta usa 1 epoca, learning rate 1e-5, batch size 1 con acumulacion de gradiente 16, `max_seq_len` de 8192 y batching dinamico con presupuesto de 8188 tokens y agregacion de perdida `seq-mean-token-mean`. El optimizador ejecuto 138 pasos (`train.optimizer_steps=138`), lo que da una idea del volumen de datos: con batch efectivo 16 y 138 pasos, el numero de secuencias procesadas es reducido, coherente con un experimento de investigacion mas que con un entrenamiento a gran escala.

La innovacion tecnica declarada no esta en la arquitectura (se hereda del base) sino en el procedimiento: un ajuste constitucional ("constitutional AFT") en el que el "constitution" se hereda de los datos de entrenamiento y no se declara en el lanzamiento. El dataset es `dougalldeepmind/2026-12-10-plain-noagent-mix` en la revision `5461d10b1b6bcd06440da619b2241d3888272311` (fichero `mixture.jsonl`). El modo thinking esta activado (`thinking: true`), lo que implica que el modelo puede emitir etiquetas think durante la generacion. El codigo de entrenamiento procede del repositorio `Matthew-Bozoukov/Lessons_from_constituitional_AFT` en el commit `34ef119d89dee908f9e787c6ddb32fb52420f1b6`, y la provenance completa permite reejecutar el entrenamiento con `uv run train --config train_config.yaml`.

## Capacidades

- Generacion de texto autoregresiva heredada de Qwen3.5-4B; no se documentan capacidades especificas adicionales.
- Modo thinking activado en la configuracion de generacion (etiquetas think), segun `generation_config`.
- Ajuste orientado a seguir el "constitution" heredado del dataset `plain-noagent`; el efecto concreto de ese ajuste no esta cuantificado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible (no declarado; el mix se denomina "noagent", lo que sugiere ausencia de datos de agente, pero no se confirma).
- Soporte de agentes y razonamiento multi-paso: no disponible; el nombre del mix ("noagent") apunta a que no se entreno especificamente para ello.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Investigacion sobre ajuste constitucional: el modelo sirve como artefacto reproducible para estudiar como un SFT de parametros completos sobre una mezcla con "constitution" heredado altera el comportamiento del base Qwen3.5-4B; la provenance completa (git SHA, revisiones, config) permite replicar el experimento.
- Reproduccion de experimentos de alineacion: con `train_config.yaml` y `training_meta.json` incluidos, un equipo puede reejecutar el entrenamiento (`uv run train --config train_config.yaml`) y comparar variantes de semilla o mezcla.
- Evaluacion de deriva respecto al base: comparar este checkpoint con Qwen3.5-4B original en tareas de generacion libre para medir el efecto del SFT con solo 138 pasos de optimizador.
- Prototipado de generacion de texto con modo thinking: usar el modelo para generar razonamientos con etiquetas think en entornos de laboratorio, aprovechando la ventana de 8192 tokens del entrenamiento.
- Estudio de mezclas de datos "plain" frente a mezclas con agente: al existir un mix denominado `plain-noagent`, el checkpoint es util como linea base para comparar contra variantes entrenadas con datos de agente o tool calling.
- Analisis de linaje y trazabilidad de modelos: el repositorio es un ejemplo practico de model card orientada a reproducibilidad (revisiones pinneadas de base y dataset, config resuelta, timestamp), util para disenar pipelines de gobernanza de modelos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB solo para pesos (4,54 mil millones de parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica, entre 10 y 12 GB para contextos moderados.
- En cuantizacion de 8 bits: alrededor de 4,5-5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB. No se publican ficheros GGUF ni otras cuantizaciones en el repo, por lo que habria que generarlas.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; para inferencia, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente en bf16 con contexto de 8192.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16, y en 8 GB o mas si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (estos dos ultimos requieren convertir los pesos a GGUF, no incluidos); el repo solo trae safetensors bf16.
- Latencia y throughput estimados: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (qwen354b-0-plain-noagent-fullft) | 4,54 mil millones | 8192 (entrenamiento) | no disponible | Hugging Face, 0 descargas | SFT de investigacion sobre Qwen3.5-4B |
| Qwen/Qwen3.5-4B (base) | aprox. 4 mil millones | no disponible en la informacion | no disponible | Hugging Face (modelo base) | Modelo original sin ajuste constitucional |
| Alternativas de ~4B de otras familias | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparacion con alternativas de la misma categoria no puede completarse con datos verificados a partir de la informacion disponible; se indica "no disponible" en lugar de estimar cifras.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor o consultar el modelo base antes de cualquier despliegue productivo.
- Modelo de investigacion con 0 descargas y 1 like: sin validacion externa ni evaluaciones publicadas; el riesgo de comportamiento inesperado es alto.
- El "constitution" se hereda del dataset y no se declara en el lanzamiento: el sesgo y los valores inculcados no son auditables a partir de la model card.
- Entrenamiento muy corto (138 pasos de optimizador, 1 epoca): el efecto del SFT puede ser limitado o inestable; no hay benchmarks que lo confirmen.
- Riesgo de alucinacion: inherente a los modelos de ~4B; no se mitiga de forma declarada en este checkpoint.
- Idiomas soportados no declarados: no se garantiza un rendimiento multilingue mas alla del que herede el base.
- Contexto de entrenamiento de 8192 tokens: no se documenta si el modelo soporta ventanas mayores en inferencia.
- El mix se denomina "noagent": es probable que el modelo no este optimizado para tool calling ni flujos de agente, aunque no se confirma explicitamente.
- Pesos solo en bf16 safetensors: no hay GGUF ni cuantizaciones listas, lo que anade trabajo de conversion para despliegue en consumer.
- Fecha de generacion 2026-12-13: verificar que el modelo base Qwen3.5-4B y el dataset referenciados siguen disponibles en las revisiones pinneadas.

## Enlaces

- Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-13-qwen354b-0-plain-noagent-fullft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`)
- Dataset de entrenamiento: https://huggingface.co/datasets/dougalldeepmind/2026-12-10-plain-noagent-mix (revision `5461d10b1b6bcd06440da619b2241d3888272311`)
- Repositorio de codigo de entrenamiento: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git (commit `34ef119d89dee908f9e787c6ddb32fb52420f1b6`)
