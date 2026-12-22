# mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1

## Resumen

Tenet-8B-Llama3.1-Unslop-v1 es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.1-8B-Instruct` desarrollado por el autor independiente mr-andrey-isachenko dentro de su familia Tenet v1. El modelo aplica un proceso que el autor denomina "Lancet" de eliminación quirúrgica de rechazos (de-refusal) y de "slop" (texto genérico de relleno), y se finaliza con un entrenamiento GRPO con compuertas ("gated unslop GRPO") antes de exportarse como checkpoint FP8 (E4M3) listo para proveedores de inferencia.

La propuesta es relevante porque busca un modelo de 8B parámetros con comportamiento conversacional más directo, menor tasa de rechazos y menor verbosidad vacía, manteniendo compatibilidad total con el ecosistema estándar: no requiere código personalizado, ni `trust_remote_code`, ni `auto_map`, y se puede desplegar directamente en vLLM, proveedores de OpenRouter, GGUF y MLX. El autor publica además un informe técnico con DOI, un repositorio en GitHub, un benchmark propio (`SecGym-Eval`) y resultados declarados en IFEval, GSM8K y EQ-Bench Creative Writing & Slop.

El modelo está orientado a uso conversacional, agentes, tool calling y código, con soporte declarado para inglés, chino y ruso. La licencia es Apache-2.0 según la model card, aunque el modelo base es Llama 3.1, lo que introduce una advertencia importante sobre la licencia efectiva de los pesos derivados (ver la sección de limitaciones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 3.1 8B Instruct) |
| Parametros totales | 8B (según el nombre del modelo y el modelo base; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.1 8B soporta hasta 128K, pero el autor no lo declara) |
| Tipos de cuantizacion | FP8 (E4M3) en el checkpoint principal; GGUF disponible en el repo |
| Idiomas soportados | Inglés (en), chino (zh), ruso (ru) |
| Licencia | Apache-2.0 (declarada en la model card; ver limitaciones respecto al modelo base) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8B parámetros con atención por cabezas agrupadas (GQA) y RoPE. Sobre esa base, el autor aplica su motor "Lancet", descrito como una técnica de proyección bidireccional con preservación de norma ("bi-projected norm-preserving") para eliminar direcciones de rechazo sin degradar la capacidad del modelo, en lugar de una abliteración ingenua. Posteriormente se realiza un ajuste con GRPO (Group Relative Policy Optimization) con compuertas para reducir "slop" (verbosidad genérica) y refuerzo de comportamientos de agente y tool use.

Los datasets declarados en la model card son `mr-andrey-isachenko/Tenet-Contrast-TriAnchor`, `mr-andrey-isachenko/Tenet-Unslop-Arena-Bench` y `mr-andrey-isachenko/Tenet-Incident-SQL-RLVR`, lo que sugiere un pipeline mixto de datos de contraste, evaluación de estilo/unslopping y RLVR sobre tareas SQL de incidentes. No se especifican el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases adicionales de DPO o RLHF más allá del GRPO mencionado. El checkpoint final se exporta en FP8 (E4M3) sin código personalizado, lo que facilita su integración en motores de inferencia estándar.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (con resultados declarados en GSM8K).
- Generación de código y tareas de programación (etiqueta `coding`).
- Tool calling y function calling (etiqueta `tool-use`).
- Comportamiento agéntico y razonamiento multi-paso (etiqueta `agentic`).
- Reducción de rechazos y de "slop" en respuestas (objetivo principal del ajuste "Unslop").
- Capacidades multilingües declaradas en inglés, chino y ruso.
- Compatibilidad con despliegue en vLLM, OpenRouter, GGUF y MLX sin código personalizado.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- **Agentes de atención al cliente**: el modelo está ajustado para reducir rechazos y respuestas evasivas, lo que resulta adecuado para conversaciones multi-turno donde se requiere dar información directa; la etiqueta `conversational` y el ajuste "Unslop" apuntan a este escenario.
- **Integración en pipelines de código con tool calling**: al soportar function calling y estar etiquetado como `coding` y `tool-use`, puede integrarse en flujos de CI/CD o asistentes de desarrollo que invocan herramientas externas.
- **Automatización de consultas SQL en respuesta a incidentes**: el dataset `Tenet-Incident-SQL-RLVR` sugiere entrenamiento específico en tareas SQL de incidentes, útil para asistentes de operaciones que generan y depuran consultas.
- **Generación de contenido creativo sin relleno**: el resultado de EQ-Bench Creative Writing & Slop con tasa de slop y rechazo 0.0 lo hace candidato para tareas de escritura donde se penaliza el texto genérico.
- **Despliegue en proveedores de inferencia gestionados**: el checkpoint FP8 (E4M3) y la compatibilidad con OpenRouter y vLLM permiten servirlo en infraestructura gestionada sin pasos de conversión adicionales.
- **Asistentes multilingües para inglés, chino y ruso**: el soporte declarado de estos tres idiomas permite usarlo en productos con audiencia en esos mercados, aunque no se detalla la calidad por idioma.
- **Evaluación de seguridad y abliteración**: el autor publica un "FP8 & Abliteration Inspector Space" y el benchmark `SecGym-Eval`, por lo que el modelo también sirve como objeto de estudio para investigar técnicas de de-refusal y sus efectos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`, fuente "Tenet OpenEvals (vLLM)"):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0.60 |
| IFEval | Instruction-level Strict Accuracy | 0.7333 |
| GSM8K | Strict Match | 0.70 |
| GSM8K | Accuracy | 0.70 |
| GSM8K | Flexible Extract | 0.7333 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0.0 |

El autor declara además haber quedado en primera posición (`50 HP`) en "Model Fight — Card 16 (2026-11-20)", división Majors, por delante de `Llama-3.1-8B`, `Mistral-7B`, `Gemma-3-12B`, `Qwen3-14B` y `GPT-OSS-20B`, con 24/24 artefactos clasificables y 20/24 escapes. Estos datos proceden de una evaluación de terceros enlazada en la model card, pero no se acompañan de la tabla completa de métricas por modelo en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia basada en el tamaño del modelo (8B), el checkpoint FP8 (E4M3) ocuparía aproximadamente 8 GB de pesos, y las versiones GGUF cuantizadas podrían reducirse por debajo de 6 GB, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible en la información proporcionada. El repositorio incluye un notebook de Colab para T4, lo que indica que el modelo puede ejecutarse en una GPU de 16 GB en al menos una configuración cuantizada.
- Cabe en GPU de consumo: el notebook de Colab T4 sugiere que sí en configuraciones cuantizadas; no se detallan modelos concretos de GPU de consumo.
- Opciones de despliegue: vLLM, OpenRouter, GGUF (llama.cpp y derivados), MLX, transformers. El autor incluye una CLI `tenet-lab` con comandos `tenet fit`, `tenet inspect` y `tenet compact` para dimensionar VRAM y compactar el modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-8B-Llama3.1-Unslop-v1 | 8B | No disponible | IFEval 0.60 / GSM8K 0.70 / Slop & Refusal 0.0 | Apache-2.0 (declarada) | Hugging Face, GGUF, FP8 |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K (según el modelo base) | No disponible en la información proporcionada | Llama 3.1 Community License | Hugging Face |
| Mistral-7B | 7B | No disponible | No disponible en la información proporcionada | Apache-2.0 (según versión) | Hugging Face |
| Qwen3-14B | 14B | No disponible | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |

La comparativa se limita a los modelos mencionados por el autor en su evaluación "Model Fight". No se dispone de métricas comparativas detalladas en la información proporcionada, por lo que la comparación de rendimiento no puede establecerse con rigor.

## Limitaciones y advertencias

- **Licencia efectiva**: la model card declara Apache-2.0, pero el modelo base es `meta-llama/Llama-3.1-8B-Instruct`, sujeto a la Llama 3.1 Community License. Los pesos derivados de Llama 3.1 están sujetos a las condiciones de esa licencia (incluida la cláusula de usuarios de más de 700 millones de usuarios mensuales), por lo que la declaración Apache-2.0 debe verificarse antes de uso comercial.
- **Resultados no verificados**: todos los benchmarks del `model-index` tienen `verified: false` y proceden del propio autor.
- **Sesgos conocidos**: no se documentan sesgos específicos en la información disponible. El ajuste de de-refusal puede aumentar la probabilidad de respuestas a solicitudes sensibles que el modelo base rechazaría, lo que supone un riesgo de seguridad en producción.
- **Alucinación**: no se publican métricas de fidelidad factual ni de tasa de alucinación.
- **Contexto e idiomas**: no se declara la longitud de contexto efectiva del ajuste; los idiomas soportados son solo inglés, chino y ruso, sin evaluación por idioma.
- **Madurez del proyecto**: el modelo tiene 1 like y 3913 descargas en el momento de la consulta, y procede de un autor individual; no hay evidencia de validación independiente más allá de la evaluación "Model Fight" enlazada.
- **Uso en producción**: la combinación de de-refusal agresivo y ausencia de métricas de seguridad verificadas recomienda evaluar el modelo en el dominio concreto antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab (T4): https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Informe técnico (DOI): https://doi.org/10.5281/zenodo.24845085
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
- Colección Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Space de inspección FP8 y abliteración: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Discusión Model Fight Card 16: https://onlymodels.gg/cards/2026-11-20.html
- Discusión en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1/discussions/1
