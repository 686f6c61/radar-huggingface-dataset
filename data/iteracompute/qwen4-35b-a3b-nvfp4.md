# IteraCompute/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion de precision mixta del modelo multimodal Qwen4-35B-A3B de Alibaba, publicada por IteraCompute. El objetivo es claro: hacer que un modelo de 56.800 millones de parametros totales con ventana de contexto de 1M tokens quepa en una unica GPU de consumo de 32 GB, en concreto una RTX 5090. Para ello combina cuantizacion NVFP4 (W4A16) en las matrices de expertos enrutados con capas sensibles mantenidas en BF16 nativo y una tabla de embeddings PLE en FP8.

El checkpoint reduce los pesos residentes en GPU de 67,69 GiB (BF16) a 24,58 GiB, un 63,7% menos, y un 33,5% menos que la version oficial FP8. La tabla PLE de 20.000 millones de parametros se descarga a RAM de host o SSD mediante offload de vLLM, de modo que no consume VRAM. La arquitectura del modelo base combina capas de atencion lineal Gated DeltaNet con atencion dispersa QSA, mezcla de expertos y un encoder de vision, lo que lo situa en la categoria de modelos multimodales eficientes.

La relevancia actual reside en que permite desplegar en hardware de gama alta de consumo un modelo que de otro modo requeria 96 GB de VRAM o multiples GPU. La licencia Apache 2.0 y la publicacion de los scripts de cuantizacion facilitan la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Gated DeltaNet (atencion lineal) + QSA (atencion dispersa), encoder de vision y cabezas MTP/NextN |
| Parametros totales | 56.800 millones (40.717.134.483 segun safetensors del checkpoint cuantizado; el autor desglosa 35B backbone MoE + 20B tabla PLE + 2B MTP + vision) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | NVFP4 E2M1 con group_size=16 y escalas de bloque FP8-E4M3 en expertos enrutados (W4A16); FP8-E4M3 en tabla PLE; BF16 en atencion, vision, routers, shared experts, embeddings, lm_head y MTP |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, nvfp4-pack-quantized), cargable con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida poco convencional: 30 capas de atencion lineal Gated DeltaNet, 10 capas de atencion dispersa QSA (incluido un indexador), 40 capas MoE con 256 expertos enrutados cada una, hyper-conexiones de 4 flujos, expertos compartidos y un encoder de vision de 27 bloques. Incorpora ademas 31 tensores de decodificacion especulativa MTP/NextN y una tabla Per-Layer N-gram Embedding (PLE) de 20.000 millones de parametros que actua como memoria de lookup n-grama por capa, descargable a RAM o SSD.

Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo. IteraCompute parte del commit fijado `849378c8db0d4537b7c6731738147378729d8920` de Qwen/Qwen4-35B-A3B y aplica cuantizacion post-entrenamiento: las 30.720 matrices de expertos enrutados (40 capas x 256 expertos x 3 proyecciones) se comprimen a NVFP4 con escalas FP8-E4M3 por bloque y escalas globales FP32 por experto, compartidas entre `gate_proj` y `up_proj` para los kernels fusionados de vLLM. El SQNR medio de reconstruccion de pesos medido es de 20,479 dB (RMSE relativo aproximado del 9,46%), 1,58 dB superior a la variante MXFP4 del mismo autor. La tabla PLE se cuantiza a FP8 con una escala escalar identica a la del checkpoint oficial FP8. No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal: pipeline image-text-to-text, con encoder de vision de 27 bloques en BF16.
- Razonamiento multi-paso y modo de pensamiento del modelo base (etiquetas think), preservado por mantener las cabezas y capas criticas en BF16.
- Generacion de codigo y matematicas, segun las capacidades declaradas del modelo base Qwen4.
- Soporte multilingue: ingles, chino y otros idiomas.
- Contexto ultralargo de hasta 1M tokens gracias a la combinacion de atencion lineal Gated DeltaNet y atencion dispersa QSA, con KV cache compacta.
- Decodificacion especulativa MTP/NextN integrada (31 tensores en BF16) para acelerar la generacion.
- Memoria n-grama PLE de 20B parametros con offload a RAM/SSD, que aporta recuperacion de conocimiento factual sin coste de VRAM.
- Compatibilidad con vLLM y sus kernels fusionados de MoE; soporte de tool calling y function calling segun el modelo base (no verificado de forma independiente en esta cuantizacion).

## Casos de uso

- Despliegue en estacion de trabajo con una sola RTX 5090: servir el modelo completo en 24,58 GiB de pesos GPU mas la KV cache, con ~7,4 GiB de margen, para prototipado e investigacion sin cluster.
- Analisis de documentos largos: procesar contratos, informes o bases de codigo de hasta 1M tokens en una sola pasada, aprovechando la atencion lineal y dispersa para mantener la KV cache manejable.
- Asistente multimodal de soporte tecnico: responder consultas que combinan capturas de pantalla, diagramas o texto, gracias al encoder de vision y al contexto largo para historiales de conversacion extensos.
- Generacion de codigo en pipelines de CI/CD: integracion via API compatible con vLLM para revision de parches y generacion de tests, con decodificacion especulativa MTP para reducir latencia.
- Investigacion sobre cuantizacion: banco de pruebas reproducible (scripts y SHA256SUMS publicos) para estudiar el impacto de NVFP4 frente a MXFP4 y FP8 en modelos MoE multimodales.
- Recuperacion aumentada con memoria n-grama: usar la tabla PLE con offload a SSD para escenarios de conocimiento factual denso donde interesa evitar cargar un indice vectorial externo.
- Evaluacion comparativa de recetas de cuantizacion: medir la retencion de calidad (~98,5-99,5% segun el autor) en tareas de matematicas y codigo frente al BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas de fidelidad de cuantizacion: SQNR medio de pesos de 20,479 dB, RMSE relativo aproximado del 9,46% y una retencion estimada de calidad del 98,5-99,5% frente a BF16 en evaluaciones comunitarias de recetas equivalentes, sin cifras concretas de MMLU, GSM8K o HumanEval.

## Requisitos de hardware

- VRAM para inferencia: 24,58 GiB de pesos residentes en GPU (16,89 GiB de expertos + 7,69 GiB de atencion/vision/MTP/embeddings), mas la KV cache de Gated DeltaNet + QSA.
- RAM/almacenamiento adicional: tabla PLE de 19,07 GiB en FP8, en RAM de host o SSD mediante `--engram-config '{"disk_offload":true}'`.
- GPU minima: una RTX 5090 de 32 GB (arquitectura Blackwell, requisito para NVFP4). No cabe en GPU de 24 GB.
- Alternativas: A100 80 GB, H100 80 GB o cualquier GPU Blackwell con 32 GB o mas; la version BF16 requiere 96 GB o 2x 48/80 GB.
- Despliegue: vLLM (libreria declarada), con soporte de kernels fusionados de MoE y offload de PLE. No se indica soporte de llama.cpp, Ollama ni TGI para NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Pesos GPU | VRAM minima | Licencia |
|---|---|---|---|---|---|
| IteraCompute/Qwen4-35B-A3B-NVFP4 | 56,8B (3B activos) | 1M | 24,58 GiB | 1x 32 GB (RTX 5090) | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B (3B activos) | 1M | 67,69 GiB | 1x 96 GB o 2x 48/80 GB | Apache 2.0 |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B (3B activos) | 1M | 36,96 GiB | 1x 48/80 GB | Apache 2.0 |
| IteraCompute/Qwen4-35B-A3B-MXFP4 | 56,8B (3B activos) | 1M | 23,64 GiB | 1x 32 GB (RTX 5090 / Marlin) | Apache 2.0 |

Frente a la variante MXFP4, la NVFP4 ocupa 0,94 GiB mas pero ofrece 1,58 dB mas de fidelidad de pesos. No se dispone de datos de rendimiento comparativo en benchmarks entre estas variantes.

## Limitaciones y advertencias

- Requiere hardware Blackwell para NVFP4; no es desplegable en GPU Ampere o Ada sin conversion previa.
- El SQNR de 20,479 dB implica un RMSE relativo de pesos de aproximadamente 9,46%, con posible degradacion en tareas sensibles a precision numerica.
- La retencion de calidad del 98,5-99,5% es una estimacion del autor basada en evaluaciones comunitarias, no una medicion directa sobre este checkpoint.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Idiomas: el soporte declarado se centra en ingles y chino; el rendimiento en castellano no esta documentado.
- La tabla PLE depende de offload a RAM/SSD; un almacenamiento lento puede incrementar la latencia de forma notable.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B.
- No se documentan sesgos especificos de esta cuantizacion; aplican los del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint oficial FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante MXFP4: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-MXFP4
- Repositorio de herramientas de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
