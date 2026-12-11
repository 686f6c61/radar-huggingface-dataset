# IteraCompute/cellgemma-e4b-MXFP4

## Resumen

CellGemma-E4B-MXFP4 es una cuantización de precisión mixta del modelo `google/cellgemma-e4b` de Google DeepMind, publicada por IteraCompute. Se trata de un modelo de lenguaje especializado en biología computacional, concretamente en transcriptómica de célula única y predicción de perturbaciones génicas: dado un gen o una perturbación experimental, el modelo predice cambios de expresión (log-fold change) y razona sobre símbolos génicos. Parte de la arquitectura Gemma 4 E4B, con 7.730.531.370 parámetros totales y 42 capas de transformer.

La aportación de esta variante es la compresión: cuantiza las 258 matrices lineales activas del transformer a MXFP4 (formato abierto OCP, pesos E2M1 de 4 bits con `group_size=32` y escalas E8M0 optimizadas por error cuadrático medio), reduciendo el checkpoint de 14,40 GiB a 9,08 GiB (-37,0%) y los pesos lineales activos de 7,11 GiB a 1,93 GiB (-72,9%). Preserva intactos en BF16 los embeddings de 282.240 símbolos génicos, el lookup PLE y los 13 submodelos `ExpressionDecoder` de la etapa 2, de modo que la fidelidad en la salida biológica no se ve comprometida por la cuantización.

Es relevante ahora porque permite ejecutar un modelo biológico especializado en GPUs de consumo y en hardware diverso: soporta W4A4 nativo con FlashInfer en NVIDIA Blackwell, W4A16 Marlin en Ampere, Ada y Hopper (RTX 3090, RTX 4090, A100, L40S, H100) y ROCm en AMD Instinct. Con licencia Apache 2.0 y un SQNR medio de 18,931 dB, se posiciona como una alternativa práctica para cribado de perturbaciones a gran escala sin clústeres de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 E4B (42 capas, con Per-Layer Embeddings) |
| Parametros totales | 7.730.531.370 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configurado en el ejemplo de servicio vLLM; el máximo nativo del modelo base no se detalla) |
| Tipos de cuantizacion | MXFP4 W4A16 (Marlin) y W4A4 FP4 (FlashInfer); pesos E2M1 de 4 bits, `group_size=32`, escalas E8M0; embeddings, PLE y decoders en BF16 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (librería vLLM) |

## Arquitectura y entrenamiento

El modelo base es un transformer Gemma 4 E4B de 42 capas con 7.730 millones de parámetros. Incluye un vocabulario de 282.240 símbolos génicos en `model.embed_tokens` (con `lm_head` atado) y un mecanismo de Per-Layer Embeddings (PLE) mediante `model.embed_tokens_per_layer` y proyecciones `per_layer_*`. Sobre esta base, CellGemma añade 13 submodelos `ExpressionDecoder` de etapa 2 preentrenados, uno por dominio experimental (`tahoe`, `l1000`, `emeraldbay`, `sciplex`, `vcc`, `norman`, `parse`, `dong`, `tisch`, `hepg2`, `jurkat`, `k562`, `rpe1`), que producen predicciones continuas de log-fold change. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación de esta variante es puramente de cuantización. Cada bloque de 32 elementos evalúa tres candidatos de exponente E8M0 y selecciona el que minimiza el error cuadrático de reconstrucción de pesos, lo que arroja un SQNR medio de 18,931 dB (RMSE aproximado del 11,31%) en las matrices lineales. Se protegen en precisión nativa los 7,15 GiB correspondientes a embeddings génicos, PLE y decoders, de forma que los logits de símbolos génicos (`+GENE` / `-GENE`) y la inferencia de LFC se mantienen sin pérdida. El artefacto está anclado al commit `google/cellgemma-e4b@6212145e0131d3744171739ea5232afc6aaa7c76` y verificado mediante preflight estructural y `SHA256SUMS`.

## Capacidades

- Generación de texto y razonamiento especializado en biología molecular y transcriptómica.
- Predicción de perturbaciones génicas con salida continua de log-fold change mediante los 13 decoders de etapa 2.
- Manejo de un vocabulario de 282.240 símbolos génicos con logits exactos preservados en BF16.
- Razonamiento sobre relaciones gen-gen y contexto experimental (archivos `kg_sentences.json` y `controls_sample.json` incluidos).
- Inferencia de expresión génica por dominio experimental (líneas celulares y tratamientos específicos por decoder).
- Soporte de serving de alto rendimiento con vLLM, incluyendo prefix caching.
- Capacidades multilingües: limitadas al inglés.
- Tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Cribado de perturbaciones a gran escala: el modelo permite evaluar miles de perturbaciones génicas simuladas en paralelo, y la reducción a 9,08 GiB junto con el soporte Marlin en RTX 3090/4090 y A100 permite distribuir el cribado en varias GPUs de consumo en lugar de un clúster dedicado.
- Predicción de log-fold change en experimentos de CRISPR: usando el decoder correspondiente al dominio (`norman`, `sciplex`, etc.), se puede estimar el efecto transcripcional de un gen knockout antes de ejecutar el experimento húmedo, priorizando candidatos.
- Análisis de datos de célula única (scRNA-seq): el vocabulario de 282.240 símbolos génicos y los embeddings BF16 intactos permiten consultar expresión diferencial por gen con fidelidad de logits completa.
- Priorización de dianas terapéuticas: combinando el razonamiento del modelo con los grafos de conocimiento incluidos (`kg_sentences.json`), se pueden generar hipótesis sobre relaciones gen-enfermedad y validarlas contra predicciones de expresión.
- Despliegue en estaciones de trabajo con GPU de consumo: con W4A16 Marlin en una RTX 4090 o RTX 3090, el checkpoint de 9,08 GiB deja margen de VRAM para KV cache con contexto de 16.384 tokens, lo que hace viable la inferencia local en laboratorios sin acceso a H100.
- Servicio de API interna con vLLM: el ejemplo oficial de `vllm serve` con `--enable-prefix-caching` permite montar un endpoint de predicción biológica para equipos de investigación, reutilizando prefijos de prompts experimentales repetidos.
- Reproducibilidad y auditoría: los `SHA256SUMS` y el commit fijado del modelo base permiten integrar el modelo en pipelines de validación regulada donde se exige trazabilidad del artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento publicados son métricas de fidelidad de cuantización:

| Metrica | BF16 (base) | NVFP4 (IteraCompute) | MXFP4 (este repo) |
|---|---:|---:|---:|
| Tamano del checkpoint | 14,40 GiB | 9,19 GiB | 9,08 GiB |
| Reduccion vs BF16 | referencia | -36,2% | -37,0% |
| Pesos lineales activos | 7,11 GiB | 2,04 GiB | 1,93 GiB |
| SQNR medio lineal | referencia | 20,465 dB (RMSE ≈ 9,48%) | 18,931 dB (RMSE ≈ 11,31%) |
| Ecosistemas GPU | 24 GB+ | Blackwell | Blackwell W4A4, RTX 30/40 y Hopper Marlin, AMD ROCm |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 9,08 GiB; con KV cache y overhead de vLLM para contexto de 16.384 tokens, se recomienda un mínimo de 12-16 GB de VRAM.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, B200) para W4A4 nativo con FlashInfer; RTX 3090, RTX 4090, A100, L40S y H100 mediante W4A16 Marlin; AMD Instinct con ROCm.
- GPU de consumo: sí, cabe en RTX 3090, RTX 4090 y RTX 5090; en GPUs de 8 GB no es viable por el tamaño del checkpoint.
- Opciones de despliegue: vLLM es la librería oficial del repo (`vllm serve` con `--max-model-len 16384` y `--enable-prefix-caching`); llama.cpp, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponible; no se publican cifras de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| IteraCompute/cellgemma-e4b-MXFP4 | 7,73B | 16.384 (config. vLLM) | MXFP4 + BF16 parcial | Apache 2.0 | Blackwell, RTX 30/40, Hopper, ROCm |
| IteraCompute/cellgemma-e4b-NVFP4 | 7,73B | 16.384 (config. vLLM) | NVFP4 + BF16 parcial | Apache 2.0 | Solo Blackwell |
| google/cellgemma-e4b | 7,73B | no disponible | BF16 | Apache 2.0 | 24 GB+ VRAM |

La comparativa se limita a las variantes del mismo modelo base porque no se dispone de información sobre otros modelos biológicos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Pérdida de fidelidad en pesos lineales: SQNR de 18,931 dB implica un RMSE aproximado del 11,31% en las matrices cuantizadas, inferior a la variante NVFP4 (20,465 dB); para aplicaciones que exijan máxima precisión numérica, la versión BF16 o NVFP4 es preferible.
- Idioma: el modelo solo declara soporte de inglés, lo que limita su uso en entornos en castellano sin traducción intermedia.
- Riesgo de alucinación: como modelo generativo, puede producir asociaciones gen-gen o predicciones de expresión plausibles pero incorrectas; las salidas deben validarse experimentalmente.
- Sesgos: no se documentan sesgos específicos en la información disponible; los sesgos del corpus biológico de entrenamiento del modelo base no se detallan.
- Limitaciones de dominio: los 13 decoders cubren dominios experimentales concretos; las predicciones fuera de esos contextos (líneas celulares o tratamientos no representados) pueden degradarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base `google/cellgemma-e4b`, que conviene revisar.
- Dependencia de hardware: el W4A4 nativo requiere Blackwell; en otras GPUs se usa Marlin W4A16, con posible variación de rendimiento no cuantificada.
- Producción: no hay benchmarks de tareas publicados, por lo que la calidad en uso real no está avalada por métricas estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/cellgemma-e4b-MXFP4
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Variante NVFP4: https://huggingface.co/IteraCompute/cellgemma-e4b-NVFP4
- Toolkit abierto de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Colección de modelos FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio de IteraCompute: https://iteracompute.com/
