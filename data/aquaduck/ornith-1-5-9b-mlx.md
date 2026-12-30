# aquaduck/Ornith-1.5-9B-MLX

## Resumen

Ornith-1.5-9B-MLX es una redistribucion en formato MLX de 4 bits del modelo de lenguaje causal Ornith-1.5-9B (9.7B parametros) de ornith-ai, publicada por aquaduck. No se trata de un reentrenamiento ni de una nueva cuantizacion: el repositorio aloja el MLX 4bit completo en un unico `model.safetensors` (unos 5.04 GB) y ofrece, ademas, dos shards opcionales cortados en el punto medio de la pila de capas (capa 16) para carga escalonada o distribuida en varios nodos mediante el formato `aqd mlx-package-v1`.

Su relevancia practica radica en el ecosistema Apple Silicon: al estar en MLX, el modelo puede ejecutarse de forma nativa en chips M-series con el runtime mlx-lm, reduciendo el peso de 9.7B parametros a unos 5 GB en disco, lo que permite inferencia local en equipos de consumo con memoria unificada. Conserva la ventana de contexto nativa de 262.144 tokens del modelo base y la licencia MIT, lo que facilita su integracion en flujos de trabajo en produccion y en investigacion.

Es importante subrayar que los shards no son modelos completos: solo tienen sentido con clientes compatibles (Aquaduck CLI o Aquaduck Desktop). Para uso estandar con mlx-lm debe utilizarse el archivo completo `model.safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con GQA (16 cabezas Q / 4 cabezas KV), 32 capas, dimension oculta 4096 |
| Parametros totales | 9.7B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (nativa) |
| Tipos de cuantizacion | 4 bits (MLX); no se documentan otras variantes en este repositorio |
| Idiomas soportados | Multilingue (mismos idiomas que el modelo base; no se listan explicitamente) |
| Licencia | MIT (heredada de ornith-ai/Ornith-1.5-9B) |
| Formato de pesos | safetensors en formato MLX 4bit; paquete `mlx-package-v1` con shards opcionales |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 9.7B parametros con atencion de consultas agrupadas (GQA) con 16 cabezas de consulta y 4 cabezas de clave/valor, 32 capas y una dimension oculta de 4096. La cuantizacion a 4 bits se ha realizado con mlx-lm sobre los pesos originales del modelo base, y no incluye cambios de arquitectura ni reentrenamiento: aquaduck solo aloja y empaqueta los pesos.

Este repositorio no realiza entrenamiento alguno. La informacion sobre datos de entrenamiento, composicion del dataset, numero de tokens, uso de RLHF/DPO u otras innovaciones tecnicas no esta disponible en la model card proporcionada; debe consultarse la del modelo base ornith-ai/Ornith-1.5-9B. El empaquetado en shards divide las 32 capas en dos bloques contiguos (capas 0-15 y 16-31) usando indices finales exclusivos, sin modificar los pesos.

## Capacidades

- Generacion de texto conversacional en modo instruct y modos con etiquetas think, segun la documentacion del modelo base.
- Soporte multilingue equivalente al del modelo base (conjunto de idiomas no detallado).
- Compatible con plantilla de chat del modelo base; otras plantillas no funcionan correctamente.
- Inferencia en Apple Silicon mediante MLX y mlx-lm.
- Carga escalonada o distribuida en varios nodos con el cliente Aquaduck (`aqd mlx-package-v1`).
- Capacidades especificas de razonamiento, codigo, tool calling o agentes: no disponibles en la informacion proporcionada (deben consultarse en la model card del modelo base).

## Casos de uso

- Inferencia local en Mac con Apple Silicon: cargar `model.safetensors` con mlx-lm en un equipo con 16-32 GB de memoria unificada para ejecutar conversaciones o generacion de texto sin GPU dedicada, gracias al tamano de 5 GB del 4bit.
- Asistentes conversacionales de contexto muy largo: los 262.144 tokens de contexto permiten mantener conversaciones multi-turno extensas o analizar documentos largos de una sola vez en local.
- Prototipado de aplicaciones de IA en macOS: usar el archivo MLX como backend de pruebas en aplicaciones de escritorio para Mac antes de pasar a despliegues en servidor.
- Carga escalonada en entornos con memoria limitada: los shards `layers-0-16` y `layers-16-32` permiten cargar y descargar bloques de capas progresivamente usando el cliente Aquaduck, util en equipos con menos memoria disponible.
- Computacion distribuida en varios nodos: dividir las 32 capas en dos etapas para ejecutar el modelo entre dos maquinas Apple Silicon con comunicacion entre nodos mediante `aqd`.
- Investigacion reproducible sin costes de licencia: al ser MIT, permite estudiar y adaptar el modelo en entornos academicos y comerciales, siempre que se necesite ejecucion sobre MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay evaluaciones separadas para el MLX alojado ni para los shards, y remite a la model card de ornith-ai/Ornith-1.5-9B.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: unos 5 GB solo para pesos en 4bit; con contexto largo y cache KV se necesita bastante mas (la cache KV para 262.144 tokens es significativa y no se documenta).
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; no es compatible de forma nativa con A100, H100 ni RTX 4090, porque el formato MLX esta orientado a Metal/Apple Silicon.
- Cabe en GPU de consumo: si, en Mac con 16 GB de memoria unificada o mas para contexto corto; para contexto largo se recomienda 32 GB o mas.
- Opciones de despliegue: mlx-lm para el archivo completo; Aquaduck CLI y Aquaduck Desktop para la carga escalonada de shards. No aplica vLLM, llama.cpp, Ollama ni TGI sobre estos ficheros MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aquaduck/Ornith-1.5-9B-MLX | 9.7B | 262.144 | 4bit MLX | MIT | Hugging Face (este repo) |
| ornith-ai/Ornith-1.5-9B | 9.7B | 262.144 | Original (no detallada) | MIT | Hugging Face |
| Otros modelos de ~9B en MLX | No disponible | No disponible | 4bit | No disponible | No disponible |

La alternativa directa es el modelo base ornith-ai/Ornith-1.5-9B, del que esta ficha solo difiere por la cuantizacion 4bit MLX y el empaquetado en shards; los datos de rendimiento comparados con otros modelos de ~9B no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Los shards `layers-*-*/model.safetensors` no son modelos completos y no funcionan con mlx-lm estandar; solo con clientes compatibles (Aquaduck CLI/Desktop).
- La cuantizacion 4bit puede degradar la calidad frente a las versiones originales de mayor precision del modelo base.
- Sesgos y riesgos: identicos a los de ornith-ai/Ornith-1.5-9B; no se documentan sesgos concretos en este repositorio.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican las advertencias del modelo base.
- Idiomas soportados: no se detallan; heredera de la model card base.
- Plantillas de chat distintas a la del modelo base producen resultados incorrectos.
- Licencia MIT: permite uso comercial, pero deben respetarse tambien las indicaciones del modelo base.
- Compatibilidad limitada a MLX/Apple Silicon; no usable de forma estandar en GPUs NVIDIA/AMD sin conversion adicional no documentada.
- Recuento de parametros sin verificar segun la informacion de Hugging Face; el tamano de 9.7B procede de la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aquaduck/Ornith-1.5-9B-MLX
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Descarga de Aquaduck: https://aquaduck.ai/download
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Perfil del autor: https://huggingface.co/aquaduck
