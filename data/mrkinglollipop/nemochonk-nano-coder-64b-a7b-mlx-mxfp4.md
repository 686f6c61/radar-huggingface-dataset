# MrKingLollipop/NemoChonk-Nano-Coder-64B-A7B-MLX-MXFP4

## Resumen

NemoChonk-Nano-Coder-64B-A7B-MLX-MXFP4 es un port nativo para Apple Silicon (formato MLX) del modelo MoE `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario MrKingLollipop. Se trata de un modelo Mixture-of-Experts de aproximadamente 64,3B parametros totales y 6,7B activos por token, con una ventana de contexto de 1M tokens, orientado a generacion de codigo y flujos agenticos.

El port esta optimizado para hardware Apple: los expertos enrutados se conservan en MXFP4 (E2M1 con escalas E8M0 de bloque 32) de forma bit-identica, el tronco compartido se cuantiza a 4 bits y se recortan los expertos inactivos para codigo (336 de 512 por capa, manteniendo los 512 del drafter MTP). El checkpoint ocupa 33,6 GiB y se distribuye como un unico repositorio de 48,7 GB en safetensors para MLX.

Es relevante porque combina un contexto de 1M tokens con un cache KV muy reducido (atencion lineal GDP en mas del 75% de las capas y `SparseMQA` con `n_kv_heads=1`) y decodificacion especulativa MTP de profundidad 3, lo que permite ejecutar modelos de decenas de miles de millones de parametros en Macs de 64 GB o 128 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida: `Gated DeltaProduct` (atencion lineal, 3-Householder), `SparseMQA` NoPE con indexador `DSA` top-2048, `WideResidual` de 3 flujos, `MistralLatentMoE` de 336 expertos top-10 y cabeza MTP de profundidad 3 |
| Parametros totales | ~64,3B (segun la model card; recuento del Hub sin verificar) |
| Parametros activos | ~6,7B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (E2M1, escalas E8M0 de bloque 32) en expertos enrutados; 4 bits con `group_size=64` en el tronco compartido; routers, gates de `WideResidual`, estado recurrente GDP, normas e indexador DSA en FP32/BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (categoria "other") |
| Formato de pesos | safetensors (MLX), tamano de checkpoint 33,6 GiB; repo de 48,7 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo `MistralLatentMoE` con 336 expertos enrutados por capa y top-10 activos, sobre una arquitectura hibrida de atencion: mas del 75% de las capas usan `Gated DeltaProduct` (atencion lineal con estado recurrente O(1), implementada con 3 transformaciones de Householder), mientras que las capas restantes emplean `SparseMQA` sin codificacion posicional (NoPE) con `n_kv_heads=1`, `head_dim=256` y un indexador `DSA` de seleccion top-2048. Ademas incorpora `WideResidual` de 3 flujos y una cabeza de decodificacion especulativa MTP de profundidad 3 con 512 expertos enrutados en `mtp.layers.0`.

Este port concreto no ha sido reentrenado: es una conversion y optimizacion para MLX del checkpoint de Mistral. El autor aplico un perfilado de router sobre trayectorias de codigo en TypeScript, Python, Swift y Rust para recortar expertos inactivos (336 de 512 por capa, reteniendo mas del 96,4% de la masa de enrutamiento de codigo por capa, sin solapamiento con benchmarks), conservando los 512 expertos del drafter MTP. Los expertos MXFP4 se preservan bit a bit en `QuantizedSwitchLinear` de Metal (`mode="mxfp4"`, `group_size=32`, `bits=4`), y el tronco compartido BF16 se cuantiza a 4 bits. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y codigo en TypeScript, Python, Swift y Rust (segun el perfilado de enrutamiento del autor).
- Razonamiento con niveles configurables mediante `reasoning_effort` (`"low"`, `"high"`, `"max"`).
- Flujos agenticos y multi-paso (etiquetado `agentic` en el modelo).
- Contexto largo de hasta 1M tokens con cache KV reducido (~0,25 GiB para 106.000 tokens).
- Decodificacion especulativa integrada (cabeza MTP de profundidad 3).
- Inferencia nativa en Apple Silicon mediante MLX, con opcion de offload de expertos a NVMe mediante `SlotCache`.
- Soporte de tool calling: no disponible (no se menciona en la informacion proporcionada).
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Asistente de programacion en local para Mac: el modelo puede generar codigo en Rust, Python, TypeScript y Swift directamente en memoria unificada de un Mac de 64 GB o 128 GB, sin depender de la nube, gracias a los 33,6 GiB de checkpoint y a la cuantizacion MXFP4.
- Refactorizacion y analisis de repositorios completos: con 1M tokens de contexto y solo ~0,25 GiB de cache KV para 106.000 tokens, es viable cargar un repositorio entero y hacer preguntas de arquitectura o buscar dependencias entre modulos.
- Agentes de codigo multi-paso: la etiqueta `agentic` y el modo de razonamiento configurable permiten encadenar planificacion, edicion y verificacion en pipelines automatizados.
- Generacion de pruebas unitarias y documentacion tecnica: el modelo puede recibir un modulo completo en el prompt y producir tests o documentacion coherente con el contexto del proyecto.
- Autocompletado de bajo coste en entornos de desarrollo: con 6,7B parametros activos por token, la latencia es baja incluso sin GPU dedicada, lo que permite integrarlo en editores o servidores locales.
- Evaluacion de codigo en entornos aislados: al ejecutarse 100% en local con MLX, se pueden procesar bases de codigo propietarias sin enviar datos a servicios externos.
- Prototipado de investigacion sobre MoE y atencion lineal: el runner incluido (`nemochonk_mlx_runner.py`) permite experimentar con offload de expertos, decodificacion especulativa y perfilado de enrutamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son de inferencia: en un M5 Max de 128 GB, el modelo Nano 95B alcanza ~72-81 tok/s en contexto corto y ~70,5 tok/s con 106.000 tokens de contexto usando MTP de profundidad 3.

## Requisitos de hardware

- VRAM/memoria unificada: 33,6 GiB de checkpoint; el autor recomienda Macs de 48 GB o 64 GB en adelante para cargar el modelo completo en memoria unificada. Con el offloader NVMe `SlotCache` incluido, el modelo base de 95B puede ejecutarse en ~47-75 GiB de memoria unificada en Macs de 64 GB o 128 GB sin swap.
- GPU recomendadas: Apple Silicon (M-series) con Metal; no hay soporte documentado para GPU NVIDIA o AMD en esta release.
- GPU de consumo: si, en Macs con 48 GB o 64 GB de memoria unificada (M-series Pro/Max/Ultra).
- Opciones de despliegue: MLX (`mlx-lm`) con el runner incluido `nemochonk_mlx_runner.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~72-81 tok/s en contexto corto y ~70,5 tok/s a 106.000 tokens en M5 Max de 128 GB con MTP de profundidad 3.
- Cache KV: ~0,25 GiB para 106.000 tokens de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-Coder-64B-A7B-MLX-MXFP4 | ~64,3B totales / 6,7B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | Hugging Face (MLX) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | no disponible | 1M tokens | no disponible | Hugging Face |
| Alternativas comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el modelo base del que deriva: el port MLX reduce el numero de expertos enrutados de 512 a 336 por capa (manteniendo 512 en el drafter MTP) y cuantiza a MXFP4, lo que reduce el checkpoint a 33,6 GiB. No se dispone de datos de benchmarks que permitan comparar rendimiento con otros modelos.

## Limitaciones y advertencias

- El recorte de expertos a 336/512 esta perfilado exclusivamente para codigo en TypeScript, Python, Swift y Rust; el rendimiento en otras tareas o lenguajes (por ejemplo, matematicas, prosa o idiomas distintos del ingles) puede degradarse respecto al modelo base.
- Los idiomas soportados no estan documentados; no hay garantia de calidad multilingue.
- Licencia `mistral-5-ecosystem-open-weight-license` con condiciones especificas en `LICENSE.md`; es necesario revisar el texto completo antes de uso comercial.
- El recuento de parametros del Hub esta sin verificar y el tamano del repo (48,7 GB) no coincide con el checkpoint declarado (33,6 GiB); conviene verificar el contenido antes de desplegar.
- No hay benchmarks publicados, por lo que no se puede validar el rendimiento frente a alternativas.
- El modelo esta orientado exclusivamente a Apple Silicon (MLX); no es portable directamente a entornos NVIDIA sin reconversion.
- Riesgo de alucinacion: no disponible (no se documenta).
- Sesgos conocidos: no disponibles.
- El runner de offload NVMe requiere almacenamiento rapido y puede introducir latencia adicional segun la tasa de aciertos de la cache de expertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrKingLollipop/NemoChonk-Nano-Coder-64B-A7B-MLX-MXFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: `LICENSE.md` en el repositorio del modelo
- Runner incluido: `nemochonk_mlx_runner.py` en el repositorio del modelo
