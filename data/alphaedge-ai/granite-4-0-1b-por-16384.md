# alphaedge-ai/granite-4.0-1b-por-16384

## Resumen

`alphaedge-ai/granite-4.0-1b-por-16384` es una versión "trimmed" del modelo `ibm-granite/granite-4.0-1b` de IBM, optimizada específicamente para portugués mediante reducción del vocabulario. El autor, alphaedge-ai, aplica la técnica de trimming descrita por Hugging Face para recortar el vocabulario original de 100.352 tokens hasta 16.384 tokens, eliminando los tokens poco frecuentes en portugués.

El resultado es un modelo un 10,54% más pequeño en número de parámetros (1.459.783.680 frente a 1.631.750.144) y con una huella de memoria notablemente inferior, manteniendo un comportamiento esperado similar al original en tareas en portugués. La reducción del vocabulario es del 83,67%, lo que impacta directamente en el tamaño de la matriz de embeddings y en la memoria necesaria para inferencia.

Es relevante porque demuestra una vía práctica de especialización lingüística de modelos pequeños: en lugar de reentrenar, se recorta el vocabulario usando un corpus de minería de 200.000 textos en portugués del dataset `lbourdois/fineweb-2-trimming`. El modelo conserva la arquitectura híbrida GraniteMoE del original y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (transformer híbrido MoE, segun tag del Hub) |
| Parametros totales | 1.459.783.680 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no especificada en la informacion) |
| Idiomas soportados | portugues (pt) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `granitemoehybrid` del `ibm-granite/granite-4.0-1b` original, un transformer híbrido con componentes MoE según la etiqueta del Hub. No se dispone de detalles adicionales sobre el número de capas, dimensión de atención, número de expertos ni longitud de contexto en la información proporcionada.

El proceso de adaptación no es un reentrenamiento completo, sino un trimming de vocabulario: se minaron 200.000 textos en portugués del dataset `lbourdois/fineweb-2-trimming` para determinar qué tokens del vocabulario original de 100.352 son relevantes en portugués, y se recortó el vocabulario a 16.384 tokens. Esto reduce los parámetros totales en un 10,54% y el tamaño del vocabulario en un 83,67%. No se indica si hubo ajuste fino posterior tras el recorte, ni datos sobre RLHF, DPO o composición del dataset de entrenamiento original.

## Capacidades

- Generación de texto conversacional en portugués, con plantilla de chat aplicable mediante `apply_chat_template`.
- Razonamiento y generación de texto general en portugués, heredado del modelo base Granite 4.0.
- Soporte de conversaciones multi-turno mediante formato de chat (roles user/assistant).
- Capacidades multilingües limitadas: el modelo está especializado en portugués y puede degradarse en otros idiomas porque se eliminaron tokens poco frecuentes en portugués.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Generación de texto en portugués en entornos con memoria limitada: al reducir el vocabulario a 16.384 tokens, el modelo ocupa menos memoria en la matriz de embeddings, lo que permite desplegarlo en GPUs de gama media o incluso en CPU con cuantización adicional.
- Asistentes conversacionales en portugués: el modelo soporta plantillas de chat y conversaciones multi-turno, adecuado para chatbots de atención al cliente en portugués con requisitos de latencia bajos.
- Prototipado rápido en investigación: un modelo de 1,46B parámetros con licencia Apache 2.0 permite experimentar con fine-tuning y evaluación en portugués sin costes de licencia.
- Generación de contenido en portugués (resúmenes, redacción, paráfrasis): el modelo base Granite 4.0 está orientado a generación de texto y conversación, y el recorte preserva los tokens frecuentes en portugués.
- Despliegue en edge o entornos con recursos restringidos: el menor tamaño de pesos (repo de 2,9 GB en safetensors) facilita la carga en dispositivos con VRAM limitada.
- Evaluación comparativa de técnicas de trimming: sirve como caso de estudio reproducible para medir el impacto del recorte de vocabulario en calidad de generación en portugués frente al modelo original.
- Integración en pipelines de generación de texto con `transformers`: el código de uso está documentado y es compatible con la librería estándar, lo que facilita su incorporación en flujos existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,46B parámetros en safetensors (repo de 2,9 GB), la inferencia en fp16 requeriría aproximadamente 3 GB de VRAM más overhead de activaciones y KV cache.
- GPU recomendadas: no especificadas en la información; por tamaño, cabría en GPUs consumer como RTX 3060 (12 GB), RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en consumer GPU: sí, previsiblemente en GPUs con 6-8 GB o más en fp16; con cuantización adicional podría caber en GPUs de 4 GB, aunque no se documentan cuantizaciones disponibles.
- Opciones de despliegue: `transformers` (documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/granite-4.0-1b-por-16384 | 1.459.783.680 | no disponible | pt | apache-2.0 | Trimmed, vocabulario 16.384 |
| ibm-granite/granite-4.0-1b | 1.631.750.144 | no disponible | no disponible | apache-2.0 | Modelo base original, vocabulario 100.352 |
| Otros modelos de ~1B en portugués | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información |

## Limitaciones y advertencias

- El modelo está especializado en portugués; el rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens poco frecuentes en portugués del vocabulario.
- La reducción del vocabulario puede afectar a la tokenización de términos técnicos, nombres propios o código que usen caracteres o secuencias poco frecuentes en portugués.
- Riesgo de alucinación inherente a los modelos de lenguaje de 1,46B parámetros; no se han publicado evaluaciones de fidelidad.
- No se documentan sesgos conocidos específicos en la información disponible.
- La longitud de contexto no está especificada; no debe asumirse una ventana concreta sin verificar la del modelo base.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero deben cumplirse las condiciones de la licencia.
- El modelo tiene pocas descargas (63) y 0 likes en el Hub, lo que indica validación comunitaria limitada; conviene evaluarlo antes de usarlo en producción.
- No se documentan cuantizaciones ni formatos alternativos (GGUF), lo que puede complicar el despliegue en herramientas como llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/granite-4.0-1b-por-16384
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Repositorio Granite 4.0: https://github.com/ibm-granite/granite-4.0-language-models
