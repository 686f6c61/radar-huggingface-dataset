# bdubxdev/DeepQwen3.8-R1-FlashNext-14B-MCFT-GGUF

## Resumen

DeepQwen3.8-R1-FlashNext-14B-MCFT-GGUF es un modelo de lenguaje conversacional de 14.770.033.664 parámetros (aproximadamente 14,8 mil millones), publicado por el usuario bdubxdev en Hugging Face. Se trata de un fine-tuning sobre DeepSeek-R1-Distill-Qwen-14B, que a su vez es un destilado de DeepSeek-R1 sobre la arquitectura Qwen2 de 14B. El autor lo distribuye únicamente en formato GGUF, cuantizado y listo para su uso con llama.cpp y herramientas compatibles.

El modelo se presenta como un "MotorClaw FineTune" (MCFT) y su nombre comercial mezcla referencias a DeepSeek-R1, Qwen y un supuesto "Qwen3.8-Flash-Next". El dataset de ajuste fino declarado es Jackrong/Qwen3.8-Flash-Next-Distill. La model card es extremadamente escueta: no documenta el proceso de entrenamiento, hiperparámetros, composición del dataset ni evaluación alguna. La información disponible se limita a los metadatos del repositorio y a las instrucciones de uso con llama.cpp.

Por su tamaño y su linaje (Qwen2 de 14B con capacidad de razonamiento al estilo DeepSeek-R1), el modelo encaja en el segmento de modelos locales de gama media-alta, aptos para GPU de consumo con cuantizaciones agresivas. Su relevancia práctica es limitada dado que no hay benchmarks publicados, la licencia no está declarada y el número de descargas es bajo (273), lo que desaconseja su uso en producción sin una evaluación propia previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2, linaje DeepSeek-R1-Distill-Qwen-14B) |
| Parámetros totales | 14.770.033.664 (~14,8B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16 y Q4_K_M (los dos únicos ficheros publicados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no incluidos en el repo; el recuento de parámetros se obtuvo de los safetensors del modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2 (transformer decoder-only con atención causal, RoPE y normalización RMSNorm), heredada de DeepSeek-R1-Distill-Qwen-14B, que fue destilado a partir de DeepSeek-R1 sobre Qwen2-14B. Sobre esa base, el autor aplica un fine-tuning adicional ("MotorClaw FineTune") usando el dataset Jackrong/Qwen3.8-Flash-Next-Distill. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o SFT.

La conversión a GGUF se realizó con Unsloth, según declara la model card. No hay información sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El modelo conserva presumiblemente el comportamiento de razonamiento del destilado de DeepSeek-R1, que emplea etiquetas think para separar el razonamiento interno de la respuesta final, aunque la model card no lo confirma explícitamente.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta "conversational" del repositorio.
- Razonamiento paso a paso heredado del linaje DeepSeek-R1 (etiquetas think), no verificado en la información disponible.
- Inferencia local mediante llama.cpp, con soporte de plantillas de chat vía el flag `--jinja`.
- Compatibilidad declarada con endpoints (tag "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (visión, audio, thinking mode explícito): no disponible.

## Casos de uso

- Asistente conversacional local: al distribuirse en GGUF Q4_K_M, puede ejecutarse en estaciones de trabajo sin conexión mediante llama.cpp, útil para prototipos de chat privados donde no se requiere garantía de licencia.
- Experimentación con modelos de razonamiento destilados: sirve para estudiar el comportamiento de las etiquetas think en un destilado de 14B ajustado, comparándolo con el DeepSeek-R1-Distill-Qwen-14B original.
- Evaluación de fine-tunes comunitarios: útil como caso de estudio de la calidad de los ajustes publicados por la comunidad frente a los modelos base oficiales.
- Generación de texto en pipelines de llama.cpp: integrable vía `llama-cli` o la API compatible de llama.cpp para tareas de generación por lotes en local.
- Desarrollo y pruebas de plantillas de chat: el flag `--jinja` permite validar plantillas de conversación y formatos de prompt en un modelo de 14B.
- Docencia y formación: adecuado para demostrar el flujo completo de cuantización GGUF con Unsloth y su despliegue con llama.cpp en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero F16 ocupa aproximadamente 29,5 GB (14,77B × 2 bytes), por lo que requiere unos 30-32 GB de VRAM o memoria unificada. El fichero Q4_K_M ocupa aproximadamente 9-10 GB, con un requisito de VRAM de unos 10-12 GB incluyendo overhead de contexto.
- GPU recomendadas: para Q4_K_M, RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 3090 (24 GB) o Apple Silicon con 16 GB o más de memoria unificada. Para F16, A100 40 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, en cuantización Q4_K_M con GPUs de 12 GB o más; el F16 no cabe en GPUs de consumo de una sola tarjeta.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM ni TGI para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepQwen3.8-R1-FlashNext-14B-MCFT | ~14,8B | no disponible | no disponible | GGUF (F16, Q4_K_M) | Hugging Face, 273 descargas |
| DeepSeek-R1-Distill-Qwen-14B | ~14,8B | 128K (según model card del original) | MIT (modelo original) | safetensors, GGUF | Hugging Face, ampliamente distribuido |
| Qwen2.5-14B-Instruct | ~14,8B | 128K | Apache 2.0 | safetensors, GGUF | Hugging Face, oficial |

La comparación con el original DeepSeek-R1-Distill-Qwen-14B es la más directa: este fine-tune parte de él, pero no documenta mejoras medibles ni licencia. Frente a Qwen2.5-14B-Instruct, la diferencia clave es la trazabilidad y el soporte oficial, ausentes en este modelo.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; hay que asumir las restricciones del modelo base (DeepSeek-R1-Distill-Qwen-14B es MIT, pero el fine-tune no lo especifica).
- Ausencia total de benchmarks: no hay evidencia de que el fine-tuning mejore al modelo base; puede incluso degradarlo.
- Model card mínima: sin información sobre dataset, hiperparámetros, idiomas ni contexto, lo que impide evaluar su idoneidad.
- Riesgo de alucinación: inherente a los modelos de 14B destilados, agravado por la falta de evaluación.
- Idiomas no declarados: no se puede garantizar un rendimiento adecuado en castellano.
- Solo dos cuantizaciones publicadas (F16 y Q4_K_M): sin opciones intermedias como Q5_K_M o Q8_0.
- Bajo número de descargas (273) y cero likes: escasa validación por parte de la comunidad.
- Nombre comercial engañoso ("Qwen3.8", "FlashNext") que no corresponde a ningún modelo oficial de Qwen ni de DeepSeek; conviene tratarlo como un fine-tune comunitario no verificado.

## Enlaces

- Hugging Face: https://huggingface.co/bdubxdev/DeepQwen3.8-R1-FlashNext-14B-MCFT-GGUF
- Modelo original referenciado: https://huggingface.co/unsloth/DeepSeek-R1-Distill-Qwen-14B-GGUF
- Dataset de fine-tuning: https://huggingface.co/datasets/Jackrong/Qwen3.8-Flash-Next-Distill
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
