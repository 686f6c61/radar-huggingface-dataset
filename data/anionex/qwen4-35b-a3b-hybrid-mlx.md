# anionex/Qwen4-35B-A3B-Hybrid-MLX

## Resumen

Qwen4-35B-A3B Hybrid MLX es un checkpoint preensamblado del modelo Qwen4-35B-A3B, publicado por el usuario anionex en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una fusión (merge) de pesos procedentes de dos repositorios de la comunidad: los pesos del modelo de lenguaje provienen de unsloth/Qwen4-35B-A3B-MLX-4bit y los del tower de visión, el módulo Engram y la cabeza MTP nativa provienen de mlx-community/Qwen4-35B-A3B-oQ4e-mtp. Ambos derivan del modelo original Qwen/Qwen4-35B-A3B.

El objetivo del checkpoint es servir como directorio `weights/` para el repositorio qwen4-mac-recipes, un conjunto de recetas para ejecutar el modelo en Apple Silicon. Concretamente, es el checkpoint utilizado en el benchmark de contexto de 1M de tokens sobre un Mac con chip M5 Pro de 48 GB, donde se procesaron 1.048.320 tokens de entrada y se generaron 256 tokens a 72,9 tok/s.

La relevancia del modelo radica en su estrategia de cuantización mixta (mixed-precision) y en su orientación a inferencia local en hardware Apple. Combina cuantización de 4 y 5 bits en las proyecciones de los expertos enrutados, 8 bits en las proyecciones de atención y en la cabeza LM, y 4 bits con grupo de tamaño 32 en la tabla Engram. El repositorio ocupa 36,7 GB y contiene 56.823.261.843 parámetros totales según los safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con tower de visión, módulo Engram y cabeza MTP nativa |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | 1.048.576 tokens (ventana de 1M validada en el benchmark del autor) |
| Tipos de cuantizacion | Mixta: 4-bit affine en gate/up de expertos, 5-bit en down de expertos, 8-bit en atencion y LM head, 4-bit grupo 32 en Engram; KV cache NVFP4 en runtime |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (11 shards, 3.260 tensores, 34,17 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) identificado con la arquitectura qwen4_moe. Incluye componentes adicionales más allá del modelo de lenguaje: un tower de visión (lo que habilita la pipeline image-text-to-text), un módulo Engram con tabla de embeddings cuantizada a 4 bits con grupo de tamaño 32, y una cabeza MTP (multi-token prediction) nativa. El checkpoint no ha sido reentrenado por anionex: es una fusión que preserva los payloads de tensores seleccionados de los dos repositorios de origen, reempaqueta y alinea los shards, y combina sus índices y ajustes de cuantización.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que la model card del checkpoint fusionado no los detalla. La innovación técnica destacable de esta publicación es la cuantización mixta por tipo de tensor y la integración de la cabeza MTP para decodificación especulativa, que en el benchmark del autor se combina con un draft separado (RadixArk DFlash2) y una caché KV en NVFP4 seleccionada en runtime.

## Capacidades

- Generación de texto y conversación multi-turno, con pipeline declarada como conversational.
- Procesamiento de imagen y texto (image-text-to-text) gracias al tower de visión incluido.
- Razonamiento de contexto largo: ventana de 1.048.576 tokens validada empíricamente en el benchmark de 1M.
- Decodificación especulativa mediante cabeza MTP nativa y draft externo opcional (DFlash2).
- Soporte de cuantización mixta y caché KV en NVFP4 para reducir huella de memoria en Apple Silicon.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: la model card no lo menciona; no disponible.

## Casos de uso

- Análisis de documentos extensos en local: con una ventana de 1M de tokens, el modelo puede ingerir libros completos, bases de código o expedientes y responder preguntas sobre ellos sin fragmentación, ejecutándose en un Mac de 48 GB.
- Procesamiento de imágenes con contexto textual largo: al incluir tower de visión, permite tareas como descripción de capturas acompañadas de documentación extensa o extracción de información de diagramas con instrucciones largas.
- Prototipado de asistentes conversacionales en Apple Silicon: la integración con MLX y el formato safetensors permiten cargar el modelo directamente en entornos macOS sin GPU dedicada.
- Investigación en decodificación especulativa: la cabeza MTP y la receta con draft DFlash2 sirven para experimentar con aceleración de inferencia y medir throughput en hardware consumer.
- Evaluación de cuantización mixta: el checkpoint es un caso de estudio para comparar precisión y memoria entre esquemas de 4, 5 y 8 bits por tipo de tensor en un mismo modelo.
- Reproducción de benchmarks de contexto largo: el repositorio qwen4-mac-recipes y este checkpoint permiten replicar la prueba de 1M de tokens y comparar configuraciones de caché KV (NVFP4 frente a otras).
- Despliegue de pipelines multimodal en estaciones de trabajo Mac: para equipos que trabajan con macOS y necesitan inferencia local de un modelo visión-lenguaje sin depender de servicios en la nube.

## Benchmarks y rendimiento

| Metrica | Valor | Entorno |
|---|---|---|
| Tokens de entrada procesados | 1.048.320 | Mac M5 Pro 48 GB |
| Tokens generados | 256 | Mac M5 Pro 48 GB |
| Throughput de generación | 72,9 tok/s | Mac M5 Pro 48 GB, caché KV NVFP4, draft DFlash2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio pesa 36,7 GB en safetensors (34,17 GiB de tensores); se requiere al menos 48 GB de memoria unificada para la configuración medida, que añade caché KV NVFP4 y una caché de filas Engram de 2 GiB.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el benchmark oficial usa un M5 Pro de 48 GB. Para GPUs NVIDIA no hay datos de compatibilidad en la información disponible.
- ¿Cabe en GPU consumer? En el ecosistema Apple, sí en equipos con 48 GB o más de memoria unificada; no hay datos para GPUs consumer NVIDIA o AMD.
- Opciones de despliegue: MLX (librería declarada), con las recetas del repositorio qwen4-mac-recipes; soporte de vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: 72,9 tok/s de generación en el escenario de 1M de contexto descrito; no hay datos de latencia de prefill ni de otros tamaños de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anionex/Qwen4-35B-A3B-Hybrid-MLX | 56,8B totales | 1.048.576 | Mixta 4/5/8-bit | apache-2.0 | Hugging Face, MLX |
| unsloth/Qwen4-35B-A3B-MLX-4bit | no disponible | no disponible | 4-bit | apache-2.0 (heredada) | Hugging Face, MLX |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | no disponible | no disponible | 4-bit con MTP | apache-2.0 (heredada) | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | pesos originales | apache-2.0 | Hugging Face |

Los tres modelos de comparación son los orígenes directos o el modelo base del checkpoint; no se dispone de datos de benchmarks comparativos entre ellos en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint es una fusión de pesos de terceros, no un modelo entrenado por el autor; la calidad depende íntegramente de los repositorios de origen.
- Solo se ha validado en un entorno concreto (Mac M5 Pro de 48 GB con MLX y configuraciones específicas de caché); el rendimiento en otros hardware es desconocido.
- La cuantización mixta puede introducir degradaciones de precisión frente al modelo original en tareas sensibles; no se han publicado evaluaciones de calidad.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento multilingüe.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las licencias y condiciones de los repositorios de origen y del modelo base Qwen4.
- El uso de la cabeza MTP y del draft DFlash2 requiere configuración adicional; no funciona como un checkpoint estándar sin seguir las recetas indicadas.
- El tamaño de 36,7 GB y los 56,8B parámetros totales limitan su despliegue a equipos con memoria unificada amplia; no es apto para GPUs consumer de 24 GB o menos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anionex/Qwen4-35B-A3B-Hybrid-MLX
- Repositorio de recetas para Mac: https://github.com/Anionex/qwen4-mac-recipes
- Benchmark de contexto de 1M: https://github.com/Anionex/qwen4-mac-recipes/blob/main/evaluations/1m-context.md
- Modelo base de pesos LM (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-MLX-4bit/tree/5bd475d476564d08547250ef48373f5faf387e62
- Modelo base de pesos Engram/visión/MTP (mlx-community): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp/tree/1818a053e7a73515b84be7661dd628c4db7e375f
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Draft DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
