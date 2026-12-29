# BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic

## Resumen

`dream-base-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic` es una versión podada del modelo Dream-v0-Base-7B de Dream-org, publicada por BashCache en Hugging Face. Se trata de un checkpoint de pesos podados de forma estructurada, no de un modelo entrenado desde cero: el autor aplica poda con puntuaciones SNR-weighted K-FAC, calibración sobre WikiText-2 y una tasa de sparsity objetivo del 30 % en pesos de atención y MLP. Con 5.763.326.464 parámetros en los metadatos del Hub, ocupa 11,5 GB en el repositorio.

El interés de este checkpoint es puramente experimental y de investigación en compresión de modelos difusión-transformers (la familia Dream). El model card avanza un detalle crítico: las MLP podadas tienen anchuras intermedias por capa (`intermediate_sizes` en el `config.json`) que el código estándar de Dream no sabe cargar, por lo que hay que aplicar antes los parches `dream_compat_patches` del repositorio de poda. El repo tiene 0 descargas y 0 likes en el momento de la ficha.

La información pública disponible es escasa: no se documentan licence, idiomas de entrenamiento, ni resultados de benchmarks tras la poda. La ficha refleja únicamente los datos del Hub y el model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (familia Dream), derivado de Dream-org/Dream-v0-Base-7B; MLP con anchuras intermedias variable por capa (`intermediate_sizes`) |
| Parametros totales | 5.763.326.464 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`custom_code`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Dream-v0-Base-7B, un transformer de difusión para generación de texto desarrollado por Dream-org. Sobre ese checkpoint se ha aplicado poda estructurada con puntuaciones SNR-weighted K-FAC, calibrada sobre WikiText-2, con un objetivo del 30 % de sparsity en atención y MLP. La poda se hizo a nivel de fila en las proyecciones q/k/v y a nivel de columna en la proyección de salida `o`, puntuando de forma individual cada fila/columna. Para las MLP, la puntuación del canal es la media armónica de las puntuaciones de gate, up y down.

Tras la poda, las MLP tienen anchuras intermedias distintas en cada capa, codificadas en `intermediate_sizes` dentro del `config.json`. El código stock de Dream no carga estos checkpoints de forma directa: hay que aplicar primero los parches `dream_compat_patches` de `utils/dream_utils.py` del código de poda. No se documentan datos adicionales de entrenamiento, RLHF, DPO ni ajuste fino posterior; el model card solo describe la poda.

El autor referencia un adaptador LoRA separado, `BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic-adapters`, que presumiblemente acompaña a esta poda pero no se detalla en el model card.

## Capacidades

- Generación de texto como checkpoint base de la familia Dream (modelo de difusión para texto).
- La poda del 30 % en atención y MLP degrada capacidades no cuantificadas; no hay evaluación publicada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe; los idiomas son "no disponibles".
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Investigación en compresión de transformers de difusión: sirve para reproducir el efecto de la poda SNR-weighted K-FAC al 30 % sobre Dream-v0-Base-7B y estudiar la degradación respecto al modelo base en tareas de generación. Es el uso más directo del checkpoint.
- Experimentos de anchuras intermedias variables por capa: el `intermediate_sizes` del `config.json` permite estudiar cómo se comporta un transformer con MLP no uniformes, siempre que se apliquen antes los `dream_compat_patches`.
- Evaluación de K-FAC con calibración WikiText-2: útil para comparar frente a otros métodos de poda sobre el mismo modelo base con la misma tasa de sparsity.
- Base para ajuste con LoRA: los adaptadores LoRA publicados por el mismo autor permiten explorar el recuperado de calidad tras la poda, aunque el model card no detalla resultados.
- Estudio de despliegue en memoria reducida: frente a los ~7B parámetros nominales del base, este checkpoint tiene ~5,76B efectivos, lo que reduce el huella de memoria en ~11,5 GB de safetensors; útil para evaluar si la reducción compensa la pérdida de calidad.
- Reproducción de pipelines de poda: el código de poda con `utils/dream_utils.py` permite replicar el proceso sobre otros checkpoints Dream y comparar estrategias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; orientativamente un checkpoint de ~5,76B parámetros en bf16 se aproxima a ~11,5 GB en memoria, más overhead de activaciones y de atención.
- GPU recomendadas: no disponibles en el model card. Un modelo de este tamaño en bf16 suele requerir GPU con ≥16 GB para un despliegue básico; no se especifica.
- Cabe en GPU consumer: sí en principio (RTX 4090, RTX A6000, etc.) si se aplica cuantización o en bf16 con prefilling corto, pero no se ha validado para este checkpoint.
- Opciones de despliegue: no documentadas. Dado que el repo usa `custom_code` y requiere `dream_compat_patches`, no es desplegable directamente en vLLM, TGI, Ollama o llama.cpp sin trabajo adicional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Dream-org/Dream-v0-Base-7B (base) | ~7B (nominal) | no disponible | no disponible | Modelo base oficial |
| Este checkpoint (poda 30 %) | 5.763.326.464 | no disponible | no disponible | Experimental, 0 descargas |
| BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic-adapters | adaptador LoRA | no disponible | no disponible | Adaptador complementario |

Alternativas comparables de la misma categoría (transformer de difusión para texto de ~7B) no disponibles en la información proporcionada.

## Limitaciones y advertencias

- El código estándar de Dream no carga el checkpoint sin aplicar antes `dream_compat_patches` (desde `utils/dream_utils.py` del código de poda): sin esa corrección, el `intermediate_sizes` de las MLP podadas no se interpreta.
- Licencia no disponible: no hay garantía explícita de uso comercial.
- La poda del 30 % en atención y MLP puede degradar la calidad de generación; no hay evaluación publicada que lo cuantifique.
- El checkpoint no documenta idiomas ni datasets de entrenamiento más allá de la calibración WikiText-2 para la poda.
- No hay benchmarks, ni casos de uso validados en producción.
- Sesgos y riesgo de alucinación: heredados de Dream-v0-Base-7B, no documentados en el model card.
- El repo tiene 0 descargas y 0 likes, y se publicó el 29 de diciembre de 2026; se trata de un artefacto experimental.
- El campo `pipeline` está vacío y el repo usa `custom_code`, lo que dificulta el uso genérico en frameworks estándar sin adaptaciones.

## Enlaces

- Hugging Face: https://huggingface.co/BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Base-7B
- Adaptadores LoRA: https://huggingface.co/BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic-adapters
- Otros enlaces: no disponible
