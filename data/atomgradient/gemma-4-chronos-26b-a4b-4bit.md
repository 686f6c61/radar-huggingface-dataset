# AtomGradient/Gemma-4-Chronos-26B-A4B-4bit

## Resumen

Gemma-4-Chronos-26B-A4B-4bit es un paquete de pesos en safetensors de 4 bits derivado de google/gemma-4-26B-A4B-it, adaptado por AtomGradient para su framework Chronos v0.6.16 de aprendizaje continuo ("continual learning"). El modelo conserva los pesos cuantizados del language model de la familia Gemma 4 (variante 26B-A4B, presumiblemente MoE con 4B activos segun la nomenclatura) y elimina de forma sin perdida las torres de vision y audio, quedando como un modelo puramente textual.

La relevancia de este paquete reside en su integracion con Chronos: incluye un puente de roles continuo firmado denominado `chronos_coupling.v9rk` (formato `0x1c9 / VSP1`) que permite abrir directamente ledgers cognitivos cifrados `H/C` generados por modelos de la familia Qwen3.5-Chronos, sin migracion de datos y con arbitraje latente de Tier-2 sin generacion de texto. Esta orientado a despliegue on-device en Apple Metal y CPU SIMD, y se distribuye bajo licencia Apache-2.0.

El repositorio ocupa 14,2 GB y fue creado el 16 de diciembre de 2026, con cero descargas y cero likes en el momento de la consulta. La informacion disponible sobre arquitectura, entrenamiento y benchmarks es muy limitada; los datos que no aparecen en la model card se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Gemma 4 (variante 26B-A4B); detalles de capas y atencion no disponibles |
| Parametros totales | 26B (segun el identificador del modelo; recuento sin verificar) |
| Parametros activos | 4B (segun el identificador "A4B"; recuento sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX 4-bit, segun la model card) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cuantizacion 4-bit) |

## Arquitectura y entrenamiento

La model card indica que el paquete adapta google/gemma-4-26B-A4B-it, originalmente cuantizado a 4 bits en formato MLX por mlx-community/gemma-4-26b-a4b-it-4bit. El identificador "26B-A4B" sugiere una arquitectura Mixture of Experts con aproximadamente 26.000 millones de parametros totales y 4.000 millones activos por token, aunque la model card no detalla el numero de expertos, la dimension del modelo ni la estructura de atencion. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO o similares.

La innovacion propia de este paquete es la eliminacion sin perdida de los tensores redundantes de vision y audio (`vision_tower.*`, `embed_vision.*`, `audio_tower.*`, `embed_audio.*`) en la capa binaria de safetensors, preservando de forma bit-exacta los pesos cuantizados del language model (`language_model.model.*`). Ademas, incorpora el puente de manifold de roles `chronos_coupling.v9rk` (formato firmado `0x1c9 / VSP1`) que habilita la interoperabilidad de ledgers cognitivos entre familias de modelos dentro del framework Chronos. No se documentan innovaciones de decodificacion especulativa, atencion lineal ni tecnicas de entrenamiento adicionales.

## Capacidades

- Generacion de texto y razonamiento en modalidad puramente textual (las torres de vision y audio han sido eliminadas).
- Aprendizaje continuo mediante el framework Chronos: el modelo puede almacenar y recuperar recuerdos persistidos en un directorio de estado (`state_dir`), como muestra el ejemplo de la model card con `brain.remember(...)` y `brain.ask(...)`.
- Interoperabilidad de ledgers cognitivos: los ledgers cifrados `H/C` escritos por modelos Qwen3.5-Chronos se abren directamente sin migracion.
- Arbitraje latente de Tier-2 sin generacion de texto (`tier2_generated_text_tokens == 0`).
- Ejecucion on-device en Apple Metal y CPU SIMD.
- Soporte de tool calling, function calling, modo thinking, agentes multi-paso y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente personal on-device con memoria persistente: el modelo puede recordar hechos entre sesiones mediante `brain.remember` y recuperarlos con `brain.ask`, usando un directorio de estado local y ejecutandose en Apple Metal sin depender de la nube.
- Despliegue en portatiles Apple Silicon: al estar cuantizado a 4 bits y pensado para Metal y CPU SIMD, es adecuado para inferencia local en Macs con memoria unificada, reduciendo costes de servidor.
- Migracion entre familias de modelos sin perdida de memoria: un equipo que cambie de Qwen3.5-Chronos a Gemma-4-Chronos puede conservar los ledgers cognitivos `H/C` sin reescribir ni reindexar el historial.
- Sistemas de arbitraje latente en pipelines de agentes: el modo Tier-2 sin generacion de texto permite tomar decisiones de enrutamiento o seleccion de herramientas sin emitir tokens, reduciendo latencia y coste.
- Prototipado de investigacion en aprendizaje continuo: el paquete sirve como base reproducible para experimentar con actualizacion de conocimiento a largo plazo y comparar comportamientos entre familias de modelos bajo el mismo framework Chronos.
- Aplicaciones de privacidad estricta: al ejecutarse localmente y mantener el estado cognitivo en disco del usuario, encaja en escenarios donde los datos no pueden salir del dispositivo (notas personales, documentacion interna, registros medicos o legales).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 14,2 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos completos; el requisito real de inferencia (incluyendo KV cache y overhead) no esta documentado.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card menciona explicitamente Apple Metal y CPU SIMD como backends soportados.
- Encaje en GPU consumer: no confirmado; por tamano de pesos (14,2 GB) podria encajar en GPUs con 16 GB o mas de VRAM, pero no hay datos oficiales que lo verifiquen.
- Opciones de despliegue: el paquete esta disenado para `chronos-infer` (`ChronosBrain.open(...)`) y `chronos-learn`, instalables via pip. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-Chronos-26B-A4B-4bit | 26B totales / 4B activos (sin verificar) | No disponible | Apache-2.0 | safetensors 4-bit | Paquete Chronos con eliminacion de torres de vision/audio y puente de roles |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos (sin verificar) | No disponible | No disponible en esta ficha | safetensors | Modelo base original de Google |
| mlx-community/gemma-4-26b-a4b-it-4bit | 26B totales / 4B activos (sin verificar) | No disponible | No disponible en esta ficha | safetensors MLX 4-bit | Cuantizacion 4-bit de referencia usada como origen |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El recuento de parametros indicado en el identificador (26B totales, 4B activos) no esta verificado; no deben inferirse requisitos de VRAM ni tamano de pesos a partir de el.
- La eliminacion de las torres de vision y audio implica que el modelo no puede procesar imagenes ni audio; es estrictamente textual.
- No hay informacion sobre sesgos, tasas de alucinacion, cobertura idiomatica ni longitud de contexto efectiva.
- El paquete depende de las librerias `chronos-learn` y `chronos-infer` y del framework Chronos v0.6.16; fuera de ese ecosistema su uso no esta documentado.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no existe validacion comunitaria del funcionamiento del paquete.
- Aunque la licencia declarada es Apache-2.0, la model card remite a `NOTICE.md` y `LICENSE-weights.txt` para la atribucion de los pesos originales; conviene revisar esos ficheros antes de un uso comercial.
- No se documentan requisitos de hardware minimos ni comportamiento en GPUs no Apple.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Gemma-4-Chronos-26B-A4B-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Cuantizacion MLX de origen: https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit
- Ficheros de atribucion referenciados en la model card: `NOTICE.md` y `LICENSE-weights.txt` dentro del repositorio.
