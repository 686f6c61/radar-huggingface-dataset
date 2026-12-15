# kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-HLUT4

## Resumen

DeepSeek-V4.1-Flash-1214-RAREBAL-HLUT4 es una cuantizacion y reoptimizacion de segundo paso (Pass-2) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario `kapitoshkina-ai`. Se trata de un transformer multimodal de tipo Mixture-of-Experts (MoE) con backbone hibrido de 40 capas que combina atencion MLA y CSA2, un modulo `Engram` de tablas de consulta y un codificador de vision `DeepSeek-ViT`. El trabajo aplica rotacion isometrica `WHT128` (Walsh-Hadamard) seguida de cuantizacion `HLUT4` (4 bits) con `RAREBAL-LDLQ` calibrado sobre activaciones empiricas, manteniendo intactos la espina dorsal, el router, el LM head y el modulo de vision.

El modelo se presenta como una distribucion orientada a entornos regulados y sistemas bare-metal, con ejecucion en C++17 sin dependencias de Python, inferencia determinista y reproducibilidad de builds. La model card declara conformidad con un conjunto amplio de normas ISO/IEC/FDA y marcos regulatorios de California y Estados Unidos, y ofrece un paquete de auditoria offline (`iso-audit-pack/`).

Es relevante ahora porque propone una via para desplegar un modelo MoE de gran escala con contexto de 1M tokens en infraestructura aislada (air-gapped), con cuantizacion W4A16 y acumulacion en FP32, y porque documenta metricas de fidelidad de cuantizacion (SQNR, similitud coseno, KLD) en lugar de limitarse a publicar pesos. El tamano del repositorio es de 503,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con backbone hibrido CED (MLA + CSA2), modulo Engram y codificador DeepSeek-ViT |
| Parametros totales | No disponible de forma verificada; la model card menciona una arquitectura logica de 763B y un recuento de 792.461.135.340 / 779.402.431.980 en el arbol de cuantizaciones |
| Parametros activos | No disponible |
| Longitud de contexto | 1M tokens (contexto y prefill de 1M declarados) |
| Tipos de cuantizacion | W4A16 con WHT128 + HLUT4 (4 bits) en expertos enrutados; espina dorsal, Engram y ViT sin cuantizar |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (shards Xet CAS); ejecucion mediante libreria `bespoke-dsv41-cpp17` |

## Arquitectura y entrenamiento

El modelo parte de `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revision `1589ebaad349c28fa53ee02584ff0b48c1728522`, licencia MIT) y se publica como finetune/derivado. La arquitectura descrita combina un backbone de 40 capas con atencion MLA y CSA2 (20+20), un modulo `Engram` de 196,6B parametros en tablas de consulta, 15.360 expertos enrutados en el backbone mas 384 expertos en tres etapas de draft multi-token `DSpark` (15.744 expertos en total), 40 expertos compartidos, routers, LM head y un codificador de vision `DeepSeek-ViT` de 0,485B.

El procesamiento de cuantizacion aplica una rotacion isometrica `WHT128` a cada matriz de pesos de experto enrutado y la empareja con `RAREBAL-LDLQ` basado en Cholesky amortiguado de Bogdan Dumitrescu en FP64 (gamma = 1), junto con una permutacion empirica de routing (`router_perm.safetensors`, tasa de acierto de silicio activo del 97,67%). La model card reporta una SQNR compuesta de 43 etapas sobre bloques FFN `SwiGLU10` de 3 matrices de 15,7258 dB de media (coseno medio 0,985868), con pico en `layer_38` de 22,7228 dB (coseno 0,997795) y minimo en `mtp_2` de 9,5446 dB (coseno 0,951705), cero violaciones de `DualReceiptGate`, una ganancia de autotest de +7,77 dB, KLD discreta MC32 de Cramer-Kolmogorov de 0,001741 nats, HSI del 100,000% a 1M, 3/3 needles y paridad 1,00000000 en CSA2 y `.kvblk`. Las tablas de `Engram` (188,83 GiB en MXFP8 nativo, repartidas en 12 shards `.safetensors` alineados a DMA de 8.192 B) y el resto de componentes se mantienen sin perdida.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Procesamiento multimodal imagen-texto a texto (pipeline `image-text-to-text`) mediante `DeepSeek-ViT`.
- Razonamiento y matemáticas: la model card menciona tecnicas de metrologia matricial y estabilidad numerica, aunque no detalla tareas especificas.
- Generacion de codigo: no se documenta de forma explicita en la informacion disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: la decodificacion especulativa `DSpark` con tres etapas de draft sugiere optimizacion para generacion multi-token, pero no se documenta explicitamente el soporte de agentes.
- Capacidades multilingues limitadas a ingles y chino segun la metadata.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Inferencia determinista y reproducible, con ejecucion en C++17 sin Python en bare metal.
- Contexto de 1M tokens con prefill de 1M y HSI del 100% declarado.
- Aislamiento de red en tiempo de enlace (zero-egress) y ausencia de PII (zero-pii).

## Casos de uso

- Atencion clinica asistida en entornos regulados: el modelo puede integrarse en sistemas que exigen trazabilidad IEC 62304 e ISO 13485, con inferencia determinista y sin salida de red, para tareas de resumen de historiales o apoyo a la decision documental con contexto de hasta 1M tokens.
- Analisis de documentacion regulatoria extensa: con 1M tokens de contexto, permite cargar expedientes completos de calidad, historiales de diseño o paquetes de auditoria y responder consultas sobre ellos sin fragmentacion.
- Despliegue air-gapped en infraestructura critica: la ejecucion en C++17 sin Python y el zero-egress en tiempo de enlace facilitan la instalacion en redes aisladas de fabricacion avanzada o microelectronica.
- Revision multimodal de imagenes tecnicas: el codificador `DeepSeek-ViT` permite procesar imagenes junto con texto para inspeccion de documentacion visual, diagramas o imagenes clinicas, siempre que el caso de uso no requiera idiomas distintos de ingles o chino.
- Generacion de codigo y asistencia en pipelines de ingenieria: aunque no se documenta tool calling, el modelo puede emplearse como generador de texto tecnico en herramientas internas de desarrollo con requisitos de reproducibilidad de builds.
- Sistemas de soporte con contexto largo en ingles o chino: conversaciones multi-turno con historial extenso gracias a la ventana de 1M tokens, en despliegues donde la licencia MIT y la ausencia de egress sean requisitos.
- Evaluacion de tecnicas de cuantizacion: el paquete de auditoria y las metricas de fidelidad publicadas permiten usar el modelo como referencia para investigar cuantizacion W4A16 con rotaciones WHT y metodos LDLQ.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR compuesta (43 etapas, SwiGLU10) | 15,7258 dB de media |
| Similitud coseno media | 0,985868 |
| Pico SQNR (`layer_38`) | 22,7228 dB (coseno 0,997795) |
| Minimo SQNR (`mtp_2`) | 9,5446 dB (coseno 0,951705) |
| KLD discreta MC32 (Cramer-Kolmogorov) | 0,001741 nats |
| HSI a 1M | 100,000% |
| Needles | 3/3 |
| Paridad CSA2 y `.kvblk` | 1,00000000 |
| Tasa de acierto de silicio activo | 97,67% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 503,1 GB en safetensors, y la model card menciona 188,83 GiB para las tablas de `Engram` en MXFP8 nativo. No se debe inferir el tamano de pesos ni la VRAM a partir del recuento de parametros, que la propia metadata marca como no verificado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el despliegue documentado apunta a bare-metal C++17 y a aceleradores ROCm (gfx906) y Tenstorrent Blackhole P150A, no a GPUs de consumo.
- Opciones de despliegue: libreria propietaria `bespoke-dsv41-cpp17` en C++17 sin Python; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card menciona una verificacion de 266 tensores de `DeepSeek-ViT` en 636-647 ms sobre el puerto 3081, sin contexto suficiente para extrapolar rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-RAREBAL-HLUT4 | No verificado (arquitectura logica 763B) | 1M | MIT | Hugging Face | Cuantizacion W4A16 con WHT128-HLUT4 y RAREBAL-LDLQ |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | MIT | Hugging Face | Modelo base del que deriva |
| kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-WHT128-HLUT4 | No verificado | 1M | MIT | Hugging Face | Pass-1 con shards Xet CAS identicos |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros de la metadata esta marcado como no verificado; no deben extraerse conclusiones de tamano o VRAM a partir de el.
- Los benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) no estan publicados; las metricas disponibles son de fidelidad de cuantizacion, no de capacidad.
- Idiomas limitados a ingles y chino; no hay soporte documentado de castellano ni de otros idiomas.
- La cuantizacion a 4 bits en los expertos enrutados introduce perdida (SQNR minimo de 9,5446 dB en `mtp_2`), lo que puede degradar tareas sensibles a precision numerica.
- La conformidad declarada con normas ISO, FDA y marcos regulatorios de California y Estados Unidos es una afirmacion del autor en la model card; no se aporta certificacion externa verificable en la informacion disponible.
- El despliegue depende de una libreria propietaria (`bespoke-dsv41-cpp17`) sin soporte documentado en los ecosistemas habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- La licencia MIT permite uso comercial, pero el cumplimiento regulatorio en sectores sanitarios o criticos requiere validacion independiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-HLUT4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante Pass-1 relacionada: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-WHT128-HLUT4
- Executive Order 14363 (Genesis Mission): https://www.whitehouse.gov/presidential-actions/2025/11/launching-the-genesis-mission/
