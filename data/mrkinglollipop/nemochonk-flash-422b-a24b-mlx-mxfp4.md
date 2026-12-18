# MrKingLollipop/NemoChonk-Flash-422B-A24B-MLX-MXFP4

## Resumen

NemoChonk-Flash-422B-A24B-MLX-MXFP4 es un port nativo a Apple Silicon MLX del modelo mistralai/NemoChonk-Flash, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 422,1 mil millones de parametros totales y 24,1 mil millones activos por token. Lo publica el usuario MrKingLollipop en Hugging Face bajo la licencia Mistral 5 Ecosystem Open-Weight License, y esta optimizado para ejecutarse en equipos con chip de Apple (M-series) mediante el framework MLX.

El modelo destaca por combinar una ventana de contexto de 1 millon de tokens con una arquitectura hibrida que alterna atencion lineal Gated DeltaProduct (GDP) y atencion dispersa SparseMQA con indexador DSA top-2048, lo que reduce drasticamente el coste de memoria de la cache KV en contextos largos. Ademas, incorpora decodificacion especulativa integrada mediante una cabeza MTP de profundidad 3 y un router MoE con 512 expertos y top-10.

La relevancia de esta publicacion reside en que demuestra que un modelo de 422B parametros puede ejecutarse en Macs de 64 GB o 128 GB de memoria unificada gracias a la cuantizacion MXFP4 de los expertos (sin perdida, bit a bit identica a la version original) y a un mecanismo de offloading de expertos a NVMe incluido en el runner.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal GDP y atencion dispersa SparseMQA + DSA |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B (MoE, 512 expertos, top-10) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, sin perdida) y 4-bit MLX group_size=64 (tronco compartido) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (MLX), checkpoint de 215,3 GiB |

## Arquitectura y entrenamiento

El modelo base mistralai/NemoChonk-Flash emplea una arquitectura hibrida con tres flujos WideResidual, atencion lineal Gated DeltaProduct con tres transformaciones de Householder, atencion SparseMQA sin posicionamiento (NoPE) con un indexador DSA que selecciona los top-2048 tokens, y una capa MoE MistralLatentMoE con 512 expertos y top-10. Mas del 75% de las capas de atencion son GDP, lo que mantiene un estado recurrente constante O(1) y reduce el coste de la cache KV a unos 0,25 GiB para 106.000 tokens de contexto.

Incorpora una cabeza de decodificacion especulativa MTP (Multi-Token Prediction) de profundidad 3 integrada en el propio modelo. El port MLX preserva los expertos enrutados en MXFP4 (formato OCP E2M1 con escalas E8M0 por bloques de 32) de forma bit a bit identica al original, y cuantiza el tronco compartido BF16 a 4 bits con group_size=64, manteniendo en FP32/BF16 los routers, las compuertas de los flujos WideResidual, los parametros recurrentes de GDP (decay, beta, conv1d), las normas y los pesos del indexador DSA. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con contexto de hasta 1.000.000 de tokens.
- Razonamiento avanzado con control de esfuerzo mediante el parametro `reasoning_effort` (valores "low", "high" y "max").
- Generacion de codigo, con enfasis declarado en tareas de programacion y flujos agenticos (tags `coding` y `agentic`).
- Soporte de tool calling y function calling segun la model card del modelo base.
- Capacidades de agente y razonamiento multi-paso.
- Decodificacion especulativa integrada (cabeza MTP de profundidad 3) para acelerar la inferencia.
- Offloading de expertos a NVMe mediante `SlotCache` con politica de expulsion por frecuencia y `read_ahead` asincrono.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de codigo en produccion: el modelo soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar o corregir codigo en repositorios grandes, aprovechando su ventana de 1M tokens para cargar el contexto completo del proyecto.
- Asistentes de programacion en local sobre Apple Silicon: con el runner incluido y un offload del 18% de expertos, el modelo cabe en unos 47 GiB de memoria unificada en Macs de 64 GB, lo que permite asistencia de codigo sin conexion a la nube.
- Analisis de repositorios completos: la combinacion de atencion lineal GDP y SparseMQA mantiene la cache KV en torno a 0,25 GiB para 106.000 tokens, lo que hace viable indexar y razonar sobre bases de codigo extensas en una sola pasada.
- Agentes autonomas multi-paso: el modelo puede planificar y ejecutar tareas encadenadas con llamadas a herramientas, usando el modo de razonamiento configurable para equilibrar latencia y precision.
- Razonamiento complejo con contexto largo: tareas de investigacion o sintesis documental que requieran procesar cientos de miles de tokens sin degradacion de memoria.
- Despliegue en estaciones de trabajo con chip M-series: el checkpoint de 215,3 GiB y el offloading a NVMe permiten servir el modelo en hardware de consumo profesional de Apple sin necesidad de GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mediciones de velocidad del modelo Nano 95B sobre un M5 Max de 128 GB (aproximadamente 72-81 tok/s en contexto corto y 70,5 tok/s con 106.000 tokens usando MTP de profundidad 3), pero no se proporcionan resultados de evaluacion estandar (MMLU, HumanEval, GSM8K u otros) para este modelo de 422B.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 47-75 GiB de memoria unificada con un offload del 18% de los expertos; el checkpoint completo ocupa 215,3 GiB en disco.
- GPU recomendadas: chips de Apple Silicon (M-series) con 64 GB o 128 GB de memoria unificada; el modelo esta disenado para MLX y no para CUDA.
- Compatibilidad con GPU de consumo: si, en Macs con 64 GB o 128 GB de memoria unificada; no cabe en GPUs NVIDIA de consumo de 24 GB.
- Opciones de despliegue: `nemochonk_mlx_runner.py` (runner de un solo archivo incluido, dependencia cero), API compatible con `mlx-lm`, y offloading de expertos a NVMe mediante `SlotCache`.
- Latencia y throughput: no disponible para este modelo de 422B; la model card solo reporta cifras del modelo Nano 95B en un M5 Max de 128 GB (72-81 tok/s en contexto corto y 70,5 tok/s a 106.000 tokens con MTP de profundidad 3).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-MLX-MXFP4 | 422,1B totales / 24,1B activos | 1.000.000 tokens | mistral-5-ecosystem-open-weight-license | Hugging Face (MLX, Apple Silicon) |
| mistralai/NemoChonk-Flash (base) | 422,1B totales / 24,1B activos | 1.000.000 tokens | mistral-5-ecosystem-open-weight-license | Hugging Face (formato original) |
| NemoChonk-Flash Nano 95B (mencionado en la model card) | 95B (no se detalla el desglose activo) | no disponible | mistral-5-ecosystem-open-weight-license | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos especificos.
- Riesgo de alucinacion: no disponible; no se han publicado evaluaciones de fiabilidad.
- Limitaciones de contexto o idioma: el modelo declara una ventana de 1M tokens, pero no se especifican los idiomas soportados ni si el rendimiento es uniforme en todos ellos.
- Restricciones de licencia: la licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de uso comercial que deben revisarse en `LICENSE.md` antes de un despliegue en produccion; no es una licencia permisiva estandar.
- Caveat importante: el port esta optimizado exclusivamente para Apple Silicon mediante MLX; no es directamente utilizable en GPUs NVIDIA o en infraestructura CUDA sin reconversion.
- El modelo base es de terceros (mistralai) y este port lo publica un usuario individual (MrKingLollipop); la trazabilidad de los pesos cuantizados conviene verificarla antes de usarlos en produccion.
- El repo figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/MrKingLollipop/NemoChonk-Flash-422B-A24B-MLX-MXFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash
- Licencia: LICENSE.md (incluido en el repositorio del modelo)
- Runner incluido: nemochonk_mlx_runner.py (incluido en el repositorio del modelo)
