# IteraCompute/cellgemma-e4b-NVFP4

## Resumen

CellGemma-E4B es un modelo de lenguaje especializado en biología computacional, desarrollado originalmente por Google DeepMind, que predice genes diferencialmente expresados (DEG, *differentially expressed genes*) ante perturbaciones experimentales como CRISPR, fármacos de molécula pequeña, citoquinas o intervenciones clínicas. El modelo devuelve genes ordenados por relevancia con signo (`+GENE` para sobreexpresión, `-GENE` para represión), lo que lo convierte en una herramienta para cribados de perturbación de alto rendimiento en transcriptómica de célula única.

La ficha que nos ocupa, `IteraCompute/cellgemma-e4b-NVFP4`, es una cuantización mixta NVFP4 (formato de 4 bits con escalas FP8-E4M3 y group size de 16) del checkpoint original, publicada por IteraCompute bajo licencia Apache 2.0. Emplea el formato `compressed-tensors` en modo W4A16 (pesos en 4 bits, activaciones en 16 bits) y está pensada para servir el modelo con vLLM sobre GPUs NVIDIA Blackwell (RTX 50-series, B200). La cuantización reduce el checkpoint de 14,40 GiB a 9,19 GiB (-36,2 %) y los pesos lineales activos de 7,11 GiB a 2,04 GiB, manteniendo en BF16 nativo las partes críticas para la biología: la tabla de embeddings de genes, la tabla PLE por capa y los 13 submodelos decodificadores de expresión.

El interés actual de esta variante radica en que hace viable el despliegue del modelo en GPUs de consumo de 12-16 GB con vLLM, manteniendo una fidelidad de reconstrucción medida de 20,465 dB de SQNR medio (RMSE aproximado del 9,48 %). El modelo base tiene 7.730.531.370 parámetros totales según los safetensors, con 3,81B de parámetros activos en matmuls lineales según la model card, y una arquitectura Gemma 4 E4B de 42 capas con 18 capas con KV compartida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 E4B (42 capas, 18 capas con KV compartida), con Per-Layer Embedding (PLE) y decodificadores de expresión en etapa 2 |
| Parametros totales | 7.730.531.370 (safetensors); 3,81B activos en matmuls lineales según model card |
| Parametros activos | No es MoE; 3,81B en matmuls lineales del transformer (258 matrices) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de servicio usa `--max-model-len 16384`) |
| Tipos de cuantizacion | NVFP4 W4A16 con `compressed-tensors`, group_size=16, escalas FP8-E4M3 por bloque y `weight_global_scale` compartido; embeddings, PLE y decodificadores en BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `compressed-tensors`), servible con vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer Gemma 4 E4B de 42 capas con 18 capas que comparten claves y valores (KV compartida), lo que reduce el coste de memoria del KV-cache. Incorpora una innovación específica para el dominio biológico: una tabla de Per-Layer Embedding (PLE) de dimensiones 282.240 × 10.752 que inyecta información por capa, y una segunda etapa compuesta por 13 submodelos `ExpressionDecoder` preentrenados que convierten las predicciones discretas de genes en valores continuos de log-fold change (LFC). El vocabulario de 282.240 tokens incluye 20.000 símbolos de genes humanos codificantes de proteínas como tokens únicos, lo que permite que cada gen se represente con un solo token y conserve una calibración de logits exacta.

La cuantización de IteraCompute aplica NVFP4 a las 258 matrices lineales activas del transformer (3,81B parámetros de matmul), usando group_size=16, escalas FP8-E4M3 por bloque y una escala global compartida entre proyecciones co-fusionadas: `(gate_proj, up_proj)` y `(q_proj, k_proj, v_proj)`, lo que soporta de forma nativa las 18 capas con KV compartida de Gemma 4. Los tensores críticos para la biología se mantienen en BF16 byte a byte: `model.embed_tokens` (282.240 × 2.560, atado con `lm_head`), `model.embed_tokens_per_layer` (282.240 × 10.752) y las compuertas `per_layer_*`, en total 7,15 GiB de tensores BF16 protegidos. También se incluyen intactos los 13 submodelos `decoders/*`, `controls_sample.json` y `kg_sentences.json`. No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Predicción de genes diferencialmente expresados con signo (`+GENE` / `-GENE`) ordenados por relevancia ante perturbaciones CRISPR, fármacos de molécula pequeña, citoquinas y perturbaciones clínicas.
- Predicción de expresión génica continua mediante los 13 decodificadores de etapa 2, que producen log-fold change (LFC) a partir de las predicciones discretas.
- Representación de 20.000 símbolos de genes humanos codificantes de proteínas como tokens únicos del vocabulario.
- Generación de texto en inglés (`text-generation`) con el pipeline estándar de vLLM.
- Compatibilidad con `Gemma4ForCausalLM` de vLLM, incluyendo soporte de prefix caching y servicio OpenAI-compatible.
- Capacidad de servir en modo W4A16 con vLLM sobre GPUs Blackwell, incluyendo RTX 50-series y B200.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Cribado de perturbaciones CRISPR a gran escala: el modelo permite predecir, para cada guía o gen diana, la lista ordenada de genes con cambio de expresión significativo, lo que sirve para priorizar experimentos húmedos antes de ejecutar el cribado completo. La reducción del checkpoint a 9,19 GiB permite ejecutar varias instancias en un solo servidor Blackwell.
- Priorización de fármacos de molécula pequeña: dado un compuesto y una línea celular, el modelo genera el perfil transcriptómico esperado (`+GENE`/`-GENE`) y los decodificadores de etapa 2 estiman el LFC continuo, lo que facilita comparar compuestos por similitud de firma génica.
- Análisis de perturbaciones por citoquinas en inmunología: el modelo permite simular respuestas transcripcionales a estímulos con citoquinas y contrastarlas con datos de scRNA-seq reales, útil para generar hipótesis en estudios de inflamación.
- Reposicionamiento de fármacos y estudios de mecanismo de acción: al predecir firmas de expresión para compuestos conocidos y compararlas con las de una enfermedad, se pueden identificar candidatos con firmas inversas, un enfoque clásico de *drug repurposing* acelerado por el modelo.
- Servicio de inferencia de alto rendimiento en laboratorio: con vLLM, `--enable-prefix-caching` y `--gpu-memory-utilization 0.90`, el modelo puede atender lotes concurrentes de perturbaciones en una RTX 5090 o en un servidor B200, integrable en pipelines bioinformáticos existentes.
- Sustitución directa del checkpoint original en pipelines existentes: al conservar intactos los 13 decodificadores, `controls_sample.json` y `kg_sentences.json`, el modelo puede reemplazar a `google/cellgemma-e4b` en flujos de LFC continuo sin cambios de código, reduciendo los requisitos de VRAM de 24 GB+ a 12-16 GB.
- Validación de integridad en producción: el repositorio incluye `SHA256SUMS` y un script `validate_artifact.py` de preflight estructural, lo que permite verificar la integridad del artefacto antes de desplegarlo en un clúster de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card sí reporta métricas de fidelidad de la cuantización:

| Metrica | Valor |
|---|---|
| Tamano del checkpoint BF16 (base) | 14,40 GiB (15,46 GB) |
| Tamano del checkpoint NVFP4 (este repo) | 9,19 GiB (9,87 GB) |
| Reduccion total vs BF16 | -36,2 % |
| Pesos lineales activos BF16 | 7,11 GiB |
| Pesos lineales activos NVFP4 | 2,04 GiB |
| SQNR medio lineal | 20,465 dB (RMSE aproximado 9,48 %) |
| Tensores BF16 protegidos | 7,15 GiB (embeddings, PLE, gates, decodificadores) |

## Requisitos de hardware

- VRAM estimada para inferencia: 12-16 GB es el objetivo declarado de la cuantización; el checkpoint completo ocupa 9,19 GiB, por lo que con overhead de KV-cache y activaciones cabe en GPUs de 12 GB y holgadamente en 16 GB.
- GPU recomendadas: NVIDIA Blackwell, es decir, RTX 50-series (RTX 5090 mencionada explícitamente) y B200. El formato NVFP4 requiere soporte de hardware Blackwell para máximo rendimiento.
- Cabe en GPU de consumo: sí, en RTX 5090 y otras Blackwell de 16 GB o más. Para GPUs RTX 30/40 y Hopper (Marlin) o AMD ROCm, la model card remite a la variante hermana `IteraCompute/cellgemma-e4b-MXFP4` (W4A4).
- Opciones de despliegue: vLLM (librería declarada, con `vllm serve`), soporte de prefix caching y servicio OpenAI-compatible. No se mencionan llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada. La model card solo indica que la reducción de pesos activos de 7,11 GiB a 2,04 GiB amplía la concurrencia de lotes en KV-cache en GPUs de 12-16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| `google/cellgemma-e4b` (BF16) | 7,73B totales; 3,81B activos | No disponible | safetensors BF16 | Apache 2.0 | GPU de 24 GB+ |
| `IteraCompute/cellgemma-e4b-NVFP4` (este) | 7,73B totales; 3,81B activos | No disponible | safetensors NVFP4 W4A16 | Apache 2.0 | Blackwell 12-16 GB+ |
| `IteraCompute/cellgemma-e4b-MXFP4` | 7,73B totales; 3,81B activos | No disponible | MXFP4 W4A4 (~8,9 GiB) | Apache 2.0 | Blackwell W4A4, RTX 30/40 y Hopper con Marlin, AMD ROCm |

No se dispone en la información proporcionada de otros modelos comparables de predicción de perturbaciones de célula única con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés (`en`); no se documenta cobertura multilingüe.
- La cuantización NVFP4 introduce un error de reconstrucción medido de 20,465 dB de SQNR (RMSE aproximado del 9,48 %) en los pesos lineales; aunque los módulos biológicos críticos se conservan en BF16, las predicciones pueden diferir ligeramente de las del checkpoint original en tareas sensibles.
- El formato NVFP4 está atado al hardware Blackwell; en GPUs RTX 30/40, Hopper o AMD ROCm debe usarse la variante MXFP4, no este repositorio.
- No se documentan en la información disponible sesgos conocidos, tasas de alucinación ni evaluaciones de robustez del modelo base.
- El modelo está especializado en predicción de expresión génica y no es un modelo de propósito general; su uso fuera del dominio de transcriptómica de célula única no está validado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Google DeepMind y conviene revisar los términos del repositorio original `google/cellgemma-e4b` antes de un despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-08, por lo que no hay evidencia de uso en producción ni validación independiente de la cuantización.
- La longitud de contexto no se especifica en la información disponible; el ejemplo de servicio de la model card usa `--max-model-len 16384`, que no debe interpretarse necesariamente como el máximo del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/cellgemma-e4b-NVFP4
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Variante MXFP4 hermana: https://huggingface.co/IteraCompute/cellgemma-e4b-MXFP4
- Toolkit de cuantización de IteraCompute: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Sitio de IteraCompute: https://iteracompute.com/
- Commit del modelo base referenciado: `google/cellgemma-e4b@6212145e0131d3744171739ea5232afc6aaa7c76`
