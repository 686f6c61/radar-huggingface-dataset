# mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2

## Resumen

Tenet-4B-Qwen3-Unslop-v2 es un ajuste fino del modelo Qwen3-4B de Alibaba, desarrollado por el laboratorio independiente unipersonal de Andrey Isachenko (mr-andrey-isachenko). El objetivo del modelo es corregir el comportamiento de rechazo excesivo y la verbosidad ("slop") del modelo base sin destruir su capacidad de razonamiento nativo con etiquetas think, un problema habitual cuando se aplican técnicas de abliteration sobre modelos que deliberan antes de responder.

La propuesta técnica combina una cirugía de pesos por fases ("Tri-Anchor Lancet surgery") que actúa sobre los anclajes de autocorrección del razonamiento, de razonamiento general y de herramientas/SQL, junto con un entrenamiento GRPO con doble ventana y calibración de longitud. El resultado declarado por el autor es un modelo que mantiene la integridad de las etiquetas think al 100 %, elimina el colapso de longitud y reduce drásticamente las respuestas de rechazo.

Con 4.022 millones de parámetros, licencia Apache-2.0 y pesos en safetensors y GGUF, es un modelo pequeño orientado a despliegue local en GPUs de consumo, con capacidades declaradas de razonamiento, uso de herramientas, generación de código y SQL, y soporte de inglés, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B), con modo de razonamiento nativo mediante etiquetas think |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3-4B soporta contextos largos, pero el autor no declara un valor concreto para este checkpoint) |
| Tipos de cuantizacion | GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (repositorio companero); pesos FP8 E4M3 mencionados en el entrenamiento |
| Idiomas soportados | Ingles, chino, ruso (segun metadatos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (transformers), GGUF (llama.cpp, Ollama, LM Studio), compatible con vLLM y text-generation-inference |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only denso con modo de razonamiento explícito mediante etiquetas think. Sobre esa base, el autor aplica una técnica propia denominada "Tri-Anchor Lancet surgery", una modificación de pesos segmentada por fases que actúa sobre tres anclajes: el de autocorrección dentro del razonamiento, el de razonamiento general y el de herramientas/SQL. El objetivo es eliminar el comportamiento de rechazo y la verbosidad sin colapsar la coherencia interna del chain-of-thought, algo que según el autor ocurre con la abliteration de secuencia completa aplicada a modelos que deliberan.

El ajuste se completa con GRPO (Group Relative Policy Optimization) de doble ventana con calibración de longitud, usando datasets propios publicados por el autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El autor declara métricas internas de control: 100 % de integridad de etiquetas think, 0,0 % de colapso de longitud, 0,0 % de slop/rechazo, 6/6 en SQL de solo lectura, 2,49 % de re-fuga de subespacio en FP8 E4M3 y un factor de cresta de fila de 3,18 (por debajo del umbral de 25,0). También advierte que los cuantizadores automáticos de terceros degradan la ortogonalidad del subespacio quirúrgico y recomienda usar los GGUF oficiales protegidos con CKA.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento explícito con modo thinking nativo y etiquetas think preservadas íntegras tras el ajuste.
- Autocorrección dentro del razonamiento (anclaje de deliberación).
- Generación de código y tareas de programación (etiqueta "coding" en los metadatos).
- Uso de herramientas y function calling (etiquetas "tool-use" y "agentic").
- Generación de SQL, con validación declarada de 6/6 consultas de solo lectura en el conjunto de evaluación del autor.
- Razonamiento matemático y resolución de problemas aritméticos de varios pasos.
- Reducción de rechazos innecesarios y de respuestas evasivas ("unslop"), orientada a respuestas más directas.
- No se declaran capacidades de visión ni de audio.

## Casos de uso

- Asistente de código en local: con 4 B de parámetros y cuantización Q4_K_M cabe en GPUs de 8 GB, por lo que puede ejecutarse como copiloto de programación offline en estaciones de trabajo sin conexión a la nube.
- Generación y revisión de SQL: el ajuste incluye un anclaje específico para SQL y el autor reporta 6/6 en consultas de solo lectura, lo que lo hace adecuado para asistentes de consulta sobre bases de datos con validación previa de seguridad.
- Agentes con tool calling: las etiquetas agentic y tool-use indican soporte para pipelines de agentes que encadenan llamadas a funciones; su tamaño reducido permite desplegarlo como planificador local dentro de un sistema mayor.
- Atención al cliente automatizada: el ajuste "unslop" reduce rechazos y respuestas evasivas, lo que mejora la tasa de respuestas útiles en conversaciones multi-turno; conviene verificar el contexto efectivo antes de asumir ventanas largas.
- Razonamiento matemático asistido: con 70,2 % en MATH-500 y 88,9 % de coincidencia estricta en GSM8K, es utilizable para tutoría o verificación de cálculos de varios pasos en entornos educativos.
- Procesamiento de documentación técnica multilingüe: al cubrir inglés, chino y ruso, sirve para resumir y extraer información de documentación en esos tres idiomas.
- Prototipado e investigación de técnicas de edición de pesos: al publicar datasets y metodología, es un caso de estudio para quienes investigan abliteration, GRPO y preservación de chain-of-thought.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM); no verificados de forma independiente.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,8059 |
| IFEval | Instruction-level Strict Accuracy | 0,8597 |
| MATH-500 | Accuracy | 0,7020 |
| GSM8K | Strict Match (CoT) | 0,8893 |
| GSM8K | Accuracy | 0,7801 |
| GPQA Diamond | Accuracy (zero-shot) | 0,3434 |
| MMLU-Pro | Accuracy | 0,5635 |

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 8 GB solo para pesos, más overhead de contexto; se recomienda GPU de 16 GB o superior.
- Cuantización Q8_0: en torno a 4,3 GB de pesos; Q6_K alrededor de 3,3 GB; Q5_K_M unos 2,8 GB; Q4_K_M unos 2,5 GB; IQ4_XS algo menos.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090 con margen amplio en cuantizaciones de 4 a 8 bits; en 8 GB (RTX 3070, RTX 4060) solo con Q4_K_M o inferior y contexto moderado.
- Apple Silicon: ejecutable vía llama.cpp u Ollama con los GGUF oficiales; el modelo base de 4 B es manejable en Mac con 16 GB de memoria unificada.
- Despliegue: vLLM y text-generation-inference para safetensors; llama.cpp, Ollama y LM Studio para GGUF. El autor proporciona comandos de ejemplo para Ollama y llama-cli.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-4B-Qwen3-Unslop-v2 | 4,02 B | No disponible | Apache-2.0 | Ajuste "unslop" sobre Qwen3-4B con GRPO y edición de pesos |
| Qwen/Qwen3-4B | 4 B | No disponible en esta ficha | Apache-2.0 | Modelo base; referencia directa de comparación |
| Gemma-4-E4B (variante Tenet Terse-Unslop-v4) | No disponible | No disponible | Apache-2.0 | Alternativa del mismo autor orientada a equipos con menos de 10 GiB |
| Qwen3.5-4B (variante Tenet Terse-Unslop-v4) | No disponible | No disponible | No disponible | Alternativa del mismo autor en formato GGUF de 2,6 GiB |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben tomarse como indicativos.
- El modelo es un ajuste fino de un modelo de 4 B: su techo de conocimiento factual y razonamiento complejo es limitado en comparación con modelos de mayor tamaño.
- GPQA Diamond con 34,3 % y MMLU-Pro con 56,3 % indican un rendimiento moderado en conocimiento científico y de dominio amplio; no es adecuado para tareas de alta exigencia factual sin verificación.
- Riesgo de alucinación inherente a los modelos de esta escala, especialmente en preguntas abiertas y datos actualizados.
- Cobertura lingüística declarada limitada a inglés, chino y ruso; el rendimiento en castellano no está documentado.
- La edición de pesos puede introducir sesgos o degradaciones no detectadas por las métricas internas del autor; se recomienda evaluación propia antes de producción.
- El autor advierte que los cuantizadores automáticos de terceros degradan la calidad del ajuste; deben usarse los GGUF oficiales del repositorio companero.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de Qwen3-4B conviene revisar también las condiciones del modelo base.
- La longitud de contexto efectiva de este checkpoint no está declarada; no asumir la del modelo base sin probarla.
- Proyecto mantenido por una sola persona: el soporte, las actualizaciones y la continuidad no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio GGUF companero: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Perfil del laboratorio: https://huggingface.co/tenet-lab
- DOI (Zenodo): 10.5281/zenodo.24845085
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
