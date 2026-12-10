# mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2

## Resumen

Tenet-8B-Qwen3-Unslop-v2 es un ajuste fino del modelo Qwen3-8B desarrollado por un laboratorio de investigación independiente (mr-andrey-isachenko / tenet-lab). El modelo se presenta como el buque insignia de la familia Tenet v2 y está orientado a razonamiento con cadena de pensamiento, uso de herramientas, generación de código y SQL, y conversación multi-turno. Cuenta con 8.190.735.360 parámetros en formato safetensors y un repositorio de 26,8 GB que incluye pesos en safetensors y GGUF.

El autor describe un proceso de "cirugía Lancet" segmentada por fases sobre Qwen3-8B, combinando anclas de autocorrección de CoT (etiquetas think), razonamiento y herramientas/SQL, junto con GRPO con compuerta calibrada por longitud y doble ventana. También publica una receta de cuantización GGUF protegida por CKA (i1-CKA-Q4_K_M) y afirma superar 10 de 10 puertas de calidad de su propio pipeline de evaluación.

La relevancia del modelo radica en su enfoque en la eliminación de "slop" y rechazos innecesarios, la integridad de las etiquetas think y el soporte declarado de tool calling y SQL de solo lectura, con licencia Apache 2.0 y disponibilidad en vLLM, llama.cpp y Ollama. No obstante, los benchmarks y métricas proceden del propio autor y no están verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-8B soporta contexto nativo de 32.768 tokens, ampliable; el autor no lo declara) |
| Tipos de cuantizacion | GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; pesos originales en safetensors y variante FP8 E4M3 |
| Idiomas soportados | en, zh, ru (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, FP8 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 8B parámetros, y aplica un proceso que el autor denomina "Tri-Anchor Lancet surgery" segmentado por fases. Este proceso combina anclas de autocorrección de la cadena de pensamiento (etiquetas think), anclas de razonamiento y anclas de herramientas/SQL, con el objetivo de preservar la coherencia del razonamiento mientras se eliminan comportamientos de rechazo y "slop". El ajuste se realiza mediante GRPO (Group Relative Policy Optimization) con doble ventana y calibración de longitud, según la model card.

El autor menciona el uso de tres conjuntos de datos propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. Declara métricas internas como 100 % de integridad de etiquetas think, 0,0 % de colapso de longitud, 0,0 % de slop/rechazo, 6/6 en SQL de solo lectura, 100 % de tasa de superación de "unslop", 2,72 % de re-fuga en el subespacio FP8 E4M3 y un Crest-Factor de fila de 4,37 (por debajo de 25,0). No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de los nombres citados. La model card advierte que las cuantizaciones uniformes de terceros degradan la ortogonalidad del subespacio Lancet, por lo que recomienda usar la escalera GGUF oficial protegida por CKA.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con cadena de pensamiento explícita mediante etiquetas think, con integridad declarada del 100 %.
- Razonamiento matemático y resolución de problemas (GSM8K, MATH-500).
- Generación de código y soporte de tool calling / function calling.
- Generación y validación de SQL de solo lectura (6/6 declarado).
- Comportamiento agéntico y razonamiento multi-paso.
- Capacidades multilingües limitadas a inglés, chino y ruso según la model card.
- Modo de razonamiento con etiquetas think y modo sin ellas (no confirmado explícitamente en la información disponible).
- Reducción de rechazos y "slop" declarada por el autor.

## Casos de uso

- Asistencia al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto gestionado por el servidor de inferencia, y su entrenamiento orientado a reducir rechazos y respuestas vacías lo hace adecuado para flujos de atención donde se penaliza el "no puedo ayudarte".
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para sugerir parches, generar tests o explicar errores, con la ventaja de una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.
- Análisis de datos con SQL: su especialización declarada en SQL de solo lectura permite usarlo como capa de traducción de lenguaje natural a consultas seguras sobre bases de datos analíticas, limitando operaciones de escritura.
- Agentes autónomos de múltiples pasos: el modo de razonamiento con etiquetas think y el soporte de tool calling permiten encadenar llamadas a APIs y razonamiento intermedio en tareas de investigación o automatización.
- Tutoría y resolución de problemas matemáticos: con un 90,9 % de precisión declarada en GSM8K y un 72,2 % en MATH-500, es adecuado para asistentes educativos que muestran el razonamiento paso a paso.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF oficiales (Q4_K_M, Q5_K_M) permiten ejecutarlo en GPUs de consumo y en Mac mediante llama.cpp, Ollama o LM Studio, útil para prototipado sin conexión.
- Procesamiento de documentación técnica en inglés, chino y ruso: su soporte trilingüe declarado cubre casos de soporte interno y traducción técnica en esas combinaciones.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente), obtenidos con Tenet OpenEvals sobre vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,807763 |
| IFEval | Instruction-level Strict Accuracy | 0,868106 |
| MATH-500 | Accuracy | 0,722 |
| GSM8K | Strict Match | 0,893101 |
| GSM8K | Accuracy | 0,909022 |
| GSM8K | Flexible Extract | 0,909022 |
| GPQA Diamond | Accuracy (zero-shot) | 0,40404 |
| MMLU-Pro | Accuracy | 0,597222 |

No se han publicado en la información disponible resultados de benchmarks de código (HumanEval, MBPP) ni comparaciones verificadas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,4 GB en FP16/BF16 (8,19B parámetros), unos 8,2 GB en FP8, y entre 4,5 y 8,7 GB según la cuantización GGUF (IQ4_XS ~4,5 GB, Q4_K_M ~5 GB, Q5_K_M ~5,8 GB, Q6_K ~6,7 GB, Q8_0 ~8,7 GB; estimaciones a partir del número de parámetros).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para FP16 con contexto largo; RTX 4090/4080 (24/16 GB) para FP8 o GGUF Q8_0; RTX 3090/4070 Ti para Q5_K_M o Q4_K_M.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores usando cuantizaciones Q4_K_M o Q5_K_M; también en Mac con memoria unificada de 16 GB o más.
- Opciones de despliegue: vLLM (usado por el autor para las evaluaciones), llama.cpp, Ollama, LM Studio, Hugging Face Text Generation Inference (el repo declara compatibilidad con endpoints).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-8B-Qwen3-Unslop-v2 | 8,19B | no disponible | Apache 2.0 | Ajuste de Qwen3-8B con GRPO y receta GGUF propia |
| Qwen/Qwen3-8B (base) | 8,19B | 32.768 tokens nativo (ampliable) | Apache 2.0 | Modelo original; referencia directa de partida |
| Llama 3.1 8B Instruct | 8,03B | 128.000 tokens | Llama 3.1 Community License | Alternativa generalista con contexto muy superior |
| Mistral 7B Instruct | 7,24B | 32.000 tokens | Apache 2.0 | Alternativa de tamaño similar con licencia permisiva |

La comparación de rendimiento con estas alternativas no está disponible en la información proporcionada; los benchmarks del modelo son declarados por el autor y no se han contrastado con evaluaciones independientes.

## Limitaciones y advertencias

- Los benchmarks proceden exclusivamente del autor (Tenet OpenEvals) y figuran como no verificados; deben tomarse como orientativos.
- El modelo base es Qwen3-8B, por lo que hereda sus sesgos y limitaciones de conocimiento, aunque no se detallan sesgos específicos en la información disponible.
- Riesgo de alucinación inherente a los modelos de 8B; no se han publicado evaluaciones de fidelidad factual.
- Soporte idiomático declarado limitado a inglés, chino y ruso; el rendimiento en castellano no está evaluado.
- La longitud de contexto efectiva no se declara en la model card; conviene verificar el comportamiento en contextos largos antes de usarlo en producción.
- La model card advierte que las cuantizaciones uniformes de terceros degradan el subespacio Lancet; se recomienda usar la escalera GGUF oficial.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; es un proyecto de un único investigador.
- Las afirmaciones sobre eliminación de rechazos ("0,0 % slop/refusal") pueden implicar una menor cautela ante peticiones sensibles; conviene añadir capas de seguridad externas en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Organización tenet-lab: https://huggingface.co/tenet-lab
- DOI: https://doi.org/10.5281/zenodo.24845085
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
