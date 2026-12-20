# Jlfn/Swift-Qwen4-35B-A3B-MXFP4

## Resumen

Swift-Qwen4-35B-A3B-MXFP4 es un paquete de ficheros "engine-ready" derivado de `ukisai/Swift-Qwen4-35B-A3B` (revision `1b5a2e9eaf9d57d36a89038e9dfcf17cf603e10f`), publicado por el usuario Jlfn bajo licencia Apache 2.0. No es un modelo entrenado desde cero ni un fine-tune nuevo: es una redistribucion empaquetada de los pesos de un modelo base Qwen4 de 35B con arquitectura MoE (A3B indica aproximadamente 3B de parametros activos), con los expertos enrutados pre-empaquetados en paneles MXFP4 y el resto de tensores en BF16.

El repositorio contiene exclusivamente los ficheros que carga el motor Qwen4 (denominado `nosia-nano` en los comandos de ejemplo): un pack derivado con mapa de precision `nosia-nano-fp4-v1`, los 11 shards de origen que respaldan la tabla PLE (128 shards de n-gramas, 40,96 GB) y el tokenizador tiktoken. El autor declara explicitamente que no incluye benchmarks, logs ni reclamaciones de cualificacion.

Su relevancia es acotada pero tecnica: sirve como formato de distribucion optimizado para inferencia de bajo nivel con expertos en FP4 (E2M1 con una escala UE8M0 por cada 32 valores) y soporte de decodificacion especulativa mediante un draft externo (DFlash2). El repo ocupa 64,6 GB y tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un uso experimental y no una adopcion amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de tipo transformer (Qwen4), con expertos enrutados en MXFP4 y tensores no-expertos en BF16; etiqueta `nosia-qwen` |
| Parametros totales | 35B (segun el nombre del modelo; no se detalla desglose) |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | 1.048.576 tokens (valor configurado en `QWEN4_CONTEXT=1048576`) |
| Tipos de cuantizacion | MXFP4 (E2M1, una escala UE8M0 por cada 32 valores) para expertos enrutados; BF16 para tensores no-expertos; KV cache en NVFP4 (`QWEN4_KV_CACHE=nvfp4`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack propietario del motor Qwen4 (`qwen4-pack.mxfp4.bin`, `qwen4-pack.bf16.bin`, `qwen4-pack.i64.bin`, `manifest.json`) mas shards `safetensors` de origen en `ple-source/` |

Datos adicionales del paquete: payload total de 23.656.607.736 bytes; `qwen4-pack.bf16.bin` 6.543.847.136 bytes; `qwen4-pack.mxfp4.bin` 17.112.760.320 bytes; `ple-source/` 40.960.917.504 bytes; se omiten 31 tensores `mtp.*`; la tabla PLE no se copia al pack.

## Arquitectura y entrenamiento

El modelo base es un Qwen4 de 35B con arquitectura MoE y aproximadamente 3B de parametros activos por token. El empaquetado de este repositorio reorganiza los pesos para el motor `nosia-nano`: los expertos enrutados se almacenan como paneles MXFP4 pre-empaquetados (codigos E2M1 con una escala UE8M0 compartida por cada 32 valores, con un pitch de experto `nosia` de 1088/272), mientras que los tensores no-expertos permanecen en BF16. El pack incluye un `manifest.json` con los offsets de fila y los nombres, tamanos y SHA-256 de los shards de origen.

Una peculiaridad estructural es la tabla PLE (probablemente "perplexity lookup embeddings" o n-gram lookup embeddings), que se reparte en 128 shards y se sirve desde los 11 primeros shards `model-00001-of-00033.safetensors` a `model-00011-of-00033.safetensors`; los shards 12 a 33 no los usa el motor. No se proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Tampoco se documenta ninguna innovacion de entrenamiento propia de este repositorio, ya que es un artefacto de conversion.

Como mecanismo de aceleracion, el autor documenta soporte de decodificacion especulativa con un draft externo, `RadixArk/Qwen4-35B-A3B-Dflash2` (revision `162f0a55c9d0649a91eaf7d4514df15f6c5c95c8`, `model.safetensors` de 790.326.352 bytes), que se activa con `QWEN4_DRAFT_PATH` y `--speculative dflash2`. El autor aclara que no existe modo MTP ni modo de contexto e4m3 en el motor Qwen4.

## Capacidades

- Generacion de texto autoregresiva con contexto configurable de hasta 1.048.576 tokens.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4, no verificadas en este repositorio (el autor no incluye benchmarks ni reclamaciones de cualificacion).
- Decodificacion especulativa mediante draft externo DFlash2, que puede reducir la latencia por token en generacion larga.
- Gestion de KV cache en NVFP4, lo que reduce el consumo de memoria en contextos largos.
- Soporte de multiples sesiones concurrentes via parametro `QWEN4_SESSIONS` (el ejemplo usa 2).
- Servidor HTTP integrado mediante el subcomando `serve` del motor `nosia-nano` (puerto 8024 en el ejemplo, bind a 127.0.0.1).
- Tool calling, function calling, modo agente, vision, audio y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local de contexto muy largo: con 1.048.576 tokens de ventana y KV cache en NVFP4, el modelo es adecuado para analisis de repositorios completos, libros tecnicos o transcripciones extensas en una sola pasada, sin troceado agresivo.
- Servicio self-hosted de bajo consumo por token: al activar solo 3B de parametros por token en un MoE de 35B, el coste computacional por token es mucho menor que el de un modelo denso de 35B, lo que permite servir cargas moderadas en hardware de gama alta consumer o una sola GPU de datacenter.
- Evaluacion de cuantizacion MXFP4 en produccion: el pack permite medir el impacto real de E2M1 con escalas UE8M0 por bloque de 32 frente a BF16 en tareas de codigo y razonamiento, con la ventaja de que el motor ya expone el formato de forma nativa.
- Aceleracion con decodificacion especulativa: integrando el draft DFlash2, el sistema puede servir chat interactivo con menor latencia por token, util en asistentes de programacion con respuesta en streaming.
- Investigacion en formatos de empaquetado para motores propietarios: el `manifest.json` con offsets, SHA-256 y pitch de experto sirve como referencia reproducible para construir conversores de safetensors a packs de inferencia.
- Despliegue en entornos aislados (air-gapped): al ser un repositorio autocontenido con tokenizador, licencia y pesos, se puede descargar con `hf download` y ejecutar sin dependencias de red adicionales, algo relevante en entornos con requisitos de soberania de datos.
- Prototipado de agentes con contexto persistente: las sesiones multiples (`QWEN4_SESSIONS`) permiten mantener varias conversaciones con estados independientes sobre el mismo proceso de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el repositorio "no contiene registros de benchmark, recibos, logs ni reclamaciones de cualificacion".

## Requisitos de hardware

- VRAM estimada para inferencia: el payload del pack es de aproximadamente 23,66 GB (17,11 GB en MXFP4 mas 6,54 GB en BF16), a lo que hay que sumar la tabla PLE servida desde `ple-source/` (40,96 GB en disco, lectura bajo demanda por offsets) y la KV cache en NVFP4, cuyo tamano depende de la longitud de contexto y del numero de sesiones.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por volumen de pesos, el pack de 23,66 GB encaja en GPUs con 32 GB o mas de VRAM; el modelo base de 35B en BF16 completo requeriria del orden de 70 GB.
- Cabe en GPU consumer: previsiblemente en tarjetas de 32 GB o mas (por ejemplo, clase RTX 5090), aunque el autor no lo confirma; en tarjetas de 24 GB el margen para KV cache de contexto largo es muy ajustado.
- Opciones de despliegue: el motor propietario `nosia-nano` del proyecto Qwen4, invocado con `serve` y configurado por variables de entorno (`QWEN4_MODEL_DIR`, `QWEN4_PACK`, `QWEN4_PLE_SOURCE_DIR`, `QWEN4_CONTEXT`, `QWEN4_SESSIONS`, `QWEN4_KV_CACHE`, `QWEN4_SPECULATIVE`, `QWEN4_DRAFT_PATH`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato de pack no es GGUF ni safetensors estandar.
- Latencia y throughput estimados: no disponibles. Solo se conoce el efecto cualitativo de la decodificacion especulativa con DFlash2 (draft de 790 MB) y del KV cache NVFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jlfn/Swift-Qwen4-35B-A3B-MXFP4 | 35B totales / 3B activos | 1.048.576 | Pack Qwen4 (MXFP4 + BF16 + PLE) | Apache 2.0 | Hugging Face, 0 descargas |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors | Apache 2.0 (heredada) | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (draft) | 790 MB de pesos | no disponible | safetensors | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para los modelos comparables, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El repositorio no incluye benchmarks ni verificaciones de calidad; cualquier afirmacion sobre su rendimiento frente al modelo base en BF16 es una hipotesis no contrastada.
- La cuantizacion MXFP4 de los expertos enrutados introduce error numerico frente a BF16, especialmente sensible en tareas de matematicas y codigo de precision.
- El formato de pesos es propietario del motor `nosia-nano`; no se puede cargar directamente en vLLM, llama.cpp, Ollama ni TGI sin un conversor adicional.
- El pack omite 31 tensores `mtp.*` y no copia la tabla PLE: el motor debe leer los shards de origen por nombre y offset, lo que acopla el despliegue a la estructura exacta de `ple-source/`.
- El draft DFlash2 no esta incluido y debe descargarse por separado; sin el, la decodificacion especulativa queda desactivada.
- El autor declara que no existe modo MTP ni modo de contexto e4m3 en el motor Qwen4, lo que limita las opciones de optimizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; es una propiedad del modelo base y no hay evaluaciones publicadas en este repositorio.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue sin verificacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia; el fichero `LICENSE` proviene del modelo de origen.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jlfn/Swift-Qwen4-35B-A3B-MXFP4
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Draft para decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Revision del modelo base referenciada: `1b5a2e9eaf9d57d36a89038e9dfcf17cf603e10f`
- Revision del draft referenciada: `162f0a55c9d0649a91eaf7d4514df15f6c5c95c8`
- Paper, blog, repositorio del motor ni demos: no disponibles en la informacion proporcionada.
