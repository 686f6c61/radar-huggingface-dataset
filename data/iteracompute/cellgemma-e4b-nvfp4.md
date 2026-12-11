# IteraCompute/cellgemma-e4b-NVFP4

## Resumen

CellGemma-E4B en su variante NVFP4 es una cuantizacion de precision mixta del modelo `google/cellgemma-e4b` de Google DeepMind, publicada por IteraCompute. El modelo base es un Gemma 4 E4B especializado en biologia de celula unica y transcriptomica, disenado para predecir genes diferencialmente expresados (sobreexpresados `+GENE` o reprimidos `-GENE`) ante perturbaciones CRISPR, farmacos de molecula pequena, citocinas y perturbaciones clinicas. Esta version reduce el checkpoint de 14,40 GiB (BF16) a 9,19 GiB mediante cuantizacion NVFP4 W4A16 sobre las 258 matrices lineales activas del transformer, manteniendo intactos en BF16 los embeddings de genes y los decodificadores de expresion.

La relevancia de esta build radica en que hace viable el despliegue del modelo en GPUs de consumo de 12-16 GB con arquitectura NVIDIA Blackwell (RTX 50-series) y en servidores de laboratorio, ampliando la concurrencia de batch en la cache KV. La cuantizacion preserva el vocabulario de 282.240 simbolos de genes y la tabla de embeddings por capa, lo que mantiene la calibracion exacta de logits para simbolos de genes de token unico.

El modelo tiene 7.730.531.370 parametros totales, arquitectura Gemma 4 con atencion por capas compartida en KV (18 capas), y esta pensado exclusivamente para generacion de texto en ingles. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors compatible con vLLM a traves de `compressed-tensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 E4B (42 capas, atencion KV compartida en 18 capas) |
| Parametros totales | 7.730.531.370 |
| Parametros activos | no disponible (no es MoE; 3,81B parametros en matmuls lineales activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1 4-bit, group_size=16, escalas FP8-E4M3, escalas globales FP32 compartidas); embeddings y decodificadores en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vLLM |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 E4B de 42 capas con atencion KV compartida en 18 capas, disenado especificamente para tareas de transcriptomica. Incorpora una tabla de embeddings por capa (`embed_tokens_per_layer`) de 282.240 x 10.752 entradas que codifica el vocabulario de simbolos de genes, junto con gates `per_layer_*`. La cabeza de salida (`lm_head`) esta atada a `model.embed_tokens` (282.240 x 2.560), lo que permite que cada simbolo de gen humano codificante de proteina se represente como un token unico con calibracion exacta de logits.

La cuantizacion NVFP4 de IteraCompute aplica precision mixta: las 258 matrices lineales del transformer (3,81B parametros activos, 7,11 GiB en BF16) se comprimen a 2,04 GiB en NVFP4, una reduccion del 71,3%. Se usa `group_size=16` con escalas de bloque FP8-E4M3 y escalas globales FP32 compartidas entre proyecciones co-fusionadas `(gate_proj, up_proj)` y `(q_proj, k_proj, v_proj)`, alineadas con el esquema de fusion de vLLM. Los tensores criticos para la fidelidad biologica (embeddings de genes, tabla PLE, gates y los 13 submodelos `ExpressionDecoder` de la etapa 2) se mantienen byte a byte en BF16, sumando 7,15 GiB protegidos. El SQNR medio de las lineales cuantizadas es de 20,465 dB (RMSE aproximado del 9,48%). No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Prediccion de genes diferencialmente expresados con salida rankeada en formato `+GENE` / `-GENE` ante perturbaciones CRISPR, farmacos de molecula pequena, citocinas y clinicas.
- Generacion de texto en ingles orientada a dominio biologico y transcriptomico.
- Razonamiento sobre expresion genica y log-fold change (LFC) continuo mediante los 13 submodelos `ExpressionDecoder` incluidos.
- Codificacion de vocabulario completo de 282.240 simbolos de genes humanos codificantes de proteina como tokens unicos.
- Integracion con vLLM mediante `Gemma4ForCausalLM` para inferencia de alto rendimiento.
- Compatibilidad drop-in con pipelines downstream de `google/cellgemma-e4b` (incluye `controls_sample.json` y `kg_sentences.json`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Cribado de perturbaciones CRISPR a gran escala: el modelo predice que genes se sobreexpresan o reprimen ante un knockdown, y la reduccion del 71,3% en pesos lineales activos permite aumentar el tamano de batch en la cache KV para procesar cientos de perturbaciones por pasada en una sola GPU Blackwell.
- Descubrimiento de farmacos y reposicionamiento: dado un compuesto de molecula pequena, el modelo genera el perfil de genes diferencialmente expresados, util para priorizar candidatos antes de validacion experimental en laboratorio.
- Analisis de respuestas a citocinas en inmunologia: permite simular el efecto transcripcional de citocinas sobre poblaciones celulares y generar hipotesis de mecanismo de accion.
- Despliegue en laboratorio con hardware de consumo: al caber en 12-16 GB de VRAM en RTX 50-series, un grupo de investigacion puede ejecutar el modelo localmente sin acceso a clusters, usando vLLM como servidor de inferencia.
- Integracion en pipelines de analisis de celula unica: los 13 `ExpressionDecoder` incluidos permiten sustituir directamente el modelo BF16 en flujos existentes que calculan log-fold change continuo.
- Generacion de hipotesis en estudios clinicos: el modelo puede predecir firmas de expresion asociadas a perturbaciones clinicas y servir como generador de hipotesis previo a experimentos de validacion.
- Servicio de inferencia de alto throughput: con vLLM y NVFP4, el modelo puede atender multiples peticiones concurrentes en un servidor B200 o RTX 5090 para equipos que necesiten screening masivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento publicados son metricas de fidelidad de cuantizacion:

| Metrica | BF16 (base) | NVFP4 (esta build) | MXFP4 (alternativa) |
|---|---|---|---|
| Tamano total del checkpoint | 14,40 GiB | 9,19 GiB (-36,2%) | 9,08 GiB (-37,0%) |
| Pesos lineales activos | 7,11 GiB | 2,04 GiB (-71,3%) | 1,93 GiB |
| SQNR medio de lineales | referencia | 20,465 dB (RMSE ~9,48%) | 18,931 dB (RMSE ~11,31%) |

## Requisitos de hardware

- VRAM estimada para inferencia: 12-16 GB para el checkpoint completo en NVFP4, segun el autor; el checkpoint pesa 9,19 GiB y los tensores BF16 protegidos suman 7,15 GiB.
- GPU recomendadas: NVIDIA Blackwell (RTX 50-series, B200) por el soporte nativo de NVFP4; el autor indica RTX 5090 como objetivo explicito.
- Cabe en GPU de consumo: si, en RTX 50-series con 12-16 GB o mas de VRAM.
- Opciones de despliegue: vLLM (libreria declarada, con `Gemma4ForCausalLM` y `compressed-tensors`); otras opciones como llama.cpp, Ollama o TGI no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles; el autor solo indica que la reduccion de pesos activos amplia la concurrencia de batch en la cache KV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| `IteraCompute/cellgemma-e4b-NVFP4` (este) | 7,73B | no disponible | NVFP4 W4A16, 9,19 GiB | Apache 2.0 | Blackwell (RTX 50-series, B200) |
| `IteraCompute/cellgemma-e4b-MXFP4` | 7,73B | no disponible | MXFP4, 9,08 GiB, SQNR 18,931 dB | Apache 2.0 | RTX 30/40, Hopper Marlin, Blackwell, AMD ROCm |
| `google/cellgemma-e4b` (BF16) | 7,73B | no disponible | BF16, 14,40 GiB | Apache 2.0 | GPU de 24 GB o mas |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (prediccion de perturbaciones transcriptomicas) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado unicamente en ingles; no se garantiza comportamiento en otros idiomas.
- La cuantizacion NVFP4 introduce un error medio de reconstruccion de aproximadamente 9,48% (RMSE) en las lineales activas; aunque los embeddings y decodificadores se preservan en BF16, la fidelidad de las predicciones puede diferir del modelo BF16 original.
- Requiere hardware NVIDIA Blackwell para aprovechar NVFP4; en GPUs sin soporte nativo el rendimiento puede degradarse o no ser compatible. Para RTX 30/40, Hopper o AMD ROCm, el autor recomienda la variante MXFP4.
- Riesgo de alucinacion en la generacion de simbolos de genes no presentes en el vocabulario o en contextos fuera de la distribucion de entrenamiento; no se han publicado evaluaciones de calibracion en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base `google/cellgemma-e4b` y citar adecuadamente.
- El modelo es una herramienta de generacion de hipotesis; las predicciones de expresion genica no deben usarse como sustituto de validacion experimental.
- Solo 62 descargas y 0 likes en el momento de la consulta; ecosistema de validacion externa limitado.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/IteraCompute/cellgemma-e4b-NVFP4
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Variante MXFP4: https://huggingface.co/IteraCompute/cellgemma-e4b-MXFP4
- Repositorio de la toolkit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Coleccion de modelos FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio del autor: https://iteracompute.com/
- Commit upstream fijado: `google/cellgemma-e4b@6212145e0131d3744171739ea5232afc6aaa7c76`
