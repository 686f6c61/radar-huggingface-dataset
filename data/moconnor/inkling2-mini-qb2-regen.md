# moconnor/inkling2-mini-qb2-regen

## Resumen

`moconnor/inkling2-mini-qb2-regen` es un paquete de despliegue y motor de inferencia para el modelo multimodal `thinkingmachines/Inkling-2-Mini`, adaptado específicamente a hardware Tenstorrent QuietBox 2 (dos tarjetas p300c, equivalentes a cuatro ASIC Blackhole con 128 GiB de GDDR6). No se trata de un modelo entrenado desde cero, sino de un fine-tune/port del modelo base con cuantización mixta BFP4/BFP8, decodificación especulativa integrada y una pila de servicio compatible con la API de OpenAI escrita en C++20 sin dependencias de Python en tiempo de ejecución.

El interés del repositorio reside en que demuestra inferencia de un modelo MoE multimodal con ventana de contexto de 1 millón de tokens sobre aceleradores no-GPU, con cifras de rendimiento medidas (hasta 373,8 tok/s agregados con batch 8 y 264 tok/s por usuario en decodificación a batch 1) y una verificación de paridad de precisión frente a la referencia en FP32. La licencia es Apache 2.0.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño declarado de 0,0 GB, lo que sugiere que los pesos no están alojados en el propio repositorio o que la información de tamaño no está actualizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (looped core L6..19) y capas de entrada/salida no en bucle; ViT de 23 capas para visión (Overlay V) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE; el 79,2% de las visitas MoE se ejecutan en el núcleo en bucle L6..19) |
| Longitud de contexto | 1.000.000 tokens (pool de KV paginado de 44.800 páginas físicas, ~2,87M tokens en BFP8) |
| Tipos de cuantizacion | BFP4 + LoFi (núcleo en bucle), BFP8 + HiFi2 (capas L0..5 y L20..23), KV cache en BFP8 con RNE hardware; modo `--accuracy-mode` All-BFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ttq` (formato propietario Tenstorrent, 21,7 GiB por archivo) |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, un transformer MoE multimodal con 48 capas de las cuales las capas 6 a 19 forman un núcleo en bucle que concentra el 79,2% de las visitas MoE. El port de `moconnor` aplica una cuantización mixta: promueve las capas de entrada L0..5 (que reciben embeddings de visión sin normalizar) y las capas de salida L20..23 (nativamente MXFP8) a BFP8 con HiFi2, y ejecuta el núcleo en bucle en BFP4 con LoFi. Según la model card, esta configuración mantiene una divergencia KLD de 0,000000 frente a la referencia nativa a 10 tokens y se mantiene dentro de 0,6 sigma de la precisión de referencia completa en AIME 2025, GPQA Diamond y MMMU-Pro Vision.

El stack incluye dos borradores de decodificación especulativa co-residentes en dispositivo: un MTP/DSpark de 3 capas integrado (opción por defecto) con atención global en capa 1 y verificación residual Leviathan sobre un vocabulario de 200.058 tokens, y un borrador DFlash2 de 5 capas con ventana deslizante W=2048 (opción `--dflash2`). También incorpora un pool de KV paginado unificado de 1M tokens con caché de prefijos copy-on-write anti-thrashing, planificación SRPF y prefill por chunks. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, pipeline `image-text-to-text`).
- Modo de razonamiento configurable mediante `reasoning_effort` (la model card evalúa con `"high"`).
- Soporte de tool calling y function calling con hasta 1.024 herramientas.
- Salidas estructuradas con JSON Schema Draft-2020-12 ejecutado en dispositivo (ShardedStripMask).
- Decodificación especulativa con dos borradores intercambiables (MTP/DSpark y DFlash2) para acelerar la generación.
- Procesamiento de visión en dispositivo con un ViT de 23 capas y 480 núcleos (Overlay V, DP=4), con 208+ imágenes por segundo a 448×448 y 1,26 s para 256 imágenes.
- Gestión de contexto largo mediante caché de prefijos CoW con retención del 100% de sesiones inactivas a lo largo de 66 turnos intermedios.
- Servicio compatible con las APIs Chat, Completions y Responses de OpenAI.

## Casos de uso

- Atención al cliente multi-turno: el pool de KV de 1M tokens y la caché de prefijos CoW permiten mantener conversaciones largas con hasta 498 peticiones concurrentes y 156K tokens sin re-prefill en frío, lo que reduce la latencia en sesiones recurrentes.
- Análisis de documentos e imágenes en producción: el pipeline image-text-to-text con ViT en dispositivo procesa lotes de imágenes (208+ img/s a 448×448) y puede extraer información estructurada mediante JSON Schema sin salir del dispositivo.
- Agentes autónomos con uso de herramientas: el soporte de hasta 1.024 herramientas y la API Responses de OpenAI facilitan la integración en pipelines agénticos multi-paso con razonamiento de alta profundidad.
- Generación de código asistida en entornos con requisitos de privacidad: al ejecutarse en hardware local Tenstorrent sin dependencias de Python en runtime, es adecuado para despliegues on-premise donde no se permite enviar datos a la nube.
- Procesamiento de contexto largo (hasta 128K tokens medidos): útil para resumen y preguntas sobre contratos, informes o bases de código extensas, con TTFT de 24,32 s a ~173K tokens y decodificación de 261,5 tok/s por usuario.
- Servicio de inferencia de alto rendimiento por coste: con 373,8 tok/s agregados a batch 8 y 0,53 tok/s por vatio, es viable para cargas de trabajo con muchos usuarios concurrentes en un único QuietBox 2.
- Razonamiento matemático y científico: los resultados de AIME 2025 y GPQA Diamond dentro de 0,6 sigma de la referencia indican que el modelo es apto para tareas de razonamiento complejo en modo `reasoning_effort="high"`.

## Benchmarks y rendimiento

Rendimiento de servicio medido con SPEED-Bench (`low_entropy`, T=1.0, top_p=1.0, top_k=0, `reasoning_effort="high"`, max_tokens=1024, 0% caché de prefijos) sobre QuietBox 2:

| Batch | MTP/DSpark Agg (t/s) | MTP/DSpark E2E (t/s/u) | MTP/DSpark TTFT p50 | Perf/$ (t/s/$1K) | Potencia (W / t/s/W) | DFlash2 Agg (t/s) |
|---:|---:|---:|---:|---:|---:|---:|
| B=1 | 258,7 | 264,0 | 0,99 s | 25,9 | 700 W / 0,37 | 214,6 |
| B=2 | 305,1 | 163,1 | 1,18 s | 30,5 | 696 W / 0,44 | 274,1 |
| B=4 | 326,0 | 86,9 | 1,55 s | 32,6 | 690 W / 0,47 | 284,8 |
| B=8 | 373,8 | 50,1 | 2,30 s | 37,4 | 703 W / 0,53 | 331,6 |

Escalado de contexto a batch 1:

| Contexto | MTP/DSpark Dec (t/s/u) | MTP/DSpark TTFT p50 | DFlash2 Dec (t/s/u) | DFlash2 TTFT p50 |
|---|---:|---:|---:|---:|
| 1K | 333,3 | 0,21 s | 466,9 | 0,23 s |
| 2K | 353,8 | 0,31 s | 375,7 | 0,36 s |
| 8K | 334,4 | 0,99 s | 280,5 | 1,03 s |
| 16K | 369,6 | 2,12 s | 289,6 | 2,15 s |
| 32K | 403,8 | 4,41 s | 318,9 | 4,43 s |
| 64K* (~85K tok) | 366,5 | 9,87 s | 289,4 | 9,86 s |
| 128K* (~173K tok) | 261,5 | 24,32 s | 245,1 | 24,25 s |

Calidad: AIME 2025, GPQA Diamond completo y MMMU-Pro Vision se mantienen dentro de 0,6 sigma de la referencia en FP32 según la model card; los valores numéricos completos de esos benchmarks no aparecen en la información proporcionada (la tabla de calidad está truncada en el texto disponible).

## Requisitos de hardware

- Hardware objetivo: Tenstorrent QuietBox 2, compuesto por 2× p300c (4 ASIC Blackhole en total, TP=4), con 128 GiB de GDDR6. El precio indicado en la model card es de 9.999 USD.
- No es un modelo para GPU convencional: el formato de pesos `.ttq` y el motor en C++20 están vinculados a Blackhole/KMD.
- VRAM estimada en GPU: no disponible (no se contempla despliegue en CUDA en la información proporcionada).
- Despliegue: binario nativo C++20 con pila compatible con OpenAI; se menciona compatibilidad con vLLM en las etiquetas, aunque el motor principal es propio. No hay soporte documentado para llama.cpp, Ollama o TGI.
- Potencia: 690–703 W medidos a nivel de placa en los escenarios de servicio; certificado para soaks térmicos sostenidos a 1.000 Hz con T_asic <= 63,5 °C y sin throttling de TDP.
- Latencia y throughput: TTFT de 0,99 s a 8K y 24,32 s a ~173K; decodificación de 264 tok/s/u a batch 1 y 373,8 tok/s agregados a batch 8.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El único punto de referencia es el modelo base `thinkingmachines/Inkling-2-Mini` en su configuración nativa, frente al cual este port mantiene la precisión dentro de 0,6 sigma según la model card.

| Modelo | Parametros | Contexto | Licencia | Hardware |
|---|---|---|---|---|
| moconnor/inkling2-mini-qb2-regen | no disponible | 1M | Apache 2.0 | QuietBox 2 (4× Blackhole) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y un tamaño declarado de 0,0 GB; no hay evidencia de que los pesos estén publicados o verificados por terceros.
- El despliegue está fuertemente acoplado a hardware Tenstorrent Blackhole y al formato `.ttq`; no es portable a GPU NVIDIA o AMD sin trabajo adicional.
- La cuantización BFP4 en el núcleo en bucle introduce una pérdida de precisión controlada (<= 0,6 sigma según el autor), pero no se han publicado evaluaciones independientes que la confirmen.
- Los idiomas soportados no están documentados; no se puede asumir un rendimiento multilingüe homogéneo.
- Los datos de entrenamiento, el número de parámetros y la composición del dataset del modelo base no están disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podría tener condiciones adicionales no reflejadas en esta ficha.
- Riesgo de alucinación no cuantificado: no hay benchmarks de fidelidad factual en la información disponible.
- El rendimiento reportado corresponde a un único entorno de medición (SPEED-Bench low_entropy con muestreo del model card); cargas con mayor entropía pueden reducir la tasa de aceptación de la decodificación especulativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moconnor/inkling2-mini-qb2-regen
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Benchmark SPEED-Bench: https://huggingface.co/datasets/nvidia/SPEED-Bench
