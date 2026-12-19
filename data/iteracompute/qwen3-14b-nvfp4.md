# IteraCompute/Qwen3-14B-NVFP4

## Resumen

IteraCompute/Qwen3-14B-NVFP4 es una cuantizacion en formato NVFP4 (W4A16) del modelo Qwen/Qwen3-14B, publicada por IteraCompute bajo licencia Apache-2.0. El modelo base es un transformer denso de 40 capas con hidden_size=5120 e intermediate_size=17408, orientado a generacion de texto, razonamiento y codigo. La cuantizacion reduce el checkpoint de 27,51 GiB en BF16 a 9,82 GiB, un 64,3 % menos, lo que permite desplegarlo en una unica GPU de 12-16 GB.

La propuesta es relevante porque aplica cuantizacion de 4 bits con escalas FP8-E4M3 por bloque (group_size=16) solo a las 280 proyecciones lineales densas, manteniendo en BF16 nativo las capas sensibles: embed_tokens y lm_head sin atar (152K parametros), las 80 QK-Norms de atencion y las 81 RMSNorms. El autor reporta una fidelidad media de 20,469 dB de SQNR (RMSE aproximado del 9,47 %).

El checkpoint esta pensado para vLLM sobre GPUs NVIDIA Blackwell (RTX 5070/5080/5090, B200), con una alternativa hermana en MXFP4 para entornos Hopper, Ampere con Marlin y AMD ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3ForCausalLM), 40 capas, hidden_size=5120, intermediate_size=17408 |
| Parametros totales | 14B (modelo base Qwen/Qwen3-14B); recuento sin verificar en la ficha |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 E2M1 W4A16 con group_size=16 y escalas FP8-E4M3 por bloque; capas sensibles en BF16 nativo |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards, 1.003 tensores), libreria vllm, formato compressed-tensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3-14B fijado en el commit 40c069824f4251a91eefaf281ebe4c544efd3e18. La arquitectura subyacente es un transformer denso de 40 capas con hidden_size=5120 e intermediate_size=17408. La cuantizacion afecta a las 280 proyecciones lineales densas (6,92 GiB en NVFP4), con escalas FP8-E4M3 por bloque de 16 elementos y una weight_global_scale cofusionada e identica en bits para gate_proj/up_proj y para q_proj/k_proj/v_proj. El resto del checkpoint (2,90 GiB) permanece en BF16 nativo: embed_tokens y lm_head sin atar, las 80 QK-Norms y las 81 RMSNorms.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. El pipeline de cuantizacion es abierto y verificable: incluye scripts/validate_artifact.py para preflight estructural, SHA256SUMS con sumas exactas, quantization-run.json y el repositorio IteraCompute/qwen4-35b-a3b-quant.

## Capacidades

- Generacion de texto conversacional y multilingue (ingles, chino y otros idiomas).
- Razonamiento con modo thinking y no-thinking (el autor indica que las capas BF16 preservan el cambio de modo).
- Generacion de codigo, segun las etiquetas del repositorio (coding, reasoning).
- Soporte de tool calling y function calling, segun el autor, estabilizado por el mantenimiento de QK-Norms y RMSNorms en BF16.
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base Qwen3-14B.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con 9,82 GiB de pesos cabe en una RTX 5070/5080/4080 o L4 de 12-16 GB, permitiendo autocompletado, explicacion y refactorizacion de codigo sin depender de la nube.
- Atencion al cliente multilingue: el soporte de ingles, chino y otros idiomas, junto con el modo conversacional, permite gestionar dialogos multi-turno en un unico servidor vLLM con tensor-parallel-size 1.
- Agentes con tool calling en produccion: el modelo conserva en BF16 las capas sensibles a la estabilidad del function calling, lo que reduce el riesgo de degradacion en pipelines de agentes que invocan APIs externas.
- Razonamiento con modo thinking para analisis tecnicos: el cambio entre modo thinking y no-thinking permite usar el mismo checkpoint para tareas que requieren cadena de razonamiento y para respuestas rapidas.
- Despliegue en entornos con VRAM limitada: la reduccion del 64,3 % frente a BF16 permite servir el modelo en GPUs de 12-16 GB donde el checkpoint original (27,51 GiB) no cabria.
- Evaluacion e investigacion de cuantizacion FP4: el repositorio incluye SHA256SUMS, quantization-run.json y scripts de validacion, lo que facilita reproducir y auditar el proceso de cuantizacion.
- Prototipado de aplicaciones RAG y generacion aumentada: el modelo base Qwen3-14B es compatible con vLLM y prefix caching (la guia de servicio incluye --enable-prefix), util para reutilizar prefijos largos en consultas repetidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la fidelidad de cuantizacion: SQNR medio de 20,469 dB, minimo de 20,41 dB y RMSE aproximado del 9,47 % sobre las proyecciones lineales.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos de 9,82 GiB (10,54 GB); con cache KV y overhead de vLLM, el autor indica que cabe en una GPU de 12-16 GB.
- GPU recomendadas: NVIDIA Blackwell (RTX 5070, RTX 5080, RTX 5090, B200) para NVFP4 nativo; el autor menciona tambien RTX 4080 y L4 como tier de 12-16 GB.
- Cabe en GPU consumer: si, en RTX 5070/5080/4080 de 12-16 GB; el modelo base en BF16 requiere 40-48 GB (A100/L40S) o 2x24 GB.
- Opciones de despliegue: vLLM (libreria declarada, con --tensor-parallel-size 1 y --enable-prefix); no se documentan llama.cpp, Ollama ni TGI para este formato NVFP4.
- Latencia y throughput estimados: no disponibles.
- Alternativa para otras plataformas: IteraCompute/Qwen3-14B-MXFP4 (9,44 GiB, SQNR 18,910 dB) para Hopper/Ampere con Marlin, Blackwell y AMD ROCm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano checkpoint | SQNR / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen/Qwen3-14B (BF16) | 14B | No disponible | 27,51 GiB | Referencia | Apache-2.0 | Hugging Face |
| IteraCompute/Qwen3-14B-NVFP4 | 14B | No disponible | 9,82 GiB (-64,3 %) | 20,469 dB SQNR medio | Apache-2.0 | Hugging Face, vLLM |
| IteraCompute/Qwen3-14B-MXFP4 | 14B | No disponible | 9,44 GiB (-65,7 %) | 18,910 dB SQNR medio | Apache-2.0 | Hugging Face, vLLM, Marlin, ROCm |

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de fidelidad (SQNR medio 20,469 dB, RMSE aproximado del 9,47 %); no se han publicado evaluaciones de calidad downstream (MMLU, HumanEval, GSM8K) que cuantifiquen el impacto real.
- Requiere hardware compatible con NVFP4 (Blackwell) para aprovechar el formato; en GPUs no Blackwell puede no ser ejecutable o degradar el rendimiento. Para esos entornos el autor ofrece la variante MXFP4.
- El recuento de parametros de la ficha de Hugging Face no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- No se documenta la longitud de contexto soportada en la informacion disponible.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen3-14B; no se aportan datos especificos sobre sesgos en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de la licencia del modelo base Qwen/Qwen3-14B.
- El modelo tiene un numero reducido de descargas (63) y 0 likes en el momento de la consulta; no hay evidencia comunitaria de produccion.
- La model card menciona etiquetas think para el modo de razonamiento; no se detalla su comportamiento exacto tras la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen3-14B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante MXFP4: https://huggingface.co/IteraCompute/Qwen3-14B-MXFP4
- Coleccion de modelos FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio del pipeline de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
