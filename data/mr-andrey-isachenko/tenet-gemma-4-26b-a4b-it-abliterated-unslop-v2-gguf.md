# mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF es una cuantización GGUF oficial, publicada por mr-andrey-isachenko (proyecto Tenet Lab), del modelo Tenet-26B-A4B-Gemma4-Unslop-v2, un fine-tune quirúrgico del modelo base google/gemma-4-26B-A4B-it. El objetivo declarado del ajuste es la "de-refusal" y la eliminación de "slop" (respuestas genéricas o de relleno), es decir, reducir los rechazos innecesarios y el estilo verboso típico de los modelos alineados, manteniendo capacidades conversacionales, de código, agentes y uso de herramientas.

Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 25.233.142.046 parámetros totales según los metadatos del Hub y una nomenclatura A4B que indica aproximadamente 4.000 millones de parámetros activos por token. El pipeline declarado es image-text-to-text, por lo que conserva la capacidad multimodal de visión del modelo base, y la model card declara soporte para inglés, chino y ruso. La licencia es Apache-2.0 y los pesos se distribuyen exclusivamente en formato GGUF, lo que permite ejecutarlo con llama.cpp, Ollama, LM Studio y Jan.

Su relevancia práctica radica en que ofrece una alternativa cuantizada con receta de precisión mixta "CKA-protected" (en lugar de un `llama-quantize` uniforme) para desplegar un MoE multimodal de 26B en hardware de consumo, con un ajuste orientado a agentes y tool calling. El repositorio ocupa 103,2 GB y acumula 18.422 descargas en el Hub, aunque no registra likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal image-text-to-text, derivada de google/gemma-4-26B-A4B-it |
| Parametros totales | 25.233.142.046 (metadatos del Hub) |
| Parametros activos | No disponible (la nomenclatura A4B sugiere ~4B activos, sin cifra oficial en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con receta CKA-protected de precisión mixta; disponible al menos Q4_K_M (según el ejemplo de Ollama) |
| Idiomas soportados | en, zh, ru (declarados en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 103,2 GB |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-26B-A4B-it (relacion: quantized) |
| Cuantizado por | mr-andrey-isachenko |

## Arquitectura y entrenamiento

El modelo es una cuantización del fine-tune Tenet-26B-A4B-Gemma4-Unslop-v2, que a su vez parte de google/gemma-4-26B-A4B-it. La arquitectura subyacente es un transformer Mixture of Experts con ~25,2B parámetros totales y aproximadamente 4B activos por token (según la convención A4B del nombre), con capacidad multimodal de imagen y texto. La cuantización no se realizó con un `llama-quantize` uniforme, sino con una receta de precisión mixta denominada CKA-protected, que según el autor protege las capas o tensores más sensibles mediante análisis de similitud de representaciones (CKA, Centered Kernel Alignment) para reducir la degradación de calidad respecto a una cuantización homogénea.

El ajuste "Lancet" (de-refusal / de-slop) se apoya en tres conjuntos de datos publicados por el autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. Este último sugiere entrenamiento con RLVR (Reinforcement Learning with Verifiable Rewards) sobre tareas de SQL e incidentes, y el primero apunta a un entrenamiento contrastivo con anclas triples. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición detallada del dataset, ni de si se aplicaron fases de RLHF, DPO u otras técnicas de alineación adicionales. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, chino y ruso.
- Razonamiento y matemáticas, con resultados declarados en MATH-500 y GSM8K.
- Generación y edición de código, orientada a escenarios de tipo SQL e incidentes según el dataset de RLVR.
- Soporte de tool calling / function calling (etiqueta `tool-use`).
- Flujos agénticos y razonamiento multi-paso (etiquetas `agentic` y `tool-use`).
- Capacidades multimodales de visión: pipeline image-text-to-text (etiqueta `vision`).
- Modo conversacional optimizado para reducir rechazos y respuestas de relleno ("unslop").
- Compatibilidad con endpoints y con el ecosistema GGUF: llama.cpp, Ollama, LM Studio, Jan.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un tono menos restrictivo que el modelo base, lo que reduce fricción en consultas legítimas que otros modelos alineados rechazan por exceso de cautela. La longitud exacta de contexto no está disponible, por lo que conviene validar el límite real antes de desplegar.
- Asistentes de código en pipelines de CI/CD: gracias al soporte de tool calling y a la orientación a agentes, puede invocarse desde un orquestador para generar parches, revisar diffs o ejecutar consultas SQL en herramientas internas.
- Análisis de documentos con imágenes: al conservar el pipeline image-text-to-text, es adecuado para extraer información de capturas, diagramas o documentos escaneados en flujos de back office.
- Agentes de operaciones e incidentes: el dataset Tenet-Incident-SQL-RLVR indica especialización en tareas de diagnóstico con SQL, útil para asistentes que consultan bases de datos de telemetría o tickets.
- Despliegue local en estaciones de trabajo: al estar en GGUF y con cuantización Q4_K_M, puede ejecutarse en GPU de consumo o en Mac con memoria unificada mediante Ollama o LM Studio, sin depender de la nube.
- Generación de contenido multilingüe en inglés, chino y ruso: útil para equipos que necesitan un único modelo para documentación técnica o soporte en esos tres idiomas.
- Evaluación comparativa de ajustes de alineación: investigadores que estudian el efecto de la "de-refusal" y del de-slop pueden usar este modelo como referencia frente al Gemma-4 base en tareas de instrucciones y matemáticas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (fuente: Tenet OpenEvals vLLM; métricas no verificadas):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,879852 |
| IFEval | Instruction-level Strict Accuracy | 0,913669 |
| MATH-500 | Accuracy | 0,87 |
| GSM8K | Strict Match | 0,432904 |
| GSM8K | Accuracy | 0,463988 |
| GSM8K | Flexible Extract | 0,463988 |
| GPQA Diamond | Accuracy | 0,323232 |
| GPQA Diamond | Zero-shot Accuracy | 0,323232 |
| MMLU-Pro | Accuracy | 0,246032 |

No se han publicado en la información disponible resultados de benchmarks comparativos frente al modelo base ni frente a otros modelos, ni métricas de HumanEval, MMLU clásico o tareas multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~25,2B parámetros totales, una cuantización Q4_K_M rondaría aproximadamente 14-16 GB de pesos, más overhead de contexto y de la torre de visión; una Q8 rondaría los 26-27 GB. Estas cifras son estimaciones basadas en el tamaño de parámetros, no datos publicados por el autor.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría esperar que una RTX 4090 (24 GB) ejecute Q4_K_M con contexto moderado, y que A100 40/80 GB o H100 ejecuten cuantizaciones superiores o contextos largos.
- GPU de consumo: probablemente compatible con RTX 4090 y, en cuantizaciones más agresivas, con GPUs de 16 GB; no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama (comando de ejemplo `ollama run hf.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF:Q4_K_M`), LM Studio, Jan y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF | 25,2B totales (~4B activos, MoE) | No disponible | Apache-2.0 | GGUF | Fine-tune de-refusal/de-slop con cuantización CKA-protected |
| google/gemma-4-26B-A4B-it | 25,2B totales (~4B activos, MoE) | No disponible | Apache-2.0 (según el modelo base) | safetensors | Modelo base oficial; alineación estándar y sin de-slop |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF | ~14B (MoE) | No disponible | Apache-2.0 | GGUF | Variante v4 más pequeña (~9,66 GiB en Q4_K_M) del mismo autor |
| Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF | ~4B (edge VLM) | No disponible | Apache-2.0 | GGUF | Variante edge (~4,97 GiB) para GPUs pequeñas o Mac |

La comparativa con modelos de otros fabricantes (Qwen, Llama, Mistral) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Al tratarse de un ajuste de "de-refusal", el modelo puede producir respuestas que el modelo base rechazaría; es responsabilidad del desplegador aplicar sus propias salvaguardas y políticas de contenido.
- Riesgo de alucinación no cuantificado: no hay benchmarks de fidelidad ni de tasas de alucinación en la información disponible.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados; además, GSM8K (0,46 de accuracy) y MMLU-Pro (0,246) son valores bajos que conviene contrastar antes de usar el modelo en tareas de razonamiento exigentes.
- La cuantización GGUF introduce pérdida de precisión adicional respecto al fine-tune original en safetensors; la receta CKA-protected mitiga pero no elimina este efecto.
- Contexto máximo no documentado: no se puede asumir una ventana larga sin validación empírica.
- Idiomas limitados a inglés, chino y ruso según la model card; el español no está declarado como soportado.
- Licencia Apache-2.0: permisiva para uso comercial, pero conviene revisar las condiciones del modelo base google/gemma-4-26B-A4B-it y de los datasets empleados.
- El repositorio ocupa 103,2 GB, lo que implica un coste de almacenamiento y descarga considerable si se quieren varias cuantizaciones.
- No hay likes ni verificación de terceros en el Hub; el proyecto es de un autor individual y la documentación depende de sus propias evaluaciones.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Fine-tune original: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- DOI del informe de sistemas: https://doi.org/10.5281/zenodo.24845085
- DOI del paper v4: https://doi.org/10.5281/zenodo.24945467
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Colección HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
