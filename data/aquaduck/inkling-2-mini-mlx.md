# aquaduck/Inkling-2-Mini-MLX

## Resumen

Inkling-2-Mini-MLX es un paquete de pesos en formato MLX con cuantización nvfp4 de 4 bits derivado de `thinkingmachines/inkling-2-mini`, un modelo de lenguaje causal de 26.400 millones de parámetros desarrollado por Thinking Machines. El repositorio, alojado por Aquaduck, no introduce un nuevo entrenamiento ni una nueva cuantización: redistribuye la cuantización MLX nvfp4 ya publicada por Thinking Machines y añade, de forma opcional, particiones por capas (layer shards) para carga escalonada o distribuida en varios nodos.

El modelo base emplea una arquitectura transformer con atención por grupos (GQA) de 24 cabezas de consulta y 8 de clave/valor, 24 capas y dimensión oculta de 2304. Su relevancia actual radica en que permite ejecutar un modelo de 26,4B parámetros en hardware Apple Silicon mediante MLX con pesos de 4 bits, reduciendo el peso del modelo completo a unos 19,57 GB, y en que ofrece un mecanismo de empaquetado (`aqd mlx-package-v1`) pensado para servir el modelo por etapas desde la aplicación de escritorio de Aquaduck.

La ficha describe tanto el modelo base como el empaquetado MLX, indicando explícitamente qué datos no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con GQA (24 cabezas Q / 8 cabezas KV), 24 capas, dimensión oculta 2304 |
| Parametros totales | 26,4B (según model card; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card indica "unknown tokens") |
| Tipos de cuantizacion | nvfp4 (4 bits) |
| Idiomas soportados | Multilingüe (según la model card, igual que el modelo base; lista concreta no disponible) |
| Licencia | other (heredada de `thinkingmachines/inkling-2-mini`) |
| Formato de pesos | safetensors (MLX); empaquetado `aqd mlx-package-v1` con shards por capas |
| Modelo base | `thinkingmachines/inkling-2-mini` |
| Fuente de cuantizacion | `thinkingmachines/Inkling-2-Mini` (tag nvfp4) |
| Tamano del repo | 40,8 GB |
| Libreria | mlx (mlx-lm) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer causal con atención por grupos: 24 cabezas de consulta y 8 cabezas de clave/valor, 24 capas y dimensión oculta de 2304. El repositorio no documenta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO; esos datos no están disponibles en la información proporcionada.

Este repositorio concreto no realiza entrenamiento alguno. Los pesos provienen de Thinking Machines y la cuantización nvfp4 en MLX de `thinkingmachines/Inkling-2-Mini`, generada con `mlx-lm`. Aquaduck añade un empaquetado de capas intermedias (`layers-0-18` y `layers-18-24`) que divide el modelo en dos etapas en el límite de la capa 18 (máximo 2 etapas). Los shards no modifican los pesos: son cortes contiguos del MLX nvfp4 completo. El archivo `model-00001-of-00004.safetensors` (~19,57 GB) es el modelo completo en un solo archivo compatible con mlx-lm; los shards (`layers-0-18`, ~12,83 GB, y `layers-18-24`, ~7,72 GB) están pensados para carga escalonada con la aplicación de Aquaduck y no son modelos completos utilizables directamente con mlx-lm estándar.

## Capacidades

- Generación de texto conversacional en modo instruct y modo de razonamiento (la model card menciona "thinking / instruct modes" y etiquetas think; debe usarse la plantilla de chat del modelo base).
- Razonamiento multi-paso y conversaciones multi-turno, sujeto a la ventana de contexto del modelo base (no disponible).
- Capacidades multilingües, heredadas del modelo base (lista de idiomas no disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponible; el pipeline declarado es text-generation.
- Ejecución en Apple Silicon mediante MLX con cuantización nvfp4 de 4 bits.
- Carga escalonada o distribuida en varios nodos mediante shards por capas (solo con el formato `aqd mlx-package-v1`).

## Casos de uso

- Asistente conversacional local en Mac con Apple Silicon: usando `model-00001-of-00004.safetensors` con mlx-lm, el modelo completo (~19,57 GB en nvfp4) puede servirse en equipos con memoria unificada suficiente, sin depender de la nube.
- Servicio de chat multi-turno con modo de razonamiento: la model card indica soporte de modos thinking e instruct mediante la plantilla de chat del modelo base, adecuado para asistentes que alternan respuestas directas y razonamiento extendido.
- Despliegue escalonado en clústeres o equipos con memoria limitada: los shards `layers-0-18` y `layers-18-24` permiten cargar el modelo por etapas con la aplicación de Aquaduck, repartiendo la carga entre nodos conectados.
- Distribución gestionada por catálogo de modelos: la aplicación de escritorio de Aquaduck asigna y descarga automáticamente el archivo correspondiente (`model-00001-of-00004.safetensors` o una mitad), útil para flotas de dispositivos con aprovisionamiento centralizado.
- Prototipado e investigación en inferencia cuantizada en MLX: el repositorio sirve como referencia para evaluar el impacto de nvfp4 frente a los pesos originales de mayor precisión en tareas de generación de texto.
- Integración en aplicaciones de escritorio con backend MLX: al ser compatible con mlx-lm en el archivo completo, puede embeberse en herramientas locales de generación de texto que requieran pesos en formato safetensors MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay evaluaciones separadas para el MLX alojado ni para los shards, y remite a la model card de `thinkingmachines/inkling-2-mini`.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el archivo completo nvfp4 ocupa ~19,57 GB en disco; se necesita al menos esa cantidad de memoria más margen para el contexto y el runtime de MLX (estimación orientativa, no confirmada en la model card).
- Shards: `layers-0-18` ocupa ~12,83 GB y `layers-18-24` ~7,72 GB; el reparto en dos etapas reduce el pico de memoria por nodo en despliegues escalonados.
- GPU recomendadas: no disponible; el formato MLX está orientado a Apple Silicon (chips de la serie M con memoria unificada). No se documenta soporte para GPU NVIDIA o AMD.
- ¿Cabe en GPU de consumo? No disponible para GPU dedicadas; en Apple Silicon depende de la memoria unificada del equipo (no se especifican modelos concretos).
- Opciones de despliegue: mlx-lm para el archivo completo; aplicación de escritorio de Aquaduck para descarga y carga escalonada de shards. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La única comparación documentada es con el propio modelo base y su cuantización de origen:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Relacion |
|---|---|---|---|---|---|
| `aquaduck/Inkling-2-Mini-MLX` (este repo) | 26,4B | no disponible | nvfp4 (MLX) | other | Paquete MLX + shards |
| `thinkingmachines/Inkling-2-Mini` | 26,4B | no disponible | nvfp4 | other | Fuente de la cuantizacion MLX |
| `thinkingmachines/inkling-2-mini` | 26,4B | no disponible | pesos originales | other | Modelo base |

No se identifican en la información disponible alternativas de otros desarrolladores para comparar parámetros, contexto, rendimiento y disponibilidad.

## Limitaciones y advertencias

- Sesgos: los mismos que el modelo base `thinkingmachines/inkling-2-mini`; no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no cuantificado; aplican las advertencias generales de modelos de lenguaje del modelo base.
- La cuantización nvfp4 puede degradar la calidad respecto a las versiones originales de mayor precisión, según advierte la propia model card.
- Los shards `layers-*-*/model.safetensors` no son modelos completos y no funcionan directamente con mlx-lm estándar; solo son válidos para carga escalonada con la aplicación de Aquaduck.
- Es obligatorio usar la plantilla de chat del modelo base (incluidos los modos thinking e instruct); otros formatos no funcionarán correctamente.
- Licencia "other" heredada del modelo base: deben revisarse los términos de `thinkingmachines/inkling-2-mini` antes de cualquier uso comercial, ya que las restricciones concretas no están disponibles en esta ficha.
- Longitud de contexto nativa desconocida ("unknown tokens" en la model card), lo que limita la planificación de cargas con contextos largos.
- El recuento de parámetros (26,4B) figura como no verificado en los metadatos de Hugging Face.
- El repositorio ocupa 40,8 GB en total por incluir el modelo completo y los shards; la descarga completa no es necesaria si solo se usa uno de los archivos.
- No hay evaluaciones publicadas del MLX cuantizado ni de los shards; el rendimiento debe validarse contra el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aquaduck/Inkling-2-Mini-MLX
- Modelo base: https://huggingface.co/thinkingmachines/inkling-2-mini
- Fuente de la cuantización MLX: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Perfil del anfitrión: https://huggingface.co/aquaduck
- mlx-lm: https://github.com/ml-explore/mlx-lm
