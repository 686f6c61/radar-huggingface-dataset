# goodmai/Huihui-Qwen3.8-27B-abliterated-mlx-4Bit

## Resumen

Huihui-Qwen3.8-27B-abliterated-mlx-4Bit es una cuantizacion en formato MLX de 4 bits del modelo huihui-ai/Huihui-Qwen3.8-27B-abliterated, un derivado "abliterated" (sin rechazo de contenido) de la familia Qwen3. El repositorio lo publica el usuario goodmai y el propio autor de la model card indica que la conversion a MLX se realizo con mlx-lm 0.31.2 a partir del repositorio AutisticAF/Huihui-Qwen3.8-27B-abliterated-mlx-4Bit.

El modelo esta orientado a ejecucion local en Apple Silicon mediante MLX, con un pipeline declarado de image-text-to-text, lo que sugiere capacidad multimodal de entrada de imagen y texto. Su relevancia practica radica en ofrecer un modelo de aproximadamente 27.000 millones de parametros (segun el nombre del repositorio, dato no verificado) comprimido a 4 bits para caber en memoria unificada de equipos Mac con GPU integrada, con una licencia Apache 2.0.

El repositorio ocupa 15,2 GB, lo que es coherente con pesos de 4 bits de un modelo de ese tamano. No se dispone de informacion detallada sobre arquitectura interna, datos de entrenamiento ni evaluaciones en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Qwen3, tags indican qwen3_5) |
| Parametros totales | no disponible (el nombre del repo indica 27B, dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (safetensors), cuantizado a 4 bits |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Los tags del repositorio apuntan a la familia Qwen3 (con la etiqueta qwen3_5) y al pipeline image-text-to-text, lo que indica un modelo multimodal de entrada de imagen y texto. El modelo base es huihui-ai/Huihui-Qwen3.8-27B-abliterated, que a su vez es una variante "abliterated" de un modelo Qwen3 de 27.000 millones de parametros: la tecnica de abliteration modifica los pesos para eliminar direcciones de rechazo, reduciendo las negativas del modelo a peticiones consideradas sensibles.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion a MLX se realizo con mlx-lm 0.31.2, y el repositorio se presenta como conversor del modelo de AutisticAF, que a su vez deriva del modelo de huihui-ai.

## Capacidades

- Generacion de texto conversacional en formato chat (la model card muestra el uso de chat template).
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text declarado).
- Razonamiento y generacion de codigo: capacidades esperables de la familia Qwen3, aunque no documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Comportamiento "uncensored": el modelo ha sido modificado mediante abliteration para reducir rechazos, segun los tags del repositorio.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local en Mac con Apple Silicon: el formato MLX y la cuantizacion a 4 bits permiten cargar el modelo en memoria unificada de equipos Mac, usando mlx-lm o la aplicacion Basalt, sin necesidad de GPU dedicada ni Python en el caso de Basalt.
- Asistente conversacional offline: la model card proporciona un ejemplo de carga con mlx-lm y chat template, adecuado para prototipos de chatbot local con privacidad de datos.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text permite tareas de vision-lenguaje como descripcion de imagenes o preguntas sobre imagenes, siempre que el modelo base conserve esas capacidades tras la cuantizacion.
- Investigacion sobre modelos sin rechazo: util para estudiar el efecto de la abliteration en el comportamiento del modelo y en la calidad de las respuestas.
- Integracion mediante API local compatible con OpenAI y Anthropic: Basalt expone endpoints /v1/* y /v1/messages, lo que permite conectar el modelo a herramientas existentes que hablan esos protocolos.
- Servidor MCP para agentes: Basalt ofrece modo MCP (basalt serve --mcp), util para integrar el modelo en flujos de agentes locales.
- Evaluacion comparativa de cuantizaciones: permite medir la perdida de calidad de la cuantizacion 4 bits frente al modelo base sin cuantizar en tareas de chat y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 15,2 GB, por lo que se necesita al menos esa cantidad de memoria unificada, mas overhead de contexto y KV cache; el valor exacto no esta documentado.
- GPU recomendadas: Apple Silicon exclusivamente, ya que el formato es MLX; no hay soporte documentado para CUDA.
- Cabe en consumer GPU: no en GPUs NVIDIA convencionales por el formato MLX; en Mac con memoria unificada de 24 GB o superior es el escenario previsto, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: mlx-lm (pip install mlx-lm), Basalt v0.11.0 o v0.23.0 (macOS 27+, Swift 6.4, Apple Silicon, sin Python), con servidor REST compatible con OpenAI y Anthropic y modo MCP.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| goodmai/Huihui-Qwen3.8-27B-abliterated-mlx-4Bit | 27B (segun nombre, no verificado) | no disponible | MLX 4 bits | apache-2.0 | Cuantizado, abliterated, Apple Silicon |
| AutisticAF/Huihui-Qwen3.8-27B-abliterated-mlx-4Bit | 27B (segun nombre, no verificado) | no disponible | MLX 4 bits | no disponible | Repositorio upstream de la conversion MLX |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27B (segun nombre, no verificado) | no disponible | safetensors (formato original) | no disponible | Modelo base abliterated sin cuantizar |

Los datos de rendimiento comparativo no estan disponibles.

## Limitaciones y advertencias

- La abliteration elimina direcciones de rechazo, lo que puede aumentar la probabilidad de generar contenido sensible o inapropiado; requiere filtros y politicas de uso en produccion.
- La cuantizacion a 4 bits introduce perdida de calidad frente al modelo original, no cuantificada en la informacion disponible.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de alucinacion.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a CUDA sin reconversion.
- La licencia apache-2.0 se declara en el repositorio, pero la model card advierte que cada repositorio de modelo lleva su propia licencia de pesos; conviene verificar la del modelo base antes de uso comercial.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se documentan capacidades de tool calling, agentes ni modo de pensamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goodmai/Huihui-Qwen3.8-27B-abliterated-mlx-4Bit
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Repositorio upstream MLX: https://huggingface.co/AutisticAF/Huihui-Qwen3.8-27B-abliterated-mlx-4Bit
- Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Web de Basalt: https://bas-alt.vercel.app
- Indice de agentes (llms.txt): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- Lanzador de un clic: https://goodmai-run-with-basalt.static.hf.space/
