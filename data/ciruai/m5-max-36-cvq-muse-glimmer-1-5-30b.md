# ciruai/M5-Max-36-CVQ-Muse-Glimmer-1.5-30B

## Resumen

Muse Glimmer 1.5 30B CVQ v4.0 es un empaquetado cuantizado del modelo denso de 30B parámetros Muse Glimmer 1.5 30B, desarrollado originalmente por Meta y redistribuido por ciruai en formato CVQ v4.0 con licencia Apache 2.0. El pack comprime el checkpoint original en BF16 (59,6 GB) a una descarga de 15,0 GiB, es decir, 4,15 bits por peso, manteniendo cachés de atención en BF16 exacto, embeddings y cabeza de salida en 8 bits y la ventana de contexto nativa completa de hasta 1 millón de tokens.

El objetivo es hacer viable la inferencia de un modelo de 30B en Macs de Apple silicon con 36 GB, 48 GB o más de memoria unificada, algo inviable con el checkpoint original. La cuantización busca un equilibrio entre reducción de memoria y fidelidad: según el autor, la coincidencia de la predicción top-1 con el modelo BF16 es del 96,38 % sobre 130.944 posiciones evaluadas, con una divergencia KL media de 0,0161 nats.

Es relevante ahora porque demuestra cuantización de bajo bitwidth con decodificación especulativa (drafter CVQ de 1,6 GiB) aplicada a contextos muy largos en hardware de consumo, un espacio tradicionalmente reservado a GPUs de datacenter. El modelo está orientado a generación de texto y conversación, y su ecosistema de ejecución depende de la aplicación propietaria Ciru RCS para Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base denso; arquitectura del transformer no detallada en la información proporcionada) |
| Parametros totales | 30B (modelo base Muse Glimmer 1.5 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens nativos; configuraciones verificadas a 262.144 (36 GB) y 524.288 (48 GB) |
| Tipos de cuantizacion | CVQ v4.0 a 4,15 bits/peso; embeddings y cabeza de salida en 8 bits; cachés de atención en BF16 exacto |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0, sujeta a USAGE_POLICY.md |
| Formato de pesos | safetensors (55 archivos, índice model.safetensors.index.json, cvq_manifest.json) |
| Tamano del repositorio | 16,5 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B (revision 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

No se ha publicado en la información proporcionada la arquitectura interna del modelo base más allá de que se trata de un modelo denso de 30B parámetros con contexto nativo de 1 millón de tokens. Tampoco se detallan los datos de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO.

La innovación técnica destacable de esta ficha es el propio formato de compresión CVQ v4.0, que reduce un checkpoint BF16 de 59,6 GB a 15,0 GiB mientras preserva cadenas de atención en BF16 exacto y cabezas de embeddings y salida en 8 bits. El pack se complementa con un drafter especulativo CVQ de 1,6 GiB (ciruai/M5-Max-CVQ-Muse-Glimmer-1.5-30B-DFlash2) para decodificación especulativa sin pérdida. El autor reporta una coincidencia top-1 del 96,38 % y una KL media de 0,0161 nats frente al BF16 sobre 130.944 posiciones técnicas y de razonamiento, además de 97,34 % top-1 y 0,0066 nats de KL sobre un holdout sellado de 65.536 posiciones. Las mediciones de velocidad se realizaron el 30 y 31 de diciembre de 2026 en un Apple M5 Ultra de 512 GiB con Metal 4.1; los perfiles de memoria para 36 GB y 48 GB se verificaron bajo límites simulados de memoria y núcleos.

## Capacidades

- Generación de texto y conversación multi-turno en contextos de hasta 1 millón de tokens nativos.
- Capacidad de razonamiento y contenido técnico, inferida de la evaluación de fidelidad sobre posiciones técnicas y de razonamiento.
- Decodificación especulativa mediante drafter complementario CVQ v4.0 (1,6 GiB).
- Concurrencia de hasta 8 slots en configuración de 1M de contexto (64 GB o más) y 4 slots en configuraciones de 256K y 512K.
- Renderizado de prompts y procesamiento de contexto largo, con throughput de prompt reportado de 2.660–2.771 tokens/s a 4K y 2.434–2.479 tokens/s a 32K.
- Soporte de tool calling, function calling y capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modalidades adicionales (visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: gracias a la ventana de 1M de tokens nativa, el modelo puede ingerir manuales completos, código corporativo o expedientes largos en una sola pasada sin técnicas de fragmentación, con la ventaja de mantener la atención en BF16 exacto.
- Asistente de programación sobre repositorios completos: la combinación de contexto de 1M y 4–8 slots concurrentes permite atender peticiones de desarrolladores sobre bases de código grandes en local, sin depender de infraestructura cloud.
- Generación de texto conversacional local en Mac: el perfil de 22,86 GiB RSS en un Mac de 36 GB y 28,04 GiB en un de 48 GB permite desplegar un modelo de 30B en hardware de consumo, adecuado para prototipado y demos privadas.
- Investigación y evaluación de cuantización: el modelo sirve como caso de estudio de compresión a 4,15 bits con métricas de fidelidad documentadas (KL, top-1), útil para investigadores que comparen esquemas de cuantización en contextos largos.
- Servicios de inferencia con alta concurrencia local: con 8 slots y 408–443 tokens/s agregados en la configuración de 1M en M5 Ultra, el modelo puede atender varias sesiones simultáneas en un único equipo de 512 GiB.
- Procesamiento de prompts muy largos: el throughput de prefill de 2.434–2.771 tokens/s permite aplicaciones como resumen o extracción sobre documentos de decenas de miles de tokens con latencias acotadas.
- Entornos con requisitos de privacidad: la ejecución completamente local en Mac evita el envío de datos a servicios externos, adecuado para prototipos con datos sensibles bajo revisión de la política de uso.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Coincidencia top-1 con BF16 (130.944 posiciones) | 96,38 % |
| Coincidencia top-1 de alta confianza con BF16 | 99,86 % |
| Divergencia KL media vs BF16 (130.944 posiciones) | 0,0161 nats |
| Divergencia KL media vs BF16 (holdout sellado, 65.536 posiciones) | 0,0066 nats |
| Top-1 en holdout sellado | 97,34 % |
| Decodificación especulativa híbrida (T=0 / T=1.0, M5 Ultra) | 141–149 / 131–151 tokens/s |
| Procesamiento de prompt 4K / 32K (M5 Ultra) | 2.660–2.771 / 2.434–2.479 tokens/s |
| Throughput agregado con 8 slots (M5 Ultra) | 408–443 tokens/s |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible. Las métricas anteriores evalúan fidelidad frente al checkpoint BF16 y velocidad de inferencia, no calidad de las respuestas.

## Requisitos de hardware

- Memoria después de carga: 22,86 GiB en Mac de 36 GB (256K, 4 slots), 28,04 GiB en Mac de 48 GB (512K, 4 slots) y 34,73 GiB en Mac de 64 GB o más (1M, 8 slots). Presupuestos declarados de 24,8 GiB y 33,0 GiB respectivamente.
- Descarga total: 15,0 GiB de modelo más 1,6 GiB de drafter.
- Hardware soportado: familia Apple M5 en adelante, con Metal 4.1 y macOS 27.2 o posterior. Las medidas de velocidad se obtuvieron en un Apple M5 Ultra de 512 GiB.
- No se proporcionan requisitos para GPUs NVIDIA/AMD ni datos de VRAM en CUDA.
- El modelo no cabe en GPUs de consumo convencionales con el formato CVQ v4.0, que está diseñado para memoria unificada de Apple silicon; no se reportan alternativas para RTX 4090, A100 o H100.
- Opciones de despliegue: Ciru RCS for Mac 0.2.0-beta.45 o superior. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Velocidad y latencia: según la tabla de benchmarks en M5 Ultra; en Macs de 36 GB y 48 GB las velocidades están proyectadas a partir del ancho de banda de memoria y el número de núcleos GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B CVQ v4.0 (ciruai) | 30B denso | 1M | safetensors CVQ v4.0, 15,0 GiB | Apache 2.0 | Hugging Face; ejecución con Ciru RCS for Mac |
| Muse Glimmer 1.5 30B (meta-models) | 30B denso | 1M | BF16, 59,6 GB | No especificada en la ficha | Hugging Face; checkpoint original |
| Muse Glimmer 1.5 30B DFlash2 (drafter, ciruai) | No disponible | No aplica | safetensors CVQ v4.0, 1,6 GiB | No especificada en la ficha | Hugging Face; complemento de decodificación |

No se dispone de datos comparativos de benchmarks de calidad ni de especificaciones de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4,15 bits introduce una divergencia respecto al BF16 (KL media de 0,0161 nats, 3,62 % de desacuerdo en top-1), con riesgo de acumulación de errores en generaciones muy largas o de razonamiento complejo.
- La inferencia depende de la aplicación Ciru RCS for Mac y de la familia Apple M5 con Metal 4.1 y macOS 27.2; no se documentan formatos estándar alternativos, lo que limita la portabilidad.
- El formato CVQ v4.0 es específico del autor y no se indica que sea compatible con ecosistemas como llama.cpp, vLLM u Ollama, lo que dificulta la integración en pipelines de producción convencionales.
- Los idiomas soportados no están documentados, por lo que no se garantiza cobertura multilingüe.
- El repositorio tiene 0 descargas y 0 likes y fue subido el 31 de diciembre de 2026; no hay validación independiente de las métricas reportadas, todas obtenidas por el propio author.
- La memorización y el sesgo del modelo base no se describen; al ser un modelo de 30B orientado a texto, puede alucinar hechos, citas y código.
- La licencia Apache 2.0 incluye un USAGE_POLICY.md adicional cuyo contenido no se detalla; conviene revisarlo antes de uso comercial.
- El alcance del recuento de parámetros no está verificado en Hugging Face y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Los perfiles de 36 GB y 48 GB se validaron en memoria simulada, no en hardware físico; el rendimiento real dependerá del ancho de banda y de los núcleos GPU del equipo.

## Enlaces

- Hugging Face: https://huggingface.co/ciruai/M5-Max-36-CVQ-Muse-Glimmer-1.5-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter especulativo: https://huggingface.co/ciruai/M5-Max-CVQ-Muse-Glimmer-1.5-30B-DFlash2
- Licencia: LICENSE (archivo del repositorio)
- Política de uso: USAGE_POLICY.md (archivo del repositorio)
