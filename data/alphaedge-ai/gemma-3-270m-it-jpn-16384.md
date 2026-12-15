# alphaedge-ai/gemma-3-270m-it-jpn-16384

## Resumen

`gemma-3-270m-it-jpn-16384` es una version podada (trimmed) de `google/gemma-3-270m-it`, publicada por el usuario `alphaedge-ai` en Hugging Face. El modelo aplica la tecnica de trimming de vocabulario descrita por Loick Bourdois et al. para reducir el vocabulario del tokenizador de 262.144 a 16.384 tokens, seleccionando los tokens mas frecuentes en un corpus de japones. El resultado es un modelo un 58,67% mas pequeno en numero de parametros (110.811.776 frente a 268.098.176) y con un repo de apenas 0,2 GB.

El objetivo es ofrecer un modelo de generacion de texto conversacional especializado en japones con una huella de memoria mucho menor, adecuado para entornos con recursos limitados o para despliegues en el borde. Al eliminar tokens poco frecuentes en japones, el modelo pierde cobertura en otros idiomas, por lo que su uso queda restringido practicamente al japones.

La relevancia actual reside en que demuestra una via practica de compresion de modelos pequenos mediante reduccion de vocabulario, sin reentrenar desde cero, manteniendo el comportamiento del modelo base dentro del idioma objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text) |
| Parametros totales | 110.811.776 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base es cuantizable, pero no se detallan formatos en la model card) |
| Idiomas soportados | japones (ja) |
| Licencia | Gemma Terms of Use (licencia gemma) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` de Gemma 3, un transformer decoder-only con atencion por capas y normalizacion RMSNorm, tal como se describe en el informe tecnico de Gemma 3 (arXiv:2503.19786). No se ha reentrenado el modelo: se parte de los pesos de `google/gemma-3-270m-it` y se aplica trimming de vocabulario.

El proceso de trimming consiste en identificar los 16.384 tokens mas relevantes para el japones a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, eliminar el resto del vocabulario y recortar en consecuencia las matrices de embedding y de proyeccion de salida (lm_head). Esto reduce el vocabulario un 93,75% y el total de parametros un 58,67%. No se especifica si hubo ajuste fino posterior al recorte de pesos.

## Capacidades

- Generacion de texto conversacional en japones (formato chat con `apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredadas del modelo base `-it`.
- Generacion de codigo y matematicas de forma limitada, condicionada al vocabulario japones reducido.
- Soporte multilingue muy restringido: solo japones de forma fiable; otros idiomas pueden degradarse por la eliminacion de tokens.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la model card.
- No se documentan capacidades de vision, audio ni multimodalidad (el modelo es solo texto).

## Casos de uso

- Asistentes conversacionales en japones en dispositivos con poca memoria: el modelo ocupa 0,2 GB en safetensors, por lo que cabe en moviles, Raspberry Pi o navegadores mediante cuantizacion adicional.
- Clasificacion y etiquetado de texto japones en pipelines de bajo coste: su tamano reducido permite ejecutarlo en CPU para tareas de preprocesado o moderacion.
- Generacion de respuestas cortas en chatbots de atencion al cliente en japones, con latencia baja al tener solo 110M de parametros.
- Prototipado rapido de aplicaciones NLP en japones sin necesidad de GPU dedicada.
- Filtrado o resumen de documentos japoneses en entornos con restricciones de memoria (edge computing, contenedores pequenos).
- Fine-tuning ligero en japones: al tener menos parametros y vocabulario reducido, el ajuste es mas rapido y cabe en una sola GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,22 GB de pesos mas overhead de activaciones; en la practica cabe en cualquier GPU con 1 GB o menos.
- En cuantizacion de 8 bits o 4 bits (si se aplica con herramientas estandar como llama.cpp o bitsandbytes) el modelo puede ocupar menos de 100 MB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en RTX 3060 o superiores, y en GPUs integradas.
- Cabe en GPU consumer sin problema (cualquier RTX, GTX o incluso iGPU).
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documenta GGUF ni Ollama, aunque podria convertirse.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-jpn-16384 | 110.811.776 | 16.384 | no disponible | ja | Gemma |
| google/gemma-3-270m-it | 268.098.176 | 262.144 | no disponible | multilingue | Gemma |
| Modelos trimmed similares de lbourdois | no disponible | variable | no disponible | segun idioma | segun base |

La comparativa directa es con el modelo base: el trimmed reduce parametros un 58,67% y vocabulario un 93,75%, a cambio de perder cobertura multilingue. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo solo es fiable en japones; el rendimiento en otros idiomas puede degradarse gravemente por la eliminacion de tokens.
- Riesgo de alucinacion heredado del modelo base de 270M de parametros, acentuado por el recorte de vocabulario.
- No se han publicado benchmarks que validen la calidad tras el trimming.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y requiere aceptar dichos terminos; el modelo no esta afiliado ni respaldado por Google.
- No se documenta la longitud de contexto soportada tras el trimming.
- El modelo tiene muy pocas descargas (41) y ningun like, por lo que no hay validacion comunitaria.
- No se documenta si el recorte de pesos introduce inestabilidades numericas en la proyeccion de salida.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-jpn-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Informe tecnico Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso Gemma: https://ai.google.dev/gemma/terms
