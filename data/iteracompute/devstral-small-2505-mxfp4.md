# IteraCompute/Devstral-Small-2505-MXFP4

## Resumen

Devstral-Small-2505-MXFP4 es una cuantización en formato OCP MXFP4 del modelo mistralai/Devstral-Small-2505, un transformer denso de 24 mil millones de parámetros desarrollado por Mistral AI y optimizado para tareas de ingeniería de software agéntica (flujos de trabajo con OpenHands y SWE-agent). La versión cuantizada la publica IteraCompute y reduce el peso del checkpoint de 43,91 GiB en BF16 a 13,50 GiB, una compresión del 69,2 %, manteniendo los módulos sensibles (embeddings, lm_head y todas las RMSNorm) en BF16 nativo.

El modelo base emplea una arquitectura MistralForCausalLM con 40 capas densas, hidden_size de 5120, intermediate_size de 32768, atención GQA con 32 cabezas de consulta y 8 de clave/valor, y una ventana de contexto de 128K tokens. Está orientado a generación de código, edición de ficheros y razonamiento multi-paso en entornos agénticos, con soporte declarado para inglés, chino y multilingüe.

La relevancia de esta build radica en que permite desplegar un modelo de 24B en una única GPU de 16-24 GB (Blackwell, Marlin W4A16 en Ampere/Hopper y AMD ROCm) mediante vLLM, algo inviable con el checkpoint BF16 original, que requiere 80 GB o dos GPUs de 24-48 GB. La licencia Apache-2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (MistralForCausalLM), 40 capas, GQA 32/8 cabezas |
| Parametros totales | 24B (etiqueta dense-24b del autor; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | OCP MXFP4 (W4A16, group_size=32, escalas E8M0 con busqueda MSE de 3 candidatos), formato compressed-tensors; modulo sensible en BF16 nativo |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, 643 tensores, 13,50 GiB); libreria vllm |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de la familia Mistral con 40 capas, hidden_size de 5120, intermediate_size de 32768 y atención con agrupación de consultas (32 cabezas de query, 8 de key/value), con una ventana de contexto de 128K tokens. La build cuantizada conserva la arquitectura intacta: 280 proyecciones lineales 2D cuantizadas a MXFP4 (11,00 GiB) y 2,50 GiB de módulos preservados en BF16 nativo, incluyendo los embeddings y el lm_head sin atar (131K entradas) y las 81 capas RMSNorm.

La cuantización emplea OCP MXFP4 con bloques de 32 pesos y escalas E8M0 seleccionadas mediante búsqueda MSE entre tres candidatos (E_base-1, E_base, E_base+1) por bloque, logrando un SQNR medio de 18,962 dB (mínimo 18,02 dB, RMSE aproximado del 11,27 %). El checkpoint se generó a partir del commit fijado c2a9d81a2989af566682b4cecc828c84556076c5 mediante cuantización en streaming, con validación estructural (validate_artifact.py), SHA256SUMS y quantization-run.json. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a tareas de ingeniería de software.
- Generación y edición de código, parches de diff y resolución de issues en repositorios.
- Flujos agénticos con OpenHands y SWE-agent (etiquetas swe-agent, agentic, coding).
- Soporte de tool calling y function calling (inferido de su orientación agéntica y de la preservación del lm_head en BF16 para tool-call generation).
- Capacidades multilingües declaradas: inglés, chino y multilingüe.
- Contexto largo de 128K tokens para manejar repositorios y conversaciones extensas.
- Despliegue nativo en vLLM con kernels Marlin W4A16 y soporte AMD ROCm.

## Casos de uso

- Resolución automática de issues en repositorios: el modelo puede recibir el contexto del repositorio (hasta 128K tokens) y generar parches de código verificables, integrándose en pipelines de SWE-bench o CI/CD para triaje y corrección de bugs.
- Agentes de codificación autónomos: con soporte de tool calling y entrenamiento para OpenHands/SWE-agent, puede orquestar llamadas a herramientas (ejecutar tests, leer ficheros, aplicar diffs) en bucles multi-paso.
- Asistente de revisión de código en producción: al caber en una GPU de 16-24 GB, permite desplegar un revisor de pull requests con contexto de repositorio completo en infraestructura modesta.
- Generación de tests y documentación técnica: el contexto de 128K permite analizar módulos completos y producir tests unitarios o documentación coherente con el código existente.
- Despliegue en estaciones de trabajo con GPU consumer: la cuantización MXFP4 (13,50 GiB) habilita inferencia local en RTX 4090/5090 o GPUs AMD con ROCm, útil para equipos de desarrollo sin acceso a clústeres.
- Migración de código y refactorización multi-fichero: el modelo puede procesar varios ficheros simultáneamente dentro de su ventana de contexto y proponer cambios coordinados.
- Atención al cliente técnica sobre bases de código: combinando contexto largo y capacidades multilingües, puede responder consultas sobre APIs y documentación interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de cuantización: SQNR medio de 18,962 dB (mínimo 18,02 dB) y RMSE aproximado del 11,27 % en las 280 proyecciones lineales. La build hermana NVFP4 reporta 20,453 dB de SQNR medio.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,50 GiB de pesos en MXFP4; con overhead de KV cache y activaciones, el despliegue práctico se sitúa en una GPU de 16-24 GB.
- GPU recomendadas: Blackwell (kernels nativos MXFP4), Ampere/Hopper con Marlin W4A16, y AMD con ROCm. El checkpoint BF16 original requería 1× 80 GB A100/H100 o 2× 24-48 GB.
- Cabe en GPU consumer: sí, en RTX 4090/5090 (24 GB) y GPUs de 16 GB con margen ajustado; la build NVFP4 hermana está orientada específicamente a RTX 5090/4090/L4.
- Opciones de despliegue: vLLM (librería declarada, con kernels Marlin y ROCm); no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso checkpoint | SQNR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mistralai/Devstral-Small-2505 (BF16) | 24B denso | 128K | 43,91 GiB | Referencia | Apache-2.0 | Hugging Face |
| IteraCompute/Devstral-Small-2505-MXFP4 | 24B denso | 128K | 13,50 GiB | 18,962 dB | Apache-2.0 | Hugging Face (70 descargas) |
| IteraCompute/Devstral-Small-2505-NVFP4 | 24B denso | 128K | 14,15 GiB | 20,453 dB | Apache-2.0 | Hugging Face |

La diferencia clave entre las dos builds cuantizadas es el compromiso entre fidelidad y portabilidad: NVFP4 ofrece mayor SQNR (group_size=16 con escalas FP8-E4M3) pero está orientada a NVIDIA Blackwell, mientras que MXFP4 (group_size=32, escalas E8M0) prioriza compatibilidad cruzada con Ampere/Hopper vía Marlin y AMD ROCm. No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización W4A16 introduce pérdida de fidelidad (SQNR medio 18,962 dB, RMSE aproximado del 11,27 %); puede degradar tareas sensibles a precisión numérica o generación de código muy específica.
- Riesgo de alucinación inherente a modelos de 24B en tareas de código; conviene validar los parches generados con tests automáticos.
- El recuento de parámetros (24B) procede de la etiqueta del autor y no está verificado; no debe inferirse VRAM a partir de él sin considerar el tamaño real del checkpoint.
- Idiomas soportados limitados a inglés, chino y multilingüe declarado; el rendimiento en castellano no está documentado.
- Aunque la licencia Apache-2.0 permite uso comercial, la cuantización añade una capa de artefacto de terceros (IteraCompute) cuya reproducibilidad depende del commit fijado y de los scripts de validación publicados.
- El soporte de tool calling y agentes se infiere de la orientación del modelo base y de la preservación del lm_head en BF16; no hay evaluación publicada de esta build cuantizada en SWE-bench.
- Compatibilidad de kernels limitada a vLLM con Marlin/ROCm; otros runtimes (llama.cpp, Ollama, TGI) no están documentados para este formato MXFP4.

## Enlaces

- Hugging Face (build MXFP4): https://huggingface.co/IteraCompute/Devstral-Small-2505-MXFP4
- Modelo base: https://huggingface.co/mistralai/Devstral-Small-2505
- Build hermana NVFP4: https://huggingface.co/IteraCompute/Devstral-Small-2505-NVFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
