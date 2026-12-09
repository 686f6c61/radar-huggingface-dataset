# amd/Qwen3.8-Flash-Next-Quark-MXFP4

## Resumen

Qwen3.8-Flash-Next-Quark-MXFP4 es una versión cuantizada del modelo multimodal Qwen3.8-Flash-Next de Qwen, publicada por AMD a través de su herramienta de optimización AMD-Quark. El checkpoint reduce a MXFP4 (formato de coma flotante de 4 bits definido por OCP) todos los expertos MoE del modelo de lenguaje, incluido el experto compartido, mientras que el resto de componentes (atención completa, proyecciones de atención lineal de estilo Mamba, cabeza MTP, routers, torre de visión, mixers de hiperconexión y `lm_head`) se mantienen en bf16. Con 119.484.039.059 parámetros totales y un repositorio de 182,3 GB, es un modelo de gran escala orientado a despliegue en hardware AMD Instinct MI350 y MI355.

El modelo resuelve el problema de servir un modelo multimodal de razonamiento de gran tamaño con requisitos de memoria reducidos y pérdida de precisión mínima: en los benchmarks publicados por AMD, la diferencia frente al modelo original en bf16 es inferior a un punto en la mayoría de tareas, con alguna excepción notable como DeepSWE v1.1 (61,06 frente a 56,64). Es relevante ahora porque demuestra que la cuantización MXFP4 de extremo a extremo sobre arquitecturas MoE híbridas es viable en producción con vLLM sobre ROCm.

La arquitectura subyacente es `Qwen4ExpForConditionalGeneration`, con entrada de texto, imagen y vídeo y salida de texto. La licencia es "other", con enlace a un fichero LICENSE propio del repositorio, y el único idioma declarado es inglés. La librería es transformers (5.16.1) y el motor de inferencia recomendado es vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4ExpForConditionalGeneration (transformer MoE híbrido con atención lineal estilo Mamba, torre de visión, cabeza MTP y mixers de hiperconexión) |
| Parámetros totales | 119.484.039.059 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 estático en pesos de expertos MoE; MXFP4 dinámico en activaciones de expertos MoE; resto en bf16 |
| Idiomas soportados | en |
| Licencia | other (enlace a LICENSE en el repositorio) |
| Formato de pesos | safetensors |
| Hardware soportado | AMD MI350 / MI355 |
| ROCm | 7.2.3 |
| PyTorch | 2.12.0+git6bbd260 |
| Transformers | 5.16.1 |
| Motor de inferencia | vLLM |
| Optimizador de cuantización | AMD-Quark V0.13 |
| Tamaño del repositorio | 182,3 GB |
| Modalidades de entrada | texto, imagen, vídeo |
| Modalidad de salida | texto |

## Arquitectura y entrenamiento

El checkpoint no se ha reentrenado: es una cuantización post-entrenamiento del modelo base Qwen/Qwen3.8-Flash-Next aplicada con AMD-Quark V0.13. La arquitectura del modelo base es `Qwen4ExpForConditionalGeneration`, un transformer con mezcla de expertos (MoE) que combina atención completa con proyecciones de atención lineal de estilo Mamba, e incorpora componentes adicionales como una cabeza MTP (multi-token prediction), routers con puertas separadas para expertos enrutados y expertos compartidos, un camino PLE basado en n-gramas, mixers de hiperconexión y una torre de visión para el procesamiento de imágenes y vídeo.

La cuantización afecta exclusivamente a los pesos y activaciones de los expertos MoE (tanto enrutados como compartidos), que pasan a OCP MXFP4. Se excluyen explícitamente de la cuantización `lm_head`, las puertas del router (`*mlp.gate`), la puerta del experto compartido, la cabeza MTP, la torre visual, los mixers de hiperconexión, el camino PLE, las proyecciones de atención lineal y las proyecciones de autoatención. El script de cuantización usa `SplitFusedExperts` para descomponer `gate_up_proj` y `down_proj` antes de cuantizar. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base, ya que la model card no los detalla.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable a través del parser `qwen3` en vLLM.
- Comprensión de imágenes y vídeo (pipeline image-text-to-text), evaluada en MMMU Pro en sus variantes estándar y vision.
- Razonamiento matemático de alto nivel, con resultados en AIME26 y GSM8K.
- Generación y razonamiento sobre código, evaluado en SciCode y DeepSWE v1.1.
- Tool calling y function calling, con soporte nativo en vLLM mediante `--enable-auto-tool-choice` y el parser `qwen3_coder`.
- Capacidad de agente y razonamiento multi-paso, evidenciada por las evaluaciones de DeepSWE v1.1.
- Soporte de contexto largo en la práctica: las configuraciones de evaluación usan `max_tokens` de hasta 131.072 en generación.
- Capacidad de predicción multi-token mediante la cabeza MTP (mantenida en bf16).
- Multilingüismo limitado: solo inglés declarado.

## Casos de uso

- Razonamiento matemático asistido: el modelo obtiene 96,5 en GSM8K y 98,33 en AIME26, por lo que es adecuado para tutorización matemática, verificación de demostraciones y generación de problemas resueltos con trazas de razonamiento largas.
- Agentes de ingeniería de software: con 56,64 en DeepSWE v1.1 y soporte de tool calling, puede integrarse en pipelines que resuelven issues reales sobre repositorios, ejecutan tests y aplican parches de forma autónoma.
- Análisis de documentación técnica con imágenes: al aceptar imagen y vídeo como entrada, sirve para extraer información de diagramas de arquitectura, capturas de pantalla, gráficos y documentación escaneada, con resultados de 80,00 en MMMU Pro standard.
- Asistencia científica y QA experto: sus 91,67 en GPQA Diamond lo hacen apto para responder preguntas de nivel posgrado en física, química y biología, siempre con revisión humana dado el riesgo de alucinación.
- Generación de código en producción: con 48,58 en SciCode (subproblem) y tool calling habilitado, puede integrarse en pipelines de CI/CD para generar código científico, completar funciones y validar resultados contra sandboxes de ejecución.
- Evaluación de instrucciones complejas: 82,67 en IFBench indica buen seguimiento de restricciones múltiples, útil para sistemas de extracción estructurada, formateo de datos y generación de informes con requisitos estrictos de formato.
- Procesamiento de contexto largo: con 80,63 en AA-LCR (mean@16), es adecuado para resumir y razonar sobre documentos extensos, contratos o transcripciones de reuniones en una sola pasada.
- Atención al cliente automatizada multi-turno: combinando comprensión de imágenes (capturas de error, productos) y tool calling para consultar sistemas internos, puede gestionar conversaciones con contexto amplio y derivar a agentes humanos cuando sea necesario.

## Benchmarks y rendimiento

Resultados publicados por AMD, comparando el modelo cuantizado con el original en bf16. Evaluados con vLLM, EvalScope 1.14.1 y lm-evaluation-harness.

| Benchmark | Qwen3.8-Flash-Next (bf16) | Quark-MXFP4 (este modelo) |
|---|---|---|
| GSM8K (5-shot) | 96,8 | 96,5 |
| GPQA Diamond (mean@8) | 91,67 | 91,67 |
| AIME26 (mean@16) | 99,17 | 98,33 |
| MMMU Pro, standard (mean@1) | 79,65 | 80,00 |
| MMMU Pro, vision (mean@1) | 78,38 | 77,40 |
| SciCode, subproblem (mean@8) | 49,01 | 48,58 |
| AA-LCR (mean@16) | 78,50 | 80,63 |
| IFBench (mean@5) | 83,27 | 82,67 |
| DeepSWE v1.1 (mean@3) | 61,06 | 56,64 |

La degradación es mínima en la mayoría de tareas (por debajo de un punto) y el modelo cuantizado incluso supera al original en MMMU Pro standard y AA-LCR. La mayor pérdida se concentra en DeepSWE v1.1, con una caída de 4,42 puntos. AMD advierte que los resultados pueden variar entre ejecuciones.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 182,3 GB en safetensors, por lo que la inferencia requiere al menos esa cantidad de memoria más overhead de activaciones y caché KV. Con 119,5 mil millones de parámetros totales, no cabe en GPUs de consumo.
- GPU recomendadas: AMD Instinct MI350 o MI355, el hardware para el que está validado el checkpoint. La configuración de referencia usa `--tensor-parallel-size 2` con `--gpu-memory-utilization 0.90`, lo que implica al menos dos aceleradores de esa familia.
- Para DeepSWE v1.1 se recomienda `--tensor-parallel-size 4 --enable-expert-parallel`, es decir, cuatro aceleradores.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU consumer; el tamaño del checkpoint lo impide incluso con cuantización adicional.
- Opciones de despliegue: vLLM sobre ROCm 7.2.3 con la imagen `vllm/vllm-openai-rocm:nightly-83c078d955cd6e0c63d3b12abe669c8de936a370`. Se recomienda activar `VLLM_USE_RUST_FRONTEND=1`, `VLLM_ROCM_USE_AITER=1`, `VLLM_ROCM_USE_AITER_FUSION_SHARED_EXPERTS=1`, `AITER_USE_FLYDSL_MOE_SORTING=1` y `--gdn-prefill-backend aiter_flydsl`.
- Latencia y throughput: no disponible. La model card no publica métricas de latencia ni de tokens por segundo; solo se indica `--max-num-seqs 256` y `--enable-prefix-caching` como configuración de referencia.
- No se documenta soporte para llama.cpp, Ollama, TGI ni otras herramientas fuera del stack ROCm/vLLM.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| amd/Qwen3.8-Flash-Next-Quark-MXFP4 | 119,48 B | no disponible | other | Hugging Face, safetensors | Cuantizado MXFP4 en expertos MoE, validado en MI350/MI355 |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Hugging Face | Modelo base en bf16; sirve de referencia de precisión en los benchmarks |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre otros modelos comparables en la documentación proporcionada |

La comparación cuantitativa más directa es contra el modelo base, con las diferencias recogidas en la sección de benchmarks. No se han proporcionado datos de otros modelos de la misma categoría para establecer una comparativa adicional.

## Limitaciones y advertencias

- Pérdida de precisión por cuantización: DeepSWE v1.1 cae 4,42 puntos respecto al bf16 (61,06 a 56,64), lo que puede afectar a tareas de agente sobre repositorios reales.
- Riesgo de alucinación: es un modelo de razonamiento de gran escala; los resultados en GPQA y AIME no garantizan corrección factual en dominios abiertos. Requiere verificación humana en producción.
- Idiomas: solo se declara inglés. No hay garantía de calidad en castellano ni en otros idiomas, aunque el modelo base pudiera tener capacidades adicionales no documentadas.
- Licencia "other": las condiciones de uso comercial dependen del fichero LICENSE del repositorio y, en última instancia, de la licencia del modelo base Qwen3.8-Flash-Next. Es imprescindible revisarlas antes de un despliegue comercial.
- Dependencia de hardware: el checkpoint está validado exclusivamente para AMD MI350/MI355 con ROCm 7.2.3, PyTorch 2.12.0 y Transformers 5.16.1. No se documenta compatibilidad con CUDA ni con GPUs NVIDIA.
- Dependencia de versiones concretas de vLLM y de la imagen nightly indicada; cambios de versión pueden alterar el rendimiento o el comportamiento del parser.
- Contexto máximo no documentado: aunque las evaluaciones usan hasta 131.072 tokens de generación, la longitud de contexto oficial no aparece en la información disponible.
- Resultados variables: AMD advierte explícitamente de que los resultados pueden variar entre ejecuciones, especialmente en benchmarks con mean@N.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amd/Qwen3.8-Flash-Next-Quark-MXFP4
- Licencia: https://huggingface.co/amd/Qwen3.8-Flash-Next-Quark-MXFP4/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Documentación de AMD-Quark: https://quark.docs.amd.com/latest/index.html
- Documentación de vLLM: https://docs.vllm.ai/en/latest/
- Receta de vLLM para Qwen3.8-Flash-Next en MI355X: https://recipes.vllm.ai/Qwen/Qwen3.8-Flash-Next?hardware=mi355x&variant=bf16&frontend=rust
- EvalScope: https://evalscope.readthedocs.io/en/latest/
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
