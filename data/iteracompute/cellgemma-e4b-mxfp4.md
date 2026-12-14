# IteraCompute/cellgemma-e4b-MXFP4

## Resumen

CellGemma-E4B-MXFP4 es una cuantización en precisión mixta MXFP4 del modelo google/cellgemma-e4b, desarrollada por IteraCompute. El modelo base es un transformer de Google DeepMind especializado en biología computacional y transcriptómica de célula única, orientado a la predicción de perturbaciones génicas y la modelización de expresión génica. Esta versión cuantizada reduce el checkpoint total de 14,40 GiB a 9,08 GiB (-37,0%), manteniendo intactas en BF16 las partes críticas del modelo biológico.

La relevancia de esta build radica en su portabilidad: emplea el formato abierto OCP MXFP4 con `compressed-tensors`, lo que permite ejecución nativa W4A4 en NVIDIA Blackwell y W4A16 mediante Marlin en Ampere, Ada y Hopper, además de soporte para AMD Instinct con ROCm. Esto habilita el despliegue del modelo en GPUs de consumo como la RTX 4090 o la RTX 5090 sin renunciar a los componentes biológicos especializados.

El modelo conserva el vocabulario de 282.240 símbolos génicos, la lookup de embeddings por capa (PLE) y los 13 decodificadores de expresión de la etapa 2, todos ellos sin cuantizar, lo que preserva la fidelidad de las predicciones biológicas mientras se comprime únicamente el tronco transformer.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 E4B (42 capas), con decodificadores de expresión específicos por dominio |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (W4A4 nativo en Blackwell, W4A16 Marlin en Ampere/Ada/Hopper), grupo de 32 con escalas E8M0 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer Gemma 4 E4B de 42 capas con un diseño específico para biología: incorpora un vocabulario de 282.240 símbolos génicos en `model.embed_tokens` (2560 dimensiones, con `lm_head` atado) y `model.embed_tokens_per_layer` (282.240 × 10.752), además de proyecciones por capa y RMSNorms. Sobre el tronco transformer se montan 13 decodificadores de expresión de la etapa 2 preentrenados (`tahoe`, `l1000`, `emeraldbay`, `sciplex`, `vcc`, `norman`, `parse`, `dong`, `tisch`, `hepg2`, `jurkat`, `k562`, `rpe1`), junto con `controls_sample.json` y `kg_sentences.json`.

La cuantización de IteraCompute comprime las 258 matrices lineales activas del transformer (7,11 GiB en BF16 a 1,93 GiB en MXFP4) aplicando una búsqueda de exponente E8M0 de tres candidatos por bloque de 32 elementos para minimizar el error de reconstrucción cuadrático. El SQNR medio resultante es de 18,931 dB (RMSE ≈ 11,31%). Los detalles sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Predicción de perturbaciones génicas y modelización de expresión génica en contextos de célula única.
- Procesamiento de transcriptómica y vocabulario de símbolos génicos (282.240 entradas).
- Predicción de expresión mediante 13 decodificadores específicos por dominio biológico (líneas celulares y experimentos como tahoe, l1000, sciplex, norman, parse, entre otros).
- Generación de texto en inglés (pipeline text-generation).
- Integración con vLLM para servir el modelo en producción.
- Ejecución en múltiples ecosistemas de GPU (Blackwell, Ampere, Ada, Hopper y AMD ROCm).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Cribado de perturbaciones a gran escala: el modelo permite evaluar el efecto de perturbaciones génicas sobre la expresión en múltiples líneas celulares usando los 13 decodificadores, lo que resulta adecuado para priorizar experimentos de laboratorio antes de ejecutarlos.
- Análisis de transcriptómica de célula única: con el vocabulario de 282.240 símbolos génicos, se puede alimentar al modelo con perfiles de expresión y obtener predicciones de estados celulares en pipelines de investigación.
- Despliegue en GPUs de consumo: gracias a la reducción a 9,08 GiB y al soporte Marlin W4A16, un investigador puede ejecutar el modelo en una RTX 4090 o RTX 5090 para experimentación local sin infraestructura de centro de datos.
- Servicio de inferencia en producción con vLLM: la build está empaquetada para vLLM con `compressed-tensors`, lo que facilita el despliegue como endpoint de generación de texto para aplicaciones biológicas internas.
- Reproducción de experimentos de perturbación: al conservar intactos los decodificadores y las muestras de control, se pueden replicar análisis de referencia (tahoe, norman, etc.) con fidelidad BF16 en los componentes biológicos.
- Evaluación comparativa de cuantizaciones: sirve como build de referencia para comparar MXFP4 frente a NVFP4 (20,465 dB SQNR) en cargas biológicas y decidir qué formato conviene según el hardware disponible.
- Investigación en hardware heterogéneo: el soporte ROCm permite desplegar el modelo en AMD Instinct, útil para laboratorios con clústeres mixtos.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| SQNR medio (lineales activas) | 18,931 dB |
| RMSE de reconstrucción | ≈ 11,31% |
| Tamaño del checkpoint | 9,08 GiB (vs 14,40 GiB BF16, -37,0%) |
| Pesos lineales activos | 1,93 GiB (vs 7,11 GiB BF16) |
| Matrices lineales cuantizadas | 258 de 42 capas |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 9,08 GiB; con overhead de ejecución en vLLM se recomienda al menos 12-16 GiB de VRAM para inferencia.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090) para W4A4 nativo con FlashInfer; RTX 3090, RTX 4090, A100, L40S y H100 mediante Marlin W4A16; AMD Instinct con ROCm.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GiB) y RTX 5090, así como en RTX 3090.
- Opciones de despliegue: vLLM (librería declarada), con soporte de `compressed-tensors`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño checkpoint | Cuantización | SQNR medio | GPUs soportadas | Licencia |
|---|---|---|---|---|---|
| google/cellgemma-e4b (BF16) | 14,40 GiB | BF16 | Referencia | 24 GB+ | Apache 2.0 |
| IteraCompute/cellgemma-e4b-NVFP4 | 9,19 GiB | NVFP4 (grupo 16) | 20,465 dB | NVIDIA Blackwell | Apache 2.0 |
| IteraCompute/cellgemma-e4b-MXFP4 | 9,08 GiB | MXFP4 (grupo 32) | 18,931 dB | Blackwell, Ampere, Ada, Hopper, ROCm | Apache 2.0 |

## Limitaciones y advertencias

- El modelo está entrenado y orientado únicamente al inglés; no se declara soporte multilingüe.
- La cuantización MXFP4 introduce un error de reconstrucción de aproximadamente 11,31% RMSE en las lineales activas, superior al de la build NVFP4 (≈9,48%); para tareas biológicas sensibles a la precisión conviene evaluar NVFP4 en Blackwell.
- El SQNR de 18,931 dB es el valor medio; módulos concretos pueden presentar mayor degradación.
- Aunque los decodificadores biológicos y los embeddings se conservan en BF16, el tronco transformer cuantizado puede afectar a la coherencia de predicciones en escenarios fuera de la distribución de entrenamiento.
- Riesgo de alucinación inherente a los modelos generativos; las predicciones biológicas deben validarse experimentalmente y no usarse como sustituto de evidencia de laboratorio.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base google/cellgemma-e4b y las condiciones de los datos biológicos subyacentes.
- El recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.
- No se han publicado benchmarks de tareas, por lo que el rendimiento funcional frente al modelo base no está cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/cellgemma-e4b-MXFP4
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Build NVFP4: https://huggingface.co/IteraCompute/cellgemma-e4b-NVFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Toolkit en GitHub: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
