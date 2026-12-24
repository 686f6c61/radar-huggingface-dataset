# MrKingLollipop/NemoChonk-Flash-422B-A24B-MLX-MXFP4

## Resumen

NemoChonk-Flash-422B-A24B-MLX-MXFP4 es un port nativo para Apple Silicon (formato MLX) del modelo `mistralai/NemoChonk-Flash` publicado por el usuario MrKingLollipop. Se trata de un modelo de lenguaje de gran escala con arquitectura Mixture-of-Experts: 422,1 mil millones de parametros totales y 24,1 mil millones activos, con una ventana de contexto de 1 millon de tokens. El modelo esta orientado a generacion de codigo y flujos agenticos, y esta distribuido bajo la Mistral 5 Ecosystem Open-Weight License.

La relevancia de esta version reside en la preservacion bit-a-bit de los expertos enrutados en MXFP4 (sin perdida por re-cuantizacion), combinada con un runner en un unico fichero para macOS que permite ejecutar el modelo en 47-75 GiB de memoria unificada en Macs de 64 o 128 GB mediante offload de expertos a NVMe. La ficha se centra en los datos disponibles en la model card y en la informacion del repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: MoE `MistralLatentMoE` (512 expertos, top-10) con atencion lineal `Gated DeltaProduct`, `SparseMQA` (NoPE) y `DSA` top-2048 lightning indexer |
| Parametros totales | 422,1 B (segun model card; recuento no verificado por Hugging Face) |
| Parametros activos | 24,1 B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (E2M1 + escalas E8M0, grupo 32) en expertos enrutados; tronco compartido en 4-bit MLX (grupo 64); pesos criticos (routers, gates, norm, indexer) en FP32/BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (proyecto derivado con aviso de atribucion de Mistral, 2026) |
| Formato de pesos | MLX safetensors con `QuantizedSwitchLinear` apilados; checkpoint de 215,3 GiB (repositorio 231,2 GB) |

## Arquitectura y entrenamiento

El modelo base (`mistralai/NemoChonk-Flash`) emplea una arquitectura hibrida. La mayoria de capas de atencion (mas del 75 % segun la model card) son de atencion lineal `Gated DeltaProduct` con estado recurrente constante O(1), mientras que las restantes usan `SparseMQA` (sin RoPE, con 1 cabeza KV y `head_dim=256`) y un indexer `DSA` top-2048. El bloque MoE `MistralLatentMoE` dispone de 512 expertos con activacion top-10. Ademas, el modelo incorpora una estructura `WideResidual` de 3 flujos, 3 transformaciones Householder en `Gated DeltaProduct` y una cabeza de decodificacion especulativa `MTP` de profundidad 3 integrada.

En esta version MLX, los expertos enrutados conservan su cuantizacion MXFP4 original (OCP E2M1 con escalas E8M0 por bloque de 32) en slabs `QuantizedSwitchLinear` `[512, out, in]` sobre Metal, sin re-cuantizacion adicional. El tronco compartido, originalmente en BF16, se cuantiza a 4 bits MLX (grupo 64), manteniendo routers, gates de `WideResidual`, decaimiento recurrente/beta/conv1d de `GDP`, normas e indexer `DSA` en FP32/BF16. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de proposito general.
- Generacion de codigo (el modelo se etiqueta como `coding`) y resolucion de problemas algoritmicos.
- Soporte para flujos agenticos (`agentic`), segun las etiquetas del repositorio.
- Modo de razonamiento configurable mediante el parametro `reasoning_effort` con valores `"low"`, `"high"` y `"max"`.
- Decodificacion especulativa integrada mediante la cabeza `MTP` de profundidad 3.
- Contexto muy largo (hasta 1M tokens) con KV cache reducida: 106.000 tokens ocupan aproximadamente 0,25 GiB segun la model card.
- Capacidades multilingues: no disponible (no se enumeran idiomas).
- Tool calling / function calling: no disponible (no se detalla en la model card).

## Casos de uso

- Generacion de codigo en Rust, Python y otros lenguajes: la etiqueta `coding` y los ejemplos de la model card (cache LRU thread-safe en Rust, algoritmo de Tarjan en Python) indican un uso directo en asistentes de programacion.
- Refactorizacion y revision sobre repositorios grandes: con 1M de tokens de contexto y una KV cache de ~0,25 GiB para 106K tokens, es viable cargar repositorios completos y hacer preguntas sobre ellos sin truncar.
- Agentes de multiple paso: la etiqueta `agentic` y el uso en flujos con `reasoning_effort` permiten desplegar agentes que planifican, ejecutan y corrigen.
- Ejecucion local en Mac de 64 o 128 GB: el runner incluido (`nemochonk_mlx_runner.py`) hace posible inferencia de un modelo de 422B en memoria unificada mediante offload de expertos a NVMe con `--offload-fraction`.
- Comparacion de arquitecturas y experimentos academicos: la preservacion de expertos MXFP4 sin perdida permite estudiar el efecto de la cuantizacion en modelos MoE de gran escala.
- Servicio de generacion de texto de baja latencia con contexto largo: la decodificacion especulativa MTP y el estado recurrente O(1) permiten mantener velocidades de ~70 tok/s incluso a 106K tokens (segun datos del modelo Nano 95B de la model card).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta mediciones de velocidad de inferencia del modelo hermano Nano 95B sobre M5 Max 128 GB: ~72-81 tok/s en contexto corto y ~70,5 tok/s a 106K tokens con `MTP` de profundidad 3. No se reportan metricas de calidad tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 47-75 GiB con `--offload-fraction` activado (runter incluido), o 215,3 GiB si se carga todo el checkpoint en memoria (`--offload-fraction 1.0` mantiene 100 % de expertos en RAM segun la model card).
- Hardware recomendado: Apple Silicon con 64 o 128 GB de memoria unificada (se mencionan M5 Max 128 GB como referencia); no esta pensado para GPUs NVIDIA/AMD.
- En consumer GPU: no, el formato MLX y el requisito de memoria lo restringen a Apple Silicon en esta release.
- Opciones de despliegue: `mlx-lm` (API compatible), el runner `nemochonk_mlx_runner.py` incluido, y oMLX 0.8.8 con un parche reversible (`omlx_088_patch_compact_oqh2.py`).
- Latencia y throughput: 70-81 tok/s (datos del modelo Nano 95B sobre M5 Max 128 GB con MTP depth=3); para el 422B no se dan mediciones especificas.

## Comparativa con modelos similares

No disponible. No se proporcionan datos de rendimiento ni alternativas comparables en la informacion entregada.

## Limitaciones y advertencias

- No hay datos sobre sesgos conocidos; no se documenta la composicion del dataset de entrenamiento.
- Riesgo de alucinacion intrinseco a modelos de lenguaje de gran escala; no hay evidencia especifica en la model card.
- Idiomas soportados no disponibles: no se garantiza cobertura multilingue; el castellano no aparece como idioma declarado.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License; es necesario leer `LICENSE.md` para condiciones de uso comercial y atribucion (`2026 - Mistral`).
- Requiere Apple Silicon y MLX; no es ejecutable en CUDA/servidores x86 convencionales sin re-conversion.
- El recuento de 422B parametros no esta verificado por Hugging Face.
- El tamano del repositorio (231,2 GB) requiere almacenamiento local amplio; el offload reduce la RAM pero depende de disco NVMe rapido.
- oMLX 0.8.8 necesita un parche (KeyError 'n_layers') para cargar el checkpoint en configuracion plana.

## Enlaces

- Hugging Face: https://huggingface.co/MrKingLollipop/NemoChonk-Flash-422B-A24B-MLX-MXFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash
- Licencia: `LICENSE.md` en el repositorio
- Runner: `nemochonk_mlx_runner.py` en el repositorio
- Parche oMLX: `omlx_088_patch_compact_oqh2.py` en el repositorio
