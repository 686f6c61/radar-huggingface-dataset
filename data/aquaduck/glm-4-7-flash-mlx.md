# aquaduck/GLM-4.7-Flash-MLX

## Resumen

GLM-4.7-Flash-MLX es una distribucion del modelo GLM-4.7-Flash de Z.ai, empaquetado en formato MLX con cuantizacion 4-bit por aquaduck. El modelo base es un transformer causal de aproximadamente 31.200 millones de parametros (29.943.393.920 segun los safetensors), con 47 capas, atencion GQA (20 cabezas de consulta y 20 de clave-valor) y una dimension oculta de 2048. Su contexto nativo es de 202.752 tokens, lo que lo situa en la gama de modelos con ventana extendida para tareas de documentacion larga y agentes.

La relevancia de este repositorio concreto no esta en los pesos (que provienen del modelo base de Z.ai) sino en el empaquetado: ofrece el modelo completo en MLX 4-bit compatible con mlx-lm y, ademas, shards de capas por punto medio (capas 0-23 y 24-46) pensados para carga por etapas o en multiples nodos dentro de la plataforma Aquaduck Arc. Es una opcion practica para ejecucion local en hardware Apple Silicon, donde MLX aprovecha la memoria unificada y los aceleradores NEON/GPU del chip.

La licencia es MIT, heredada del modelo base, lo que facilita su uso comercial. El repositorio acumula 393 descargas y no tiene likes, y su publicacion se orienta a la integracion con la aplicacion de escritorio de Aquaduck, aunque el fichero completo puede cargarse manualmente con mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal GLM-4.7-Flash (GQA, 20 cabezas Q / 20 KV, 47 capas, hidden dim 2048) |
| Parametros totales | 29.943.393.920 (~31,2B segun model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 202.752 tokens (nativo) |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | multilingue (mismos que el modelo base; lista concreta no disponible) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, mlx-package-v1); shards por capas |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash es un transformer causal con atencion de consultas agrupadas (GQA) de 20 cabezas de consulta y 20 de clave-valor, 47 capas y dimension oculta de 2048. El repositorio no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esos datos corresponden a la model card del modelo base de Z.ai, no incluida en la informacion disponible. La etiqueta `glm4_moe_lite` sugiere una variante ligera de la familia GLM-4 con componentes tipo MoE, pero la model card no confirma parametros activos ni el esquema de expertos.

La innovacion de este repositorio es el empaquetado: cuantizacion 4-bit realizada con mlx-lm y division en dos etapas en la capa 24 (maxStages: 2), con ficheros `layers-0-24` y `layers-24-47` que usan indices de fin exclusivos. Los shards no son una nueva cuantizacion ni un fine-tune: son cortes contiguos del modelo completo 4-bit. El fichero `model-00001-of-00004.safetensors` (~16,85 GB) es el modelo completo listo para mlx-lm; los shards (~8,45 GB y ~8,58 GB) solo sirven para carga por etapas en Aquaduck/Arc.

## Capacidades

- Generacion de texto conversacional en modo chat, con plantilla de chat del modelo base (incluye modos thinking e instruct).
- Razonamiento multi-paso y modos de pensamiento segun la documentacion del modelo base.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base, sin evaluaciones propias en este repositorio.
- Soporte multilingue (idiomas concretos no disponibles en la informacion proporcionada).
- Contexto largo de 202.752 tokens para documentos extensos y conversaciones multi-turno.
- Carga por etapas y en multiples nodos mediante shards de capas (solo en el ecosistema Aquaduck Arc).
- Tool calling y function calling: no confirmado en la informacion disponible; depende de la model card del modelo base.

## Casos de uso

- Asistente conversacional local en Mac: cargar `model-00001-of-00004.safetensors` con mlx-lm en un equipo Apple Silicon para un chatbot de escritorio con contexto de hasta 202.752 tokens, aprovechando la memoria unificada.
- Analisis de documentacion extensa: resumir o extraer informacion de contratos, manuales o bases de codigo que superan los 100.000 tokens en una sola pasada, gracias a la ventana nativa del modelo.
- Generacion de codigo en entornos locales: usar el modelo en modo instruct dentro de un editor o CLI en macOS, sin depender de servicios en la nube, con la licencia MIT para uso interno y comercial.
- Prototipado de agentes multi-paso: emplear el modo thinking del modelo base para tareas de planificacion y razonamiento encadenado en un pipeline local.
- Despliegue por etapas en infraestructura Aquaduck: distribuir los shards `layers-0-24` y `layers-24-47` entre dos nodos o etapas de carga para reducir el pico de memoria por dispositivo.
- Evaluacion comparativa de cuantizaciones: usar el 4-bit MLX como referencia para medir la degradacion de calidad frente a precisiones mayores del modelo base en tareas de generacion y razonamiento.
- Traduccion y procesamiento multilingue: tareas de traduccion o reescritura en varios idiomas, sujetas a la lista real de idiomas del modelo base (no disponible aqui).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay evaluaciones separadas para el MLX alojado ni para los shards, y remite a la model card de zai-org/GLM-4.7-Flash.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero completo 4-bit ocupa ~16,85 GB; se recomienda al menos 20-24 GB de memoria unificada para margen de contexto y cache KV.
- Los shards reducen el pico por etapa a ~8,45 GB y ~8,58 GB, pero no son modelos completos ejecutables de forma independiente con mlx-lm estandar.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (familias M-series Pro/Max/Ultra); no se documenta soporte para A100, H100 ni RTX 4090, ya que MLX esta orientado a hardware Apple.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con suficiente memoria unificada; no aplica a GPU NVIDIA de consumo en este formato.
- Opciones de despliegue: mlx-lm para el fichero completo; aplicacion de escritorio Aquaduck para carga automatica y por etapas. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-MLX (este repo) | ~31,2B | 202.752 | 4-bit MLX | MIT | Hugging Face, app Aquaduck |
| GLM-4.7-Flash (base, zai-org) | ~31,2B | 202.752 | original (mayor precision) | MIT | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables concretos en la informacion proporcionada; la unica comparacion fiable es con el modelo base, del que este repositorio hereda capacidades y licencia pero introduce cuantizacion 4-bit y empaquetado por capas.

## Limitaciones y advertencias

- La cuantizacion 4-bit puede degradar la calidad respecto a las versiones de mayor precision del modelo base.
- Los shards `layers-*-*/model.safetensors` no son modelos completos: no funcionan como drop-in en mlx-lm estandar y solo sirven para carga por etapas en Aquaduck/Arc.
- Es obligatorio usar la plantilla de chat del modelo base (incluidos los modos thinking e instruct); otros formatos no funcionaran correctamente.
- Sesgos y riesgos de alucinacion: los mismos que el modelo base de Z.ai, no documentados en este repositorio.
- Idiomas concretos no disponibles; el soporte multilingue se hereda del modelo base sin lista verificada.
- Licencia MIT permite uso comercial, pero se recomienda revisar la model card del modelo base por si incluye orientaciones adicionales de uso.
- No hay evaluaciones propias del MLX ni de los shards; el rendimiento real en tareas concretas debe validarse por el usuario.
- El repositorio esta pensado para la aplicacion de escritorio Aquaduck; la carga manual requiere conocer mlx-lm y el formato de pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aquaduck/GLM-4.7-Flash-MLX
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Fuente de cuantizacion MLX: https://huggingface.co/zai-org/GLM-4.7-Flash
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Perfil del autor: https://huggingface.co/aquaduck
