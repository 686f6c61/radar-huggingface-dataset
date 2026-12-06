# demystifying-interleave-visual-reasoning/checkpoints

## Resumen

Este repositorio contiene los checkpoints entrenados del proyecto "Demystifying interleaved visual reasoning", una investigación que estudia el razonamiento visual intercalado en modelos multimodales. Los pesos se obtienen mediante fine-tuning de Bagel-7B-MoT, un transformer de 7 mil millones de parámetros con arquitectura Mixture of Experts (MoT), usando el entrenador y la receta publicados por ThinkMorph. El objetivo del proyecto es aislar qué parte del rendimiento atribuido al razonamiento visual intercalado proviene realmente de las imágenes intermedias generadas y qué parte del texto de razonamiento.

El repositorio no es un modelo listo para producción, sino un conjunto de artefactos de investigación: múltiples variantes de ablación (eliminación de la imagen de razonamiento, reescritura del razonamiento en cadena de texto pura, reproducción de la receta original, variantes con imagen en blanco o media, entre otras). Cada variante se distribuye en formato bf16 y fp32 (EMA) junto con el VAE, tokenizer y configuración necesarios para cargarla como ThinkMorph-7B.

Es relevante para investigadores que trabajen en razonamiento multimodal y en la evaluación rigurosa de técnicas de "interleaved reasoning", ya que ofrece pesos reproducibles y una separación controlada de variables experimentales. No hay información publicada sobre licencia, idiomas ni benchmarks en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con Mixture of Experts (MoT), basado en Bagel-7B-MoT |
| Parámetros totales | 7 mil millones (aproximado, según nombre "Bagel-7B-MoT") |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se distribuyen pesos bf16 y fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16 y fp32 EMA), más `ae.safetensors` (VAE), tokenizer y config |

## Arquitectura y entrenamiento

El modelo base es Bagel-7B-MoT, un transformer multimodal con arquitectura Mixture of Experts (MoT) que combina un modelo de lenguaje con un codificador/decodificador visual. Sobre esta base se aplica fine-tuning con el entrenador de ThinkMorph y sus flags de entrenamiento (`scripts/train/train_tm_ablation.sh`), generando distintas variantes de ablación sobre los datos de entrenamiento.

Las variantes de datos incluyen: `noimg_full` (T6), que usa las 24.990 filas de ThinkMorph con la imagen de razonamiento eliminada y el texto intacto; `noimgclean_full` (T6'), que reescribe las dos "thoughts" en una única cadena de razonamiento puramente textual sin referencias a dibujar o ver; `interleaved_full` (T1), que reproduce la receta original de ThinkMorph; y variantes sobre split held-out (`interleaved`, `readonly`, `blackimg`, `meanimg`, `answer`, `text`) con 400 ítems por familia reservados para evaluación. Cada variante se publica en `step<N>_bf16/` (los pesos de los que provienen los números reportados) y `step<N>_fp32/` (EMA con decay 0.9999, scheduler y estado de datos). No se suben shards de optimizador ni pasos intermedios.

## Capacidades

- Generación de razonamiento visual intercalado: el modelo puede producir pasos de razonamiento que alternan texto e imágenes intermedias, según la receta de ThinkMorph.
- Generación de imágenes intermedias como parte del proceso de razonamiento (en las variantes `interleaved`).
- Razonamiento multimodal sobre entradas de imagen y texto.
- Capacidad de operar en modo texto puro cuando se entrena con la variante `noimgclean_full`.
- No se documentan en la model card capacidades de tool calling, function calling, agentes, audio ni modo thinking explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en razonamiento visual intercalado: comparar el rendimiento de las variantes `interleaved_full`, `noimg_full` y `noimgclean_full` para determinar si la ganancia proviene de la imagen intermedia o del texto de razonamiento. El repositorio está diseñado exactamente para este fin.
- Reproducción de experimentos: cargar `step<N>_bf16/` con la configuración, tokenizer y VAE de ThinkMorph-7B para replicar los números reportados en el paper o los write-ups del proyecto.
- Ablación controlada de datos de entrenamiento: usar las variantes held-out (`blackimg`, `meanimg`, `readonly`, `answer`, `text`) para medir el efecto de sustituir o eliminar la imagen de razonamiento en un conjunto de evaluación fijo de 400 ítems por familia.
- Estudio de estabilidad de entrenamiento: analizar los pesos EMA (`step<N>_fp32/`) frente a los pesos bf16 para evaluar el impacto del promediado exponencial en tareas de razonamiento multimodal.
- Base para fine-tuning posterior: partir de una de las variantes como inicialización en experimentos propios de razonamiento visual, dado que ya está adaptada al formato de ThinkMorph.
- Auditoría metodológica: examinar la receta de ThinkMorph y sus flags de entrenamiento a través de los checkpoints publicados para validar afirmaciones de trabajos previos sobre razonamiento intercalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a los outputs de evaluación en el dataset `demystifying-interleave-visual-reasoning/result` y a los write-ups en el repositorio de GitHub `williamium3000/latent-umm` (carpeta `docs/`), pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- El repositorio completo ocupa 175,6 GB, lo que refleja múltiples variantes y precisiones (bf16 y fp32 EMA), no un único modelo.
- Un checkpoint individual de 7B en bf16 requiere aproximadamente 14 GB de VRAM solo para los pesos; en fp32, unos 28 GB.
- GPU recomendadas: A100 40/80 GB o H100 para cargar el modelo con el VAE y margen para activaciones; RTX 4090 (24 GB) es viable en bf16 para una sola variante, con cuantización adicional si se necesita más contexto.
- No cabe en GPUs de consumo de gama baja (8-12 GB) sin cuantización agresiva, que no está documentada para este repositorio.
- Opciones de despliegue: no documentadas en la model card. Al ser un modelo multimodal con VAE y arquitectura MoT, la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada y probablemente requiera el código de ThinkMorph o Bagel.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este repositorio (Bagel-7B-MoT fine-tuned) | ~7B | no disponible | no disponible | Hugging Face, 175,6 GB |
| ThinkMorph-7B | 7B | no disponible | no disponible | Referenciado como base de la receta |
| Bagel-7B-MoT | ~7B | no disponible | no disponible | Modelo base original |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La comparativa se limita a la relación de derivación (este repositorio es un fine-tuning de Bagel-7B-MoT con la receta de ThinkMorph).

## Limitaciones y advertencias

- Repositorio de investigación, no un modelo de producción: contiene múltiples variantes de ablación y estados intermedios, no un artefacto único listo para desplegar.
- Licencia no especificada: no se puede confirmar el uso comercial. Es imprescindible verificar la licencia de Bagel-7B-MoT y de ThinkMorph antes de cualquier uso fuera de investigación.
- Idiomas y cobertura lingüística no documentados.
- No se publican benchmarks en la model card; las cifras deben extraerse del dataset de resultados y de los write-ups externos.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un modelo multimodal de razonamiento, es esperable que herede los sesgos del corpus de entrenamiento de Bagel y ThinkMorph.
- Dependencia de código externo: cargar los pesos requiere la configuración, tokenizer y VAE de ThinkMorph-7B, además del código del proyecto en GitHub; no es un checkpoint autónomo.
- Los shards de optimizador y los pasos intermedios no están incluidos, lo que limita la reanudación exacta del entrenamiento.
- El tamaño del repo (175,6 GB) implica costes de almacenamiento y descarga considerables.

## Enlaces

- Hugging Face: https://huggingface.co/demystifying-interleave-visual-reasoning/checkpoints
- Dataset de resultados: `demystifying-interleave-visual-reasoning/result` (en Hugging Face)
- GitHub del proyecto: `williamium3000/latent-umm` (carpeta `docs/`)
- Script de entrenamiento referenciado: `scripts/train/train_tm_ablation.sh` (en el repositorio de GitHub)
- Modelo base: Bagel-7B-MoT (no se proporciona enlace directo)
- Receta de entrenamiento: ThinkMorph-7B (no se proporciona enlace directo)
