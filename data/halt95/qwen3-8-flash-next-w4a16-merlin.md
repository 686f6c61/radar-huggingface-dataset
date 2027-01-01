# halt95/Qwen3.8-Flash-Next-W4A16-Merlin

## Resumen

Qwen3.8-Flash-Next-W4A16-Merlin es un checkpoint cuantizado en W4A16 del modelo Qwen3.8-Flash-Next, publicado por el autor halt95. El modelo base es un mixto de expertos (MoE) de 125.000 millones de parametros con vision integrada y 6.000 millones de parametros activos por token. Esta version aplica cuantizacion INT4 con AutoRound a los expertos enrutados y reduce el peso a aproximadamente 115 GiB, lo que permite servir el contexto completo de 262.144 tokens sobre cuatro GPU RTX 3090 de 24 GB.

El paquete esta orientado al motor de inferencia Merlin 3.0.3.4, que expone una API compatible con OpenAI y aprovecha decodificacion especulativa con una capa MTP y cache KV en FP8. La relevancia practica esta en que un MoE de 125B con vision y contexto largo puede ejecutarse en hardware Ampere de gama de consumo agregado (sm86), sin necesidad de aceleradores de centro de datos.

La model card reporta rendimiento medido en un sistema de 4x RTX 3090: 197 tokens por segundo en decodificacion de un solo stream con 4K de contexto y 177 tokens por segundo con 262K, 712 tokens por segundo agregados con ocho peticiones concurrentes y 8.646 tokens por segundo de prefill para un prompt de 100K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrilo MoE con vision: expertos enrutados (512 por capa), capas de atencion completa QSA, capas Gated DeltaNet en 36 de 48 capas, capa MTP y tabla de embeddings N-gram |
| Parametros totales | 125B (6B activos por token segun la model card; la capa N-gram anade 51B) |
| Parametros activos | 6B por token |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | INT4 g128 en expertos enrutados y expertos de la capa MTP; INT8 por canal en proyecciones QKV/Z y salida de Gated DeltaNet (36 de 48 capas); FP8 en la tabla N-gram; BF16 en el resto; cache KV en FP8 |
| Idiomas soportados | Ingles (segun la model card; sin detalle de otros idiomas) |
| Licencia | qwen-community-1.0 (etiquetada como "other" en HF) |
| Formato de pesos | safetensors (formato compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un MoE de 125B parametros con 6B activos por token y vision integrada. La arquitectura combina capas de atencion completa QSA con capas Gated DeltaNet (una variante de atencion lineal con estado recurrente) en 36 de las 48 capas, lo que reduce el coste de atencion en contextos muy largos. Los expertos enrutados se organizan en 512 expertos por capa, con routers y expertos compartidos. Incluye ademas una tabla de embeddings N-gram de 51B parametros que, en este checkpoint, se mantiene en RAM de host y se almacena en FP8.

La cuantizacion de esta ficha es trabajo del autor halt95: los expertos enrutados y los de la capa MTP se cuantizan a INT4 g128 con Intel AutoRound; las proyecciones QKV/Z y de salida de las capas Gated DeltaNet a INT8 por canal; la tabla N-gram a FP8; y el resto (capas de atencion completa, expertos compartidos, routers, embeddings, lm_head, normas, torre de vision y otras capas MTP) permanece en BF16. El checkpoint esta afinado para el motor Merlin 3.0.3.4, que implementa decodificacion especulativa usando la capa MTP como cabeza borrador y cache KV en FP8. No se aportan datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de reflexion (thinking mode) configurable; las metricas de rendimiento se midieron con "thinking on, medium effort".
- Comprension de imagenes y texto (pipeline image-text-to-text): entrada multimodal con torre de vision en BF16.
- Contexto largo de hasta 262.144 tokens, con una piscina de cache KV de 980.346 tokens en el despliegue de referencia.
- Decodificacion especulativa mediante la capa MTP, que acelera la generacion autoregresiva.
- Servido mediante API compatible con OpenAI a traves del motor Merlin.
- Soporte de conversaciones multi-turno y sesiones concurrentes (tres sesiones simultaneas con contexto completo reportadas).
- Capacidades de codigo y matematicas: no detalladas explicitamente en la model card, aunque el modelo base Qwen3.8-Flash-Next es de proposito general; no se dispone de datos especificos en la informacion proporcionada.
- Tool calling / function calling y agentes: no documentados en la model card; no disponible.

## Casos de uso

- Asistencia con documentos extensos: analisis de contratos, informes o bases de codigo de cientos de miles de tokens aprovechando la ventana de 262K y la piscina KV de casi un millon de tokens, que permite mantener varias sesiones largas activas a la vez.
- Atencion al cliente multi-turno: conversaciones largas con historial extenso y varias sesiones concurrentes (nueve peticiones simultaneas reportadas en benchmark) sobre hardware de 4x RTX 3090.
- Procesamiento de imagenes y texto: extraccion de informacion de capturas, diagramas o documentos escaneados mediante la torre de vision, combinada con generacion de texto para resumenes y respuestas.
- Despliegue on-premise con GPU de consumo: laboratorios o equipos que no tienen acceso a A100/H100 pueden servir un MoE de 125B sobre cuatro RTX 3090 o 4090, con 96 GiB de RAM de host.
- Investigacion en cuantizacion y decodificacion especulativa: el checkpoint sirve como referencia reproducible de W4A16 con AutoRound, MTP y cache KV FP8 para comparar tecnicas de compresion.
- Evaluacion de agentes con contexto largo: escenarios que requieren memoria persistente entre pasos (piscina KV de 980K tokens) y razonamiento con modo de reflexion activado.
- Generacion de codigo asistida en local: si el modelo base mantiene las capacidades de codigo de la familia Qwen, puede servir como backend de autocompletado o chat de codigo en entornos sin datos hacia la nube; las capacidades concretas de tool calling no estan documentadas en esta ficha.

## Benchmarks y rendimiento

La model card incluye un benchmark propio del motor Merlin sobre 4x RTX 3090 (thinking on, esfuerzo medio; ocho peticiones concurrentes sobre conversaciones de 16K):

| Metrica | 4x RTX 3090 |
|---|---|
| Decodificacion, 1 stream, contexto 4K | 197 tok/s |
| Decodificacion, 1 stream, contexto 262K | 177 tok/s |
| Decodificacion agregada, 8 peticiones concurrentes | 712 tok/s |
| Prefill con prompt de 100K | 8.646 tok/s |
| Contexto maximo | 262K |
| Piscina KV | 980.346 tokens |

La model card advierte de que las cifras de decodificacion a 262K publicadas anteriormente estaban sobreestimadas en aproximadamente un 14 % y no deben compararse con las actuales. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Pesos en disco: aproximadamente 115 GiB, mas el motor y las caches (el repositorio de Hugging Face ocupa 123,8 GB).
- RAM de host: 96 GiB; la tabla de embeddings N-gram de 51B parametros en FP8 se carga en RAM de host, no en VRAM.
- VRAM: el checkpoint cuantizado ocupa unos 115 GiB, por lo que no cabe en una sola GPU de 24 GB; el despliegue de referencia usa 4x RTX 3090 (96 GB de VRAM en total).
- GPU probadas: 4x RTX 3090 (24 GB, Ampere, sm86), validada con 262K de contexto y tres sesiones simultaneas.
- GPU no probadas: 4x RTX 4090 (24 GB) figura como "untested" en la version 3.0.3.4.
- No cabe en consumer GPU individual: el modelo necesita al menos 115 GiB de VRAM por los pesos, mas cache KV en FP8 (la piscina de 980.346 tokens requiere espacio adicional).
- Opciones de despliegue: motor Merlin 3.0.3.4 (rama merlin-v3.0.3.4 del repositorio halt95/merlin-engine) con servidor compatible con OpenAI en 127.0.0.1:8000; la libreria de Hugging Face es vllm, con formato compressed-tensors, lo que sugiere compatibilidad con vLLM; llama.cpp, Ollama y TGI no aparecen documentados.
- Latencia y throughput: 197 tok/s por stream a 4K y 177 tok/s a 262K; 712 tok/s agregados con ocho peticiones; 8.646 tok/s de prefill con 100K.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-W4A16-Merlin (esta ficha) | 125B / 6B (mas 51B de tabla N-gram) | 262K | 197 tok/s 1 stream a 4K en 4x RTX 3090 | qwen-community-1.0 | HF, requiere Merlin 3.0.3.4 |
| Qwen/Qwen3.8-Flash-Next (base) | 125B / 6B | 262K | No disponible en la informacion | qwen-community-1.0 | HF |
| Intel/Qwen3.8-Flash-Next-W4A16-AutoRound | 125B / 6B | No disponible | No disponible | No disponible | HF |
| RadixArk/Qwen3.8-Flash-Next-NVFP4 | 125B / 6B | No disponible | Orientado a NVFP4 (NVIDIA Blackwell) | No disponible | HF |

No se dispone de datos comparativos de calidad (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia qwen-community-1.0: no es una licencia open source estandar; conviene revisar el archivo LICENSE antes de uso comercial en produccion.
- Modelo orientado casi exclusivamente al ingles segun la model card; no hay evidencia de soporte multilingue documentado.
- Sesgos conocidos: no se documentan sesgos del modelo base en la informacion disponible.
- Riesgo de alucinacion: inherente a un modelo de lenguaje generativo; no se aportan mitigaciones especificas. El modo de reflexion puede reducir errores en tareas de razonamiento, pero no se cuantifica.
- Despliegue acoplado al motor Merlin 3.0.3.4 y a la rama concreta merlin-v3.0.3.4; otros motores (vLLM, llama.cpp, TGI, Ollama) no estan validados en la model card, aunque el formato compressed-tensors sugiere compatibilidad con vLLM.
- Recurso intensivo: requiere 4 GPU de 24 GB y 96 GiB de RAM de host; no es apto para un unico acelerador de consumo.
- La model card advierte de que las cifras de rendimiento a 262K de versiones anteriores estaban sobreestimadas en un ~14 %; usar solo las cifras revisadas.
- La tarjeta de hardware 4x RTX 4090 esta marcada como no probada en la version 3.0.3.4; el soporte no esta garantizado.
- La tabla N-gram reside en RAM de host; si la RAM no es suficiente (96 GiB), el despliegue fallara o degradara.
- No se documentan capacidades de tool calling ni de agentes; no asumirlas en produccion sin validacion.
- El recuento de parametros de HF figura como no verificado; no inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/halt95/Qwen3.8-Flash-Next-W4A16-Merlin
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor Merlin: https://github.com/halt95/merlin-engine
- Tarjeta de benchmark: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/benchmarks/2026-12-30/Flash-Next-BENCH-CARD.md
- Changelog del motor: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/docs/CHANGELOG.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/docs/merlin/hardware-matrix.md
- Licencia: https://huggingface.co/halt95/Qwen3.8-Flash-Next-W4A16-Merlin/blob/main/LICENSE
- Variante AutoRound citada: https://huggingface.co/Intel/Qwen3.8-Flash-Next-W4A16-AutoRound
- Variante NVFP4 citada: https://huggingface.co/RadixArk/Qwen3.8-Flash-Next-NVFP4
