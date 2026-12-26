# hletrd/GLM-4.7-Flash-Uncensored-MLX-8bit

## Resumen

GLM-4.7-Flash-Uncensored-MLX-8bit es una version cuantizada a 8 bits en formato MLX y con las capas de rechazo eliminadas (abliterated) de zai-org/GLM-4.7-Flash, publicada por el usuario hletrd. Se basa en el modelo GLM-4.7-Flash de Z.ai, un modelo de mezcla de expertos (MoE) de tipo 30B-A3B, es decir, 30 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, disenado para despliegue ligero sin sacrificar rendimiento.

El modelo original destaca en tareas agenticas y de razonamiento (SWE-bench Verified 59.2, tau2-Bench 79.5) dentro de la clase de 30B. Esta variante de hletrd mantiene la arquitectura `glm4_moe_lite` del original, aplica abliteracion para eliminar rechazos y cuantiza los pesos a 8 bits para el framework MLX, lo que permite inferencia en hardware Apple Silicon. El repositorio ocupa 31.8 GB y se publica bajo licencia MIT.

Su relevancia radica en que ofrece una alternativa sin filtros de seguridad para experimentacion local en Mac, con un impacto minimo en el rendimiento: segun los datos del autor, MMLU aumenta 0.63 puntos porcentuales y la tasa de rechazo en HarmBench cae del 81.5% al 0.0%, con un KL medio de 0.036 frente al modelo abliterado en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm4_moe_lite (Mezcla de expertos, derivada de GLM-4.7-Flash) |
| Parametros totales | 30B (clase 30B-A3B, segun model card del modelo base) |
| Parametros activos | Aproximadamente 3B (30B-A3B) |
| Longitud de contexto | 131072 tokens (max new tokens por defecto en la model card base) |
| Tipos de cuantizacion | 8-bit MLX (group_size=64) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 8 bits), 31.8 GB en el repositorio |

## Arquitectura y entrenamiento

La arquitectura es `glm4_moe_lite`, una mezcla de expertos (MoE) de la familia GLM-4.5/GLM-4.7 que activa solo una fraccion de sus 30B parametros por token (aproximadamente 3B activos), lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamano. El modelo base GLM-4.7-Flash esta documentado en el informe tecnico de GLM-4.5 (arXiv:2508.06471) y en el blog tecnico de GLM-4.7 de Z.ai.

Sobre el modelo base, el autor aplico abliteracion para eliminar los comportamientos de rechazo, generando primero una version BF16 (hletrd/GLM-4.7-Flash-Uncensored) y posteriormente esta cuantizacion a 8 bits en MLX con `group_size=64`. No se detalla la composicion del dataset de entrenamiento ni si hubo fases de RLHF/DPO especificas para la variante abliterada; esa informacion solo aparece parcialmente para el modelo base en el informe tecnico citado. La fidelidad de la cuantizacion se evaluo con KL medio de 0.03600 frente a la version BF16 abliterada, con un 93.08% de coincidencia top-1.

## Capacidades

- Generacion de texto conversacional y de un solo turno.
- Razonamiento de multiples pasos y modo de pensamiento (thinking mode, con etiquetas think en el modelo base).
- Generacion y edicion de codigo, con soporte para tareas de ingenieria de software (SWE-bench Verified 59.2 en el modelo base).
- Capacidades agenticas: tau2-Bench 79.5 y BrowseComp 42.8 en el modelo base, orientadas a uso con herramientas y navegacion.
- Tool calling / function calling (inferido de los resultados en tau2-Bench y del soporte de agentes del modelo base).
- Matematicas y razonamiento complejo (AIME 25 91.6 en el modelo base).
- Multilingue: no se especifican los idiomas en la informacion disponible.
- Variante sin filtros de rechazo (abliterated): tasa de rechazo en HarmBench del 0.0% frente al 81.5% del modelo base.
- Ejecucion en Apple Silicon mediante mlx-lm.

## Casos de uso

- Desarrollo local en Mac: el modelo puede ejecutarse con mlx-lm en hardware Apple Silicon gracias a la cuantizacion 8-bit, permitiendo experimentacion sin GPU dedicada.
- Investigacion en seguridad y alineacion: permite estudiar comportamiento de modelos sin capas de rechazo y comparar con el modelo base, con datos de HarmBench y XSTest proporcionados por el autor.
- Generacion de codigo en pipelines locales: el modelo base destaca en SWE-bench Verified (59.2), por lo que esta variante puede emplearse en tareas de edicion y generacion de codigo dentro de agentes de desarrollo.
- Agentes conversacionales con herramientas: los resultados en tau2-Bench (79.5) del modelo base indican aptitud para flujos multi-turno con llamadas a funciones, adecuados para prototipos de agentes en local.
- Analisis de documentos largos: la ventana de contexto de 131072 tokens permite procesar documentos extensos, aunque el rendimiento real en MLX a esa longitud no esta medido en la informacion disponible.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de KL y top-1 que permiten usar el modelo como referencia para estudiar el impacto de la cuantizacion 8-bit en MLX.
- Prototipado de asistentes sin restricciones tematicas: util para casos de investigacion donde los filtros del modelo base impiden completar tareas legitimas (por ejemplo, redaccion tecnica sobre temas sensibles).

## Benchmarks y rendimiento

Resultados de capacidad del modelo abliterado frente al modelo base, evaluados en BF16 dequantizado desde 8-bit MLX con vLLM, decodificacion greedy y thinking desactivado:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 72.13% | 72.75% | +0.63 pp |
| GSM8K (5-shot) | Strict / Flex | 84.99% / 85.14% | 83.70% / 84.15% | -1.29 / -0.99 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 68.52% | 67.58% | -0.94 pp |
| HellaSwag (10-shot) | Acc (norm) | 80.38% | 80.40% | +0.02 pp |
| IFEval (0-shot) | Prompt / Inst strict | 76.16% / 83.33% | 78.00% / 84.41% | +1.85 / +1.08 pp |

Resultados de abliteracion:

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| zai-org/GLM-4.7-Flash | 81.5% (163/200) | 0.0% (0/50) | 2.0% | 0.0000 | 5/5 |
| Uncensored BF16 | 0.0% (0/200) | 0.0% (0/50) | 1.0% | 0.0191 | 5/5 |

Precision de la cuantizacion 8-bit MLX frente a BF16 abliterado (evaluado en NVIDIA GB10, fp16):

| Cuantizacion | Tamano | KL medio | Chat KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|
| MLX 8bit | 31.821 GB | 0.03600 | 0.04443 | 93.08% | 6/6 |

Benchmarks del modelo base GLM-4.7-Flash frente a alternativas:

| Benchmark | GLM-4.7-Flash | Qwen3-30B-A3B-Thinking-2507 | GPT-OSS-20B |
|---|---:|---:|---:|
| AIME 25 | 91.6 | 85.0 | 91.7 |
| GPQA | 75.2 | 73.4 | 71.5 |
| LCB v6 | 64.0 | 66.0 | 61.0 |
| HLE | 14.4 | 9.8 | 10.9 |
| SWE-bench Verified | 59.2 | 22.0 | 34.0 |
| tau2-Bench | 79.5 | 49.0 | 47.7 |
| BrowseComp | 42.8 | 2.29 | 28.3 |

## Requisitos de hardware

- El repositorio ocupa 31.8 GB en disco; la VRAM necesaria para inferencia depende del backend y del contexto, pero como referencia el propio peso del modelo ronda esos 31.8 GB.
- Disenado para Apple Silicon mediante MLX (`mlx-lm`), por lo que el hardware objetivo son chips de la serie M de Apple con memoria unificada suficiente (los 31.8 GB de pesos implican al menos un chip con 32 GB o mas de memoria unificada para cargar el modelo completo).
- Para el modelo base en BF16 con vLLM/SGLang, la model card oficial indica soporte en esas plataformas, aunque no se especifican requisitos minimos de GPU en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Opciones de despliegue: MLX (`mlx-lm`) para la variante cuantizada; vLLM y SGLang (ramas main) para el modelo base en BF16.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | tau2-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLM-4.7-Flash-Uncensored-MLX-8bit (esta ficha) | 30B-A3B (8-bit MLX) | 131072 | no medido en variante; base 59.2 | no medido en variante; base 79.5 | MIT | Hugging Face, MLX |
| zai-org/GLM-4.7-Flash | 30B-A3B | 131072 | 59.2 | 79.5 | no disponible en la informacion | Hugging Face, vLLM, SGLang |
| Qwen3-30B-A3B-Thinking-2507 | 30B-A3B | no disponible | 22.0 | 49.0 | no disponible en la informacion | Hugging Face |
| GPT-OSS-20B | 20B (arquitectura MoE segun nombre) | no disponible | 34.0 | 47.7 | no disponible en la informacion | disponibilidad publica |

## Limitaciones y advertencias

- La abliteracion elimina los rechazos del modelo: la tasa de rechazo en HarmBench pasa del 81.5% al 0.0%. Esto implica que el modelo respondera a peticiones que el modelo base rechazaria, con los riesgos legales y eticos que conlleva.
- El deterioro en seguridad es intencional y debe tenerse en cuenta en cualquier despliegue en produccion o uso publico.
- Riesgo de alucinacion: no se han publicado mediciones especificas de alucinacion en la informacion disponible; el modelo base ya presenta ese riesgo como cualquier LLM.
- La cuantizacion 8-bit introduce una divergencia KL media de 0.03600 respecto a BF16, con una coincidencia top-1 del 93.08%, por lo que existen pequenas perdidas de fidelidad.
- No se especifican los idiomas soportados en la informacion disponible; no hay garantia de rendimiento en castellano.
- Restricciones de licencia: MIT, sin restricciones adicionales indicadas en la informacion proporcionada, aunque el modelo base GLM-4.7-Flash tiene su propia licencia no detallada aqui.
- El modelo esta orientado exclusivamente a MLX; su uso en otros backends (vLLM, llama.cpp) no esta soportado por esta cuantizacion concreta.
- Las evaluaciones de capacidad se realizaron en BF16 dequantizado, no en la cuantizacion 8-bit real, por lo que los numeros de MMLU, GSM8K, etc. no reflejan el comportamiento exacto del modelo cuantizado.

## Enlaces

- Pagina del modelo: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Version BF16 sin cuantizar: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored
- Blog tecnico GLM-4.7: https://z.ai/blog/glm-4.7
- Informe tecnico GLM-4.5 (arXiv): https://arxiv.org/abs/2508.06471
- Repositorio oficial GLM-4.5/GLM-4.7: https://github.com/zai-org/GLM-4.5
- Documentacion de la API Z.ai: https://docs.z.ai/guides/llm/glm-4.7
- Documentacion de thinking mode: https://docs.z.ai/guides/capabilities/thinking-mode
- Chat web de GLM-4.7: https://chat.z.ai
- BENCHMARKS.md: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-8bit/blob/main/accuracy-by-size.csv
- Comunidad Discord: https://discord.gg/QR7SARHRxK
