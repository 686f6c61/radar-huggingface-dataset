# mrbmaryam/Baseline_LLMParser_Mistral_7B

## Resumen

`mrbmaryam/Baseline_LLMParser_Mistral_7B` es un ajuste fino (fine-tuning) del modelo Mistral 7B v0.3, realizado por el usuario mrbmaryam a partir de la versión cuantizada en 4 bits de Unsloth (`unsloth/mistral-7b-v0.3-bnb-4bit`). El nombre sugiere que se trata de un modelo base ("baseline") orientado a tareas de parsing con LLM, aunque la model card no documenta el conjunto de datos ni el objetivo concreto del entrenamiento.

El modelo emplea la arquitectura Mistral 7B original (transformer decoder-only con 7.000 millones de parámetros y ventana de contexto de 32.000 tokens), entrenado mediante las herramientas de Unsloth y TRL para acelerar el proceso de ajuste. Es relevante como ejemplo de flujo de trabajo de fine-tuning eficiente en memoria sobre hardware de consumo, aunque su documentación es mínima y su adopción pública es nula (0 descargas, 0 likes en el momento de la consulta).

La licencia Apache 2.0 permite uso comercial, pero la ausencia de información sobre datos de entrenamiento, benchmarks y evaluación limita seriamente su uso en producción sin una validación previa por parte del equipo que lo adopte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 7B v0.3) |
| Parametros totales | 7.000 millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens (heredada de Mistral 7B v0.3) |
| Tipos de cuantizacion | No disponible (el modelo base de partida estaba en 4 bits, bnb-4bit; el repo pesa 0,2 GB, lo que sugiere pesos cuantizados o parciales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Mistral 7B v0.3: un transformer decoder-only con atención de ventana deslizante (sliding window attention), 32 capas, dimensión oculta de 4.096 y 32 cabezas de atención. El modelo base v0.3 incorpora un tokenizador ampliado respecto a las versiones anteriores y una ventana de contexto de 32.000 tokens.

El ajuste fino se realizó con Unsloth y TRL sobre la versión `unsloth/mistral-7b-v0.3-bnb-4bit`, lo que indica un entrenamiento con cuantización de 4 bits (QLoRA o similar) para reducir el consumo de VRAM. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente indica que el entrenamiento fue "2x más rápido" gracias a Unsloth.

## Capacidades

- Generación de texto en inglés, heredada de Mistral 7B v0.3.
- Razonamiento y generación de código básicos, como en el modelo base.
- Parsing de texto estructurado (presumiblemente, según el nombre del modelo; no documentado).
- Soporte de tool calling: no documentado explícitamente en esta ficha.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- **Parsing estructurado de documentos**: el nombre del modelo sugiere un uso orientado a extraer información estructurada de texto; sería adecuado para tareas de extracción de entidades o conversión a JSON si el fine-tuning se validó con datos representativos.
- **Prototipado de pipelines de extracción de información**: al ser un modelo de 7B con licencia Apache 2.0 y pesos ligeros (0,2 GB en el repo), permite iterar rápidamente en entornos con GPU de consumo.
- **Fine-tuning adicional sobre tareas específicas**: al partir de Mistral 7B v0.3 con Unsloth, sirve como punto de partida para nuevos ajustes con QLoRA en una sola GPU de 24 GB.
- **Evaluación comparativa de baselines**: útil como referencia ("baseline") frente a otros parsers basados en LLM en experimentos académicos o internos.
- **Generación de texto en inglés en entornos de bajo presupuesto**: el tamaño reducido del repo y la cuantización permiten desplegarlo en hardware modesto con llama.cpp u Ollama.
- **Investigación sobre técnicas de fine-tuning eficiente**: documenta el uso de Unsloth + TRL sobre Mistral 7B, útil como ejemplo reproducible de flujo de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 0,2 GB, lo que sugiere pesos cuantizados en 4 bits. Para Mistral 7B en 4 bits se estiman aproximadamente 5-6 GB de VRAM en inferencia.
- GPU recomendadas: no disponible; por tamaño del modelo base, una RTX 3090/4090 (24 GB) es suficiente para inferencia en 4 bits y para fine-tuning con QLoRA.
- Cabe en GPU de consumo: probablemente sí en GPUs con 8 GB o más si se usa cuantización de 4 bits, aunque no está confirmado por el autor.
- Opciones de despliegue: transformers (etiqueta confirmada), text-generation-inference (etiqueta confirmada), llama.cpp u Ollama (no confirmado para este repo concreto).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mrbmaryam/Baseline_LLMParser_Mistral_7B | 7B | 32.000 tokens | Apache 2.0 | Hugging Face (0 descargas) |
| mistralai/Mistral-7B-v0.3 | 7B | 32.000 tokens | Apache 2.0 | Hugging Face (ampliamente usado) |
| unsloth/mistral-7b-v0.3-bnb-4bit | 7B (4 bits) | 32.000 tokens | Apache 2.0 | Hugging Face |

El modelo comparado más directo es el Mistral 7B v0.3 original, del que hereda arquitectura y licencia. La diferencia principal es el ajuste fino específico (no documentado) y el tamaño reducido del repo. No hay datos de benchmarks que permitan comparar el rendimiento del fine-tuning frente al modelo base.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe el dataset, la tarea objetivo ni los hiperparámetros del fine-tuning.
- Riesgo de alucinación: inherente a los modelos de 7B, agravado por la falta de evaluación publicada.
- Sesgos conocidos: no documentados; se heredan los del modelo base Mistral 7B v0.3.
- Idioma: solo inglés según la etiqueta; no se garantiza rendimiento en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni evaluación.
- Caveat para producción: sin benchmarks ni validación documentada, no se recomienda su uso en producción sin una evaluación propia exhaustiva.
- Repo con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/mrbmaryam/Baseline_LLMParser_Mistral_7B
- Modelo base en Unsloth: https://huggingface.co/unsloth/mistral-7b-v0.3-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
