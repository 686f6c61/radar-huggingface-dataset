# Aitherium/AitherGale-95B-MixedV3-Hadamard

## Resumen

AitherGale-95B-MixedV3-Hadamard es una cuantizacion GGUF de un solo archivo del modelo Mistral 5 Nano (`mistralai/NemoChonk-Nano-95B-A7B-Preview`), una arquitectura MoE de 94,7B parametros totales con 7,3B activos, 512 expertos enrutados, 1M de contexto y vision nativa. El trabajo lo publica Aitherium dentro de su "Aither Model Family" y aplica un esquema de cuantizacion mixto propio (`mixed_v3_hadamard`) que reduce el peso de 59,90 GB en MXFP4 a 28,851 GiB (30.978.106.944 bytes) en un unico GGUF, con un ahorro de 6,06 GB frente al `IQ2_M` de referencia (37,04 GB).

La relevancia practica es que comprime un MoE de casi 95B en un formato que cabe en una unica RTX 5090 de 32 GB o en una estacion de trabajo con 48-64 GB de memoria unificada. El tronco critico (proyecciones de atencion, `token_embd`/`output`, normas, routers, Hyper-Connections y parametros SSM) se conserva en precision alta (`Q8_0`, `Q6_K`, `F32`), mientras que los 512 expertos enrutados se cuantizan a 2 bits con una transformada de Walsh-Hadamard y un esquema Zipf global de asignacion de bits.

El modelo llega con proyectores multimodales adicionales: un proyector de vision `Q8_0` (1,702 GiB) y un proyector de audio nativo basado en Whisper-Small (72,06 MiB mas el encoder `whisper-small-q8_0.gguf` de 255,40 MiB). El autor advierte de que las verificaciones de KLD y el rendimiento de decodificacion en `batch=1` estan pendientes de integrar el grafo de arquitectura `nemochonk` de `llama.cpp` en su runtime propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion, capas SSM y Hyper-Connections (arquitectura `nemochonk`); vision y audio nativos |
| Parametros totales | 94,7B (30.887.325.455 parametros en los pesos del GGUF) |
| Parametros activos | 7,3B |
| Longitud de contexto | 1M tokens (segun la model card) |
| Tipos de cuantizacion | Mixta: expertos enrutados en `PTQ2_0` (24.307), `PTQ2_A32` (5.096) y `MXFP4` sin perdida para 293 expertos calientes; tronco en `Q8_0` (proyecciones 2D de atencion/GDP/shared/latent), `Q6_K` (`token_embd`/`output`) y `F32` (normas, gates de router, `hc_*`, parametros SSM); proyector de vision `Q8_0`; audio en `Q8_0` |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`other`, con `LICENSE.md` adjunto) |
| Formato de pesos | GGUF (archivo unico de 28,851 GiB; repo de 33,1 GB) |

## Arquitectura y entrenamiento

El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE de 94,7B parametros totales y 7,3B activos con 512 expertos enrutados distribuidos en 29 capas MoE. La model card menciona explicitamente componentes de atencion, capas SSM, Hyper-Connections (`hc_*`) y proyecciones GDP/shared/latent, lo que apunta a una arquitectura hibrida entre atencion y state space models. El contexto declarado es de 1M tokens y la vision es nativa, con un proyector multimodal separado.

Sobre el entrenamiento del modelo base no hay datos en la informacion proporcionada: no se indica numero de tokens, composicion del dataset ni si hubo RLHF, DPO u otra fase de alineamiento. La innovacion tecnica documentada corresponde a la cuantizacion de Aitherium: transformada de Walsh-Hadamard `H_128` aplicada a los expertos enrutados, mas un esquema "Global Zipf `LB2_BIN` v3" (`flags=13`) que asigna bits de forma no uniforme segun la frecuencia de activacion de cada experto. El resultado son 24.307 expertos en `PTQ2_0`, 5.096 en `PTQ2_A32` y 293 expertos "calientes" conservados en `MXFP4` sin perdida. El tronco queda protegido con 373 tensores de tronco y 644 tensores preservados en total. La cuantizacion se ejecuto con `AitherOS/lib/training/deepseek_v4_quantizer.py` (`mixed_v3_hadamard`, `trunk_quant=q8_0`) en una RTX 5070 Laptop en 519,83 segundos, partiendo del GGUF MXFP4 de `ggml-org` (59,90 GB).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Razonamiento y matemticas: capacidad esperable por el modelo base, aunque no hay benchmarks publicados que lo confirmen.
- Generacion de codigo: no hay datos especificos en la informacion disponible.
- Vision: soportada de forma nativa mediante el proyector `AitherGale-95B-mmproj-Q8_0.gguf` (1,702 GiB).
- Audio: proyector de audio nativo de etapa 1 basado en Whisper-Small a 12,5 Hz con `d_llm=3072`, acompanado de `whisper-small-q8_0.gguf` y de la libreria `libawzeal_whisper.so` con paridad CUDA declarada de 1,0000.
- Tool calling / function calling: no documentado en la informacion disponible.
- Agentes y razonamiento multi-paso: no documentado explicitamente; el contexto de 1M tokens es favorable pero no hay confirmacion de soporte de agentes.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo de razonamiento extendido: no documentado.

## Casos de uso

- Inferencia local en una unica GPU de consumo: el GGUF de 28,851 GiB cabe en una RTX 5090 de 32 GB, lo que permite ejecutar un MoE de 94,7B con 7,3B activos en hardware de escritorio sin depender de la nube.
- Analisis de documentos largos: con 1M de tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo extensas en una sola pasada, util para resumen, extraccion de entidades y busqueda semantica sobre corpus grandes.
- Procesamiento multimodal de imagenes: el proyector de vision `Q8_0` habilita tareas de descripcion de imagenes, extraccion de texto de capturas o documentos escaneados y respuesta a preguntas visuales, integrable en pipelines de digitalizacion.
- Transcripcion y comprension de audio: el proyector Whisper-Small de etapa 1 permite alimentar audio directamente al modelo para transcripcion y analisis conjunto con texto, adecuado para actas de reunion o atencion al cliente por voz.
- Asistente de codigo en estacion de trabajo: con 7,3B parametros activos, el coste por token es bajo frente a un modelo denso de 95B, lo que lo hace viable para autocompletado y refactorizacion en un entorno de desarrollo local con 48-64 GB de memoria unificada.
- Despliegue embebido en producto: la licencia permite uso en "embedded product harnesses" y pesos locales, por lo que encaja en aplicaciones de escritorio o appliances que no expongan el modelo como API de Model-as-a-Service.
- Evaluacion comparativa de cuantizaciones: el archivo publica SHA-256 y `SHA256SUMS.txt`, lo que permite reproducir y auditar experimentos de compresion de MoE a 2 bits frente a `IQ2_M` o MXFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de KLD y de velocidad de decodificacion en `batch=1` estan pendientes de integrar el grafo de arquitectura `nemochonk` de `llama.cpp` (PR `ggml-org/llama.cpp#35028`) en el runtime propio con soporte de `PTQ1_0`/`LB2_BIN`.

## Requisitos de hardware

- VRAM estimada para inferencia: 28,851 GiB para el modelo principal, mas 1,702 GiB del proyector de vision y 72,06 MiB del proyector de audio (mas 255,40 MiB del encoder Whisper-Small en `Q8_0`), lo que situa el total en torno a 31 GiB si se cargan todas las modalidades.
- GPU objetivo declarada por el autor: una unica RTX 5090 de 32 GB o una estacion de trabajo con 48-64 GB de memoria unificada.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB; en tarjetas de 24 GB no cabe el modelo completo sin descarga parcial a RAM o cuantizacion adicional.
- Opciones de despliegue: el formato es GGUF y la arquitectura `nemochonk` requiere el grafo de `llama.cpp` del PR #35028; el runtime propio de Aitherium (`LB2_BIN`/`PTQ1_0`) es el entorno de referencia. No hay confirmacion de soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; el autor indica que las mediciones `batch=1` tok/s estan pendientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherGale-95B-MixedV3-Hadamard | 94,7B totales / 7,3B activos (MoE) | 1M | GGUF, 28,851 GiB | Mistral 5 Ecosystem Open-Weight | Publicado en HF por Aitherium |
| `ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF` (MXFP4) | 94,7B / 7,3B activos | 1M | GGUF, 59,90 GB | Mistral 5 Ecosystem Open-Weight | Publicado en HF por ggml-org |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 94,7B / 7,3B activos | 1M | Pesos originales | Mistral 5 Ecosystem Open-Weight | Publicado en HF por Mistral |
| Referencia `IQ2_M` citada en la model card | 94,7B / 7,3B activos | 1M | GGUF, 37,04 GB | Mistral 5 Ecosystem Open-Weight | No se indica el repositorio exacto |

## Limitaciones y advertencias

- La cuantizacion a 2 bits de los expertos enrutados introduce degradacion de calidad no medida: no hay KLD ni benchmarks publicados que cuantifiquen la perdida frente al modelo base o a MXFP4.
- El runtime de referencia no esta completo: la model card reconoce que el soporte de `PTQ1_0`/`LB2_BIN` en el grafo `nemochonk` de `llama.cpp` esta pendiente de cherry-picking, por lo que la ejecucion en herramientas estandar puede no funcionar sin parches.
- El proyector de audio es de etapa 1 y el fine-tuning LoRA de AudioVision de etapa 2 esta "tracked separately", es decir, no finalizado.
- El modelo no declara idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- Riesgo de alucinacion: no evaluado; al tratarse de una cuantizacion agresiva de un modelo en preview, el riesgo puede ser mayor que en el modelo original.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License permite pesos locales, benchmarks y productos embebidos, pero el alojamiento como API de Model-as-a-Service independiente requiere licencia comercial de Mistral.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion es 2026-12-18; es un artefacto reciente y sin validacion comunitaria.
- El repositorio ocupa 33,1 GB, mas que el archivo GGUF principal, por la inclusion de proyectores y artefactos auxiliares.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherGale-95B-MixedV3-Hadamard
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF de origen MXFP4: https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
- PR de `llama.cpp` para la arquitectura `nemochonk`: https://github.com/ggml-org/llama.cpp/pull/35028
- Licencia: `LICENSE.md` dentro del repositorio de Hugging Face
- Checksums: `SHA256SUMS.txt` dentro del repositorio de Hugging Face
