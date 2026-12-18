# Crispyginger/NemoChonk-Flash-422B-A24B-Preview-RAD

## Resumen

NemoChonk-Flash-422B-A24B-Preview-RAD es un contenedor de pesos en formato Radiance (`.rad`) generado por el usuario Crispyginger a partir del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`. No es un modelo entrenado desde cero, sino un reempaquetado bit a bit de los pesos originales en un contenedor optimizado para el motor de inferencia Radiance (`opengfx1030/radiance`) sobre GPUs AMD `gfx1030` con ROCm. El repositorio ocupa 254,9 GB e incluye el contenedor de pesos, una plantilla de chat Jinja de Mistral Tekken v15, un perfil de residencia de expertos y la licencia upstream.

El modelo base es un Mixture-of-Experts (MoE) de 422.000 millones de parámetros totales con 24.000 millones activos por token, orientado a tareas de lenguaje, razonamiento, generación de código y uso de herramientas. La versión RAD conserva los expertos enrutados en OCP MXFP4 nativo y el tronco en BF16 sin recuantizar, e incluye una cabeza de decodificación especulativa MTP (multi-token prediction) de 3 tokens. Se ha verificado en 4× AMD Radeon PRO V620 (128 GiB de VRAM más 256 GiB de RAM) con velocidades de decodificación de 18,7 a 25,3 tok/s en un solo stream.

Su relevancia radica en demostrar que un modelo de 422B puede servirse en hardware AMD de gama profesional con cuantización MXFP4 nativa y decodificación especulativa, algo poco común en el ecosistema, donde la mayoría de los despliegues de modelos de este tamaño se hacen sobre NVIDIA con vLLM o TGI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con cabeza MTP de decodificación especulativa |
| Parámetros totales | 422B (422.000 millones) |
| Parámetros activos | 24B (24.000 millones) |
| Longitud de contexto | Hasta 131.072 tokens configurados en el ejemplo (`max-model-len: 131072`); vocabulario Tekken v15 de 262K |
| Tipos de cuantización | OCP MXFP4 nativo en expertos enrutados; BF16 en el tronco; KV cache en FP8 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License (`mistral-5-ecosystem-open-weight-license`) |
| Formato de pesos | Contenedor Radiance `.rad` (39.268 tensores, 237,36 GiB) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura Mixture-of-Experts con 422B de parámetros totales y 24B activos por token, lo que permite un coste de cómputo por token comparable a un modelo denso de ~24B mientras se mantiene la capacidad representacional de un modelo de 422B. El reempaquetado RAD no introduce cambios en los pesos: los expertos enrutados se almacenan en OCP MXFP4 nativo y el tronco en BF16, ambos preservados bit a bit desde el checkpoint original. El contenedor incluye además una cabeza MTP (multi-token prediction) nativa de 3 tokens para decodificación especulativa, lo que reduce el número de pasos de decodificación necesarios.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base, ya que la model card del reempaquetado no los detalla. La innovación técnica destacable de esta versión es el formato `.rad`, diseñado para el motor Radiance con soporte de tensor parallelism (`tp: 4`), colocación jerárquica de expertos (`placement: expert_tiered`), perfil de residencia LFU precalculado (`expert-stats.json`) y un motor de calor para gestionar qué expertos residen en VRAM frente a RAM del host. También se documenta el uso de `RADIANCE_PREFILL_RING_SCALE=1.5` para evitar desbordamientos del anillo de prefill en fragmentos de 4K tokens.

## Capacidades

- Generación de texto en inglés y otros idiomas (idiomas exactos no disponibles).
- Razonamiento con modo de pensamiento, mediante etiquetas think en la plantilla Tekken v15.
- Generación de código, verificado en C++20 según la model card.
- Matemáticas, con verificación de una respuesta numérica exacta (`97408265472`) en el benchmark de decodificación.
- Tool calling / function calling mediante los marcadores `[AVAILABLE_TOOLS]`, `[TOOL_CALLS]`, `[ARGS]` y `[TOOL_RESULTS]` de la plantilla Tekken v15.
- Razonamiento multi-paso y agentes, con soporte de turnos de herramienta (Tool Turn 2 verificado).
- Decodificación especulativa nativa con cabeza MTP de 3 tokens.
- Capacidad de contexto largo, verificado hasta 57K tokens en prefill y configurado hasta 131K.
- Solo lenguaje: los tensores del codificador de visión (`vision_encoder.*`, `vision_language_adapter.*`) se han omitido en este reempaquetado, por lo que no hay capacidades de visión.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana configurable de hasta 131.072 tokens y al soporte de tool calling de Tekken v15, lo que permite consultar sistemas internos (pedidos, tickets, CRM) sin perder el hilo de la conversación.
- Generación de código en producción: con soporte verificado de C++20 y tool calling, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o resolución de incidencias con acceso a herramientas del repositorio.
- Asistentes de razonamiento matemático: el modo de pensamiento con etiquetas think y la verificación de respuestas numéricas exactas lo hacen adecuado para tutores o validadores de cálculos en dominios técnicos.
- Procesamiento de documentos largos: con 57K tokens verificados en prefill y 131K configurados, puede resumir contratos, informes o expedientes extensos en una sola pasada sin troceado agresivo.
- Agentes autónomos multi-paso: la combinación de tool calling, razonamiento con etiquetas think y decodificación especulativa MTP permite construir agentes que encadenan varias llamadas a herramientas manteniendo latencias aceptables (18,7-25,3 tok/s en single-stream).
- Servicio de inferencia en hardware AMD: el contenedor `.rad` está optimizado para GPUs `gfx1030` con ROCm, por lo que es una opción para organizaciones con infraestructura AMD Radeon PRO V620 que quieran servir un modelo de 422B sin depender de NVIDIA.
- Despliegue con concurrencia moderada: con 4 streams concurrentes verificados a 19,3 tok/s agregados (5,2-5,4 tok/s por stream, TTFT de 2,92 s), es viable para servicios internos con pocos usuarios simultáneos.

## Benchmarks y rendimiento

La model card incluye mediciones de rendimiento del motor Radiance sobre 4× AMD Radeon PRO V620 (`gfx1030`, 128 GiB VRAM + 256 GiB RAM, límite de 180 W, `p2p: "off"`):

| Carga de trabajo | Velocidad | Notas |
|---|---|---|
| Decodificación single-stream (matemáticas, respuesta exacta `97408265472`) | 24,1 – 25,3 tok/s | `expert_tiered` + motor de calor LFU + MTP |
| Decodificación single-stream (código C++20 / Tool Turn 2) | 18,7 – 20,8 tok/s | Tool calling Tekken v15 verificado |
| Prefill / decodificación 4K en frío (`RUBY-6402`) | 572 tok/s prefill / 13,9 tok/s decodificación | TTFT de 6,28 s, PASS |
| Prefill / decodificación 12K en frío (`JADE-9047`) | 471 tok/s prefill / 22,0 tok/s decodificación | PASS |
| Prefill / decodificación 16K en frío (`EMERALD-8812`) | 462 tok/s prefill / 22,7 tok/s decodificación | PASS |
| Prefill / decodificación 64K en frío (`SAPPHIRE-3141`, 57K tokens) | 444 tok/s prefill / 16,7 tok/s decodificación | PASS |
| Decodificación concurrente de 4 streams | 19,3 tok/s agregados | 5,2 – 5,4 tok/s por stream, TTFT de 2,92 s |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: la configuración verificada usa 128 GiB de VRAM repartidos en 4 GPUs (32 GiB por GPU) más 256 GiB de RAM del host, con `host-pool-mib: 159744` y `host-mib: 215040`. El contenedor de pesos ocupa 237,36 GiB en disco.
- GPUs recomendadas: 4× AMD Radeon PRO V620 (`gfx1030`) es la configuración verificada. El motor Radiance requiere soporte de la arquitectura NemoChonk y está orientado a ROCm; no se documenta soporte para NVIDIA.
- ¿Cabe en consumer GPU? No. El modelo necesita al menos 128 GiB de VRAM más 256 GiB de RAM del host en la configuración de referencia, muy por encima de cualquier GPU de consumo.
- Opciones de despliegue: exclusivamente el motor `opengfx1030/radiance` con soporte de arquitectura NemoChonk. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 6,28 s en prefill de 4K en frío y 2,92 s en concurrencia; throughput de 18,7-25,3 tok/s en single-stream y 19,3 tok/s agregados con 4 streams. El tensor parallelism se configura con `tp: 4` y `tp-wire: wht6`; se recomienda `expert-split: "142,86,142,142"` cuando el rank 1 es PCIe Gen3 x8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-RAD | 422B totales / 24B activos | Hasta 131K configurados | Mistral 5 Ecosystem Open Weight License | Hugging Face, formato `.rad` |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B totales / 24B activos | No disponible | Mistral 5 Ecosystem Open Weight License | Hugging Face, pesos originales |
| Otros MoE de ~400B (p. ej. familia Mixtral o DeepSeek) | No disponible en la información proporcionada | No disponible | No disponible | No disponible |

La única comparación directa documentada es con el modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, del que este repositorio es un reempaquetado sin recuantización. No se dispone de datos de rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo lenguaje: los tensores de visión se han omitido, por lo que no hay capacidades multimodales.
- Motor propietario: requiere el motor `opengfx1030/radiance` con soporte de NemoChonk; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Hardware restringido: la configuración verificada es 4× AMD Radeon PRO V620 con ROCm; no se documenta funcionamiento en NVIDIA ni en GPUs de consumo.
- Licencia: Mistral 5 Ecosystem Open Weight License, con restricciones de uso comercial que deben revisarse en `LICENSE.md` antes de desplegar en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación en la información disponible.
- Idiomas: no se especifican los idiomas soportados, por lo que el rendimiento multilingüe es desconocido.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad.
- Reputación del repositorio: 0 descargas y 0 likes en el momento de la consulta; es un reempaquetado de terceros, no una publicación oficial de Mistral, por lo que conviene validar la integridad de los pesos frente al checkpoint original.
- Concurrencia limitada: con 4 streams concurrentes la velocidad cae a 5,2-5,4 tok/s por stream, insuficiente para servicios de alta concurrencia.
- El perfil `expert-stats.json` es opcional pero recomendado para arranque en caliente; sin él, el rendimiento inicial puede ser inferior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Crispyginger/NemoChonk-Flash-422B-A24B-Preview-RAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Motor Radiance: https://github.com/opengfx1030/radiance
- Licencia: `LICENSE.md` en el repositorio de Hugging Face
