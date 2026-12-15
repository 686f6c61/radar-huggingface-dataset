# alphaedge-ai/gemma-3-1b-it-tha-32768

## Resumen

gemma-3-1b-it-tha-32768 es una variante podada (trimmed) de google/gemma-3-1b-it, publicada por el usuario alphaedge-ai en Hugging Face. El modelo conserva la arquitectura Gemma 3 (transformer denso de la familia Gemma 3) pero reduce el vocabulario del tokenizador de 262.144 a 32.768 tokens mediante la técnica de trimming, lo que elimina el 87,50 % de las entradas del vocabulario y reduce el número de parámetros totales un 26,43 %, pasando de 999.885.952 a 735.644.800 parámetros.

El objetivo del podado es especializar el modelo en tailandés (código de idioma `th`), eliminando los tokens poco frecuentes en ese idioma y reduciendo así la huella de memoria del modelo. El resultado es un modelo conversacional de 1B de parámetros con una ventana de contexto de 32.768 tokens (de ahí el sufijo `-32768` del nombre), pensado para despliegues con recursos limitados en entornos tailandeses.

La relevancia de esta ficha radica en que muestra un caso práctico de trimming aplicado a un modelo instructivo de Gemma 3: un modelo más pequeño y con menor consumo de memoria que mantiene el comportamiento del modelo original en el idioma objetivo, a costa de perder cobertura en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 735.644.800 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (según el nombre del modelo) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base admite cuantización estándar) |
| Idiomas soportados | Tailandés (`th`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamaño del repo 1,5 GB, librería `transformers`, pipeline `text-generation`, 40 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Gemma 3, derivado de google/gemma-3-1b-it mediante la técnica de trimming documentada en el blog de Hugging Face "Introduction to Trimming". El proceso consiste en reducir el vocabulario del tokenizador a 32.768 tokens, seleccionados a partir de la minería de 200.000 textos del conjunto de datos lbourdois/fineweb-2-trimming, y recortar en consecuencia las matrices de embeddings y de proyección de salida del modelo.

No se ha realizado un reentrenamiento completo: el modelo resultante es una versión podada del modelo base instructivo, por lo que conserva el ajuste de instrucciones del original (Gemma 3 1B IT) y la mayor parte de sus pesos. El modelo base Gemma 3 fue entrenado por Google y su informe técnico está disponible en arXiv (2503.19786); los detalles concretos de datos de entrenamiento, RLHF/DPO y composición del dataset del modelo base no se especifican en la información proporcionada para esta variante.

## Capacidades

- Generación de texto conversacional en tailandés, con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones heredados del modelo base instructivo google/gemma-3-1b-it.
- Contexto de 32.768 tokens, adecuado para conversaciones multi-turno y documentos de longitud media.
- Capacidades multilingües limitadas: el podado del vocabulario elimina tokens poco frecuentes en tailandés, por lo que el rendimiento en otros idiomas puede degradarse.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para esta variante (el modelo base Gemma 3 IT sí lo soporta, pero no se documenta aquí).
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades de visión, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente en tailandés: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para mantener el historial de una sesión de soporte y consultar documentación adjunta en el prompt.
- Generación de contenido en tailandés: redacción de textos, resúmenes y respuestas a instrucciones en tailandés con un modelo de 1B de parámetros que cabe en hardware modesto.
- Despliegue en el borde o en servidores con poca memoria: al reducirse un 26,43 % el número de parámetros respecto al original, el modelo ocupa menos memoria y es adecuado para entornos con GPU de gama media o incluso CPU con cuantización.
- Prototipado rápido de asistentes conversacionales en tailandés: el tamaño reducido permite iterar rápidamente en desarrollo y pruebas antes de pasar a modelos mayores.
- Clasificación y extracción de información en tailandés: tareas de etiquetado, resumen o extracción de entidades sobre textos tailandeses dentro de la ventana de contexto.
- Integración en pipelines de `transformers` y `text-generation-inference`: el modelo es compatible con endpoints y con la librería estándar, lo que facilita su incorporación en servicios existentes.
- Fine-tuning ligero en tailandés: al tener menos parámetros en el vocabulario, el ajuste fino con LoRA o adaptadores es más económico en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta las estadísticas de reducción de vocabulario y parámetros (vocabulario de 262.144 a 32.768 tokens, reducción del 87,50 %; parámetros de 999.885.952 a 735.644.800, reducción del 26,43 %) y afirma que el modelo podado "debería comportarse de forma similar al original" en el idioma objetivo, sin cifras de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 1,5 GB de pesos más overhead de activaciones y caché KV; en la práctica, alrededor de 2-3 GB para contextos moderados.
- VRAM estimada con cuantización de 8 bits: aproximadamente 0,8-1 GB de pesos.
- VRAM estimada con cuantización de 4 bits: aproximadamente 0,4-0,6 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16 (RTX 3060, RTX 4060, T4); para cuantización 4/8 bits cabe en GPUs consumer de gama baja e incluso en CPU.
- Cabe en GPU consumer: sí, en la mayoría de GPUs modernas con 4 GB o más de VRAM.
- Opciones de despliegue: `transformers` (documentado en la model card), `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible`), y previsiblemente llama.cpp/Ollama si se generan pesos GGUF, aunque no se documenta en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-it-tha-32768 | 735.644.800 | 32.768 | Tailandés | Gemma Terms of Use | Hugging Face |
| google/gemma-3-1b-it | 999.885.952 | 32.768 (según modelo base) | Multilingüe | Gemma Terms of Use | Hugging Face |
| google/gemma-3-1b-pt | No disponible en la información | No disponible | Multilingüe | Gemma Terms of Use | Hugging Face |

La comparativa principal es con el modelo base google/gemma-3-1b-it: la variante podada reduce parámetros y vocabulario a cambio de especializarse en tailandés. No se dispone de datos de benchmarks que permitan comparar el rendimiento real entre ambos.

## Limitaciones y advertencias

- El podado del vocabulario elimina tokens poco frecuentes en tailandés; el rendimiento en otros idiomas puede degradarse significativamente respecto al modelo original.
- Riesgo de alucinación inherente a un modelo de 1B de parámetros, mayor que en modelos de mayor tamaño.
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan los del modelo base Gemma 3.
- Restricciones de licencia: el uso está gobernado por los Gemma Terms of Use; es necesario revisar sus condiciones para uso comercial y de redistribución.
- El modelo no está afiliado ni respaldado por Google, según indica la propia model card.
- No se han publicado evaluaciones de rendimiento que confirmen la afirmación de que el modelo "debería comportarse de forma similar al original".
- El contexto de 32.768 tokens está indicado en el nombre del modelo, pero no se detalla en la model card cómo se gestiona la ventana deslizante o el attention pattern de Gemma 3 en esta variante.
- Uso en producción: conviene validar el comportamiento en tailandés con conjuntos de evaluación propios antes de desplegar, dado que no hay benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-tha-32768
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe técnico Gemma 3 (arXiv): https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Imagen de estadísticas de trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/gemma-3-1b-it-32768.png
