# aquaduck/Qwen3-14B-MLX

## Resumen

aquaduck/Qwen3-14B-MLX es un paquete de pesos derivado de Qwen/Qwen3-14B, publicado por el usuario aquaduck en Hugging Face. Consiste en una cuantizacion a 4 bits en formato MLX del modelo base de 14,8B de parametros, junto con shards por capas (layer shards) pensados para carga por etapas o en multiples nodos mediante el formato propietario aqd mlx-package-v1. No es un fine-tune ni una nueva cuantizacion: los pesos provienen de Qwen Team / Alibaba Cloud y la cuantizacion MLX de la distribucion oficial del modelo base.

El modelo resuelve el problema de ejecutar un LLM de ~14,8B en hardware Apple Silicon usando la libreria MLX, reduciendo el peso en disco a aproximadamente 8,31 GB para el fichero completo en 4 bits. Su relevancia radica en la posibilidad de cargar el modelo en dos etapas (capas 0-19 y 20-39) para entornos con memoria limitada o despliegues multi-nodo, aunque esos shards no son modelos completos utilizables con mlx-lm estandar.

La arquitectura subyacente es un transformer causal Qwen3 con 40 capas, atencion GQA (40 cabezas Q y 8 KV) y dimension oculta de 5120, con una ventana de contexto nativa de 32.768 tokens. Se distribuye bajo licencia Apache 2.0 y esta orientado a generacion de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen3 (GQA: 40 Q / 8 KV heads, 40 capas, hidden dim 5120) |
| Parametros totales | 14,8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (nativa) |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | Multilingue (segun el modelo base; sin listado explicito) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX, 4 bits, con shards por capas) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-14B: un transformer causal de tipo decoder-only con 40 capas, dimension oculta de 5120 y atencion Grouped-Query Attention con 40 cabezas de consulta y 8 de clave-valor. El repositorio no introduce cambios arquitectonicos ni reentrenamiento alguno; su aportacion es exclusivamente de empaquetado.

En cuanto al entrenamiento, no se ha realizado ninguno en este repositorio: los pesos originales provienen de Qwen Team / Alibaba Cloud y la cuantizacion a 4 bits en formato MLX se ingiere de la distribucion oficial del modelo base. No se aportan datos sobre tokens de entrenamiento, composicion del dataset ni procesos de RLHF/DPO en la informacion disponible. La innovacion tecnica del repo es el particionado en shards de capas contiguas con indices de fin exclusivo (layers-0-20 y layers-20-40), orientado a carga por etapas en el formato aqd mlx-package-v1, con un maximo de dos etapas.

## Capacidades

- Generacion de texto conversacional en modo instruct y modo thinking, siempre que se aplique la plantilla de chat del modelo base.
- Razonamiento multi-paso con etiquetas think, segun la documentacion de Qwen/Qwen3-14B.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base; sin evaluaciones propias publicadas en este repo).
- Soporte multilingue segun el modelo base, sin listado de idiomas en este repositorio.
- Compatibilidad con mlx-lm para el fichero completo en 4 bits.
- Carga por etapas o multi-nodo mediante los shards de capas, solo con clientes compatibles Aquaduck (CLI o Desktop App).
- No se documentan en esta ficha capacidades de vision, audio ni tool calling especificas mas alla de las del modelo base.

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar el fichero completo model-00001-of-00002.safetensors (~8,31 GB) con mlx-lm en un Mac con memoria unificada suficiente, obteniendo un asistente conversacional de 14,8B sin depender de la nube.
- Prototipado de aplicaciones conversacionales: usar el modelo en modo instruct con la plantilla de chat de Qwen3 para construir chatbots de uso interno con contexto de hasta 32.768 tokens.
- Carga por etapas en equipos con memoria limitada: dividir la carga en los shards layers-0-20 (~4,15 GB) y layers-20-40 (~4,59 GB) mediante un cliente Aquaduck para reducir el pico de memoria durante la inicializacion.
- Despliegue multi-nodo o distribuido: emplear los shards midpoint en un entorno con dos nodos o dispositivos, cargando 20 capas en cada uno con el formato aqd mlx-package-v1.
- Evaluacion comparativa de cuantizacion: medir la degradacion de calidad del modelo 4 bits MLX frente a las versiones de mayor precision de Qwen3-14B en tareas de generacion y razonamiento.
- Generacion de codigo asistida en local: aprovechar las capacidades del modelo base para autocompletado y explicacion de codigo dentro de un flujo de desarrollo en Mac, sin enviar codigo a servicios externos.
- Experimentacion academica con sharding por capas: investigar el rendimiento de la carga escalonada de modelos cuantizados por capas en pipelines de investigacion sobre inferencia distribuida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay evaluaciones separadas para el MLX alojado ni para los shards, y remite a la model card de Qwen/Qwen3-14B.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero completo 4 bits ocupa ~8,31 GB en disco; se requiere memoria unificada disponible del orden de 9-10 GB como minimo practico para la carga y generacion (estimacion orientativa, no verificada en la informacion).
- GPU recomendadas: hardware Apple Silicon con MLX (Mac con chip M-series); no se documentan requisitos para GPU NVIDIA.
- Shards individuales: layers-0-20 (~4,15 GB) y layers-20-40 (~4,59 GB) reducen el pico por etapa, pero no son ejecutables como modelos completos con mlx-lm estandar.
- Opciones de despliegue: mlx-lm para el fichero completo; Aquaduck CLI o Aquaduck Desktop App para carga por etapas con el formato mlx-package-v1.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aquaduck/Qwen3-14B-MLX | 14,8B | 32.768 | 4 bits MLX + shards | Apache 2.0 | Hugging Face (repo MLX) |
| Qwen/Qwen3-14B | 14,8B | 32.768 | pesos originales (mayor precision) | Apache 2.0 | Hugging Face (modelo base oficial) |
| Otros derivados MLX 4 bits de Qwen3-14B | 14,8B | 32.768 | 4 bits MLX | Apache 2.0 | Hugging Face (no disponible en esta busqueda) |

La diferencia principal frente al modelo base es la cuantizacion a 4 bits y el empaquetado en shards; el contexto, parametros y licencia son identicos. No se dispone de datos de rendimiento comparado en la informacion disponible.

## Limitaciones y advertencias

- Mismos sesgos y riesgos que Qwen/Qwen3-14B; la model card lo indica explicitamente.
- La cuantizacion a 4 bits puede degradar la calidad frente a las versiones de mayor precision del modelo base.
- Los shards por capas no son modelos completos: no funcionan con mlx-lm estandar y solo son utilizables con clientes compatibles Aquaduck.
- Es obligatorio aplicar la plantilla de chat del modelo base (incluidos los modos thinking e instruct); otras plantillas producen resultados incorrectos.
- Licencia Apache 2.0 heredada; deben respetarse tambien las indicaciones de uso de la model card de Qwen/Qwen3-14B.
- Riesgo de alucinacion propio de un LLM de 14,8B; no se han publicado evaluaciones especificas de este paquete.
- Repo con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de validacion comunitaria.
- No se dispone de listado explicito de idiomas soportados en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aquaduck/Qwen3-14B-MLX
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3-14B
- Cuantizacion MLX de origen: https://huggingface.co/Qwen/Qwen3-14B (tag 4bit)
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Cliente Aquaduck: https://aquaduck.ai/download
- Perfil del autor: https://huggingface.co/aquaduck
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada.
