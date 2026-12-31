# aquaduck/Qwen4-35B-A3B-MLX

## Resumen

`aquaduck/Qwen4-35B-A3B-MLX` es un paquete de pesos en formato MLX con cuantizacion de 4 bits del modelo Qwen4-35B-A3B-UD, un modelo de lenguaje causal de tipo MoE desarrollado por Qwen Team / Alibaba Cloud. El repositorio, mantenido por Aquaduck, no introduce un nuevo entrenamiento ni una nueva cuantizacion: redistribuye la version MLX de 4 bits de `Qwen/Qwen4-35B-A3B` y anade, de forma opcional, fragmentos por capas ("layer shards") para carga por etapas o en multiples nodos mediante el formato `aqd mlx-package-v1`.

El modelo base declara 56,8B parametros totales, 40 capas, atencion con GQA (16 cabeceras Q / 2 KV) y una longitud de contexto nativa de 1.048.576 tokens. Su relevancia practica radica en que permite ejecutar un modelo de ese tamano en hardware Apple (Apple Silicon via MLX) con un peso de aproximadamente 31,3 GB en 4 bits, y ofrece una ruta de carga dividida en dos etapas para entornos con memoria limitada o despliegues distribuidos.

Es importante senalar que el recuento de parametros del repositorio es "sin verificar" segun Hugging Face y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria. Ademas, los shards no son modelos completos: solo funcionan con el cliente de Aquaduck.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE (Qwen4-35B-A3B-UD), GQA 16 Q / 2 KV, 40 capas, hidden dim 2048 |
| Parametros totales | 56,8B (segun model card; recuento sin verificar en Hugging Face) |
| Parametros activos | No disponible (el nombre "A3B" sugiere ~3B activos, pero no se confirma en la documentacion) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | Multilingue (los mismos que el modelo base; lista concreta no disponible) |
| Licencia | other (hereda de `qwen/qwen4-35b-a3b`) |
| Formato de pesos | safetensors (MLX); modelo completo en `model-00001-of-00007.safetensors` (~31,26 GB) y shards `layers-0-8` (~15,65 GB) y `layers-8-40` (~15,90 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4-35B-A3B-UD: un transformer causal de mezcla de expertos (MoE) con 40 capas, atencion agrupada por consultas (GQA) con 16 cabeceras de consulta y 2 de clave/valor, y dimension oculta de 2048. La model card declara 56,8B parametros totales y una ventana de contexto nativa de 1.048.576 tokens. El sufijo "UD" y la denominacion "A3B" aparecen en la documentacion, pero no se detalla ni la composicion de expertos ni el numero de parametros activos por token.

Este repositorio no contiene ningun entrenamiento: los pesos proceden de Qwen Team / Alibaba Cloud, la cuantizacion 4 bits en MLX se ingiere de `Qwen/Qwen4-35B-A3B` y Aquaduck solo aloja el paquete y lo divide en shards de capas contiguas. El corte se realiza en la capa 8 (dos etapas, `maxStages: 2`), con indices de fin exclusivos. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO en la informacion disponible, y no se han publicado evaluaciones propias para esta cuantizacion ni para los shards.

## Capacidades

- Generacion de texto conversacional en modo causal, con plantilla de chat del modelo base y modos thinking / instruct documentados en la model card del base.
- Razonamiento y tareas de lenguaje general propias del modelo Qwen4-35B-A3B-UD (sin evaluaciones publicadas en este repositorio).
- Soporte multilingue heredado del modelo base (lista de idiomas no disponible).
- Carga por etapas o en varios nodos mediante shards de capas (`mlx-package-v1`), pensada para entornos con memoria limitada.
- Compatibilidad con `mlx-lm` usando el fichero completo `model-00001-of-00007.safetensors`.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni agentes; deben verificarse en la model card del modelo base.

## Casos de uso

- Ejecucion local en Apple Silicon: cargar `model-00001-of-00007.safetensors` con `mlx-lm` para hacer inferencia en un Mac con memoria unificada suficiente (~32 GB o mas), evitando GPUs dedicadas.
- Despliegue en dos etapas con memoria limitada: usar los shards `layers-0-8` y `layers-8-40` con el cliente Aquaduck para repartir la carga entre dos procesos o dos maquinas y reducir el pico de memoria por dispositivo.
- Procesamiento de documentos largos: aprovechar la ventana nativa de 1.048.576 tokens para tareas de resumen, extraccion o preguntas sobre repositorios y expedientes extensos, siempre que la memoria disponible lo permita.
- Asistente conversacional multilingue: usar la plantilla de chat del modelo base para mantener dialogos multi-turno en varios idiomas, con los modos thinking e instruct segun la tarea.
- Prototipado e investigacion en MLX: emplear el paquete como punto de partida para medir latencia, consumo de memoria y calidad de la cuantizacion 4 bits frente a la version original.
- Evaluacion de carga distribuida: probar el formato `aqd mlx-package-v1` y la division en capas en pipelines internos de orquestacion antes de llevarlo a produccion.
- Generacion de codigo y texto tecnico: el modelo base esta orientado a generacion de texto; conviene validar la calidad real de la cuantizacion 4 bits en estas tareas antes de usarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso del modelo completo en 4 bits: ~31,26 GB en disco; la copia completa del repositorio ocupa 63,3 GB por incluir tambien los shards.
- Memoria para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~31 GB en pesos requiere al menos ~32 GB de memoria unificada o VRAM, mas margen para KV cache; con 1M de contexto el KV cache puede crecer de forma significativa.
- Carga por etapas: los shards de ~15,65 GB (capas 0-8) y ~15,90 GB (capas 8-40) permiten reducir el pico de memoria por dispositivo, pero solo con el cliente Aquaduck.
- GPU recomendadas: no disponibles en la informacion. El formato MLX esta orientado a Apple Silicon (series M); no se documenta soporte en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado; en Apple Silicon requiere configuraciones con memoria unificada de 32 GB o superior.
- Opciones de despliegue: `mlx-lm` para el fichero completo; Aquaduck CLI y Aquaduck Desktop App para el paquete y los shards. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `aquaduck/Qwen4-35B-A3B-MLX` | 56,8B (sin verificar) | 1.048.576 | 4 bits | other | MLX safetensors | Paquete MLX con shards; sin evals propias |
| `Qwen/Qwen4-35B-A3B` | No disponible | No disponible | 4 bits | No disponible en la informacion | No disponible | Fuente de la cuantizacion ingerida |
| `qwen/qwen4-35b-a3b` | 56,8B | 1.048.576 | Original (precision no indicada) | other | No disponible | Modelo base oficial |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Hereda los sesgos, riesgos y limitaciones del modelo base `qwen/qwen4-35b-a3b`; no se han evaluado de forma independiente en este repositorio.
- La cuantizacion a 4 bits puede degradar la calidad respecto a las versiones de mayor precision del modelo original.
- Los shards `layers-*-*/model.safetensors` no son modelos completos y no funcionan como tales en `mlx-lm` estandar; solo son validos con carga por etapas de Aquaduck.
- El recuento de 56,8B parametros aparece como "sin verificar" en Hugging Face; no debe usarse para calcular VRAM ni tamano de pesos.
- La licencia es "other" y hereda las restricciones del modelo base; es obligatorio revisar los terminos de `qwen/qwen4-35b-a3b` antes de cualquier uso comercial.
- Riesgo de alucinacion propio de un modelo de lenguaje generativo; no se documentan tasas ni mitigaciones.
- La lista de idiomas soportados no esta disponible en el repositorio; se remite a la model card del base.
- La plantilla de chat debe ser la del modelo base, incluidos los modos thinking e instruct; otros formatos no funcionaran correctamente. Si la model card del base menciona etiquetas think, deben respetarse tal cual las define.
- No se han publicado evaluaciones del paquete MLX ni de los shards; el rendimiento real en produccion es desconocido.
- El repositorio tiene un uso muy bajo (121 descargas, 1 like) y se creo el 28 de diciembre de 2026, por lo que no hay historial de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aquaduck/Qwen4-35B-A3B-MLX
- Modelo base: https://huggingface.co/qwen/qwen4-35b-a3b
- Fuente de la cuantizacion MLX 4 bits: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/aquaduck
- Cliente Aquaduck: https://aquaduck.ai/download
- mlx-lm: https://github.com/ml-explore/mlx-lm
