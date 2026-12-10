# bdubxdev/Ornith1.5-9b-Qwn38FlNxt-MCFT-GGUF

## Resumen

Ornith1.5-9b-Qwn38FlNxt-MCFT-GGUF es una conversión al formato GGUF del modelo Ornith-1.5-9B, publicada por el usuario bdubxdev. Se trata de un modelo de lenguaje de aproximadamente 9.200 millones de parámetros (9.197.093.888 según los pesos en safetensors del repositorio), derivado de la familia Qwen 3.5 y ajustado mediante un proceso que el autor denomina MCFT, sobre el conjunto de datos Qwen3.8-Flash-Next-Distill de Jackrong. La model card lo etiqueta además como modelo de visión y lenguaje, e incluye un fichero de proyección multimodal (mmproj), lo que indica soporte de entrada de imágenes.

El interés práctico del modelo reside en su formato: al distribuirse como GGUF con cuantizaciones listas para usar, puede ejecutarse con llama.cpp y sus derivados (llama-cli, llama-mtmd-cli) sin necesidad de infraestructura de GPU de datacenter. El repositorio ocupa 34,9 GB e incluye variantes BF16, F16, Q4_K_M y Q8_0, además del proyector multimodal.

La información pública disponible es escasa: el autor no detalla la licencia, los idiomas soportados ni los resultados de evaluación, y el modelo no registra likes pese a superar el millar de descargas. Por tanto, esta ficha se limita a lo verificable en los metadatos y la model card, y marca como no disponible todo aquello que el autor no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (tag `qwen3_5`), con módulo de proyección multimodal para visión; detalles internos no disponibles |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (mmproj), F16, Q4_K_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (generado con Unsloth); safetensors en el modelo original |

## Arquitectura y entrenamiento

El modelo base es Ornith-1.5-9B, de ornith-ai, construido sobre la arquitectura Qwen 3.5 según el tag del repositorio. La model card no describe la arquitectura interna (número de capas, atención, cabezas, uso de atención lineal o decodificación especulativa), por lo que estos detalles deben considerarse no disponibles. La presencia del fichero `Ornith-1.5-9B.BF16-mmproj.gguf` confirma que el modelo incorpora un proyector multimodal para procesar imágenes junto con texto.

El ajuste se realizó sobre el dataset Jackrong/Qwen3.8-Flash-Next-Distill, un conjunto de destilación, mediante un procedimiento que el autor llama MCFT y que no documenta. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. La conversión a GGUF se hizo con Unsloth, que genera los ficheros cuantizados y el proyector multimodal en un formato compatible con llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` del repositorio.
- Procesamiento de imágenes: el repositorio incluye proyector multimodal y la model card indica el uso de `llama-mtmd-cli` para modelos multimodales.
- Razonamiento y generación de código: no documentado explícitamente, pero plausible por su base Qwen 3.5; no confirmado por el autor.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: al distribuirse en GGUF Q4_K_M, puede ejecutarse en un portátil con GPU de consumo mediante llama.cpp u Ollama, lo que permite iterar sobre prompts sin coste de API.
- Análisis de imágenes con descripción textual: el proyector multimodal permite pasar una imagen y obtener una descripción o responder preguntas sobre ella usando `llama-mtmd-cli`, útil para tareas de accesibilidad o catalogación de imágenes.
- Extracción de información de documentos escaneados: combinando la entrada visual con generación de texto, puede transcribir y resumir contenido de capturas o páginas digitalizadas en un flujo local.
- Evaluación de modelos destilados para investigación: al estar ajustado sobre Qwen3.8-Flash-Next-Distill, sirve como banco de pruebas para estudiar el efecto de la destilación en un modelo de 9B dentro de un pipeline de llama.cpp.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, es adecuado para procesar datos sensibles sin enviarlos a servicios externos.
- Integración en herramientas de escritorio: el formato GGUF y la compatibilidad con llama.cpp permiten incrustarlo en aplicaciones de escritorio o plugins que ya usan esta librería, con la opción de elegir Q4_K_M para equipos modestos o Q8_0 para mayor fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M requiere aproximadamente 5-6 GB; Q8_0 en torno a 9-10 GB; F16 alrededor de 18-19 GB; el proyector multimodal añade una cantidad pequeña adicional (no cuantificada en la información disponible).
- GPU recomendadas: RTX 4090 (24 GB) para F16 y Q8_0 con comodidad; RTX 3060/4060 Ti (12-16 GB) para Q8_0; GPUs de 8 GB para Q4_K_M.
- Cabe en GPU de consumo: sí, en Q4_K_M en GPUs de 8 GB o más; Q8_0 en GPUs de 12 GB o más.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama y cualquier frontend compatible con GGUF; también es posible usar el servidor de llama.cpp con la API compatible con OpenAI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith1.5-9b-Qwn38FlNxt-MCFT-GGUF | 9,2B | no disponible | no disponible | GGUF | Este modelo; multimodal |
| Qwen2.5-7B-Instruct (GGUF) | 7,6B | 32K (modelo base) | Apache 2.0 (modelo base) | GGUF | Alternativa consolidada de tamaño similar, solo texto |
| Llama-3.1-8B-Instruct (GGUF) | 8B | 128K (modelo base) | Llama 3.1 Community License | GGUF | Alternativa de tamaño similar, solo texto |
| Gemma-2-9B-it (GGUF) | 9B | 8K (modelo base) | Gemma Terms of Use | GGUF | Alternativa de tamaño similar, solo texto |

La comparación con los modelos de la tabla se basa en el tamaño y el formato de distribución, no en resultados medidos, ya que no hay benchmarks publicados para Ornith1.5-9b. La principal diferencia es su carácter multimodal y su origen en un ajuste destilado no documentado, frente a las licencias y contextos conocidos de las alternativas.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Idiomas soportados no documentados: el rendimiento en castellano no está verificado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a modelos comparables.
- Origen del ajuste poco transparente: el proceso MCFT y el dataset de destilación no están descritos, lo que dificulta evaluar sesgos y calidad.
- Riesgo de alucinación: inherente a los modelos de 9B, especialmente en tareas de razonamiento largo o datos factuales.
- Longitud de contexto desconocida: no se puede planificar su uso en conversaciones o documentos largos sin probarlo empíricamente.
- Repositorio con pocas señales de validación: cero likes y sin discusión pública; el modelo no ha sido revisado por la comunidad.
- Fecha de creación futura en los metadatos (2026): conviene verificar la procedencia del repositorio antes de confiar en él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bdubxdev/Ornith1.5-9b-Qwn38FlNxt-MCFT-GGUF
- Modelo original: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Dataset de ajuste: https://huggingface.co/datasets/Jackrong/Qwen3.8-Flash-Next-Distill
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
