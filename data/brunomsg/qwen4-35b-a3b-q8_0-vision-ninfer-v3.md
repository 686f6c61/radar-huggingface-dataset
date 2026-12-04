# brunomsg/Qwen4-35B-A3B-Q8_0-Vision-NInfer-v3

## Resumen

Qwen4-35B-A3B-Q8_0-Vision-NInfer-v3 es un artefacto cuantizado del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario brunomsg. No se trata de un modelo entrenado desde cero, sino de un reempaquetado de los pesos oficiales en BF16 del modelo base de Qwen (Alibaba Cloud) dentro del contenedor propietario del motor de inferencia NInfer, en su version v3. El resultado es un unico fichero autocontenido de 60,1 GB que incluye la torre de vision, el bloque MTP (multi-token prediction) y la tabla n-gram embebida, sin necesidad de artefactos auxiliares como un mmproj separado.

El modelo base es un transformer con arquitectura MoE (mixture of experts) de 35B parametros totales y 3B activos por token, con capacidades multimodales image-text-to-text. Este artefacto concreto esta pensado para despliegue en tensor parallelism sobre dos GPUs de 24 GB o mas, y su receta de cuantizacion (`qwen3_8_flash_next_q8`) es, segun el autor, la unica de la familia Qwen4 que soporta tensor parallelism con bancos de expertos en GGUF Q8_0.

La relevancia de esta ficha es doble: por un lado documenta un caso practico de cuantizacion mixta (Q8_0 para expertos, Q8 para atencion y embeddings, Q6 para la cabeza de salida, BF16/FP32 para normas y routers) orientada a hardware consumer de gama alta (RTX 5090); por otro, ilustra el ecosistema emergente de motores de inferencia alternativos a vLLM o llama.cpp que compiten por eficiencia en contextos largos y decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion, Gated DeltaNet, bloque MTP y torre de vision |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (MoE, modelo base) |
| Longitud de contexto | Hasta 524.288 tokens en punto de produccion; 786.432 carga y sirve; 1.048.576 carga pero falla en prefill de 16K por OOM |
| Tipos de cuantizacion | Q8_0 (expertos enrutados y compartidos, g32 con escalas FP16), Q8 (atencion, Gated DeltaNet, embedding, g32), Q6 (cabeza de salida, g64), BF16/FP32 (normas, routers, hyper-connections, controles GDN), FP8 E4M3 (tabla n-gram con escalas FP16 por fila) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor NInfer v3 (`.ninfer`), un unico fichero con 1177 objetos; no es safetensors ni GGUF estandar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parametros totales y 3B activos, combinando capas de atencion con Gated DeltaNet (una variante de atencion lineal con estado recurrente) y un bloque MTP para decodificacion especulativa. La torre de vision del checkpoint oficial tiene profundidad 27, hidden size 1152, patch size 16 y `out_hidden_size` 2048, que coincide con el `hidden_size` del modelo de texto (el conversor valida esta igualdad). El artefacto incluye ademas una tabla n-gram de 160.003.584 filas x 128 dimensiones en FP8 E4M3, embebida en el mismo fichero.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card del artefacto remite a la de Qwen para esos datos. La innovacion tecnica destacable de este artefacto es la receta de cuantizacion mixta `qwen3_8_flash_next_q8`, que mantiene los bancos de expertos en Q8_0 (compatible con tensor parallelism en NInfer) mientras conserva en BF16/FP32 los componentes sensibles a la precision (normas, routers, controles de Gated DeltaNet). El bloque MTP usa expertos en Q8 y mixer/router en BF16, lo que permite decodificacion especulativa con draft de 3 tokens.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text (pipeline declarado en Hugging Face).
- Procesamiento de imagenes mediante la torre de vision integrada (profundidad 27, hidden 1152, patch 16).
- Decodificacion especulativa mediante bloque MTP con draft de 3 tokens y modo adaptativo (`--adaptive-mtp`).
- Soporte de contexto largo: hasta 524.288 tokens en configuracion de produccion con KV en host y disco.
- Gestion de KV cache en disco (hasta 300 GiB configurables) y en host (12 GiB), con restauracion desde disco.
- Concurrencia de 2 slots simultaneos en la configuracion medida.
- Capacidades multilingues: no disponible (no se documentan idiomas en la model card).
- Tool calling y function calling: no disponible (no se menciona en la informacion proporcionada).
- Soporte de agentes y multi-step reasoning: no disponible (no se menciona explicitamente).

## Casos de uso

- Analisis de documentos largos con imagenes intercaladas: el modelo puede procesar hasta 524.288 tokens de contexto con la torre de vision activa, lo que permite ingerir informes, contratos o papers con figuras y tablas en una sola pasada sin trocear el contenido.
- Asistencia sobre capturas de pantalla y diagramas: con `--vision-residency resident` y una latencia de vision de 0,3 s por consulta simple (segun la medicion del autor), es adecuado para tareas interactivas de descripcion, extraccion de datos o QA sobre imagenes.
- Despliegue en estaciones de trabajo con 2x RTX 5090: el artefacto esta verificado en esa configuracion (64 GB, tensor parallel, sin P2P), por lo que encaja en laboratorios o equipos de investigacion con hardware consumer de gama alta en lugar de clusters A100/H100.
- Servicio de inferencia de alta concurrencia moderada: con 209 t/s de decode y 2 slots, puede atender un endpoint interno con `--max-concurrency 2` para aplicaciones de chat o generacion asistida.
- Procesamiento por lotes de contextos muy largos: los 7.314-7.719 t/s de prefill en el rango 100K-180K permiten digerir grandes volumenes de texto en tareas de resumen, indexacion semantica o clasificacion documental.
- Investigacion en motores de inferencia alternativos: sirve como banco de pruebas para comparar NInfer frente a vLLM, llama.cpp o TGI en terminos de throughput, uso de VRAM y gestion de KV cache en disco.
- Evaluacion de decodificacion especulativa con MTP: el bloque MTP integrado y el flag `--adaptive-mtp` permiten medir el impacto del draft de 3 tokens en latencia real sobre hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que "no quality benchmark was run here" y remite a la model card de Qwen para los datos del modelo base.

Si se documentan metricas de rendimiento del artefacto medidas en 2x RTX 5090 (64 GB, tensor parallel, sin P2P):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 12-22 s (38,2 GiB de pesos) |
| Decode | 209 t/s mediana (202 / 204 / 221 / 214), completions de 256 tokens, MTP draft 3; 245 t/s en rafagas cortas |
| Prefill 16K | 5.944 t/s |
| Prefill 100K-180K | 7.314-7.719 t/s (7.850 con MTP desactivado) |
| Pool KV | 524.288 tokens (2 slots x 262.144), 10,6 GiB en runtime, 4,3-5,6 GiB libres por GPU |
| Consumo | ~305 W por GPU en decode |
| Latencia de vision | 0,3 s en consulta simple verificada (circulo rojo sobre rectangulo azul) |

Puntos de contexto medidos sobre este artefacto:

| `--max-context` | Resultado |
|---|---|
| 1.048.576 | Carga; el primer prefill de 16K agota memoria (sin espacio para activaciones) |
| 786.432 | Carga y sirve sin los flags de cache completo (2,4 GiB libres por GPU) |
| 524.288 | Punto de produccion: vision, KV en host (12 GiB), KV en disco (300 GiB) y 2 slots activos |
| 262.144 | Carga con 5,9 GiB libres por GPU |

## Requisitos de hardware

- VRAM estimada: 38,2 GiB residentes con la torre de vision incluida; 60,1 GB en disco.
- Configuracion minima verificada: 2 GPUs de 24 GB o mas en tensor parallel (`--devices 1,0 --tensor-parallel`).
- GPU recomendadas: 2x RTX 5090 (configuracion medida por el autor, CUDA 13.1 para `sm_120`); no se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en consumer GPU: si, en 2x RTX 5090 (64 GB combinados); no cabe en una sola GPU consumer de 24 GB.
- Opciones de despliegue: exclusivamente NInfer, y en concreto la variante `iamwavecut/ninfer-all` (no la version stock), verificada en `2026-12-03.2` (commit `799b3c74`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 209 t/s de decode mediana, 5.944 t/s de prefill a 16K y 7.314-7.719 t/s en 100K-180K, segun las mediciones del autor.
- Nota critica: `--vision-residency resident` es obligatorio; los modos `cpu` y `overlay` son rechazados para esta familia con el mensaje "Qwen3.8-Flash-Next runs its Vision tower resident on the device only".

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible en la informacion | safetensors BF16, transformers | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-Q8_0-Vision-NInfer-v3 | 35B | 3B | 524.288 tokens en produccion | Contenedor NInfer v3, motor NInfer-all | Apache 2.0 | Hugging Face (brunomsg) |
| Flash-Next mmproj-BF16 (mencionado) | no disponible | no disponible | no disponible | GGUF, 2560-wide | no disponible | Referenciado como incompatible con este modelo |

No se dispone de datos de benchmarks de calidad para establecer una comparacion cuantitativa con alternativas. La comparacion con el modelo base es estructural: el artefacto preserva pesos y arquitectura, anade cuantizacion mixta y reempaqueta en un contenedor especifico de motor, por lo que la calidad deberia ser proxima a la del BF16 original, aunque el autor no lo verifica con benchmarks.

## Limitaciones y advertencias

- No se han ejecutado benchmarks de calidad sobre este artefacto; el autor remite a la model card de Qwen. Cualquier afirmacion de rendimiento cualitativo es una extrapolacion del modelo base.
- Dependencia estricta de un motor no estandar (NInfer-all, fork de iamwavecut) y de una version concreta verificada; no hay soporte para vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Requiere 2 GPUs de 24 GB o mas en tensor parallel; no es desplegable en una unica GPU consumer.
- La torre de vision debe residir en dispositivo (`--vision-residency resident`); los modos `cpu` y `overlay` se rechazan, lo que reduce opciones de despliegue en entornos con VRAM ajustada.
- El contexto maximo practico es 524.288 tokens con todos los flags de cache activos; 1.048.576 tokens carga pero falla en el primer prefill de 16K por OOM.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion en la informacion proporcionada.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico; asumir su disponibilidad seria especulativo.
- La licencia Apache 2.0 permite uso comercial, pero el autor incluye un fichero NOTICE con las modificaciones; conviene revisarlo antes de redistribuir.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- El modelo base Qwen4-35B-A3B es una referencia de diciembre de 2026; verificar la revision `849378c8db0d4537b7c6731738147378729d8920` antes de reproducir la conversion.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/brunomsg/Qwen4-35B-A3B-Q8_0-Vision-NInfer-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Fork NInfer-all (familia Qwen4 y vision): https://github.com/iamwavecut/ninfer-all
