# karwin7664/Qwen4-35B-A3B-Uncensored-FITQ2-4.5bpw

## Resumen
`Qwen4-35B-A3B-Uncensored-FITQ2-4.5bpw` es un checkpoint cuantizado del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, una version sin censura ajustada sobre la arquitectura Qwen4 MoE. Lo publica el usuario `karwin7664` y usa un formato de cuantizacion poco habitual, FITQ 2.0, basado en redondeo trellis por los dos lados (`H_out`). El objetivo del repo es ofrecer una version de alta precision que quepa en GPUs de 24 GB o mas combinadas con 48-64 GB de RAM de sistema.

Segun la model card, el modelo base tiene unos 35.000 millones de parametros totales con aproximadamente 3.000 activos por token (arquitectura MoE). La cuantizacion a 4,50 bpw deja los pesos de texto en GPU en 18,83 GiB, a los que hay que sumar 0,32 GiB de vision en fq6, 0,61 GiB de MTP y una tabla Engram BF16 de 38,15 GiB alojada en RAM anfitriona. En total ocupa 57,93 GiB en disco, repartidos en 19 shards safetensors.

Su relevancia actual es muy limitada: la ficha tiene 0 descargas y 0 likes, la model card contiene pocos detalles tecnicos, y el runtime de inferencia nativo (CUDAXceed y sus forks) para FITQ 2.0 esta anunciado para `v1.1`, no para uso inmediato. Quien quiera evaluarlo hoy solo cuenta con las herramientas de verificacion y evaluacion de `Morrowmake/fitq` (`v2.0.1`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`), con torre de vision y modulo MTP |
| Parametros totales | 26.761.120.904 (metadatos del Hub, aproximadamente 26,8 B); el nombre indica 35B-A3B |
| Parametros activos | aproximadamente 3 B (segun el nombre del modelo y la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 (trellis) a 4,50 bpw en texto; fq6 en vision y MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base; `LICENSE` se conserva textual) |
| Formato de pesos | safetensors (19 shards, formato FITQ 2.0) |

## Arquitectura y entrenamiento
El modelo base es un ajuste sin censura de un Qwen4 con arquitectura dispersa por expertos (`qwen4_moe`): el nombre 35B-A3B indica del orden de 35.000 millones de parametros totales y unos 3.000 millones activados por token, con una torre de vision para la tarea `image-text-to-text` y un modulo MTP (multi-token prediction). Los metadatos del Hub registran 26.761.120.904 parametros de pesos completos, cifra que no coincide con el nombre; no hay informacion disponible que explique esa discrepancia.

El checkpoint no se entrena desde cero: es una cuantizacion posterior del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored` mediante FITQ 2.0 (`v2.0.1`), un cuantizador trellis abierto con redondeo `H_out` de dos caras que busca preservar las activaciones de salida de cada capa. La model card reporta una evaluacion sobre 94.347 tokens retenidos con un KL medio de 0,02213 (0,02129 en macro-KL por dominio), una concordancia top-1 del 95,66 % y top-5 del 99,90 %, y un incremento relativo de perplejidad de +0,06 %. La tabla de embeddings Engram se mantiene en BF16 exacto en RAM, y el vectorizador afirma que ese componente es \"lossless\". No se describe la composicion del dataset de entrenamiento del modelo base ni si hubo RLHF, DPO o alguna fase de razonamiento, ni tampoco innovaciones del Qwen4 original (decodificacion especulativa, atencion lineal, etc.).

## Capacidades
- Generacion de texto y de imagen-a-texto: la etiqueta `image-text-to-text` y los pesos fq6 de vision indican soporte multimodal con imagenes como entrada.
- Inferencia en modo MoE con unos 3 B parametros activos por token, lo que reduce el coste de computo aunque no el de memoria.
- Prediccion multi-token (MTP) presente como modulo separado (`0,61 GiB fq6`), orientada a inferencia acelerada con decodificacion especulativa si el runtime lo implementa.
- Ajuste sin censura: la model card no documenta que fugas de moderacion ni que capacidades concretas se amplian; no hay informacion disponible sobre si se desactivo el rechazo de solicitudes peligrosas o si se elimino el texto de seguridad del dataset.
- No hay informacion disponible sobre tool calling, uso de agentes, razonamiento de varios pasos, idiomas concretos ni modo thinking.

## Casos de uso
- Procesamiento de documentos escaneados con descripcion: al aceptar imagen y texto en la misma peticion, permite transcribir fichas, etiquetas o capturas y resumirlas en una sola llamada.
- Investigacion de seguridad de IA: un ajuste sin censura sirve para medir hasta que punto la cuantizacion conserva o amplifica comportamiento inseguro. Con 0 descargas no hay anecdota publica, pero el fichero `fitq eval` del repo permite reproducir la comparacion frente al modelo BF16 con KL medio de 0,02213.
- Evaluacion de tecnicas de cuantizacion: el informe de la model card (94.347 tokens, 95,66 % top-1, +0,06 % PPL) es una referencia publica en la que comparar FITQ 2.0 frente a otros esquemas de 4,5 bpw en MoE, algo que no suelen aportar los repos de cuantizacion.
- Despliegue en estacion de trabajo con 24 GB de VRAM y 48-64 GB de RAM anfitriona: es el escenario objetivo declarado, con 19,75 GiB de pesos en GPU y la tabla Engram en memoria del host.
- Laboratorio de generacion de imagen-a-texto en un pipeline de vision por computador interno: la torre de vision cuesta solo 0,32 GiB en fq6, pero la inferencia requiere CUDAXceed 1.1 o un fork compatible (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed o BlackwellXceed), todos todavia pendientes de la version anunciada.
- Prototipos de fine-tuning sobre el modelo base: la ficha declarada como Apache-2.0, al conservar el `LICENSE` del original, permite derivados legales, pero el formato FITQ obliga a reconvertir a safetensors BF16 antes de entrenar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Lo unico que la model card reporta es la evaluacion de fidelidad del proceso de cuantizacion contra el BF16 de referencia:

| Metrica | Resultado |
|---|---|
| Tokens evaluados (held-out) | 94.347 |
| KL media | 0,02213 |
| KL macro por dominio | 0,02129 |
| Concordancia top-1 | 95,66 % |
| Concordancia top-5 | 99,90 % |
| Variacion relativa de perplejidad | +0,06 % |

No hay cifras de MMLU, HumanEval, GSM8K ni de benchmarks multimodales, ni de throughput o latencia, ni comparativas numericas contra otros modelos.

## Requisitos de hardware
- VRAM estimada: 19,75 GiB de pesos en GPU (18,83 GiB de texto a 4,50 bpw + 0,32 GiB de vision fq6 + 0,61 GiB de MTP) mas espacio para KV cache, que no se puede calcular sin la longitud de contexto.
- RAM anfitriona: 38,15 GiB para la tabla Engram BF16 en modo `--table exact`; la model card recomienda 48-64 GB de RAM en el sistema.
- Disco: 57,93 GiB totales, en 19 shards safetensors.
- GPU objetivo: 24 GB de VRAM o mas. Los forks anunciados cubren desde Quadro RTX 6000 (Turing, 24 GB) y V100 a A100, RTX 40, L40S y Blackwell (B200, RTX 50, DGX Spark).
- Cabe en GPU de consumo: si, la propia recomendacion es una GPU de 24 GB (RTX 3090, 4090 o RTX 4090 Ti) con Windows o Linux.
- Despliegue: el runtime nativo FITQ 2.0 de CUDAXceed y sus forks tiene como objetivo `v1.1`. No se anuncia compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Estado de inferencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-FITQ2-4.5bpw | 35B totales / 3B activos segun nombre; 26,76 B en metadatos | FITQ 2.0, 4,5 bpw | no disponible | Apache-2.0 | Requiere CUDAXceed 1.1 (pendiente) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | igual que la anterior | BF16 original | no disponible | Apache-2.0 | Formatos estandar; rendimiento no disponible |
| Qwen4-35B-A3B (upstream original) | 35B / 3B activos segun nombre | no disponible | no disponible | no disponible | no disponible |

No hay informacion adicional sobre modelos comparables de la misma categoria y tamano en la busqueda web realizada.

## Limitaciones y advertencias
- Sesgo por ``uncensored``: la model card no documenta que filtros de seguridad se retiraron ni que comportamiento suscita el ajuste; no hay evaluaciones publicas de seguridad ni de contenido nocivo.
- Alucinacion: sin benchmarks de razonamiento ni de conocimiento factual, no se puede acotar el riesgo; la unica cifra de fidelidad es frente al BF16 original, no frente a la verdad del mundo.
- Contexto e idiomas no disponibles: no consta la ventana, ni que lenguas habla, ni si incluye castellano.
- Licencia: Apache-2.0 en la ficha, pero la atribucion Ahora del repo es el autor `karwin7664`; el uso comercial es legal solo si se conserva el `LICENSE` y la procedencia de `OpenUncensored`. Los pesos estan ligados a un formato de cuantizacion propio y a un runtime en desarrollo.
- Aviso de soporte: CUDAXceed y todos los forks anuncian FITQ 2.0 como objetivo para `v1.1`, asi que el modelo puede no ser inferible en la toolchain actual; la verificacion y evaluacion con `Morrowmake/fitq` no implican generacion.
- Repositorio sin traccion: 0 descargas, 0 likes, creado y actualizado el 27-12-2026 en el mismo dia; no hay historial de mantenimiento ni comunidad.
- La discrepancia entre el nombre (35B) y los metadatos (26,76 B) no esta explicada y conviene verificarla antes de dimensionar el despliegue.
- No se describe el entrenamiento del Qwen4 original ni del ajuste sin censura, por lo que no se puede comprobar si la cuantizacion introduce degradaciones en tareas concretas mas alla del KL reportado.

## Enlaces
- Sitio en Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-Uncensored-FITQ2-4.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador FITQ: https://github.com/Morrowmake/fitq
- Configuracion interactiva de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter) del proyecto: https://x.com/CudaXceed
- Patrocinios: https://github.com/sponsors/wjsghk7664
