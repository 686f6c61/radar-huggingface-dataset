# atopagi/qwen3.6-35b-a3b-counselos-sft-merged

## Resumen

`atopagi/qwen3.6-35b-a3b-counselos-sft-merged` es un ajuste fino (SFT) del modelo base `unsloth/Qwen3.6-35B-A3B`, desarrollado por el usuario de Hugging Face atopagi. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 35.951.822.704 parámetros totales, etiquetado en el Hub con el tipo de modelo `qwen3_5_moe` y pipeline `image-text-to-text`, lo que indica que el modelo base tiene capacidades multimodales de entrada (imagen y texto).

El ajuste se realizó con Unsloth y la librería TRL de Hugging Face, según indica la model card, que también afirma que el entrenamiento fue "2x más rápido" con Unsloth. El repositorio ocupa 71,9 GB y se distribuye en formato safetensors bajo licencia Apache 2.0. El modelo está etiquetado únicamente para inglés (`en`).

La relevancia de esta ficha es limitada: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, la model card no documenta el dataset de entrenamiento, hiperparámetros, benchmarks ni el propósito del ajuste ("counselos" sugiere un dominio de consejo o asesoramiento, pero no está confirmado en la documentación). Se trata, por tanto, de un checkpoint de investigación o uso personal sin validación pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), tipo `qwen3_5_moe` según el Hub |
| Parametros totales | 35.951.822.704 (~35,95 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo se publica en safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 71,9 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del checkpoint `unsloth/Qwen3.6-35B-A3B`, que pertenece a la familia Qwen 3.6 en su variante MoE con 35 B de parámetros totales y etiqueta `qwen3_5_moe`. La arquitectura es, por tanto, un transformer con mezcla de expertos, aunque la model card no detalla el número de expertos, el número de parámetros activos por token, la dimensión oculta ni la longitud de contexto nativa. El pipeline declarado (`image-text-to-text`) sugiere que el modelo base acepta entradas de imagen y texto, pero el ajuste no documenta si conserva o modifica esa capacidad.

El entrenamiento se realizó con Unsloth y TRL, según la model card, que menciona un entrenamiento "2x más rápido" con Unsloth sin aportar cifras de tokens, composición del dataset, número de épocas, tasa de aprendizaje ni uso de RLHF/DPO. No hay información sobre la naturaleza del dataset de SFT ni sobre qué comportamiento se pretendía inducir con el sufijo "counselos". Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del Hub.
- Procesamiento de entradas imagen-texto (pipeline `image-text-to-text`), heredado del modelo base; no se confirma que el ajuste preserve esta capacidad.
- Razonamiento, código, matemáticas y capacidades multilingües: no disponibles en la documentación proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente conversacional en inglés de dominio acotado: el modelo puede usarse como chatbot de un solo turno o multi-turno en inglés, aprovechando su etiqueta `conversational` y la licencia Apache 2.0, que permite uso comercial sin restricciones adicionales.
- Prototipado de aplicaciones de asesoramiento ("counseling") en inglés: el nombre del checkpoint sugiere un ajuste orientado a conversaciones de consejo; podría emplearse en demos internas de asesoramiento genérico, siempre que se valide su comportamiento antes de exponerlo a usuarios.
- Experimentación con modelos MoE de ~36 B en entornos de investigación: útil para estudiar el efecto del SFT con Unsloth/TRL sobre un modelo base Qwen 3.6 MoE, comparando el checkpoint ajustado con el base.
- Generación de texto en pipelines de TGI: el tag `text-generation-inference` y `endpoints_compatible` indican compatibilidad con Text Generation Inference, por lo que puede desplegarse en infraestructura estándar de HF Inference Endpoints.
- Evaluación de capacidades multimodales del modelo base: si el ajuste conserva la torre de visión, podría emplearse para tareas image-text-to-text en inglés, como descripción de imágenes o respuesta a preguntas visuales, aunque esto no está verificado.
- Base para futuros ajustes: al estar en safetensors y con licencia Apache 2.0, puede servir como punto de partida para nuevos SFT o DPO en dominios específicos en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia orientativa para un modelo MoE de ~36 B en safetensors (71,9 GB en el repo, lo que implica pesos en bf16/fp16), la carga completa en precisión nativa requeriría del orden de 72 GB de VRAM más overhead de activaciones y KV cache; con cuantización a 8 bits rondaría los 36-40 GB y a 4 bits los 18-22 GB, aunque estas cifras son estimaciones generales y no están confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar despliegue en A100 80 GB, H100 80 GB o múltiples GPU consumer; no hay datos del autor.
- Cabe en GPU consumer: no confirmado; con cuantización agresiva (4 bits) podría caber en GPUs de 24 GB como la RTX 4090, pero no hay cuantizaciones publicadas en el repo.
- Opciones de despliegue: Text Generation Inference (tag `text-generation-inference`), transformers, y potencialmente vLLM o llama.cpp si se generan cuantizaciones; no se documentan recetas de despliegue.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| atopagi/qwen3.6-35b-a3b-counselos-sft-merged | ~35,95 B (MoE) | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| unsloth/Qwen3.6-35B-A3B (modelo base) | ~35,95 B (MoE) | no disponible | no disponible en esta ficha | Hugging Face |
| Qwen3.6-35B-A3B (familia original) | ~35,95 B (MoE) | no disponible | no disponible en esta ficha | no disponible en esta ficha |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoría. La única comparación directa posible es con el modelo base `unsloth/Qwen3.6-35B-A3B`, del que este checkpoint es un ajuste fino SFT.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un SFT sobre un modelo base Qwen, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni evaluación cualitativa publicada.
- Limitaciones de contexto o idioma: el modelo está etiquetado solo para inglés (`en`); no se garantiza un buen rendimiento en castellano u otros idiomas. La longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, conviene verificar la licencia del modelo base `unsloth/Qwen3.6-35B-A3B` por si impone condiciones adicionales.
- Caveats para producción: el checkpoint tiene 0 descargas y 0 likes, no incluye model card detallada (sin dataset, hiperparámetros ni evaluación), y el propósito del ajuste ("counselos") no está documentado. No se recomienda su uso en producción sin una evaluación exhaustiva previa.
- El repositorio ocupa 71,9 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga y despliegue.
- No se publican cuantizaciones, lo que dificulta el despliegue en hardware consumer.

## Enlaces

- Hugging Face: https://huggingface.co/atopagi/qwen3.6-35b-a3b-counselos-sft-merged
- Modelo base: https://huggingface.co/unsloth/Qwen3.6-35B-A3B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): no se proporciona enlace en la información disponible.
