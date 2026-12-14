# IteraCompute/cellgemma-e4b-NVFP4

## Resumen

CellGemma-E4B NVFP4 es una versión cuantizada en precisión mixta del modelo `google/cellgemma-e4b` de Google DeepMind, publicada por IteraCompute. El modelo base es un transformer Gemma 4 E4B de 42 capas especializado en biología computacional: predice genes diferencialmente expresados (con notación `+GENE` / `-GENE`) ante perturbaciones CRISPR, de moléculas pequeñas, citoquinas y clínicas. Esta build reduce el checkpoint de 14,40 GiB (BF16) a 9,19 GiB mediante cuantización NVFP4 con `compressed-tensors` (W4A16), manteniendo en BF16 nativo las partes críticas para la fidelidad biológica.

La cuantización afecta a las 258 matrices lineales activas del transformer (3,81B parámetros de matmul activos), que pasan de 7,11 GiB en BF16 a 2,04 GiB en NVFP4. Se preservan byte a byte el vocabulario de 20K símbolos de genes (`embed_tokens`, 282.240 × 2.560, atado con `lm_head`), la tabla Per-Layer Embedding (`embed_tokens_per_layer`, 282.240 × 10.752), las compuertas `per_layer_*` y los 13 submodelos `ExpressionDecoder` de la etapa 2, junto con `controls_sample.json` y `kg_sentences.json`.

El resultado es un artefacto pensado para servir con vLLM sobre GPUs NVIDIA Blackwell (RTX 50-series, B200) de 12–16 GB, lo que permite ejecutar cribado de perturbaciones de alto throughput en hardware consumer. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 E4B (42 capas, atención con 18 capas KV-compartidas) |
| Parámetros totales | no disponible (recuento sin verificar en HF; no inferir de pesos) |
| Parámetros activos | 3,81B en matrices lineales activas (matmul) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 W4A16 (group_size=16, escalas FP8-E4M3 por bloque, `weight_global_scale` compartido); pesos protegidos en BF16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer Gemma 4 E4B de 42 capas con atención de tipo KV-compartido en 18 capas y una arquitectura Per-Layer Embedding (PLE) que incorpora una tabla de embeddings por capa de 282.240 × 10.752 entradas. Sobre esta base, CellGemma añade 13 submodelos `ExpressionDecoder` preentrenados que producen predicciones continuas de log-fold change (LFC) a partir de las representaciones del transformer. El vocabulario está compuesto por 282.240 entradas correspondientes a símbolos de genes humanos codificantes de proteína, con tokens `+GENE` / `-GENE` para indicar dirección de expresión diferencial.

Esta build de IteraCompute no reentrena el modelo: aplica cuantización post-entrenamiento NVFP4 sobre las 258 matrices lineales activas. Usa `group_size=16` con escalas FP8-E4M3 por bloque y una `weight_global_scale` compartida entre proyecciones co-fusionadas en vLLM (`gate_proj`/`up_proj` y `q_proj`/`k_proj`/`v_proj`), lo que respeta las 18 capas KV-compartidas de Gemma 4. La fidelidad media medida es de 20,465 dB SQNR (RMSE ≈ 9,48 %), superior a la variante MXFP4 del mismo autor (18,931 dB). No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF/DPO.

## Capacidades

- Predicción de genes diferencialmente expresados con salida rankeada en formato `+GENE` / `-GENE`.
- Modelado de perturbaciones CRISPR, de moléculas pequeñas, citoquinas y clínicas.
- Predicción continua de log-fold change (LFC) mediante los 13 submodelos `ExpressionDecoder`.
- Generación de texto (pipeline `text-generation`) sobre vocabulario de símbolos de genes.
- Integración con vLLM mediante `Gemma4ForCausalLM` y kernels NVFP4 de `compressed-tensors`.
- Compatibilidad drop-in con pipelines downstream de `google/cellgemma-e4b` (incluye `controls_sample.json` y `kg_sentences.json`).
- Capacidades multilingües: solo inglés (`en`).
- Tool calling, function calling, agentes y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Cribado de perturbaciones a gran escala: el modelo permite rankear genes de respuesta a bibliotecas CRISPR en lote, y la reducción a 9,19 GiB permite ejecutar múltiples instancias concurrentes en un solo servidor Blackwell.
- Predicción de respuesta a fármacos: dado un compuesto y una línea celular, el modelo genera la lista de genes con cambio de expresión, útil para priorizar candidatos antes de validación experimental.
- Análisis de citoquinas y perturbaciones inmunológicas: permite simular el perfil transcriptómico esperado ante estímulos inflamatorios y compararlo con datos de scRNA-seq reales.
- Modelado de LFC continuo en pipelines de investigación: los 13 `ExpressionDecoder` permiten obtener valores de log-fold change en lugar de solo rankings, integrándose en flujos de análisis transcriptómico existentes.
- Despliegue en laboratorio con hardware consumer: al caber en GPUs de 12–16 GB, un grupo de investigación puede servir el modelo en una RTX 5090 sin infraestructura de centro de datos.
- Prototipado de pipelines bioinformáticos: la compatibilidad drop-in con el modelo base permite sustituir este último por la versión cuantizada sin cambiar el código de inferencia.
- Servicio de inferencia de alto throughput con vLLM: la reducción del 71 % en pesos activos libera VRAM para caché KV y aumenta la concurrencia de batch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento publicados son métricas de fidelidad de cuantización:

| Métrica | BF16 (base) | NVFP4 (esta build) | MXFP4 (variante) |
|---|---|---|---|
| Tamaño del checkpoint | 14,40 GiB | 9,19 GiB (-36,2 %) | 9,08 GiB (-37,0 %) |
| Pesos lineales activos | 7,11 GiB | 2,04 GiB | 1,93 GiB |
| SQNR medio | referencia | 20,465 dB (RMSE ≈ 9,48 %) | 18,931 dB (RMSE ≈ 11,31 %) |

## Requisitos de hardware

- VRAM estimada: 12–16 GB para servir el checkpoint completo con vLLM en NVFP4, según el autor.
- GPUs recomendadas: NVIDIA Blackwell (RTX 50-series, B200). La build NVFP4 requiere soporte de kernels NVFP4.
- GPU consumer: sí, en RTX 5090 y otras tarjetas Blackwell de 12–16 GB o más.
- Opciones de despliegue: vLLM (soporte nativo de `compressed-tensors` y `Gemma4ForCausalLM`). Otras opciones (llama.cpp, Ollama, TGI) no están documentadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Cuantización | SQNR | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| IteraCompute/cellgemma-e4b-NVFP4 | 9,19 GiB | NVFP4 W4A16 | 20,465 dB | Blackwell (RTX 50 / B200) | Apache 2.0 |
| IteraCompute/cellgemma-e4b-MXFP4 | 9,08 GiB | MXFP4 | 18,931 dB | Blackwell, RTX 30/40 (Marlin), Hopper, ROCm | Apache 2.0 |
| google/cellgemma-e4b | 14,40 GiB | BF16 | referencia | 24 GB+ | Apache 2.0 |

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no hay capacidades multilingües documentadas.
- La cuantización NVFP4 requiere hardware NVIDIA Blackwell; en GPUs anteriores no es desplegable con estos kernels (para ello existe la variante MXFP4).
- Pérdida de fidelidad de cuantización: SQNR medio de 20,465 dB (RMSE ≈ 9,48 %) en los pesos lineales activos; puede afectar a predicciones de genes de baja señal.
- Riesgo de alucinación inherente a modelos generativos: las predicciones de expresión génica deben validarse experimentalmente antes de uso clínico o traslacional.
- Sesgos del modelo base no documentados en la información disponible.
- El recuento de parámetros de Hugging Face está sin verificar; no debe usarse para inferir tamaño de pesos o VRAM.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base `google/cellgemma-e4b` para uso comercial en contextos regulados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/cellgemma-e4b-NVFP4
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Variante MXFP4: https://huggingface.co/IteraCompute/cellgemma-e4b-MXFP4
- Toolkit de cuantización (GitHub): https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Colección de modelos FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Commit upstream fijado: `google/cellgemma-e4b@6212145e0131d3744171739ea5232afc6aaa7c76`
