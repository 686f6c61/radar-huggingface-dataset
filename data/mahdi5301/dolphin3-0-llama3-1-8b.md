# mahdi5301/Dolphin3.0-Llama3.1-8B

## Resumen

Dolphin3.0-Llama3.1-8B es un ajuste fino por instrucciones (SFT) del modelo base meta-llama/Llama-3.1-8B, publicado en Hugging Face por el usuario mahdi5301 como réplica del modelo homónimo de Cognitive Computations (Eric Hartford y colaboradores). El objetivo declarado de la serie Dolphin es ofrecer un modelo generalista local y "dirigible" por el propietario del sistema, sin alineamiento impuesto, orientado a código, matemáticas, uso agéntico y function calling.

Se trata de un transformer decoder-only de 8.030.277.632 parámetros en formato safetensors, con ventana de contexto heredada del modelo base (128.000 tokens según la arquitectura Llama 3.1, no documentada explícitamente en la ficha del repositorio). El repositorio ocupa 16,1 GB y se distribuye bajo licencia llama3.1, con idioma declarado únicamente inglés. Su relevancia actual es limitada: el modelo se creó y actualizó el mismo día, acumula 0 descargas y 1 like, y no incluye pipeline declarado ni documentación técnica propia más allá de la model card heredada.

La ficha se limita a los datos disponibles en el repositorio y en la model card; aquellos campos no documentados se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parámetros totales | 8.030.277.632 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la ficha (modelo base Llama 3.1: 128.000 tokens) |
| Tipos de cuantización | No disponible en la ficha (compatible con cuantización estándar de Llama 3.1: GGUF, AWQ, GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo sobre meta-llama/Llama-3.1-8B, un transformer decoder-only denso con atención por ventanas y RoPE. No hay innovaciones arquitectónicas propias: el repositorio no introduce cambios estructurales respecto al modelo base y no documenta hiperparámetros de entrenamiento (learning rate, número de pasos, tokens vistos, tamaño de lote), ni si se aplicó DPO, RLHF o fusión de checkpoints. Los tags de la ficha indican únicamente el pipeline safetensors, la librería llama y el idioma inglés.

Los datasets declarados en la model card son una mezcla SFT heredada de la receta de Dolphin 3.0: opc-sft-stage1 y opc-sft-stage2 (OpenCoder), orca-agentinstruct-1M-v1, orca-math-word-problems-200k, hermes-function-calling-v1, NuminaMath-CoT, NuminaMath-TIR, tulu-3-sft-mixture, dolphin-coder, smoltalk, samantha-data, CodeFeedback-Filtered-Instruction y Code-Feedback. No se publica el número total de tokens de entrenamiento ni la proporción por dominio, y tampoco se indica si el autor mahdi5301 reprodujo la receta original de Cognitive Computations o una submuestra.

## Capacidades

- Generación de texto general en inglés.
- Razonamiento matemático con datos de entrenamiento procedentes de NuminaMath-CoT, NuminaMath-TIR y orca-math-word-problems.
- Generación y edición de código, con mezcla de OpenCoder, CodeFeedback y dolphin-coder.
- Soporte declarado de tool calling / function calling vía el dataset hermes-function-calling-v1.
- Datos agénticos y de instrucciones multi-paso vía orca-agentinstruct-1M-v1.
- Seguimiento de instrucciones evaluado con IFEval a 0-shot.
- Capacidades multilingües: limitadas al inglés según los metadatos (el modelo base sí tiene multilingüismo amplio, pero la ficha declara solo "en").
- Modo de razonamiento explícito o etiquetas think: no disponible en la ficha.
- Capacidades de visión o audio: no soportadas (modelo exclusivamente de texto).

## Casos de uso

- Generación de código local sin dependencia de API: el modelo puede emplearse con llama.cpp u Ollama en una estación de desarrollo para autocompletar y refactorizar código en inglés, aprovechando los datos de entrenamiento procedentes de OpenCoder y CodeFeedback.
- Asistente de matemáticas simbólicas y de problemas verbales: el entrenamiento con NuminaMath-CoT le permite resolver problemas paso a paso en inglés, útil como componente de un pipeline educativo o de validación de soluciones.
- Integración de function calling en herramientas internas: el dataset hermes-function-calling-v1 habilita la generación de llamadas a funciones estructuradas, lo que permite invocar APIs locales o de terceros en flujos automatizados.
- Flujos agénticos acotados: al disponer de datos de orca-agentinstruct, puede encadenar instrucciones multi-paso en tareas controladas, por ejemplo consulta de base de datos, generación de un script y validación sintáctica.
- Procesamiento batch de documentación técnica en inglés: gracias a los 128.000 tokens de contexto heredados del base (no documentados en la ficha), es apto para resumir o extraer información de ficheros extensos si se despliega con suficiente VRAM.
- Sustitución de modelos cerrados en entornos con soberanía de datos: al ser un modelo local bajo licencia llama3.1, permite a un equipo mantener el control del prompt del sistema y de los registros sin filtrar consultas a terceros.
- Prototipado de asistentes conversacionales en inglés para validación interna antes de recurrir a modelos de mayor tamaño o a APIs comerciales.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (source: Open LLM Leaderboard, no verificados):

| Benchmark | Modalidad | Métrica | Resultado |
|---|---|---|---|
| IFEval | 0-shot | averaged accuracy | 76,21 |
| BBH | 3-shot | acc_norm | 27,63 |
| MATH Lvl 5 | 4-shot | exact match | 10,50 |
| GPQA | 0-shot | acc_norm | 4,36 |
| MuSR | 0-shot | acc_norm | 8,97 |
| MMLU-PRO | 5-shot | accuracy | 22,13 |

No se han publicado en la información disponible resultados de HumanEval, GSM8K, MMLU clásico, ARC ni de benchmarks de código adicionales. Todas las métricas figuran como no verificadas.

## Requisitos de hardware

- Inferencia en FP16/BF16: aproximadamente 16 GB de VRAM, por lo que requiere GPUs de gama alta o dos GPUs consumer de 12-16 GB con sharding.
- Cuantización 8 bits: alrededor de 8-9 GB de VRAM; cabe en una RTX 4090, RTX 4080 o incluso RTX 3080 de 12 GB.
- Cuantización 4 bits (GGUF Q4_K_M, AWQ o GPTQ): alrededor de 5-6 GB de VRAM; cabe en RTX 3090, RTX 4090, RTX 3060 12 GB e incluso en placas Apple Silicon con 16 GB de memoria unificada.
- Cuantización 4 bits con contexto reducido: puede ejecutarse en CPU con 16 GB de RAM, a costa de una latencia mucho mayor.
- GPUs recomendadas para producción: L40S, A100 40 GB, H100 80 GB o RTX 6000 Ada, con margen para KV cache de contexto largo.
- Despliegue: compatible con vLLM, TGI, llama.cpp, Ollama, LM Studio y Transformers (los repositorios derivados en GGUF no están referenciados en la ficha, deben cuantizarse a partir de los safetensors).
- Latencia y throughput: no disponibles en la información proporcionada.
- Impacto de contexto largo: si se utilizan los 128.000 tokens del modelo base, la KV cache puede consumir múltiples GB adicionales de VRAM en función del batch y de la cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento (según la ficha del modelo analizado) |
|---|---|---|---|---|---|
| mahdi5301/Dolphin3.0-Llama3.1-8B | 8,03 B | No disponible (base: 128k) | llama3.1 | Repo HF, 0 descargas, 1 like | IFEval 76,21; MMLU-PRO 22,13; BBH 27,63; MATH Lvl 5 10,50 |
| cognitivecomputations/Dolphin3.0-Llama3.1-8B | 8,03 B | No disponible en la información proporcionada | llama3.1 | Repo HF del autor original | Mismo origen de la receta; resultados oficiales no disponibles en esta búsqueda |
| meta-llama/Llama-3.1-8B | 8,03 B | 128.000 tokens | llama3.1 | Repo HF oficial | Benchmark oficial disponible; no comparable en la información proporcionada |
| Llama-3.1-8B-Instruct | 8,03 B | 128.000 tokens | llama3.1 | Repo HF oficial | Benchmark oficial disponible; no comparable en la información proporcionada |

No se dispone de datos comparativos suficientes para contrastar cifras de rendimiento con los modelos alternativos mencionados en el alcance de esta ficha.

## Limitaciones y advertencias

- Sesgos: al ser un fine-tuning con datos mezclados y sin documentación de filtrado, no se dispone de análisis de sesgos; la ausencia de alineamiento estricto (filosofía Dolphin) puede facilitar respuestas no filtradas en producción.
- Alucinación: los resultados declarados en BBH (27,63), MMLU-PRO (22,13) y GPQA (4,36) indican una fiabilidad limitada en tareas de razonamiento avanzado y conocimiento científico; conviene no usarlo como fuente de verdad sin validación.
- Contexto: aunque el modelo base soporta 128.000 tokens, la ficha del fine-tuning no documenta si la capacidad se preserva tras el entrenamiento; no debe asumirse.
- Idioma: los metadatos declaran solo inglés, por lo que la calidad en castellano u otros idiomas no está garantizada.
- Licencia llama3.1: impone restricciones a usuarios con más de 700 millones de usuarios activos mensuales, obliga a incluir aviso de licencia y a ignorar la política de uso aceptable del modelo base; revisar antes de uso comercial.
- Riesgo de atribución: el autor mahdi5301 no es el equipo original de Cognitive Computations; las métricas están marcadas como no verificadas y el número de descargas es 0, por lo que el modelo no cuenta ni con validación comunitaria ni con mantenimiento evidenciado.
- Formato: sólo safetensors publicados; no hay cuantizaciones GGUF, AWQ ni GPTQ oficiales en el repositorio, lo que implica trabajo previo de conversión para despliegues ligeros.
- Reproducibilidad: no se documentan hiperparámetros, datos exactos por dominio ni número de tokens de entrenamiento, de modo que no es posible reproducir el resultado.
- Sin pipeline declarado en la ficha, por lo que la configuración de inferencia (chat template, eos_token) debe tomarse de la del modelo base Llama 3.1 y validarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mahdi5301/Dolphin3.0-Llama3.1-8B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Colección Dolphin 3.0 (referencia en la model card): https://huggingface.co/collections/cognitivecomputations/dolphin-30-677ab47f73d7ff66743979a3
- Perfil del autor original de la receta: https://huggingface.co/ehartford
- Organización Cognitive Computations: https://huggingface.co/cognitivecomputations
- Open LLM Leaderboard (origen de las métricas declaradas): https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard
- Discord de Cognitive Computations: https://discord.gg/cognitivecomputations
- Datasets citados: https://huggingface.co/datasets/OpenCoder-LLM/opc-sft-stage1 , https://huggingface.co/datasets/OpenCoder-LLM/opc-sft-stage2 , https://huggingface.co/datasets/microsoft/orca-agentinstruct-1M-v1 , https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k , https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1 , https://huggingface.co/datasets/AI-MO/NuminaMath-CoT , https://huggingface.co/datasets/AI-MO/NuminaMath-TIR , https://huggingface.co/datasets/allenai/tulu-3-sft-mixture , https://huggingface.co/datasets/cognitivecomputations/dolphin-coder , https://huggingface.co/datasets/HuggingFaceTB/smoltalk , https://huggingface.co/datasets/cognitivecomputations/samantha-data , https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction , https://huggingface.co/datasets/m-a-p/Code-Feedback
- Licencia Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B/blob/main/LICENSE
