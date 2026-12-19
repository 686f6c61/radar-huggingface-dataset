# Aitherium/AitherGale-422B-PTQ1_0

## Resumen

AitherGale-422B-PTQ1_0 es una cuantizacion GGUF de muy baja precision (ternaria, 1,75 bits por peso) del modelo Mistral 5 Flash (`mistralai/NemoChonk-Flash-422B-A24B-Preview`), publicada por el usuario Aitherium dentro de su denominada Aither Model Family. El modelo base es un transformer de arquitectura MoE con 422,1 mil millones de parametros totales y 24,1 mil millones activos, 512 expertos enrutados, contexto de 1 millon de tokens y vision nativa. La cuantizacion reduce el peso de 255 GB (MXFP4) o 158 GB (IQ2_M) hasta 101,1 GiB, con el objetivo declarado de que quepa en una unica maquina con 128 GB de memoria unificada (DGX Spark o Mac Studio).

El interes tecnico esta en el esquema de cuantizacion mixto: los 512 expertos enrutados en 37 bloques usan un formato ternario propio llamado `TYPE_PTQ1_0` a 1,75 bpw, mientras que el "tronco protegido" (proyecciones de atencion, gates del router, Hyper-Connections, parametros SSM y embeddings) se mantiene en `Q8_0`, `Q6_K` o `F32`. El repositorio incluye un proyector de vision separado en `Q8_0` (1,73 GiB).

Es relevante como ejemplo de estrategia de compresion agresiva para modelos MoE de gran escala, pero conviene senalar que el propio autor reconoce que las verificaciones de calidad (KLD y velocidad de decodificacion) estan pendientes de un parche de llama.cpp, por lo que no hay todavia evidencia publicada de que la cuantizacion preserva el rendimiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes SSM y Hyper-Connections (arquitectura `nemochonk` en llama.cpp) |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | `TYPE_PTQ1_0` ternario (1,75 bpw) en expertos enrutados; `Q8_0` y `Q6_K` en el tronco; `F32` en normas, gates y parametros SSM; `Q8_0` en el proyector de vision |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | GGUF (9 shards, 101,105 GiB; proyector de vision GGUF separado) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 512 expertos enrutados distribuidos en 37 bloques, 422,1B de parametros totales y 24,1B activos por token. La model card menciona explicitamente parametros SSM y Hyper-Connections (`hc_*`), lo que indica una arquitectura hibrida entre atencion y mecanismos de estado, ademas de vision nativa con un proyector multimodal independiente. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion de esta publicacion no esta en el entrenamiento sino en la cuantizacion posterior (PTQ, post-training quantization). El autor aplica un formato ternario propio (`PTQ1_0`, 1,75 bpw) exclusivamente a los expertos enrutados, que concentran la mayor parte de los parametros, y protege el resto de componentes criticos en precisiones superiores. El proceso se ejecuto en 1809,54 segundos sobre CUDA con un cuantizador propio (`deepseek_v4_quantizer.py`). El resultado son 9 shards GGUF con SHA-256 verificado y un ahorro declarado de 49,15 GB respecto al IQ2_M de 157,71 GB del upstream.

## Capacidades

- Generacion de texto y razonamiento multimodal (`image-text-to-text`, vision nativa mediante proyector `mmproj`).
- Contexto de hasta 1 millon de tokens, segun las especificaciones del modelo base.
- Arquitectura MoE con 512 expertos y 24,1B parametros activos, lo que reduce el coste de inferencia por token respecto a un modelo denso del mismo tamano.
- Capacidades de codigo, matematicas y tool calling: no confirmadas en la informacion proporcionada para esta cuantizacion concreta.
- Idiomas: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo con memoria unificada: el modelo esta disenado para caber en una DGX Spark o un Mac Studio de 128 GB, permitiendo ejecutar un MoE de 422B sin GPU de datacenter.
- Procesamiento de documentos largos con vision: la combinacion de contexto de 1M tokens y proyector multimodal permite analizar libros tecnicos, informes con graficos o expedientes escaneados en una sola pasada.
- Experimentacion en investigacion sobre cuantizacion extrema: el esquema ternario selectivo por bloques de expertos es un caso de estudio replicable para quienes investigan compresion de MoE.
- Prototipado de asistentes con entrada de imagen: el pipeline `image-text-to-text` permite construir demos de analisis visual sin depender de APIs externas.
- Evaluacion comparativa de calidad bajo cuantizacion: util para medir la degradacion (KLD, perplejidad) de un MoE grande al bajar a 1,75 bpw en los expertos.
- Despliegue embebido en productos locales: la licencia permite uso en productos embebidos y benchmarks, lo que encaja con harnesses locales que no expongan el modelo como servicio API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de KLD y de velocidad de decodificacion en `batch=1` estan pendientes de integrar el parche `ggml-org/llama.cpp#35028` en el runtime propio del autor.

## Requisitos de hardware

- VRAM/memoria estimada: 101,105 GiB para los 9 shards del modelo mas 1,729 GiB del proyector de vision, es decir, aproximadamente 103 GiB en total.
- Hardware objetivo declarado: una unica DGX Spark de 128 GB o un Mac Studio de 128 GB de memoria unificada.
- No cabe en GPUs de consumo con 24 GB o 48 GB; requiere memoria unificada o configuraciones multi-GPU que sumen al menos 128 GB.
- Opciones de despliegue: llama.cpp con la arquitectura `nemochonk` (pendiente de merge del PR #35028) y el runtime propio `PTQ1_0`/`LB2_BIN` del autor. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; el autor no ha publicado mediciones de tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherGale-422B-PTQ1_0 | 422,1B totales / 24,1B activos | 1M | GGUF PTQ1_0, 101,1 GiB | Mistral 5 Ecosystem Open-Weight | Hugging Face (Aitherium) |
| NemoChonk-Flash-422B-A24B-Preview (MXFP4) | 422,1B / 24,1B | 1M | MXFP4, 255 GB | Mistral 5 Ecosystem Open-Weight | Upstream Mistral |
| NemoChonk-Flash-422B-A24B-Preview (IQ2_M) | 422,1B / 24,1B | 1M | GGUF IQ2_M, 157,7 GB | Mistral 5 Ecosystem Open-Weight | ggml-org |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion ternaria a 1,75 bpw en los expertos enrutados puede degradar la calidad de forma significativa; no hay mediciones publicadas de KLD ni de perplejidad que lo confirmen o descarten.
- El soporte en llama.cpp depende de un PR no integrado (#35028) y de un runtime propio del autor, lo que limita la portabilidad y el mantenimiento a largo plazo.
- La licencia Mistral 5 Ecosystem Open-Weight permite uso local, benchmarks y productos embebidos, pero exige licencia comercial a Mistral para ofrecer el modelo como servicio API (Model-as-a-Service).
- No hay informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no ha publicado verificaciones de calidad en inferencia real.
- El recuento de parametros figura como no verificado en los metadatos de Hugging Face.
- El modelo base es una version "Preview", por lo que su comportamiento puede cambiar en versiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherGale-422B-PTQ1_0
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- GGUF upstream: https://huggingface.co/ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35028
- Repositorio del autor: https://github.com/Aitherium/aitherkvcache
- Aither Model Forge: https://app.aitherium.com/forge/models
