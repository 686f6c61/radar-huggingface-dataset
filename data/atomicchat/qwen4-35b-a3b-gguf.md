# AtomicChat/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo mezcla de expertos (MoE) desarrollado por Qwen (Alibaba), capaz de procesar entradas de imagen y texto y generar texto. La versión aquí descrita es una cuantización GGUF realizada por AtomicChat, pensada para ejecución local con llama.cpp y con la aplicación Atomic Chat. El modelo base combina una arquitectura MoE con un cabezal de predicción multi-token y una tabla de búsqueda n-gram propia de Qwen4, lo que permite decodificación especulativa integrada.

La relevancia de esta ficha radica en que AtomicChat distribuye cuantizaciones dinámicas (AD) que incluyen la tabla n-gram y el cabezal de predicción multi-token, de modo que llama.cpp puede leer filas de la tabla y pesos de expertos directamente desde el SSD cuando los necesita. Esto permite ejecutar un modelo con 56.376.690.560 parámetros totales en entornos con tan solo 8 GB de RAM, a costa de velocidad.

El pipeline declarado es image-text-to-text, la licencia es Apache 2.0 y el repositorio ocupa 1079,9 GB, albergando múltiples variantes de cuantización. El modelo base es Qwen/Qwen4-35B-A3B, del que no se detallan en la información disponible ni la composición del dataset ni los resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con cabezal de predicción multi-token y tabla n-gram |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible (el nombre indica 35B-A3B, es decir, 3B activos, pero no se confirma en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones dinámicas AD (p. ej. AD-IQ2_XS); también existe una versión MLX 4-bit en otro repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); MLX en repositorio separado |
| Tamano del repo | 1079,9 GB |
| Descargas | 122.171 |
| Likes | 145 |
| Fecha de creacion | 2026-12-04 |
| Ultima actualizacion | 2026-12-06 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con capacidades multimodales de entrada imagen-texto. Según la model card del cuantizador, cada build GGUF incluye dos componentes adicionales respecto a una cuantización convencional: la tabla de búsqueda n-gram de Qwen4 y el cabezal de predicción multi-token del modelo. Estos elementos habilitan mecanismos de decodificación especulativa que aceleran la generación al permitir proponer y verificar varios tokens por paso.

La innovación operativa más destacable de esta distribución es que llama.cpp puede leer bajo demanda filas individuales de la tabla n-gram y pesos de expertos desde el SSD. Esto convierte el almacenamiento local en una extensión de la memoria, permitiendo ejecutar cuantizaciones de 2 bits en máquinas con RAM muy limitada. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imágenes y texto combinados (pipeline image-text-to-text).
- Generación de código: la model card muestra un ejemplo de generación de geometría 3D en Python a partir de una descripción detallada.
- Decodificación especulativa mediante tabla n-gram y cabezal de predicción multi-token integrados en el GGUF.
- Ejecución local con llama.cpp y con la aplicación Atomic Chat.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidades multilingües: no disponible.
- Soporte explícito de tool calling o function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Generación de código creativo y geométrico: el modelo puede producir funciones Python completas que construyen escenas 3D a partir de prompts descriptivos, como demuestra el ejemplo del tranvía de Shanghái de la model card.
- Ejecución local en equipos con poca RAM: gracias a la lectura bajo demanda desde SSD, una cuantización AD-IQ2_XS de 24,23 GB puede ejecutarse bajo un límite de 8 GB de RAM en Linux, adecuado para portátiles modestos con SSD rápido.
- Inferencia en Apple Silicon: la versión MLX 4-bit permite aprovechar la memoria unificada de chips M-series; en un M4 Max con 48 GiB se alcanzaron 77,40 tokens/s.
- Asistentes conversacionales multimodales: al aceptar imagen y texto, puede emplearse para describir, analizar o razonar sobre capturas, diagramas o fotografías en aplicaciones de escritorio.
- Prototipado de agentes con contexto visual: útil en flujos donde el modelo debe interpretar una imagen y generar código o texto a continuación, aunque el soporte de tool calling no está confirmado.
- Despliegue en estaciones de trabajo con CPU: con 16 hilos en un EPYC se obtuvieron 8,26 tokens/s, suficiente para tareas por lotes o generación no interactiva.
- Evaluación de cuantizaciones: el repositorio con múltiples variantes AD permite comparar calidad y velocidad entre niveles de compresión para un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento medidos corresponden a velocidad de inferencia con la cuantización AD-IQ2_XS:

| Entorno | Hardware | RAM / memoria | Velocidad |
|---|---|---|---|
| Linux CPU | EPYC, 16 hilos, lectura desde SSD | límite de 8 GB | 8,26 tokens/s |
| Apple Silicon | M4 Max, memoria unificada | 48 GiB | 77,40 tokens/s |

## Requisitos de hardware

- VRAM/RAM estimada: la cuantización AD-IQ2_XS ocupa 24,23 GB en disco y se ejecutó con un límite de 8 GB de RAM en Linux gracias a la lectura bajo demanda desde SSD.
- GPU recomendadas: no disponible en la información proporcionada; el ejemplo de Apple Silicon usa un M4 Max con 48 GiB de memoria unificada.
- ¿Cabe en GPU de consumidor?: no disponible; el fabricante documenta ejecución en CPU y en Apple Silicon, no en GPUs discretas concretas.
- Opciones de despliegue: llama.cpp, aplicación Atomic Chat, mlx-vlm en Apple Silicon (con la versión MLX 4-bit) y API externa mediante AIMLAPI para la variante Uncensored.
- Almacenamiento: se recomienda SSD local, ya que llama.cpp lee filas de la tabla n-gram y pesos de expertos desde disco según necesidad.
- Latencia y throughput: 8,26 tokens/s en CPU EPYC de 16 hilos con 8 GB de RAM; 77,40 tokens/s en M4 Max con 48 GiB de memoria unificada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos que permitan una comparación rigurosa. Como referencia estructural, el propio repositorio ofrece variantes del mismo modelo base (MLX 4-bit y Uncensored GGUF), pero no modelos de otros fabricantes.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos del modelo base ni sobre evaluación de seguridad.
- Riesgo de alucinación inherente a los modelos generativos; no hay datos publicados que lo cuantifiquen.
- Las cuantizaciones de 2 bits (como AD-IQ2_XS) pueden degradar la calidad respecto a los pesos originales; no se documenta la pérdida exacta.
- La ejecución con lectura desde SSD depende de la velocidad del disco y puede degradar la latencia en almacenamiento lento.
- Idiomas soportados no confirmados; no se garantiza un rendimiento óptimo en castellano.
- Longitud de contexto no disponible, lo que impide planificar cargas de contexto largo.
- Soporte de tool calling y modo thinking no confirmados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B por separado.
- El repositorio ocupa 1079,9 GB; descargar la colección completa requiere espacio de almacenamiento considerable.
- La model card incluye enlaces con parámetros UTM y promocionales; no constituyen aval técnico independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-locally
- Versión MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-MLX-AD-4bit
- Versión Uncensored GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Colección Qwen4 de AtomicChat: https://huggingface.co/collections/AtomicChat/qwen-4-35b-a3b-6b1266868eebb7a64cd95391
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API de la variante Uncensored: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
