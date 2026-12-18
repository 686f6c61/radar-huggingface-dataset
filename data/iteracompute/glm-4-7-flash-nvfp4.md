# IteraCompute/GLM-4.7-Flash-NVFP4

## Resumen

GLM-4.7-Flash-NVFP4 es una cuantización en precisión mixta NVFP4 (W4A16) del modelo zai-org/GLM-4.7-Flash, publicada por IteraCompute bajo licencia MIT. El modelo base es un transformer MoE de tipo Glm4MoeLiteForCausalLM con 47 capas (capa 0 densa y 46 capas MoE con 64 expertos enrutados), atención Multi-Head Latent Attention (MLA) y una cabeza MTP inline en la capa 47 para decodificación especulativa. La nomenclatura "30B-A3B" indica un modelo de aproximadamente 30.000 millones de parámetros totales con unos 3.000 millones activos por token.

El propósito de esta build es reducir el peso del checkpoint de 58,16 GiB en BF16 a 20,88 GiB (un 64,1 % menos), de modo que el modelo quepa en una única GPU de 24–32 GB como la RTX 5090, RTX 4090 o L4. Para preservar la fidelidad funcional, se cuantizan 8.835 proyecciones lineales 2D con NVFP4 E2M1 (group_size=16, escalas FP8-E4M3 por bloque y weight_global_scale en FP32), mientras que todos los módulos sensibles se mantienen en BF16 nativo: las 47 capas MLA, los 141 tensores de expertos compartidos, los 46 routers MoE, la cabeza MTP de la capa 47, embed_tokens y lm_head.

Es relevante ahora porque permite desplegar un MoE de razonamiento y código con arquitectura MLA y decodificación especulativa en hardware de consumo o de gama media, usando vLLM y el formato compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Glm4MoeLiteForCausalLM) con MLA y cabeza MTP inline |
| Parametros totales | ~30B (nomenclatura 30B-A3B del modelo base) |
| Parametros activos | ~3B (nomenclatura 30B-A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, group_size=16, escalas FP8-E4M3, weight_global_scale FP32) con módulos sensibles en BF16 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, 5 shards, 27.373 tensores) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 47 capas de transformer: una capa densa inicial (capa 0) seguida de 46 capas MoE con 64 expertos enrutados cada una, más una cabeza MTP inline en la capa 47 (num_nextn_predict_layers=1) para decodificación especulativa. La atención es Multi-Head Latent Attention (MLA), que comprime el KV cache y reduce el coste de memoria en contextos largos.

Esta build de IteraCompute no reentrena el modelo, sino que aplica cuantización en streaming desde el commit fijado 7dd20894a642a0aa287e9827cb1a1f7f91386b67 del repositorio zai-org/GLM-4.7-Flash. Se cuantizan 8.835 proyecciones lineales 2D (14,59 GiB) y se conservan 6,29 GiB en BF16 nativo. La fidelidad media de las proyecciones lineales cuantizadas es de 20,435 dB de SQNR (mínimo 20,41 dB, RMSE aproximado del 9,51 %). No se dispone de información sobre datos de entrenamiento, número de tokens ni técnicas de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento (tag "reasoning" en la model card).
- Generación de código (tag "coding").
- Soporte multilingüe, con especial cobertura de inglés y chino.
- Decodificación especulativa mediante la cabeza MTP inline de la capa 47.
- Atención MLA con KV cache comprimido, adecuada para contextos largos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de programación en local: el modelo puede generar y revisar código en una única GPU de 24–32 GB, lo que permite integrarlo en flujos de trabajo de desarrollo sin depender de APIs externas.
- Razonamiento multi-paso en estación de trabajo: la arquitectura MoE con ~3B parámetros activos reduce el coste computacional por token, adecuado para tareas de análisis y resolución de problemas con presupuesto de VRAM limitado.
- Atención al cliente bilingüe (inglés/chino): el modelo soporta ambos idiomas y puede gestionar conversaciones multi-turno; la longitud máxima de contexto no está disponible en la información proporcionada.
- Despliegue en servidores con GPU L4 o RTX 4090: el checkpoint de 20,88 GiB cabe en 24 GB de VRAM, lo que facilita servir el modelo en infraestructura de gama media con vLLM.
- Evaluación de cuantización en investigación: el repositorio incluye scripts de validación estructural (scripts/validate_artifact.py), SHA256SUMS y quantization-run.json, útiles para reproducir y auditar el proceso de cuantización.
- Generación de texto en pipelines de CI/CD: la licencia MIT y el formato safetensors compatible con vLLM permiten integrar el modelo en flujos automatizados de generación o revisión de documentación técnica.
- Comparativa NVFP4 frente a MXFP4: la build hermana MXFP4 (20,07 GiB, 18,992 dB SQNR) permite evaluar el compromiso entre fidelidad y compatibilidad multi-vendor (Blackwell, Marlin, AMD ROCm).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento numérico son métricas de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| Mean Linear SQNR | 20,435 dB |
| Min Linear SQNR | 20,41 dB |
| RMSE aproximado | 9,51 % |
| Tamano del checkpoint | 20,88 GiB (22,42 GB) |
| Reduccion vs BF16 | -64,1 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 20,88 GiB; se necesita margen adicional para el KV cache y activaciones, por lo que se recomienda una GPU de 24–32 GB.
- GPU recomendadas: 1× RTX 5090 (32 GB), 1× RTX 4090 (24 GB) o 1× L4 (24 GB). El modelo base en BF16 requiere 1× A100/H100 de 80 GB o 2× GPU de 32–48 GB.
- Compatibilidad: NVFP4 está orientado a NVIDIA Blackwell (RTX 5090, PRO 6000, B200). Para otras GPUs (Hopper/Ampere con Marlin o AMD ROCm) la build recomendada es la hermana MXFP4.
- Opciones de despliegue: vLLM (librería declarada en el repositorio, con formato compressed-tensors). No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/GLM-4.7-Flash-NVFP4 | ~30B totales, ~3B activos | no disponible | NVFP4 W4A16 + BF16 en módulos sensibles, 20,88 GiB | MIT | Hugging Face, vLLM, Blackwell |
| IteraCompute/GLM-4.7-Flash-MXFP4 | ~30B totales, ~3B activos | no disponible | MXFP4 (group_size=32, E8M0), 20,07 GiB, SQNR 18,992 dB | MIT | Hugging Face, Blackwell/Marlin/AMD ROCm |
| zai-org/GLM-4.7-Flash (BF16) | ~30B totales, ~3B activos | no disponible | BF16, 58,16 GiB | MIT | Hugging Face, 1× 80 GB o 2× 32–48 GB |

## Limitaciones y advertencias

- La cuantización NVFP4 introduce pérdida de precisión en las proyecciones lineales (SQNR medio de 20,435 dB, RMSE aproximado del 9,51 %); los módulos sensibles se mantienen en BF16 para mitigar el impacto en atención, routing y decodificación especulativa.
- La compatibilidad de NVFP4 está orientada a NVIDIA Blackwell; en GPUs Hopper/Ampere o AMD se debe usar la build MXFP4 o el modelo en BF16.
- La longitud máxima de contexto no está documentada en la información disponible; debe verificarse en la model card del modelo base antes de usarlo en producción con contextos largos.
- Sesgos conocidos del modelo base: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas para esta build cuantizada.
- Idiomas: cobertura declarada de inglés, chino y multilingüe; el rendimiento en otros idiomas no está documentado.
- La licencia MIT permite uso comercial, pero se recomienda revisar los términos del modelo base zai-org/GLM-4.7-Flash.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM; los datos de VRAM proceden del tamaño real del checkpoint (20,88 GiB).

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/GLM-4.7-Flash-NVFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Build hermana MXFP4: https://huggingface.co/IteraCompute/GLM-4.7-Flash-MXFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
