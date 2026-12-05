# bouroo/MiniCPM5-15B-A2.5B-oQ4e

## Resumen

MiniCPM5-15B-A2.5B-oQ4e es una compilación cuantizada en formato MLX del modelo openbmb/MiniCPM5-15B-A2.5B, desarrollado originalmente por OpenBMB y ModelBest. Se trata de un transformer de tipo mezcla de expertos (MoE) disperso con 15.002.556.640 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, diseñado específicamente para tareas de programación y agentes con tool calling sobre Apple Silicon.

El autor de esta versión, bouroo, aplica una cuantización mixta de precisión (método oQ, grupo de tamaño 64, base 4 bits con 198 tensores elevados) que resulta en 4,81 bits por peso y un tamaño de 9,01 GB distribuido en dos shards de safetensors. El repositorio incluye además el drafter oficial DSpark para decodificación especulativa, lo que permite acelerar la generación en decodificación hasta 1,24 veces según las mediciones del autor.

La relevancia de esta ficha radica en que documenta una ruta de despliegue nativa para Mac con Apple Silicon (mlx-vlm 0.8.3 o superior), una arquitectura MoE de contexto muy largo (524.288 tokens nativos) y un conjunto de perfiles de servicio orientados a agentes de código, con advertencias concretas sobre qué backends funcionan y cuáles no con esta arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (minicpm5_moe) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | ~2.500 millones (según denominación del modelo base) |
| Longitud de contexto | 524.288 tokens nativos (max_position_embeddings) |
| Tipos de cuantizacion | oQ mixed-precision: base 4 bits, 170 tensores a 8 bits, 28 tensores a 6 bits, grupo de 64; 4,81 bpw |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), sin GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos disperso con 15B parámetros totales y 2,5B activos, orientado a agentes de código y tool calling en dispositivo. La model card de esta compilación no detalla la composición del dataset de entrenamiento ni el número de tokens utilizados, ni si se aplicaron fases de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación técnica destacable de este repositorio es la cuantización oQ: una matriz de importancia (imatrix) con 277 entradas que cubre los 12.960 expertos, sin expertos fríos y con un mínimo de 496 tokens por experto, más un refinamiento por Hessiano aplicado a las 28 capas que reduce el error un 9,8 % en 515 segundos. El repositorio también incorpora el drafter DSpark oficial (817 MB, 5 capas, tamaño de bloque 7, target_layer_ids [1,7,13,19,25]) para decodificación especulativa, verificado byte a byte contra el original.

## Capacidades

- Generación de texto conversacional y de código, con modo de razonamiento (thinking) activable por plantilla.
- Razonamiento multi-paso y bucles de agente con uso de herramientas (tool calling).
- Programación: refactorizaciones, edición de ficheros, generación de funciones y parches.
- Razonamiento matemático y lógico dentro de la ventana de contexto extendida.
- Capacidades multilingües limitadas a inglés y chino.
- Separación de la cadena de razonamiento en el campo `reasoning_content`, independiente de `content`.
- Compatibilidad con decodificación especulativa mediante el drafter DSpark incluido.
- Modelo solo de texto: el checkpoint base no incluye torre de visión.

## Casos de uso

- Agentes de código en local sobre Mac: el modelo puede ejecutar bucles de agente con tool calling y razonamiento multi-paso, aprovechando el perfil `coder-thinking` (temperatura 1.0, top_p 0.95, repetición 1.05) para refactorizaciones y tareas encadenadas.
- Asistente de edición de ficheros individuales: con el perfil `coder-fast` (temperatura 0.7, top_p 0.80, top_k 20, presencia 1.5, thinking desactivado) se obtienen respuestas rápidas para cambios acotados y preguntas puntuales.
- Servicio de inferencia en Apple Silicon: mediante mlx-vlm 0.8.3 o superior se puede levantar un servidor compatible con la API de OpenAI y servir el modelo con el drafter DSpark para obtener hasta 1,24 veces más velocidad en decodificación.
- Procesamiento de repositorios grandes: la ventana nativa de 524.288 tokens permite cargar ficheros completos, documentación y trazas de herramientas en una sola conversación sin truncamiento.
- Automatización de pipelines de revisión de código: el modelo puede integrarse en scripts que generan parches y revisan diffs, manteniendo el razonamiento previo como `reasoning_content` para maximizar la reutilización de la caché KV entre pasos de herramienta.
- Prototipado de asistentes conversacionales bilingües inglés-chino: el soporte nativo de ambos idiomas lo hace adecuado para herramientas internas de equipos con esa combinación lingüística.
- Investigación en cuantización: el repositorio incluye el informe de imatrix y el plan de bits, útil para estudiar el impacto de la precisión mixta en modelos MoE.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) para este checkpoint. Los únicos datos de rendimiento disponibles son mediciones de velocidad de inferencia realizadas por el autor en un M4 Pro de 48 GB con mlx-vlm 0.8.3.

| Escenario | Mediana tok/s | Media tok/s |
|---|---:|---:|
| oQ4e sin drafter (MLX) | 91,05 | 89,60 |
| oQ4e + DSpark (MLX) | 112,96 | 117,66 |
| Aceleración | 1,241× | 1,313× |
| GGUF IQ4_XS sin drafter (llama.cpp) | 95,1 | no disponible |
| GGUF IQ4_XS + DSpark (llama.cpp) | 73,2 | no disponible |

La aceptación del drafter en MLX fue de 2,4 a 4,3 tokens aceptados por ronda y entre el 46 % y el 59 % de tokens redactados aceptados. En la ruta GGUF la aceptación cayó al 29,6 % y el drafter resultó contraproducente en todos los ajustes de `--spec-draft-n-max` probados (3, 5 y 7).

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio pesa 9,01 GB en pesos; se recomienda al menos 16 GB de memoria unificada para cargar el modelo con margen para caché KV y el drafter (817 MB adicionales).
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior para contexto largo; el autor midió en un M4 Pro de 48 GB.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de gama alta; no está pensado para GPUs NVIDIA en este formato MLX.
- Opciones de despliegue: mlx-vlm 0.8.3 o superior (obligatorio; versiones anteriores fallan con "Model type minicpm5_moe not supported"), servidor `mlx_vlm.server` o la aplicación oMLX. LM Studio no puede cargar este repositorio MLX porque sus runtimes incluyen mlx-vlm 0.8.1 o inferior.
- Latencia y throughput: aproximadamente 91 tok/s sin drafter y 113 tok/s con drafter en M4 Pro de 48 GB, con pesos calientes y decodificación greedy.
- Alternativa GGUF: para LM Studio o llama.cpp se debe usar la compilación GGUF oficial, desactivando el drafter en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-oQ4e | 15,0B | ~2,5B | 524.288 | Apache-2.0 | safetensors MLX |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15,0B | ~2,5B | 524.288 | Apache-2.0 | safetensors BF16 |
| Compilación GGUF oficial del mismo modelo | 15,0B | ~2,5B | 524.288 | Apache-2.0 | GGUF IQ4_XS |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y formato de pesos.

## Limitaciones y advertencias

- Solo admite inglés y chino; no hay soporte declarado para castellano ni otros idiomas.
- Es un modelo de texto: no procesa imágenes ni audio.
- No se han publicado resultados de benchmarks académicos en la información disponible, por lo que su calidad frente a alternativas no está verificada de forma independiente.
- La cuantización a 4,81 bpw introduce pérdida de precisión respecto al checkpoint BF16 original, aunque el autor reporta una reducción del 9,8 % de error en las capas refinadas.
- El drafter DSpark solo aporta ganancias en la ruta MLX; en llama.cpp con GGUF reduce el throughput (73,2 frente a 95,1 tok/s).
- LM Studio no puede cargar este repositorio MLX; requiere la compilación GGUF y desactivar el drafter en Apple Silicon.
- El cambio de modo thinking no es trivial: `enable_thinking: false` en `chat_template_kwargs` puede ser ignorado por servidores compatibles con OpenAI, y en esos casos hay que usar `reasoning_effort: "none"` para obtener cero tokens de razonamiento.
- El razonamiento histórico no se elimina automáticamente de la plantilla; si no se gestiona como `reasoning_content`, puede inflar el contexto y el coste.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del drafter por separado.
- Riesgo de alucinación y sesgos no cuantificados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bouroo/MiniCPM5-15B-A2.5B-oQ4e
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Paper del drafter DSpark: https://arxiv.org/abs/2607.05147
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
