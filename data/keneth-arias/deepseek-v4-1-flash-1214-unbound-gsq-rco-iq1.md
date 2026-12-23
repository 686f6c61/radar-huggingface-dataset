# keneth-arias/DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1

## Resumen

DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1 es una cuantización comunitaria en formato GGUF y Basalt del modelo DeepSeek-V4.1-Flash-1214, un transformer de tipo mixture-of-experts (MoE) con capacidad de visión. Lo publica el usuario keneth-arias sobre el trabajo previo de nokeepai (overlay Unbound, que modifica el comportamiento de rechazo) y de ISTA-DASLab (asignaciones de cuantización GSQ-RCO IQ1_S e IQ1_M). El modelo base lo desarrolla DeepSeek.

La relevancia de esta ficha radica en que demuestra una configuración híbrida de inferencia para dos GPU Blackwell de 16 GB, 64 GB de RAM de sistema y un SSD NVMe local: el backbone MoE se reparte entre VRAM, RAM y almacenamiento, con 42,4 GiB de pesos de expertos respaldados por SSD y una tabla Engram separada de 103 GiB. El contexto configurado llega a 262.144 tokens, con decodificación especulativa (DSpark) y visión dinámica. La cuantización IQ es con pérdida, por lo que la calidad debe evaluarse antes de usarla en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con visión y módulo Engram; 40 capas, 384 expertos enrutados por capa, 6 seleccionados por token |
| Parametros totales | 748.494.643.824 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configurado en el servidor Basalt de referencia) |
| Tipos de cuantizacion | IQ1_S e IQ1_M (backbone GSQ-RCO), IQ4_NL (tabla Engram), BF16 (visión), MXFP4/BF16 (drafter DSpark), KV en FP8 |
| Idiomas soportados | no disponible |
| Licencia | other (mit-and-apache-2-0) |
| Formato de pesos | GGUF (6 shards + 2 companions) y Basalt (2 pack files) |

## Arquitectura y entrenamiento

El backbone es un transformer MoE de 40 capas con 384 expertos enrutados por capa y 6 expertos seleccionados por token. La cuantización sigue las asignaciones GSQ-RCO IQ1_S e IQ1_M de ISTA-DASLab: de las 120 matrices enrutadas, 64 usan el layout S y 56 el layout M, incluyendo las 52 posiciones que S almacena como Q1_0 tomadas de M por compatibilidad con la build de Basalt probada. La variante R conserva las proyecciones down en IQ2_XS en las capas 10, 17 y 38, y toma matrices gate y up más pequeñas en las capas 36 y 39. Esta release no introduce nueva optimización GSQ ni entrenamiento RCO.

El modelo incorpora además una tabla Engram separada de 103 GiB (cuantizada en IQ4_NL), un módulo de visión en BF16 (mmproj) y un drafter DSpark en MXFP4/BF16 para decodificación especulativa. El overlay Unbound de nokeepai modifica el comportamiento de rechazo del modelo base. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 262.144 tokens configurados).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el módulo de visión BF16.
- Razonamiento en modo thinking, con opción de desactivarlo (`--reasoning off` en llama.cpp).
- Decodificación especulativa mediante DSpark con 32 expertos en el drafter.
- Enrutamiento completo de expertos (sin overrides con pérdida en la configuración de referencia).
- Caché de conversación en disco y en memoria con reutilización de prefijos (hasta 16.554 tokens reutilizados en la prueba documentada).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y formato conversacional.

## Casos de uso

- Asistente conversacional local de contexto largo: con 262.144 tokens de ventana y caché de conversación en disco, el modelo puede mantener hilos extensos (la prueba documentada alcanzó 16.573 tokens) reutilizando prefijos y reduciendo el tiempo hasta el primer token a 0,47 s tras una interrupción.
- Análisis de documentos e imágenes en estación de trabajo: el módulo de visión BF16 permite entrada image-text-to-text para extraer información de capturas, diagramas o documentos escaneados junto con texto.
- Evaluación de modelos con comportamiento de rechazo modificado: el overlay Unbound permite estudiar cómo cambia la política de rechazo respecto al modelo base, siempre con revisión previa antes de exponerlo a usuarios.
- Investigación sobre cuantización extrema MoE: la combinación IQ1_S/IQ1_M con expertos en SSD y RAM sirve para medir el impacto de la cuantización de 1 bit en calidad y latencia en hardware de consumo profesional.
- Despliegue en dos GPU Blackwell de 16 GB: la configuración Basalt con `--gpu-mode peer` y reparto de expertos entre GPU 1, RAM y SSD permite servir un modelo de 748.000 millones de parámetros en hardware modesto.
- Generación de código y razonamiento en pipelines locales: mediante el servidor llama.cpp o Basalt con API compatible con endpoints, integrable en flujos de desarrollo que requieran privacidad de datos.
- Benchmarking de decodificación especulativa: el drafter DSpark con 32 expertos permite comparar throughput con y sin especulación en el mismo hardware (43,5 y 45,8 tokens/s medidos en dos ejecuciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se documentan métricas de rendimiento de inferencia en la configuración de referencia (dos GPU Blackwell de 16 GB a 300 W por tarjeta):

| Metrica | Valor |
|---|---|
| Throughput de generación (2 ejecuciones) | 43,5 y 45,8 tokens/s |
| Prefill sin caché (15.435 tokens) | 1.263 y 1.275 tokens/s |
| Primer token en chat de 16.525 tokens | 13,07 s |
| Primer token tras interrupción (16.554 tokens reutilizados) | 0,47 s |
| Contexto máximo configurado | 262.144 tokens |
| Chat más largo probado | 16.573 tokens |

## Requisitos de hardware

- Configuración de referencia: dos GPU Blackwell de 16 GB, 64 GB de RAM de sistema y SSD NVMe local. El repositorio ocupa 474,5 GB; cada formato de descarga pesa unos 237 GB (Basalt: 237,20 GB en 2 pack files; GGUF: 237,28 GB en 6 shards más 2 companions).
- Reparto de memoria verificado en modo peer: GPU 0 ejecuta el camino denso y la atención; por capa, 53 expertos en GPU 1, 172 en RAM y 159 en SSD. De los 102,44 GiB de pesos de expertos, 42,4 GiB permanecen en SSD junto a la tabla Engram de 103 GiB.
- Con `--ram-reserve-mib 3072`, `--resident-budget-gib 46` y `--peer-reserve-mib 640` quedaron al menos 515 MiB libres en GPU 1 y 4,27 GiB en RAM; con 320 MiB de reserva peer, GPU 1 bajó a 41 MiB libres en una conversación larga.
- No cabe en una GPU de consumo convencional (RTX 4090 de 24 GB) por el tamaño del modelo; requiere el esquema de offload a RAM y SSD o hardware con mucha más VRAM.
- Opciones de despliegue: servidor Basalt (checkout probado cf65943) con `--gpu-mode peer`, `--kv fp8`, `--spec 6`, `--draft-experts 32` y visión dinámica; llama.cpp (commit cbe12fcefd) con `--mmproj`, `--model-draft` y `--spec-type draft-dspark` para la comprobación de compatibilidad en CPU.
- Latencia y throughput: ver tabla de benchmarks (43,5-45,8 tokens/s de generación; 1.263-1.275 tokens/s de prefill).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1 (este) | 748.494.643.824 | 262.144 tokens (configurado) | GGUF, Basalt | other (mit-and-apache-2-0) | Hugging Face, 989 descargas |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | no disponible | no disponible | GGUF | no disponible | Hugging Face (donante de cuantización) |
| nokeepai/DeepSeek-V4.1-Flash-1214-Unbound | no disponible | no disponible | no disponible | no disponible | nokeep.ai (overlay de rechazo) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | modelo base original |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos donantes en la información proporcionada, por lo que la comparación se limita a la relación de dependencia entre ellos.

## Limitaciones y advertencias

- La cuantización IQ es con pérdida; la calidad de generación puede degradarse respecto al modelo base y debe evaluarse antes de usarla en producción.
- El overlay Unbound modifica el comportamiento de rechazo del modelo; el propio autor advierte de evaluarlo antes de exponerlo a usuarios.
- La inferencia depende de tráfico continuo al SSD durante la generación (42,4 GiB de expertos y 103 GiB de Engram respaldados por disco), lo que exige almacenamiento NVMe rápido y puede degradar la latencia con discos lentos.
- El rendimiento medido (43,5-45,8 tokens/s) corresponde a pruebas cortas con secuencias distintas y no garantiza resultados para otros prompts o unidades de disco.
- La memoria disponible cambia la colocación de expertos; con reservas insuficientes (320 MiB peer) la GPU 1 llegó a 41 MiB libres en conversaciones largas.
- Los procesos del host fuera del cgroup del servicio pueden hacer swap aunque el servicio lo tenga desactivado.
- La licencia es "other" con nombre mit-and-apache-2-0; conviene revisar el archivo LICENSE antes de uso comercial.
- No hay información sobre idiomas soportados ni sobre sesgos conocidos del modelo.
- El repositorio ocupa 474,5 GB y cada formato de descarga unos 237 GB; hay que descargar un solo formato y verificar los SHA256SUMS.

## Enlaces

- Hugging Face: https://huggingface.co/keneth-arias/DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Overlay Unbound (nokeep): https://nokeep.ai
- Cuantización donante ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Repositorio Basalt (checkout probado): https://github.com/jesdga95/basalt/tree/cf65943e99c8f5b2316f374c3ab88b12bdcaf0d5
- llama.cpp (commit probado): https://github.com/ggml-org/llama.cpp/tree/cbe12fcefd4a7380bc3fafce8b91f6309e0f79f4
- Pack Basalt: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1/tree/main/Basalt
- Archivos GGUF: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1/tree/main/GGUF
- Commit de conversión GGUF: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1/tree/955c94692f1bdb36c7ea3a12a224b28583a16c07/GGUF
