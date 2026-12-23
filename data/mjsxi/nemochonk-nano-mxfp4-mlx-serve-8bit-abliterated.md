# mjsxi/NemoChonk-Nano-MXFP4-MLX-Serve-8bit-Abliterated

## Resumen

NemoChonk-Nano-MXFP4-MLX-Serve-8bit-Abliterated es una conversion comunitaria de cuantizacion mixta del checkpoint NemoChonk Nano uncensored de Spellbreak, a su vez derivado del NemoChonk Nano Preview de Mistral. El modelo pertenece a la familia de arquitectura NemoChonk (`mistral_large5`) y es un transformer de mezcla de expertos (MoE) con aproximadamente 95.000 millones de parametros totales y 7.000 millones activos por token, con 512 expertos enrutados por capa MoE y 10 seleccionados por token.

La relevancia practica de esta ficha es que empaqueta el modelo en formato MLX para Apple Silicon, con los expertos enrutados en MXFP4 nativo (grupo 32) y los pesos no-expertos en cuantizacion afin de 8 bits (grupo 64). El resultado son cuatro shards de safetensors con un total de 61,10 GB de pesos, lo que permite ejecutar un MoE de 95B en memoria unificada de equipos Mac. Incluye ademas el encoder de vision en BF16 y la cabeza de prediccion multi-token (MTP) nativa.

El checkpoint es una edicion "abliterated" (sin ediciones de rechazo), por lo que el comportamiento difiere del lanzamiento original de Mistral. Esta orientado a ejecucion local mediante MLX-Serve y su compatibilidad con otros runtimes MLX o con Transformers no ha sido verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemoChonk / `mistral_large5` (MoE transformer) |
| Parametros totales | Aproximadamente 95B |
| Parametros activos | Aproximadamente 7B por token |
| Longitud de contexto | Prompt mas largo probado: 262.024 tokens |
| Tipos de cuantizacion | MXFP4 nativo en expertos enrutados (grupo 32) + 8-bit affine en pesos no-expertos (grupo 64) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | Safetensors (4 shards, 60.981 tensores indexados, 61,10 GB) |

Datos adicionales de la model card: 512 expertos enrutados por capa MoE con 10 seleccionados por token; parametros de atencion y recurrentes en precision de origen; encoder de vision en BF16 de origen; runtime probado MLX-Serve 26.12.6 con MLX 0.33.0.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NemoChonk (`mistral_large5`), un transformer de mezcla de expertos con 512 expertos enrutados por capa y 10 activos por token. La conversion no aplica entrenamiento adicional ni ediciones de rechazo: es exclusivamente una transformacion de pesos sobre el checkpoint de Spellbreak (revision `6a7173d26acc2840eaf01b717ba646338c8257c7`), que a su vez deriva del NemoChonk Nano Preview de Mistral. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La innovacion tecnica principal de esta conversion es la cuantizacion mixta: los expertos enrutados conservan su formato MXFP4 nativo con codigos y escalas empaquetados originales, mientras que los expertos compartidos, los embeddings de tokens y la cabeza de salida usan cuantizacion afin de 8 bits con grupo 64. Ademas, se conserva la cabeza de prediccion multi-token (MTP) nativa junto con sus expertos enrutados dentro de los cuatro shards principales, lo que habilita decodificacion especulativa en MLX-Serve. El encoder de vision se mantiene en BF16 de origen.

Los controles numericos publicados por el autor indican 60.801 tensores preservados byte a byte respecto al origen, 59.392 tensores de pesos y escalas de expertos enrutados y MTP identicos byte a byte, un error relativo RMS de reconstruccion de las 60 matrices convertidas a 8 bits de 0,696 % de mediana y 0,792 % maximo, una concordancia top-1 con teacher forcing de 54/55 posiciones (98,18 %), un solapamiento medio top-5 del 97,09 % y una perplejidad de 32,51 en el origen frente a 32,79 en la conversion sobre una muestra corta.

## Capacidades

- Generacion de texto y razonamiento en un MoE de 95B con 7B activos por token.
- Procesamiento de imagenes: el pipeline es `image-text-to-text` y el encoder de vision BF16 esta incluido en los shards.
- Soporte de tool calling / function calling: la model card indica salida de texto incluyendo llamadas a herramientas.
- Prediccion multi-token (MTP) nativa, activable con `--mtp` en MLX-Serve para decodificacion especulativa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente en la model card.

## Casos de uso

- Ejecucion local de un MoE de 95B en Apple Silicon: con 61,10 GB de pesos en MLX, el modelo cabe en la memoria unificada de Macs con 64 GB o mas, permitiendo inferencia privada sin GPU dedicada mediante MLX-Serve.
- Asistente multimodal de escritorio: el pipeline `image-text-to-text` con encoder de vision BF16 permite describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas en aplicaciones locales. La prueba de humo del autor (descripcion de un circulo rojo sobre fondo blanco) confirma que la ruta de vision funciona, aunque no mide calidad de razonamiento visual.
- Atencion al cliente automatizada con contexto largo: el modelo soporta prompts de hasta 262.024 tokens, suficiente para mantener historiales multi-turno extensos, documentacion de producto y politicas completas en una sola ventana.
- Generacion de codigo con llamadas a herramientas: la salida soporta tool calls estructurados; el autor verifico una llamada `get_weather` en formato JSON, lo que permite integrarlo en pipelines que invocan APIs o funciones externas.
- Analisis de documentos extensos y recuperacion: la prueba funcional de recuperacion a 4K con MTP activo produjo una respuesta correcta, lo que lo hace adecuado para tareas de question answering sobre corpus largos.
- Traduccion y redaccion asistida: la suite funcional de ocho casos incluyo pruebas de prosa y traduccion con resultado favorable en ambos casos (7 de 8 pruebas superadas).
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP nativa acelera la generacion en MLX-Serve y permite experimentar con flujos de razonamiento multi-paso en local antes de desplegar en infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de evaluacion son los controles internos del autor:

| Prueba | Resultado |
|---|---|
| Tensores preservados byte a byte | 60.801 |
| Tensores de expertos enrutados y MTP identicos | 59.392 |
| Error RMS relativo de reconstruccion 8-bit (60 matrices) | 0,696 % mediana / 0,792 % maximo |
| Concordancia top-1 con teacher forcing | 54/55 posiciones (98,18 %) |
| Solapamiento medio top-5 | 97,09 % |
| Perplejidad en muestra corta | 32,51 origen / 32,79 conversion |
| Suite funcional de 8 casos | 7 superados, 1 fallo en argumentos de tool call (`{}` en lugar de `{"city":"Paris"}`) |

El autor advierte que estas cifras describen una muestra pequena y que no se midieron la divergencia KL sobre el vocabulario completo ni la concordancia de seleccion de expertos del router.

## Requisitos de hardware

- VRAM/memoria estimada: 61,10 GB de pesos en cuatro shards safetensors; se necesita memoria unificada de al menos 64 GB para cargar el modelo completo, mas margen para el contexto KV (el prompt probado alcanzo 262.024 tokens).
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (Mac Studio, MacBook Pro de gama alta). No esta orientado a GPUs NVIDIA, ya que el formato es MLX.
- Cabe en consumer GPU: no en GPUs de consumo NVIDIA; si en equipos Apple Silicon de gama alta.
- Opciones de despliegue: MLX-Serve 26.12.6 con MLX 0.33.0 (runtime probado), con soporte de `--mtp` y `--no-mtp`, `--ctx-size` y servidor HTTP en `/v1/models`. La compatibilidad con otros runtimes MLX y con Transformers no ha sido verificada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-MXFP4-MLX-Serve-8bit-Abliterated (esta ficha) | ~95B totales / 7B activos | 262.024 tokens probados | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX safetensors |
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored | ~95B totales / 7B activos | No disponible | No disponible | Hugging Face (checkpoint base) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | ~95B totales / 7B activos | No disponible | No disponible | Hugging Face (lanzamiento original) |
| ddalcu/NemoChonk-Nano-95B-A7B-Preview-MLX-Serve-MXFP4-8bit | ~95B totales / 7B activos | No disponible | No disponible | Hugging Face (conversion MLX de referencia) |

Los tres modelos comparables son la cadena de origen y las conversiones de referencia del mismo checkpoint; no se dispone de datos de benchmarks comparativos entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated" (sin ediciones de rechazo): el comportamiento puede diferir del lanzamiento original de Mistral y no incorpora salvaguardas de contenido; requiere moderacion propia en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; la perplejidad de 32,79 en una muestra corta no permite extrapolar calidad general.
- La cuantizacion 8-bit de pesos no-expertos introduce un error RMS relativo de hasta 0,792 % en las matrices convertidas, con impacto no medido en tareas de razonamiento largo.
- La evaluacion funcional es muy limitada (8 casos, 1 fallo en argumentos de tool call), por lo que el soporte de tool calling no esta garantizado en produccion.
- Compatibilidad restringida: solo se ha verificado con MLX-Serve 26.12.6 y MLX 0.33.0; otros runtimes MLX y Transformers no estan verificados.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue.
- Restricciones de licencia: `mistral-5-ecosystem-open-weight-license` con terminos propios (licencia "other"); es necesario revisar `LICENSE.md` antes de uso comercial.
- La prueba de vision es una unica prueba de humo y no establece la calidad del razonamiento visual.
- El fallo de tool call observado (`{}` en lugar de `{"city":"Paris"}`) se reproduce tanto en el origen como en la conversion, lo que sugiere un problema del checkpoint base y no de la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/mjsxi/NemoChonk-Nano-MXFP4-MLX-Serve-8bit-Abliterated
- Checkpoint base (Spellbreak): https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Lanzamiento original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Conversion MLX de referencia (ddalcu): https://huggingface.co/ddalcu/NemoChonk-Nano-95B-A7B-Preview-MLX-Serve-MXFP4-8bit
- Repositorio MLX-Serve: https://github.com/ddalcu/mlx-serve
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
