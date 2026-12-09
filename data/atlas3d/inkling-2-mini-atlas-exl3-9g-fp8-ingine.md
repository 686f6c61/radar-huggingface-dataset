# Atlas3D/Inkling-2-Mini-atlas-exl3-9g-fp8-ingine

## Resumen

Inkling-2-Mini en su variante Atlas EXL3 + FP8 es una distribucion cuantizada del modelo MoE Inkling-2-Mini (31B parametros totales, segun la model card) empaquetada por Atlas3D en el formato nativo de safetensors de su motor `atlas-ingine`. El checkpoint combina pesos densos pre-empaquetados en FP8 con pesos MoE cuantizados a 2 bits mediante EXL3, reduciendo el peso en disco a 8,967 GB de safetensors de texto (9,633 GB incluyendo el drafter especulativo DSpark), lo que permite ejecutar un modelo de 31B MoE en GPUs de consumo de 12-24 GB.

La propuesta central es el desacoplamiento entre el tamano nominal del modelo y el hardware necesario: el motor `atlas-ingine` aporta cache KV global en Q4_0 (`--kv-q4`), streaming paginado en tres niveles (`--kv-paged`) y tiering de expertos por DMA-LRU (`--atlas-6g`), lo que habilita una ventana de contexto de 1.048.576 tokens incluso en configuraciones de 6 GB de VRAM. El autor reporta paridad numerica bit a bit (divergencia KL de 0,000000 y coincidencia top-1 de 129/129 tokens) frente al empaquetado FP8 en tiempo de ejecucion desde BF16.

Es relevante ahora porque demuestra un pipeline reproducible de cuantizacion extrema (FP8 denso + EXL3 2-bit para MoE) con verificacion criptografica (SHA256SUMS por fichero) y recibos de ejecucion, algo poco habitual en checkpoints cuantizados de la comunidad. La licencia Apache-2.0 y la integracion con las "Plato's Keys" de Omni by Atlas lo orientan a despliegues multimodales de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun tags del repo |
| Parametros totales | 16.956.401.920 (dato real de safetensors); la model card declara 31B MoE |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (segun model card); ejemplo de ejecucion con `--max-ctx 262144` |
| Tipos de cuantizacion | FP8 denso pre-empaquetado + EXL3 2-bit en expertos MoE; cache KV Q4_0 (`--kv-q4`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (nativo `atlas-ingine`), 2 shards de texto + `mtp.safetensors` (drafter DSpark) |

## Arquitectura y entrenamiento

El checkpoint es una redistribucion cuantizada del modelo base Inkling-2-Mini, descrito en la model card como un MoE de 31B parametros. La innovacion de esta ficha no esta en el entrenamiento (no se documentan tokens de preentrenamiento, composicion del dataset ni fases de RLHF/DPO) sino en el empaquetado: los pesos densos se almacenan ya en FP8, eliminando el repacking BF16->FP8 en el arranque (4,4 s de carga en caliente sobre una RTX 3090), mientras que los expertos MoE se comprimen con EXL3 a 2 bits.

El sistema se apoya en el motor `atlas-ingine` (rama `feat/kvq4-elastic-9g`, commit `a3513b6`), que implementa cache KV global cuantizada a Q4_0, streaming paginado en tres niveles para offload de KV y tiering de expertos por DMA-LRU con el perfil `--atlas-6g`. Incluye ademas un drafter de decodificacion especulativa (DSpark, fichero `mtp.safetensors`) con umbral configurable (`--spec-threshold 0.8`). La verificacion reportada compara el checkpoint pre-empaquetado contra el empaquetado en runtime y obtiene divergencia KL de 0,000000 en media, p50, p95, maximo y prefill, con 129/129 coincidencias top-1.

## Capacidades

- Generacion de texto y razonamiento de proposito general heredados del modelo base Inkling-2-Mini (no se detallan capacidades especificas en la informacion disponible).
- Procesamiento de contexto ultralargo: ventana declarada de 1.048.576 tokens, con ejemplos de ejecucion a 262.144 tokens.
- Decodificacion especulativa integrada mediante el drafter DSpark (`--spec`), orientada a reducir latencia en generacion autoregresiva.
- Actuacion como "cerebro" orquestador para generadores externos de video, audio, imagen y musica a traves de las Plato's Keys de Omni by Atlas (MiniMax-H3, FLUX.2/FLUX.1, Krea-2, YuE2, Qwen-Image, Z-Image, MOSS-Image, P-Image-OSS).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio nativas: no disponible; el acceso multimodal se realiza delegando en generadores externos.

## Casos de uso

- Analisis de repositorios y documentacion extensa: con 1.048.576 tokens de contexto, el modelo puede ingerir arboles de codigo completos o corpus documentales y responder preguntas cruzadas sin chunking, apoyandose en el streaming paginado de KV para no agotar VRAM.
- Orquestacion multimodal de bajo coste: usar el modelo como planificador que traduce instrucciones en lenguaje natural a llamadas a las Plato's Keys (por ejemplo, generar un clip con MiniMax-H3 o una imagen con FLUX.2) sin cargar en VRAM el text encoder de difusion de 27-45 GB.
- Despliegue en estaciones de trabajo con GPU de consumo: el footprint de 8,967 GB permite servir el modelo en tarjetas de 12 GB (RTX 3060 12 GB, RTX 4070) y 24 GB (RTX 3090, RTX 4090), habilitando prototipado local de un MoE de 31B.
- Procesamiento por lotes de documentos largos en servidores modestos: con `--atlas-6g` y tiering de expertos, se puede ejecutar resumen y extraccion sobre contratos, informes o expedientes de cientos de miles de tokens en GPUs de 6-8 GB.
- Investigacion en cuantizacion y paridad numerica: el checkpoint sirve como referencia reproducible (SHA256SUMS, recibo `att-6822101c`, job `job-1124005332-a6fa69`) para estudiar el impacto de EXL3 2-bit y FP8 denso sobre la calidad de un MoE.
- Evaluacion de decodificacion especulativa: el drafter DSpark y el umbral `--spec-threshold` permiten medir ganancias de throughput en distintas cargas sin reentrenar el modelo.
- Pipelines de generacion asistida en local con requisitos de licencia permisiva: al ser Apache-2.0, puede integrarse en productos comerciales sin las restricciones de licencias comunitarias tipo Llama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento reportada es operativa: carga en caliente de 4,4 s en una RTX 3090 y paridad numerica de 0,000000 de divergencia KL frente al empaquetado FP8 en runtime.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 8,967 GB en disco (9,633 GB con drafter); con cache KV Q4_0 y contexto moderado, el autor indica compatibilidad con GPUs de 12-24 GB. El perfil `--atlas-6g` apunta a configuraciones desde 6 GB mediante tiering de expertos y streaming de KV.
- GPUs recomendadas: RTX 3090 (verificada por el autor para carga en caliente), RTX 4090, y por capacidad de VRAM tambien A100 y H100 para despliegues de mayor concurrencia o contexto completo.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 3090 y RTX 4090, con contexto reducido o tiering activado.
- Opciones de despliegue: exclusivamente el motor `atlas-ingine` (binario `ingine-serve`) en la rama `feat/kvq4-elastic-9g` o posterior; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; solo se reporta el tiempo de carga en caliente (4,4 s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| Inkling-2-Mini Atlas EXL3 9g (este) | 16,96B reales (31B MoE declarados) | 1.048.576 | FP8 denso + EXL3 2-bit + KV Q4_0 | Apache-2.0 | atlas-ingine |
| Inkling-2-Mini base | 31B MoE (declarado) | no disponible | BF16 | no disponible | no disponible |
| Otras variantes de la coleccion Atlas 3D (6 GB a 96 GB) | misma base | misma base | distintas combinaciones de cuantizacion | Apache-2.0 | atlas-ingine |

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base ni de las restantes variantes de la coleccion en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa con alternativas de otros autores.

## Limitaciones y advertencias

- Dependencia total del motor `atlas-ingine`: el formato safetensors es nativo de esa libreria y no es cargable por vLLM, llama.cpp, Ollama ni transformers estandar, lo que limita la portabilidad.
- La rama requerida (`feat/kvq4-elastic-9g`, commit `a3513b6`) no esta fusionada en `main` en el momento de la publicacion, con el riesgo de inestabilidad y cambios de API.
- Discrepancia entre los parametros reales del checkpoint (16,96B) y los declarados en la model card (31B MoE): conviene verificar la configuracion antes de dimensionar infraestructura.
- La cuantizacion EXL3 a 2 bits en expertos MoE puede degradar la calidad en tareas de razonamiento o codigo; el autor solo verifica paridad frente al empaquetado FP8 en runtime, no frente al modelo en BF16.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni de tasas de alucinacion.
- Idiomas soportados no declarados: no hay garantia de cobertura multilingue mas alla del ingles.
- Ausencia de benchmarks publicos (MMLU, HumanEval, GSM8K) impide validar el rendimiento frente a alternativas.
- Repositorio con 130 descargas y 0 likes: ecosistema muy pequeno, con escasa validacion independiente y soporte comunitario limitado.
- Aunque la licencia es Apache-2.0, el uso comercial debe verificar la licencia del modelo base Inkling-2-Mini, no incluida en la informacion disponible.
- El contexto de 1.048.576 tokens depende de configuraciones especificas de KV y tiering; en GPUs de 12 GB el contexto practico sera muy inferior al nominal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-exl3-9g-fp8-ingine
- Coleccion Atlas 3D Inkling-2-Mini (6 GB a 96 GB): https://huggingface.co/collections/Atlas3D/inkling-2-mini-atlas-3d-6-gb-to-96-gb-6b054702b9c8001bb2b06675
- Repositorio del motor atlas-ingine: https://github.com/Atlas3DSS/atlas-ingine
- Repositorio de Plato's Keys: https://huggingface.co/Atlas3D/Inkling-2-Mini-Omni-Platos-Keys
- Coleccion Omni by Atlas: https://huggingface.co/collections/Atlas3D/omni-by-atlas-6b09daccd0f65e23233163b3
- Preguntas abiertas y prior art: https://nulspec.com/questions/
