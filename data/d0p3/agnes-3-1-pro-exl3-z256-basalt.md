# d0p3/Agnes-3.1-Pro-EXL3-z256-Basalt

## Resumen

Agnes-3.1-Pro-EXL3-z256-Basalt es una cuantización comunitaria del modelo Agnes-3.1-Pro (propiedad de Agnes AI, con linaje sobre Qwen3.8-Flash-Next) realizada directamente desde BF16 con ExLlamaV3 en formato EXL3 (`mul1`, codebook calibrado sobre 128 × 2048 filas) y empaquetada en un único archivo `.basalt` de 94,98 GiB para el motor de inferencia Basalt (`backend qwen4exp`). El objetivo declarado por el autor es que el modelo completo —tórreo de visión Qwen3-VL incluido— quepa al 100 % en 24 GB de VRAM más 64 GB de RAM con 0,0 GiB de expertos en SSD.

El modelo es un MoE multimodal de tipo imagen-texto a texto con 58,88 mil millones de parámetros almacenados en pesos completos según los metadatos del Hub, ventana de contexto anunciada de 1 M (YARN) y decodificación especulativa mediante un drafter DFlash2 remapeado a las capas `[5, 15, 33, 43, 53]`. La receta aprovecha la duplicación byte a byte de las capas 20-23 en 24-27 y 28-31 para cuantizar solo 48 capas únicas y recuperar 9,45 GiB mediante deduplicación en tiempo de carga.

La relevancia inmediata es de ingeniería: el autor reporta `0.0 GiB` de spill a SSD, 3.366 tok/s de prefill a 16K y 127-239 tok/s de generación en una sola RTX 4090 con 64 GB de DDR5, además de 9,3/10 en una tarea agéntica propia (ProcDeck) ejecutada de extremo a extremo con enrutado 100 % sin pérdidas. Es un artefacto de cuantización recién publicado (1 de enero de 2027) con 0 descargas y 6 likes en el momento de la consulta, licencia `qwen-community-license-1.0` y soporte dependiente de un motor no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal transformer con torre de visión Qwen3-VL, hiperconexiones (sección `hc8`), atención/SSM densos y drafter especulativo DFlash2 |
| Parametros totales | 58,88 mil millones (58.880 en metadatos del Hub; pesos EXL3 de 3,479 bpw de media sobre 48 capas únicas) |
| Parametros activos | no disponible |
| Longitud de contexto | 1 M anunciada con YARN; 512K configurados y validados en las pruebas (`max-context: 524288`), 32K en la medición de velocidad |
| Tipos de cuantizacion | EXL3 `mul1` con codebook z256 (3,0 / 3,5 / 4,0 bpw por grupo de capas), proyecciones densas a 6 bpw convertidas a Q6_K/Q8_0, `lm_head` a 8 bpw, tabla PLE n-gram IQ4_NL, KV en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | `qwen-community-license-1.0` (campo `license: other` en el Hub) |
| Formato de pesos | `.basalt` único (94,978 GiB, 101.982.144.607 bytes, 15 secciones verificadas con SHA-256); sin shards safetensors ni GGUF independiente |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 56 capas lógicas, de las cuales solo 48 son únicas: Agnes-3.1-Pro replica byte a byte las capas 20-23 en los bloques 24-27 y 28-31. La pila incluye proyecciones densas y expertos compartidos, un bloque de hiperconexiones cuantizado a 8 bits (`hc8`, 0,750 GiB), la torre de visión Qwen3-VL completa (`vision/mmproj`, 0,845 GiB) y un vocabulario de texto de visión (0,010 GiB). Sobre las atribuciones del Hub, el linaje declarado incluye `Agnes-AI/Agnes-3.1-Pro`, `Qwen/Qwen3.8-Flash-Next` e `incoai/Qwen3.8-Flash-Next-DFlash2`.

La cuantización se hizo en una sola pasada desde BF16 (139 shards, 396 GB) con ExLlamaV3 y calibración sobre 128 × 2048 filas, sin cuantización doble. A las 4 capas repetidas 20-23 se les asigna 4,0 bpw porque se ejecutan tres veces por token; 38 capas activas quedan a 3,5 bpw; y solo 6 capas frías tardías (46, 47, 49, 52, 53, 54) bajan a 3,0 bpw, seleccionadas con un perfil de enrutado real de código. Las proyecciones densas y los expertos compartidos se preservan a 6 bpw (Q6_K/Q8_0) y `lm_head` a 8 bpw con 50,16 dB de SQNR. El paquete incorpora además un perfil de expertos aprendido (`qwen4exp-56x512.prof`) necesario para servir las 56 capas, la tabla PLE n-gram con lectura directa desde NVMe (`ple-io: direct`) y el drafter DFlash2 ya remapeado. No se documenta composición del dataset de preentrenamiento, número de tokens ni uso de RLHF o DPO para el modelo base.

## Capacidades

- Generación de texto y razonamiento de propósito general en un MoE de 58,88 mil millones de parámetros almacenados.
- Generación y edición de código, con énfasis declarado en salida estructurada (JSON, código) donde el autor mide 239 tok/s frente a 118 tok/s en prosa.
- Entrada multimodal imagen-texto: la torre Qwen3-VL completa viaja dentro del paquete y la tarea agéntica reportada se ejecutó con visión activada.
- Contexto largo: ventana anunciada de 1 M con escalado YARN, 512K configurados y `pp16384` medido; los expertos permanecen residentes hasta ~256K de contexto activo.
- Decodificación especulativa nativa mediante drafter DFlash2 con `--spec 8 --suffix-draft 4`, integrada en el mismo archivo `.basalt`.
- Soporte de despliegue agéntico multi-paso: el benchmark ProcDeck se ejecutó de extremo a extremo con herramientas (FFI de Win32, NVML), aunque la model card no documenta de forma explícita tool calling o function calling como capacidad formal.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Despliegue local en estación de trabajo con RTX 4090: el paquete está calibrado para 24 GB de VRAM más 64 GB de RAM con `--resident-budget-gib 36`, lo que permite servir un MoE de 58,88 mil millones con contexto de 512K sin recurrir a GPU de datacenter.
- Asistente de código con salida estructurada: el autor mide 239 tok/s (lossless) en generación de código/JSON, casi el doble que en prosa, lo que encaja con pipelines de generación de parches, esquemas o configuraciones verificables.
- Agentes de escritorio y automatización de sistema: la integración con FFI nativa y NVML mostrada en ProcDeck (9,3/10 con enrutado 100 % sin pérdidas) sirve de referencia para tareas que combinan lectura de sistema, visión y generación de código.
- Análisis de imágenes con texto: la torre Qwen3-VL embebida permite pasar capturas, diagramas o documentos escaneados junto con instrucciones largas en una misma ventana de 1 M.
- Procesamiento de contextos masivos (repositorios, expedientes, logs): a 512K de contexto los expertos siguen residentes y solo ~2,4 GiB de cola fría salen a SSD, un compromiso razonable para trabajos de larga duración en una sola máquina.
- Inferencia de alto rendimiento por petición corta: con prefill de 3.366 tok/s a 16K y 127-239 tok/s de decodificación, es apto para servicio interactivo en un equipo personal sin cola de batching.
- Evaluación y comparación de cuantizaciones: el paquete trae receta por capas, SQNR y curva de spill a SSD, útil como referencia reproducible para quien compare EXL3 frente a NVFP4 sobre el mismo modelo base.

## Benchmarks y rendimiento

Las cifras siguientes provienen de `basalt-bench` en RTX 4090 de 24 GB con 64 GB DDR5, Ryzen 9 9950X3D, `--kv nvfp4 --ple-io direct --ple-table-ram 0 --spec 8 --suffix-draft 4 --resident-budget-gib 36 --max-context 32768`, con deduplicación lossless de 8 capas activa.

| Configuracion | pp16384 | tg conv | tg struct (codigo/JSON) | tg prose | Spill a SSD |
|---|---:|---:|---:|---:|---:|
| EXL3 z256, lossless (`route-prior 0`) | 3.366 ± 360 tok/s | 127 ± 10 tok/s | 239 ± 6 tok/s | 118 ± 5 tok/s | 0,0 GiB |
| EXL3 z256, `route-prior 0.25` | 3.544 ± 357 tok/s | 138 ± 21 tok/s | 321 ± 4 tok/s | 133 ± 1 tok/s | 0,0 GiB |
| Referencia NVFP4 + dedup + budget 36 (`route-prior 0`) | 2.227 tok/s | 54 tok/s | 87 tok/s | 49 tok/s | 13,9 GiB |
| Referencia NVFP4 + dedup + budget 36 (`route-prior 0.25`) | 2.126 tok/s | 80 tok/s | 206 tok/s | 72 tok/s | 14,7 GiB |

Calidad numérica declarada en la receta:

| Metrica | Valor |
|---|---|
| BPW medio EXL3 sobre 48 capas únicas | 3,479 bpw |
| SNR de pesos (capas a 3,5 bpw) | 20,57 dB |
| SQNR por capa calibrada | ~41–47 dB |
| SNR capas 20-23 a 4,0 bpw frente a NVFP4 | 23,53 dB vs. 21,79 dB (en L0) |
| SQNR de `lm_head` a 8 bpw | 50,16 dB |

Benchmark agéntico (ProcDeck, app nativa de procesos y GPU en Windows con FFI de Win32 y NVML, enrutado lossless, `max-context: 524288`, visión activada, DFlash2): 9,3/10, por delante de Agnes-3.1-Pro NVFP4 (9,1), Mistral 5 Nano (8,9) y DeepSeek-V4.1-Flash (8,2), y por detrás de Claude Opus 5.6 (9,8). Ejecución: 41,0 minutos de reloj y 29,5 minutos de GPU, 3,1× menos tiempo de GPU que la variante NVFP4 (90,2 minutos); la cifra de velocidad media queda truncada en la model card en `112.5 tok/s` para la mencionada ejecución y no se detalla más allá.

No hay resultados publicados de MMLU, HumanEval, GSM8K ni ningún otro benchmark académico estándar en la información disponible.

## Requisitos de hardware

- VRAM: 24 GB de GPU más 64 GB de RAM con `--resident-budget-gib 36` (36,00 GiB de RAM paginada) para ejecución con 0,0 GiB de expertos en SSD; los expertos únicos rutados ocupan 49,37 GiB y el paquete completo 94,978 GiB.
- GPU recomendadas: RTX 4090 de 24 GB es la configuración medida por el autor; para cargar el paquete sin presupuesto de memoria paginada ni deduplicación haría falta del orden de 95 GiB, es decir, A100 80 GB/H100 gestionando desbordamiento o un nodo multi-GPU (estimación derivada del tamaño exacto del archivo, no medida por el autor).
- GPU de consumo: cabe en RTX 4090 de 24 GB con la combinación de deduplicación de capas y perfil de expertos; no se documentan pruebas en GPUs de 16 GB o menos.
- Almacenamiento: SSD NVMe recomendado por el uso de `ple-io: direct` para la tabla PLE IQ4_NL; con 512K de contexto el spill a SSD se estima en ~2,4 GiB de cola fría.
- Opciones de despliegue: motor Basalt (backend `qwen4exp`, repositorio en GitHub); no se declaran soporte en vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento esperado: 3.366-3.544 tok/s de prefill a 16K, 118-321 tok/s de generación según tarea y `route-prior`, con KV en NVFP4.
- Mantenimiento de contexto: a `max-context: 524288` los expertos siguen residentes hasta ~256K de contexto activo y solo ~2,4 GiB de la cola más fría salen a SSD en 512K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamaño | Rendimiento declarado | Licencia |
|---|---|---|---|---|---|
| Agnes-3.1-Pro-EXL3-z256-Basalt | 58,88 mil millones (MoE) | 1 M (512K validado) | `.basalt` único, 94,978 GiB | 3.366 tok/s prefill 16K; 127-239 tok/s generación; ProcDeck 9,3/10 | qwen-community-license-1.0 |
| Agnes-3.1-Pro NVFP4 (referencia del autor) | 58,88 mil millones (MoE) | no disponible | NVFP4 con dedup y budget 36 | 2.227 tok/s prefill; 54-87 tok/s generación; ProcDeck 9,1/10; 13,9 GiB de spill | no disponible |
| Agnes-AI/Agnes-3.1-Pro (base BF16) | 58,88 mil millones (MoE) | no disponible | 139 shards safetensors, 396 GB | no disponible | no disponible |
| DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | ProcDeck 8,2/10 | no disponible |
| Claude Opus 5.6 | modelo propietario en la nube | no disponible | no disponible | ProcDeck 9,8/10 | propietaria, servicio gestionado |

Los dos primeros son artefactos del mismo modelo base, por lo que la comparación útil es de formato y velocidad, no de capacidad. Frente a DeepSeek-V4.1-Flash y Claude Opus 5.6 solo hay un dato de tarea agéntica propia del autor, sin especificaciones de parámetros ni contexto en la información disponible.

## Limitaciones y advertencias

- Cuantización comunitaria sin afiliación ni respaldo de Agnes AI, Qwen, ExLlamaV3 ni incoai, según declara el propio autor.
- Dependencia total del motor Basalt: el formato `.basalt` no es safetensors ni GGUF estándar y la carga de 56 capas exige el perfil `qwen4exp-56x512.prof`; fuera de Basalt el paquete no es consumible.
- El rendimiento reportado exige una combinación específica de flags (`--kv nvfp4`, `--ple-io direct`, `--spec 8 --suffix-draft 4`, `--resident-budget-gib 36`) y deduplicación por capas; sin ellas los 95 GiB no caben en 24 GB de VRAM y el spill a SSD degrada el throughput.
- Idiomas soportados, sesgos y capacidad multilingüe no están documentados en la model card.
- Las 6 capas más frías se cuantizan a 3,0 bpw usando un perfil de enrutado de código; dominios con patrón de enrutado distinto podrían sufrir más degradación de la esperada.
- La licencia `qwen-community-license-1.0` (etiquetada como `other` en el Hub) impone condiciones específicas de uso comercial que deben revisarse antes de producción; no se reproducen en la información disponible.
- Los benchmarks son del autor, sobre una única configuración de hardware y un único caso agéntico; no hay evaluación académica independiente ni comparación con modelos de igual tamaño.
- Riesgo de alucinación típico de modelos de lenguaje: no se documentan tasas, pruebas de robustez ni filtros de seguridad.
- El paquete incluye copias byte idénticas de capas duplicadas que inflan el tamaño en disco a 94,978 GiB; sin deduplicación en carga se pierden 9,45 GiB de margen de memoria.
- Cifra de throughput de la tarea agéntica truncada en la model card (`112.5 tok/s` en la línea de estadísticas); no debe tomarse como dato completo.
- Modelo recién publicado con 0 descargas y 6 likes: no hay evidencia comunitaria de estabilidad ni de errores de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d0p3/Agnes-3.1-Pro-EXL3-z256-Basalt
- Modelo base Agnes-3.1-Pro: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter DFlash2 de referencia: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Licencia: archivo LICENSE dentro del repositorio del modelo
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada
