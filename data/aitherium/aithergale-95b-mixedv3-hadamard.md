# Aitherium/AitherGale-95B-MixedV3-Hadamard

## Resumen

AitherGale-95B-MixedV3-Hadamard es una compresion cuantizada del modelo Mistral 5 Nano (`mistralai/NemoChonk-Nano-95B-A7B-Preview`), publicada por Aitherium dentro de su denominada Aither Model Family. El modelo base es un Mixture-of-Experts (MoE) de Mistral con 94,7B parametros totales, 7,3B activos, 512 expertos enrutados repartidos en 29 capas MoE, ventana de contexto de 1M tokens y vision nativa. La variante aqui descrita aplica una cuantizacion mixta con transformada de Walsh-Hadamard (`H_128`) sobre los expertos enrutados, conservando el tronco de atencion, routers y parametros SSM en precisiones altas (`Q8_0`, `Q6_K`, `F32`).

El problema que resuelve es el de ejecutar un MoE de casi 95B parametros con capacidades multimodales (imagen y audio nativo via proyector) en una unica GPU de consumo de 32 GB o en estaciones de trabajo con memoria unificada de 48-64 GB. El cuerpo principal ocupa 28,851 GiB en un solo fichero GGUF, lo que supone 6,06 GB menos que el `IQ2_M` upstream (`37,04 GB`).

Su relevancia actual es limitada por un caveat critico: el formato `LB2_BIN` v3 (`flags=13`) y la transformada Walsh-Hadamard requieren un runtime propio (`awzeal-core`) con el grafo de arquitectura `nemochonk` (PR `ggml-org/llama.cpp#35028`) que aun no ha sido integrado. Por tanto, no es ejecutable en `llama.cpp` ni `ocak` estandar sin trabajo de integracion previo, y no hay recibos publicados de KLD ni de throughput en decodificacion `batch=1`. Como alternativa ejecutable hoy, el autor remite a variantes como `AitherZeal-35B` o `AitherCore Anima 14B`, o al GGUF upstream `MXFP4`/`IQ2_M`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 29 capas MoE, 512 expertos enrutados, atencion 2D y parametros SSM (arquitectura `nemochonk` de Mistral 5) |
| Parametros totales | 94,7B (modelo base); 30.887.325.455 parametros segun metadatos del Hub para la version cuantizada |
| Parametros activos | 7,3B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Expertos enrutados: `PTQ2_0` (24.307), `PTQ2_A32` (5.096) y `MXFP4` sin perdida (293); tronco: `Q8_0` en proyecciones de atencion/GDP/shared/latent, `Q6_K` en `token_embd`/`output`, `F32` en normas y routers; proyector de vision `Q8_0`; proyector de audio con `whisper-small-q8_0.gguf` |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`mistral-5-ecosystem-open-weight-license`) |
| Formato de pesos | GGUF (un unico fichero de 28,851 GiB / 30.978.106.944 bytes) mas `mmproj` (`1,702 GiB`) y `audioproj` (`72,06 MiB`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. La arquitectura del modelo base combina capas MoE (29 capas, 512 expertos enrutados, 7,3B activos de 94,7B totales) con atencion 2D, conexiones residuales del tipo Hyper-Connections (`hc_*`) y parametros de tipo SSM. El pipeline declarado es `image-text-to-text`, con capacidad de vision nativa y, en esta build, un proyector de audio adicional basado en Whisper-Small (`12,5 Hz`, `d_llm=3072`).

La innovacion de esta variante es el esquema de compresion `mixed_v3_hadamard` implementado en `AitherOS/lib/training/deepseek_v4_quantizer.py`. Los expertos enrutados pasan por una transformada de Walsh-Hadamard `H_128` antes de cuantizarse, y se codifican con un esquema mixto de bits `LB2_BIN` v3 (`flags=13`) que asigna precision segun una distribucion Zipf global: la mayoria de expertos a 2 bits (`PTQ2_0`/`PTQ2_A32`) y 293 expertos "calientes" se conservan en `MXFP4` sin perdida. El tronco queda protegido: 373 tensores a `Q8_0`/`Q6_K` y 644 tensores preservados en `F32` (normas, gates del router, Hyper-Connections y SSM). El proceso se ejecuto en una RTX 5070 Laptop GPU en 519,83 s partiendo del GGUF `MXFP4` de 59,90 GB de `ggml-org`.

No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens, el uso de RLHF/DPO ni sobre decodificacion especulativa en esta build.

## Capacidades

- Generacion de texto conversacional y razonamiento multimodal (`image-text-to-text`).
- Vision nativa en el modelo base, con proyector multimodal `Q8_0` de 1,702 GiB.
- Entrada de audio mediante proyector Whisper-Small (`12,5 Hz`), declarado en fase Stage-1 y con paridad CUDA `libawzeal_whisper.so` verificada a `1.0000` en paridad binaria.
- Ventana de contexto de 1M tokens, adecuada para documentos extensos y conversaciones de multiples turnos.
- Arquitectura MoE con 512 expertos, que permite 7,3B parametros activos por token.
- Soporte de tool calling, agentes, multi-step reasoning y pensamiento extendido: no disponible como dato explicito en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub no esta informado).

## Casos de uso

- Analisis de documentos extensos con contexto de 1M tokens: el modelo puede ingestar libros completos, expedientes o repositorios de documentacion completos en una sola ventana y responder preguntas cruzando secciones sin troceado previo.
- Procesamiento de imagen y texto en un mismo flujo: al ser un `image-text-to-text` con proyector `Q8_0`, encaja en tareas como extraccion de informacion de facturas, capturas de pantalla o diagramas tecnicos acompanados de instrucciones textuales.
- Transcripcion y compresion de audio en una sola pasada: el proyector Whisper-Small (`12,5 Hz`, `d_llm=3072`) permite alimentar audio y texto al mismo LLM para resumir reuniones o generar actas estructuradas, siempre que se integre `libawzeal_whisper.so`.
- Despliegue en una estacion de trabajo de 32 GB: el cuerpo de 28,851 GiB cabe en una RTX 5090 de 32 GB con margen para el proyector multimodal, permitiendo inferencia local de un MoE de 94,7B parametros con 7,3B activos.
- Experimentacion en investigacion sobre cuantizacion mixta: el esquema `mixed_v3_hadamard` con `H_128` y distribucion Zipf en expertos ofrece un caso de estudio reproducible (quantizer, `SHA256SUMS.txt`, `flags=13`) para medir degradacion KLD frente a `MXFP4` upstream.
- Benchmarking de arquitecturas `nemochonk`: el autor plantea estas builds como material para medir KLD y `tok/s` una vez integrado el grafo `nemochonk` (PR 35028) en `awzeal-core`, util para equipos que evaluen el impacto de la transformada de Walsh-Hadamard en MoE.
- Base para fine-tuning multimodal: la identificacion de 293 expertos "calientes" en `MXFP4` y del tronco en `Q8_0`/`Q6_K` permite plantear ajustes LoRA sobre subconjuntos seleccionados, aunque la model card indica que el Stage-2 AudioVision LoRA se gestiona por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que los recibos de KLD y de decodificacion `batch=1` (tok/s) estan pendientes y requieren la integracion del grafo `nemochonk` (`ggml-org/llama.cpp#35028`) en el runtime propio `awzeal-core`. Los unicos datos numericos publicados son de proceso: cuantizacion en 519,83 s sobre RTX 5070 Laptop GPU, paridad CUDA `1.0000` del proyector de audio y reduccion de tamano de `37,04 GB` (`IQ2_M` upstream) a `28,851 GiB`.

## Requisitos de hardware

- VRAM estimada para el cuerpo principal: 28,851 GiB (30.978.106.944 bytes) en un unico GGUF. Sumar `1,702 GiB` para el proyector de vision `Q8_0` y `72,06 MiB` mas `255,40 MiB` para los artefactos de audio Whisper-Small.
- GPU objetivo declarada por el autor: una RTX 5090 de 32 GB, o una estacion de trabajo con memoria unificada de 48-64 GB.
- En GPU de consumo: cabe en una RTX 5090 (32 GB) por muy poco margen; no cabe en RTX 4090 (24 GB) salvo con un esquema de cuantizacion mas agresivo no publicado.
- Opciones de despliegue: llama.cpp o `ocak` estandar **no son compatibles** con esta build (`LB2_BIN` v3 `flags=13` y `H_128` requieren runtime propio). Es necesario compilar `awzeal-core` con el grafo `nemochonk` del PR `ggml-org/llama.cpp#35028`. Para runtimes estandar, el autor remite al GGUF upstream `MXFP4`/`IQ2_M` de `ggml-org`.
- Latencia y throughput: no disponible. No hay recibos publicados de tok/s ni de tiempo hasta el primer token.
- Almacenamiento: 33,1 GB de tamano de repositorio en el Hub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / ejecucion |
|---|---|---|---|---|
| AitherGale-95B-MixedV3-Hadamard | 94,7B totales / 7,3B activos (30,89B en GGUF cuantizado) | 1M tokens | Mistral 5 Ecosystem Open-Weight | Requiere `awzeal-core` + grafo `nemochonk`; no ejecutable en llama.cpp estandar |
| `ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF` (`MXFP4`, 59,90 GB) | 94,7B / 7,3B activos | 1M tokens | Licencia del modelo base Mistral 5 | Ejecutable hoy en llama.cpp estandar |
| `ggml-org` variante `IQ2_M` (37,04 GB) | 94,7B / 7,3B activos | 1M tokens | Licencia del modelo base Mistral 5 | Ejecutable hoy en llama.cpp estandar; 6,06 GB mas que esta build |
| `AitherGale-95B-PTQ1_0` | misma base, expertos ternarios `PTQ1_0` | 1M tokens | Mistral 5 Ecosystem Open-Weight | Superseded por esta build segun el autor; no ejecutable en runtimes estandar |

Nota: no hay benchmarks publicados para ninguno de los modelos de la tabla en la informacion disponible, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad de ejecucion.

## Limitaciones y advertencias

- Incompatibilidad con runtimes estandar: la build no funciona en `llama.cpp` ni `ocak` sin adaptar; requiere el PR `ggml-org/llama.cpp#35028` y el runtime `awzeal-core`. La propia model card lo marca como "Runtime Preview".
- Ausencia de verificacion de rendimiento: no hay recibos de KLD ni de tok/s `batch=1`. La verificacion publicada se limita a integridad SHA-256 de artefactos, cabeceras de tensores y paridad del proyector de audio.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en un modelo cuantizado a 2 bits en la mayoria de expertos, la degradacion frente al `MXFP4` original no ha sido medida ni publicada.
- Idiomas soportados: no disponible. El campo de idiomas no esta informado, por lo que no se puede asumir cobertura multilingue concreta.
- Sesgos: no hay informacion sobre evaluaciones de sesgo ni sobre composicion del dataset.
- Licencia: Mistral 5 Ecosystem Open-Weight License permite pesos local-first, benchmarks y productos embebidos, pero el hosting de API como servicio (Model-as-a-Service independiente) requiere licencia comercial de Mistral. Revisar `LICENSE.md` antes de uso en produccion.
- Estado del audio: el proyector de audio se declara como Stage-1, con el fine-tuning LoRA AudioVision Stage-2 gestionado aparte; la calidad del audio no esta verificada end-to-end.
- El proyector de audio depende de una libreria propietaria del autor (`libawzeal_whisper.so`), lo que anade una dependencia binaria adicional.
- El autor desaconseja esta build para quien necesite un modelo ejecutable y verificado hoy, y recomienda alternativas de la propia familia o el GGUF upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherGale-95B-MixedV3-Hadamard
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF upstream (`MXFP4` / `IQ2_M`): https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Runtime `awzeal-core`: https://github.com/Aitherium/awzeal-core
- PR de `nemochonk` en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35028
- Variante `AitherGale-95B-PTQ1_0` (superseded): https://huggingface.co/Aitherium/AitherGale-95B-PTQ1_0
- `AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE`: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- `AitherZeal-35B-Engineer-v1-Mixed`: https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed
- `AitherCore Anima 14B`: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- `AitherCore Anima 8B`: https://huggingface.co/Aitherium/AitherCore-8B-Hadamard-PTQ2_A32
- `AitherCore Anima 3B`: https://huggingface.co/Aitherium/AitherCore-3B-Hadamard-PTQ2_A32
- `AitherApex-552B-1214-MixedV3-Hadamard`: https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedV3-Hadamard
- `Aither-AudioProj-v3-WhisperSmall`: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall
- `AitherBits-4B-v3-Omni`: https://huggingface.co/Aitherium/AitherBits-4B-v3-Omni
- Aither Model Forge: https://app.aitherium.com/forge/models
- Recibos Omni: https://omni.a30.run/
- Blog de Aitherium (spine consolidation): https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
