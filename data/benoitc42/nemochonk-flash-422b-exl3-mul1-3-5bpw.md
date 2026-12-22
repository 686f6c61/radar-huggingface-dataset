# benoitc42/nemochonk-flash-422b-exl3-mul1-3.5bpw

## Resumen

`benoitc42/nemochonk-flash-422b-exl3-mul1-3.5bpw` es una cuantización EXL3 (`mul1`, 3.5 bits por peso de media) del modelo MoE `mistralai/NemoChonk-Flash-422B-A24B-Preview`, con 422,1B parámetros totales y 24,1B activos por token. El checkpoint lo publica el usuario benoitc42 y está diseñado específicamente para ejecutarse en 2× NVIDIA DGX Spark (GB10, 128 GB de memoria unificada cada uno) con tensor parallelism TP=2 sobre RoCEv2 a 200G.

La relevancia de esta ficha radica en que demuestra que un modelo MoE de 422B puede servirse en hardware de escritorio/unificado de gama alta mediante una receta de cuantización agresiva pero selectiva: 3,5 bpw en las 36 capas MoE (72 matrices de expertos), 5 bpw en atención y proyecciones, 6 bpw en `lm_head` y FFN densas, y BF16 en embeddings y normas. El repo ocupa 405,5 GB e incluye además el cabezal de draft MTP nativo para decodificación especulativa.

El modelo base declara 1M de contexto nativo y licencia Mistral 5 Ecosystem Open-Weight, con cláusulas comerciales y de Model-as-a-Service que deben revisarse antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Mistral 5 Flash), con MTP draft head nativo |
| Parametros totales | 422,1B (según model card del autor) |
| Parametros activos | 24,1B (MoE) |
| Longitud de contexto | 1.048.576 tokens nativos (1M); perfiles de despliegue de 131K a 1M |
| Tipos de cuantizacion | EXL3 `mul1`: 3,5 bpw en MoE, 5,0 bpw en atención/GDP/shared experts, 6,0 bpw en `lm_head` y FFN densas, BF16 en embeddings, normas, gates, conv1d y residuales |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (40 shards, ~177,9 GiB principales + 6,1 GiB `model-mtp.safetensors`, media 3,56 bpw) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización derivada del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, no un entrenamiento propio. La arquitectura del base es un transformer con mezcla de expertos (MoE) de 422,1B totales y 24,1B activos, con atención DSA (se mencionan `attention.indexer.wq_b` en 12 capas) y un cabezal MTP (multi-token prediction) nativo incluido en `model-mtp.safetensors` con 2.072 tensores en BF16/MXFP4 sin modificar.

La cuantización EXL3 aplicada por benoitc42 es selectiva por tipo de matriz: las 36 capas MoE (72 matrices de expertos) se cuantizan a 3,5 bpw con `k=7` y normalización `suh` por fila en las capas `w2` tempranas (L05..L33), con error L2 medido de 4,8%–8,9% y coseno 0,9960–0,9989 frente a los pesos MXFP4 originales. Las matrices de atención (`wq/wk/wv/wo/wo_gate`), GDP, `routed_expert_{down,up}_proj` y `shared_experts` van a 5,0 bpw con escalado bilateral `suh`/`svh` (coseno ≥ 0,999). El `lm_head`, los 12 `attention.indexer.wq_b` y las 8 matrices FFN densas (`layers.{1,3,89,91}.ffn.ffn.w{1,2}`) van a 6,0 bpw. Embeddings, normas, gates, conv1d, decay y conexiones residuales anchas se mantienen en BF16.

No se proporcionan datos sobre el dataset de entrenamiento ni sobre fases de RLHF/DPO del modelo base; esa información no está disponible en la model card.

## Capacidades

- Generación de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento multi-paso mediante modo thinking (`enable_thinking=true` verificado en las pruebas del autor).
- Tool calling / function calling: el autor reporta PASS en `smoke_tools.py` con prompts de 0–40 KiB (~11,2K tokens) en C=1, C=4 y C=8, sin llamadas a herramientas descartadas.
- Uso como agente: integración documentada con OpenCode mediante API compatible con OpenAI.
- Contexto largo nativo de hasta 1M tokens, con perfiles de despliegue de 131K, 262K, 393K, 524K y 1M.
- Decodificación especulativa mediante el cabezal MTP nativo (MTP=1), con ganancia reportada de ~2× en decodificación de usuario único.
- Capacidades multilingües: no disponible (el campo de idiomas no está declarado).
- Visión y audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación agéntico en local: con 262K de contexto por petición y 4 slots paralelos (perfil por defecto del autor), el modelo puede mantener sesiones largas de edición de código con tool calling verificado, integrándose en OpenCode vía endpoint compatible con OpenAI.
- Servicio de atención al cliente con contexto extenso: el contexto nativo de hasta 1M tokens permite arrastrar historiales muy largos o documentación de producto completa en una sola ventana, útil para consultas sobre contratos o bases de conocimiento extensas.
- Procesamiento de documentos largos y análisis de repositorios: el perfil `CONTEXT=1048576 PARALLEL=1` permite ingerir un repositorio o un libro completo en una única pasada, con decodificación especulativa MTP para acelerar la generación.
- Despliegue en infraestructura de borde con memoria unificada: la receta está optimizada para 2× DGX Spark (128 GB unificados cada uno), con 7,3–8,0 GiB de RAM libre por nodo según perfil, lo que permite servir un MoE de 422B en hardware no-datacenter.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y el modo thinking permiten usarlo como paso de revisión o generación de parches dentro de flujos automatizados, con TTFT de 4 ms gracias a la caché de prefijos.
- Evaluación comparativa de recetas de cuantización: el repo documenta tres perfiles de servidor (`exl3-35bpw`, `mxfp4-exl3dense`, `mxfp4-pruned`) con métricas de decode/prefill, útil para estudiar el compromiso calidad/velocidad en cuantización de MoE.
- Investigación sobre decodificación especulativa con MTP: el cabezal `model-mtp.safetensors` se incluye intacto en BF16/MXFP4, lo que facilita experimentos de draft-and-verify sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de rendimiento del servidor en 2× DGX Spark con TP=2 y RoCE 200G:

| Concurrencia | Decode agregado | Prefill agregado |
|---|---:|---:|
| C=1 | 57,3 tok/s | 1.597 tok/s |
| C=4 | 115,5 tok/s | 6.350 tok/s |
| C=8 | 101,4 tok/s | 12.583 tok/s |

Comparativa de perfiles del servidor (mismo hardware):

| Perfil | MoE | Dense + `lm_head` | Decode C=1 / C=4 | Prefill C=1 / C=4 | RAM libre / Spark |
|---|---|---:|---:|---:|---:|
| `exl3-35bpw` (este repo) | 3,5 bpw EXL3 | 5–6 bpw EXL3 | 57,3 / 115,5 tok/s | 1.597 / 6.350 tok/s | 7,7 / 7,3 GiB |
| `mxfp4-exl3dense` | MXFP4 podado nativo (99,26% Top-1) | 5–6 bpw EXL3 | 56,8 / 111,8 tok/s | 1.270 / 5.061 tok/s | 7,1 / 6,9 GiB |
| `mxfp4-pruned` | MXFP4 podado nativo (99,26% Top-1) | MXFP8 + BF16 `output` | 45,8 / 78,8 tok/s | 1.060 / 4.829 tok/s | 4,4 / 4,2 GiB |

## Requisitos de hardware

- VRAM/memoria unificada: la receta objetivo es 2× NVIDIA DGX Spark (GB10, 128 GB unificados cada uno), con tensor parallelism TP=2 sobre RoCEv2 a 200G. El repo pesa 405,5 GB en disco.
- Memoria libre tras cargar el modelo: 7,3–8,0 GiB por Spark según perfil de contexto y concurrencia (tabla del autor).
- Pool KV: 8,28 GiB para 1,05M tokens con MTP=1; 7,64 GiB con MTP=0; 1,57M tokens con MTP=0 y `CONTEXT=393216 PARALLEL=4`.
- GPU recomendadas: DGX Spark (GB10) en configuración 2×. No se documenta soporte para A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo: no disponible; el tamaño del repo (405,5 GB) y la arquitectura TP=2 sugerida indican que no está pensado para una única GPU de consumo.
- Opciones de despliegue: receta propia `mistral5flash` (TensorFold P24 con parches 0006–0023), con scripts `prepare-ours.py`, `check.sh` y `start.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 4 ms con caché de prefijos en pruebas de tool calling; throughput según la tabla de benchmarks anterior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `benoitc42/nemochonk-flash-422b-exl3-mul1-3.5bpw` (este) | 422,1B totales / 24,1B activos | 1M nativo | mistral-5-ecosystem-open-weight-license | Hugging Face, 7 descargas |
| `mistralai/NemoChonk-Flash-422B-A24B-Preview` (base) | 422,1B / 24,1B activos | 1M nativo | mistral-5-ecosystem-open-weight-license | Hugging Face |
| `TTGAI/NemoChonk-Flash-422B-A24B-MXFP4-MXFP8-1xB300` | 422,1B / 24,1B activos | no disponible | no disponible | Hugging Face |
| Perfil `mxfp4-exl3dense` (mismo repo de receta) | 422,1B / 24,1B activos | 262K × 4 slots | mistral-5-ecosystem-open-weight-license | Receta `mistral5flash` |

No se dispone de datos de benchmarks de calidad para establecer comparaciones de rendimiento frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Licencia restrictiva: `mistral-5-ecosystem-open-weight-license` incluye cláusulas comerciales, de Model-as-a-Service y umbral de ingresos > 1.000 M USD (Sección 2). Es obligatorio revisar `LICENSE.md` antes de uso comercial.
- Cuantización agresiva: los expertos MoE están a 3,5 bpw, con error L2 medido de hasta 8,9% en capas `w2` tempranas; puede haber degradación de calidad frente al modelo base, aunque no se publican benchmarks que la cuantifiquen.
- Sin benchmarks de calidad publicados: no hay MMLU, HumanEval ni GSM8K en la información disponible, por lo que la calidad real en tareas downstream no está verificada de forma independiente.
- Idiomas no declarados: el campo de idiomas está vacío; no se puede asumir cobertura multilingüe.
- Hardware muy específico: la receta está optimizada para 2× DGX Spark con RoCEv2; no se documenta funcionamiento en otras configuraciones (A100, H100, RTX).
- Riesgo de alucinación: no evaluado en la información disponible; el modo thinking y el contexto de 1M no eliminan este riesgo.
- Repo de 405,5 GB: requiere almacenamiento considerable y descarga larga.
- Modelo con 7 descargas y 0 likes: ecosistema muy pequeño, sin validación comunitaria ni soporte documentado más allá de la receta del autor.
- El recuento de parámetros no está verificado: la propia ficha de Hugging Face advierte que el alcance del recuento no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Repo Hugging Face: https://huggingface.co/benoitc42/nemochonk-flash-422b-exl3-mul1-3.5bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Receta de servidor `mistral5flash`: https://forge.enki-bridge.eu/benoitc/mistral5flash
- Perfil MXFP4 alternativo: https://huggingface.co/TTGAI/NemoChonk-Flash-422B-A24B-MXFP4-MXFP8-1xB300
- Licencia: `LICENSE.md` en el repo de Hugging Face
