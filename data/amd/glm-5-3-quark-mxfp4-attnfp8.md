# amd/GLM-5.3-Quark-MXFP4-AttnFP8

## Resumen

GLM-5.3-Quark-MXFP4-AttnFP8 es una versión cuantizada del modelo GLM-5.3 desarrollado por Z.ai (zai-org), publicada por AMD a través de su herramienta de optimización AMD-Quark. Se trata de un modelo de lenguaje de tipo mezcla de expertos (MoE) con 384.336.046.080 parámetros totales, diseñado para generación de texto y conversación, y orientado a despliegues de inferencia de gran escala en hardware AMD Instinct MI350/MI355.

La particularidad de esta ficha es que no es un modelo entrenado desde cero, sino una conversión cuantizada del GLM-5.3 original (que emplea FP8 nativo) a un esquema mixto: las capas de atención propia se cuantizan a FP8 por bloques y los expertos (router y shared experts) a MXFP4, manteniendo el resto de capas en su precisión original. El objetivo es reducir el peso en memoria y acelerar la inferencia en aceleradores AMD con soporte ROCm, conservando prácticamente intacta la precisión del modelo base.

El modelo es relevante para equipos que trabajan con infraestructura AMD y necesitan servir un LLM de casi 400.000 millones de parámetros con contexto muy largo (hasta 400.000 tokens según la configuración de vLLM documentada). Su licencia es "other" bajo el nombre glm-5.3, y solo declara soporte para inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GlmMoeDsaForCausalLM (transformer MoE, según la model card) |
| Parámetros totales | 384.336.046.080 |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 400.000 tokens en la configuración de vLLM documentada (327.680 para algunos benchmarks) |
| Tipos de cuantización | MXFP4 para expertos (router y shared experts) y FP8 por bloques para self_attn; capas excluidas en precisión original |
| Idiomas soportados | en, zh |
| Licencia | other (license_name: glm-5.3) |
| Formato de pesos | safetensors (librería transformers; repo de 409,6 GB) |

## Arquitectura y entrenamiento

La model card indica que la arquitectura es GlmMoeDsaForCausalLM, un transformer de mezcla de expertos. No se proporcionan detalles sobre el número de parámetros activos, el número de expertos, la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO. Tampoco se documenta ninguna innovación de atención específica más allá del nombre del tipo de modelo.

El proceso relevante aquí es la cuantización post-entrenamiento aplicada por AMD con Quark V0.12 sobre el modelo base zai-org/GLM-5.3. Se cuantizaron las capas self_attn en FP8 por bloques y los expertos router y shared_experts en MXFP4, excluyendo explícitamente lm_head, embed_tokens, eh_proj y mlp.gate, que se mantienen en su estado original. Los scripts de reproducción están incluidos en la model card y usan `quantize_quark.py` con `--quant_scheme mxfp4` y `--file2file_quantization`. El modelo está pensado para ejecutarse con vLLM sobre ROCm 7.1.1, PyTorch 2.10.0+rocm7.1.1 y Transformers 5.15.1.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (text-generation, conversational).
- Razonamiento matemático y científico: los benchmarks reportados incluyen GSM8K, AIME26, GPQA Diamond y SciCode.
- Razonamiento de sentido amplio y conocimiento: MMLU Pro.
- Seguimiento de instrucciones: IFBench.
- Ingeniería de software: DeepSWE.
- Razonamiento sobre contexto largo: AA-LCR.
- Soporte de tool calling y elección automática de herramientas vía vLLM (`--tool-call-parser glm47`, `--enable-auto-tool-choice`).
- Modo de razonamiento con parser dedicado (`--reasoning-parser glm47`) y etiquetas think gestionadas por la plantilla de chat (`clear_thinking`).
- Capacidades multilingües limitadas a inglés y chino.
- Sin codificador de visión: la propia model card indica que se usa MMLU Pro en lugar de MMMU Pro porque el modelo no tiene visión.

## Casos de uso

- Razonamiento matemático y científico asistido: el modelo obtiene 98,96 en AIME26 y 91,54 en GPQA Diamond en esta versión cuantizada, por lo que es adecuado para asistentes de investigación que resuelven problemas de competición y preguntas de nivel posgrado con cadenas de razonamiento largas.
- Generación y revisión de código en producción: con 67,85 en DeepSWE y soporte de tool calling en vLLM, puede integrarse en pipelines de CI/CD como agente que inspecciona repositorios, ejecuta pruebas y propone parches.
- Análisis de documentos extensos: la ventana de hasta 400.000 tokens permite procesar contratos, informes técnicos o bases de código completas en una sola pasada, evaluado mediante AA-LCR (71,69).
- Atención al cliente multilingüe (inglés y chino): conversaciones multi-turno con contexto largo y seguimiento de instrucciones medido en IFBench (66,67).
- Asistentes agénticos con múltiples pasos: el parser glm47 y la elección automática de herramientas permiten construir agentes que encadenan llamadas a funciones y razonamiento intermedio.
- Despliegue en clústeres AMD Instinct: al estar cuantizado y validado en MI350/MI355 con ROCm 7.1.1, encaja en entornos que ya operan aceleradores AMD y necesitan servir un modelo de casi 400.000 millones de parámetros con tensor parallelism de 8.
- Evaluación comparativa de precisión de cuantización: sirve como referencia para medir la degradación de MXFP4 frente a FP8 nativo en tareas de razonamiento y código.

## Benchmarks y rendimiento

Resultados reportados en la model card (evaluados con vLLM, EvalScope 1.14.1 y lm-evaluation-harness):

| Benchmark | GLM-5.3 (FP8 nativo) | Quark-MXFP4-AttnFP8 |
|---|---|---|
| GSM8K (flexible-extract) | 91,96 | 91,43 |
| GPQA Diamond (mean@8) | 92,36 | 91,54 |
| AIME26 (mean@16) | 98,12 | 98,96 |
| MMLU Pro (mean@1) | 88,19 | 87,70 |
| SciCode, subproblem (mean@8) | 56,14 | 56,60 |
| AA-LCR (mean@16) | 72,44 | 71,69 |
| IFBench (mean@5) | 67,33 | 66,67 |
| DeepSWE | 69,03 | 67,85 |

La model card advierte de que los resultados pueden variar entre ejecuciones. En DeepSWE, el tiempo de reloj medido en MI350X×8 fue de aproximadamente 8 × 33,6 h para el modelo base y 8 × 20,9 h para la versión MXFP4, lo que supone una reducción de tiempo de inferencia de en torno al 38 %.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo pesa 409,6 GB, por lo que la inferencia requiere agregar memoria de pesos más caché KV. Con `--kv-cache-dtype fp8_e4m3` y `--max-model-len 400000` la demanda de caché KV es considerable.
- GPU recomendadas: AMD Instinct MI350 y MI355, únicas microarquitecturas declaradas como soportadas.
- GPU de consumo: no disponible; no se documenta compatibilidad con GPUs de consumo.
- Software: ROCm 7.1.1, PyTorch 2.10.0+rocm7.1.1, Transformers 5.15.1, vLLM (imagen `vllm/vllm-openai-rocm:v0.31.0`).
- Despliegue: vLLM con `--tensor-parallel-size 8` en la configuración de referencia; también se documenta `tensor_parallel_size=4` para evaluación con lm-eval.
- Throughput y latencia: solo se reporta el tiempo de DeepSWE (8 × 20,9 h frente a 8 × 33,6 h del base en MI350X×8). No hay cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| amd/GLM-5.3-Quark-MXFP4-AttnFP8 | 384.336.046.080 | hasta 400.000 (config. vLLM) | other (glm-5.3) | Hugging Face, pesos safetensors |
| zai-org/GLM-5.3 (base, FP8 nativo) | no disponible en la información | no disponible | glm-5.3 | Hugging Face |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es contra el modelo base zai-org/GLM-5.3, que sirve como referencia de precisión y de tiempo de ejecución. No se aportan datos de modelos alternativos de otros fabricantes.

## Limitaciones y advertencias

- Solo se declaran los idiomas inglés y chino; el rendimiento en castellano no está evaluado.
- No dispone de codificador de visión, por lo que no admite tareas multimodales.
- La cuantización MXFP4 introduce una degradación pequeña pero medible: las mayores caídas reportadas son DeepSWE (69,03 a 67,85) y GPQA Diamond (92,36 a 91,54).
- El hardware soportado se limita a AMD MI350/MI355 con ROCm 7.1.1; no se documenta funcionamiento en GPUs NVIDIA ni en aceleradores de consumo.
- La licencia es "other" con nombre glm-5.3; es necesario revisar los términos del modelo base antes de un uso comercial.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de razonamiento con cadenas largas, el riesgo de alucinación en dominios no cubiertos por los benchmarks no está cuantificado.
- Los resultados de benchmarks pueden variar entre ejecuciones, según advierte la propia model card.
- El tamaño del repo (409,6 GB) y la necesidad de tensor parallelism de 8 complican el despliegue en entornos pequeños.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amd/GLM-5.3-Quark-MXFP4-AttnFP8
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- AMD-Quark: https://quark.docs.amd.com/latest/index.html
- vLLM: https://docs.vllm.ai/en/latest/
- Receta de vLLM para GLM-5.3: https://recipes.vllm.ai/zai-org/GLM-5.3
- EvalScope: https://evalscope.readthedocs.io/en/latest/
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Pier: https://github.com/datacurve-ai/pier
- DeepSWE: https://github.com/datacurve-ai/deep-swe
