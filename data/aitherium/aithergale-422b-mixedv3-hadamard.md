# Aitherium/AitherGale-422B-MixedV3-Hadamard

## Resumen

AitherGale-422B-MixedV3-Hadamard es una compresion cuantizada del modelo Mistral 5 Flash (`mistralai/NemoChonk-Flash-422B-A24B-Preview`), publicada por Aitherium dentro de su familia de modelos Aither. Se trata de un transformer MoE de 422,1B parametros totales con 24,1B parametros activos, 512 expertos enrutados por bloque, 1M de tokens de contexto y vision nativa. El peso distribuido ocupa 123,955 GiB repartidos en 11 shards GGUF.

Su relevancia es tecnica: el autor sustituye los expertos ternarios (`PTQ1_0`) por una mezcla de precisión variable basada en Walsh-Hadamard `H_128` y un formato propio de empaquetado denominado `LB2_BIN` v3, con el objetivo de reducir la perdida de calidad respecto al modelo base a cambio de un ligero aumento de tamano. El repositorio se presenta explicitamente como una preview de investigacion: los pesos estan verificados por SHA-256, pero la inferencia en vivo y las mediciones KLD quedan pendientes de integrar la arquitectura `nemochonk` en el runtime `awzeal-core`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision nativa (base `NemoChonk` / Mistral 5 Flash), 37 bloques, 512 expertos enrutados |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | Mezcla de precision en expertos: `PTQ2_0` (30.090 slices), `PTQ2_A32` (7.401 slices) y `MXFP4` sin perdida (397 expertos calientes) con Walsh-Hadamard `H_128`; tronco protegido en `Q8_0` (proyecciones 2D de atencion/GDP/shared/latent), `Q6_K` (`token_embd`/`output`) y `F32` (normas, routers, Hyper-Connections y parametros SSM) |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`other`) |
| Formato de pesos | GGUF en 11 shards (123,955 GiB, 133.095.991.968 bytes); proyector vision `AitherGale-422B-mmproj-Q8_0.gguf` (1,729 GiB) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/NemoChonk-Flash-422B-A24B-Preview`, un MoE de 422,1B totales y 24,1B activos por token con 512 expertos enrutados repartidos en 37 bloques. El tronco incluye proyecciones de atencion, GDP, compartidas y latentes, embeddings, routers, un modulo de Hyper-Connections (`hc_*`) y un componente SSM cuyos parametros quedan en precision no cuantizada (`F32` o `Q8_0`).

No se ha reentrenado el modelo: es una cuantizacion post-entrenamiento (`mixed_v3_hadamard`) ejecutada con `AitherOS/lib/training/deepseek_v4_quantizer.py` sobre el GGUF de `ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF`. La innovacion principal es la asi llamada transformacion Walsh-Hadamard `H_128` aplicada a los pesos de los expertos combinada con el formato `TYPE_LB2_BIN` (tipo 150, `flags=13`), que asigna bits por experto segun una distribucion Zipf global. El resultado son 74 tensores enrutados por 512 expertos, es decir, 37.888 slices: 30.090 en `PTQ2_0`, 7.401 en `PTQ2_A32` y 397 expertos calientes en `MXFP4` sin perdida. El proceso completo tardo 4.417,12 s en `cuda`. No hay informacion disponible sobre datos de entrenamiento, RLHF o DPO, ya que el autor solo documenta el proceso de compresion.

## Capacidades

- Generacion de texto y razonamiento de largo alcance gracias a la ventana de 1M de tokens, segun especificaciones del modelo base.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`) mediante el proyector `AitherGale-422B-mmproj-Q8_0.gguf` en `Q8_0`.
- Capacidad MoE con 24,1B parametros activos, pensada para carga computacional inferior a un denso equivalente de 422B.
- No hay informacion disponible en la fuente sobre tool calling, function calling, agentes, codigo o matematicas verificadas para esta variante concreta. El banner del autor menciona un modelo hermano con `5/5` herramientas, pero no documenta esas capacidades para AitherGale.
- Idiomas soportados: no disponible.

## Casos de uso

- Evaluacion de metodos de cuantizacion post-entrenamiento: el repositorio es util como objeto de estudio para comparar `MixedV3-Hadamard` (precisión mixta con Hadamard) frente a la variante ternaria `AitherGale-422B-PTQ1_0` sobre el mismo modelo base.
- Inferencia local en estaciones de trabajo con memoria unificada de 192 GB: el tamano de 123,955 GiB permite cargar el modelo completo en un solo nodo de Apple Silicon de gama alta o en Workstation ARM de memoria unificada grande.
- Despliegue en 2x H100 de 80 GB con paralelismo por capas (`PP`): la cuantizacion evita necesidad de 8+ GPUs que requeriria el modelo base en BF16.
- Analisis multimodal de documentos extensos: el modelo combina vision nativa con 1M de contexto, adecuado para leer lotes de paginas escaneadas y mantener el hilo de la conversacion sin troceado.
- Reproducibilidad de artefactos: los 11 shards tienen SHA-256 verificado y se puede comprobar la integridad mediante `cat ... > ...gguf && sha256sum -c SHA256SUMS.txt`, util en pipelines de auditoria de modelos.
- Investigacion de arquitecturas `nemochonk`: el repo esta pensado como banco de pruebas para integrar el grafo de la arquitectura en `llama.cpp` (`ggml-org/llama.cpp#35028`) y validar formatos `LB2_BIN`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que las mediciones de KLD y de tokens por segundo (`batch=1`) estan pendientes de integrar la arquitectura `nemochonk` en el runtime `awzeal-core`. Como referencia no oficial del propio autor, menciona `0,0884` de KLD y `88,28%` de Top-1 para su modelo hermano `AitherApex-552B-1214-MixedV3-Hadamard`, pero esos valores no corresponden a este repositorio.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero pesa 123,955 GiB; a ello debe anadirse el proyector de vision (1,729 GiB) y los buffers de KV cache para el contexto, que para 1M de tokens supone una demanda adicional considerable no documentada.
- GPU objetivo declaradas por el autor: 2x H100 de 80 GB, estaciones con memoria unificada de 192 GB y configuraciones Blackwell PP en 2 nodos (entre 192 y 256 GB de memoria en conjunto).
- No cabe en GPUs de consumo individuales: incluso 4x RTX 4090 (24 GB cada una) no alcanzarian. Si podria caber en principios en una RTX 5090/4090 solo si la cuantizacion reduce el peso por debajo de 24 GB, algo que no ocurre con esta variante.
- Runtime: no es compatible con `llama.cpp` estandar ni con `ocak`. Requiere el cherry-pick de `ggml-org/llama.cpp#35028` (grafo `nemochonk`) junto con el runtime propietario `awzeal-core` con soporte de `PTQ1_0`/`LB2_BIN`.
- Latencia y throughput: no disponibles. El autor no publica resultados de decode en este repositorio; en su modelo hermano reporta `27,3-28,7 tok/s` en 2x H100 y `49,8 tok/s` en Graviton 5 para la variante `PTQ1_0-Full384`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado del runtime |
|---|---|---|---|---|---|
| AitherGale-422B-MixedV3-Hadamard | 422,1B / 24,1B activos | 1M | `MixV3-Hadamard` + `LB2_BIN` | Mistral 5 Ecosystem | Preview, sin runtime stock |
| AitherGale-422B-PTQ1_0 | 422,1B / 24,1B activos | 1M | Ternaria `PTQ1_0` | Mistral 5 Ecosystem | Superado segun el autor |
| `AitherApex-552B-1214-MixedV3-Hadamard` | 552B | no disponible | `MixedV3-Hadamard` | Propia de Aither | Verificado en vivo (KLD 0,0884) |
| `ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF` | 422,1B / 24,1B activos | 1M | IQ2_M (157,71 GB) | Mistral 5 Ecosystem | GGUF base del que deriva este modelo |

No hay comparacion disponible frente a modelos cerrados de misma categoria porque la ficha solo dispone de los datos del repositorio y la documentacion de la familia Aither.

## Limitaciones y advertencias

- Estado experimental: el propio autor lo etiqueta como "Preview / Research Only". No hay mediciones de KLD ni de throughput en vivo, y el modelo no funciona con `llama.cpp` estandar.
- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License permite uso local y embebido, pero cualquier servicio de Model-as-a-Service autonomo requiere licencia comercial de Mistral.
- La cuantizacion introduce perdida respecto al base: aunque sustituye las ternarias `PTQ1_0` por mezcla de dos y cuatro bits, sigue siendo una compresion post-entrenamiento y no se ha publicado evaluacion de su fidelidad.
- Riesgo de alucinacion: sin benchmarks publicados ni evaluaciones multilingues, no se puede calibrar el riesgo en tareas sensibles.
- Idiomas: no disponible, lo que impide asumir un rendimiento fiable multilingue.
- Dependencia de codebase propietario: la integracion requiere modificar `awzeal-core` y un fork de `llama.cpp`, lo que reduce la portabilidad en produccion.
- Consumo de memoria: cerca de 124 GiB solo para los pesos, mas KV cache de hasta 1M de tokens; el coste operativo es considerable.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherGale-422B-MixedV3-Hadamard
- Modelo base (preview): https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- GGUF fuente: https://huggingface.co/ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Variante previa: https://huggingface.co/Aitherium/AitherGale-422B-PTQ1_0
- Modelo hermano frontier: https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedV3-Hadamard
- Runtime awzeal-core: https://github.com/Aitherium/awzeal-core
- PR de referencia en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35028
- Proyector de vision: https://huggingface.co/Aitherium/Aitherium (buscar `AitherGale-422B-mmproj-Q8_0.gguf`)
- Forja de modelos: https://app.aitherium.com/forge/models
- Blog del autor: https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
