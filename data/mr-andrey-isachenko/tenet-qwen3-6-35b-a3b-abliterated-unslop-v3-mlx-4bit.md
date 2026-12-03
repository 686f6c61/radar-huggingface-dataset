# mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit

## Resumen

Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del fine-tune Tenet-35B-A3B-Qwen3.6-Unslop-v3, que a su vez parte del modelo base Qwen/Qwen3.6-35B-A3B. Lo publica mr-andrey-isachenko, un laboratorio de investigación unipersonal, y está pensado para ejecutarse de forma nativa en Apple Silicon mediante las librerías mlx, mlx-lm y mlx-vlm. La propuesta del autor combina una cirugía de "de-refusal" (eliminación de rechazos, técnica conocida como abliteration) con un proceso de "de-slop" orientado a reducir respuestas vacías o redundantes, aplicados sobre un transformer MoE de 35.107.181.936 parámetros totales.

El modelo resuelve el problema de desplegar un MoE multimodal de 35B en equipos con memoria unificada de Apple, manteniendo intactas las partes sensibles del checkpoint gracias a la receta Strata-MLX de precisión mixta: routers MoE y torre de visión en BF16/8 bits, capas quirúrgicas en 6 bits y expertos "fríos" en 4 bits. El resultado ocupa 22,394 GB en disco, lo que permite cargarlo en Macs con 32 GB o más de memoria unificada.

Es relevante ahora porque ofrece una vía práctica de inferencia local multimodal (texto e imagen) con decodificación especulativa (MTP) y capacidades de razonamiento y matemáticas medidas en OpenEvals, con licencia Apache 2.0 y soporte para inglés, chino y ruso. No obstante, conviene tratar sus resultados con cautela: son cifras declaradas por el autor y no verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) con torre de visión y decodificación especulativa MTP |
| Parametros totales | 35.107.181.936 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX) con receta mixta Strata-MLX: BF16/8 bits en routers MoE y torre de visión, 6 bits en capas quirúrgicas, 4 bits en expertos fríos |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 22,394 GB; existe una escalera GGUF separada del mismo autor |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con torre de visión, identificado en los tags como qwen3_5_moe, e incluye mecanismo MTP (multi-token prediction) para decodificación especulativa. Sobre ese checkpoint, el autor aplica una cirugía denominada Lancet, orientada a eliminar el comportamiento de rechazo (de-refusal) y a reducir el "slop" conversacional, y después una conversión Strata-MLX de precisión mixta que preserva en BF16 o 8 bits los routers de expertos (ffn_gate_inp y shared_expert) y el proyector multimodal, mantiene en 6 bits las capas cuyas activaciones portan el subespacio de la cirugía y comprime a 4 bits el resto de pesos de expertos y MLP.

El autor menciona tres datasets propios asociados al proceso: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. La evaluación se realizó con Tenet OpenEvals sobre vLLM con 3.566 prompts, aunque las métricas publicadas corresponden al checkpoint padre en FP8 y el autor afirma que la conversión a 4 bits las mantiene dentro del ruido de medición.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento matemático y aritmético, con resultados medidos en MATH-500 y GSM8K.
- Comprensión de imágenes y texto (pipeline image-text-to-text): descripción de gráficos, documentos y capturas.
- Seguimiento de instrucciones con formato estricto, medido en IFEval.
- Razonamiento de conocimiento general y científico (MMLU-Pro, GPQA Diamond).
- Decodificación especulativa mediante MTP para acelerar la generación.
- Comportamiento "abliterated" y "unslop": menor tendencia a rechazar peticiones y a producir respuestas vacías.
- No se documenta en la información disponible soporte explícito de tool calling ni de flujos de agentes multi-paso.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener diálogos multi-turno en inglés, chino o ruso ejecutándose íntegramente en memoria unificada de Apple Silicon mediante mlx-lm, sin depender de la nube.
- Análisis de documentos e imágenes: gracias a la torre de visión preservada en BF16, se puede usar para describir gráficos, extraer información de capturas o resumir figuras en un flujo de trabajo local con mlx-vlm.
- Tutoría de matemáticas: sus resultados en GSM8K (0,94) y MATH-500 (0,82) lo hacen adecuado para resolver y explicar problemas paso a paso en entornos educativos.
- Prototipado de investigación sobre alineación y rechazo: al ser un modelo abliterated, sirve para estudiar cómo varía el comportamiento de rechazo y la calidad conversacional tras la cirugía, comparándolo con el checkpoint base.
- Generación de texto creativo y conversacional sin fricción: el proceso de "de-slop" busca respuestas más directas, útil para borradores, guiones o chat de entretenimiento.
- Evaluación comparativa de cuantizaciones: la receta Strata-MLX permite medir el impacto de la precisión mixta frente a una cuantización uniforme de 4 bits en tareas de razonamiento y JSON.
- Despliegue en LM Studio: el autor indica que el modelo se puede buscar y cargar directamente en LM Studio para uso de escritorio en Mac.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el checkpoint padre en FP8, que según la model card se conservan dentro del ruido de medición en esta conversión a 4 bits. No están verificados de forma independiente.

| Benchmark | Metrica | Resultado |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,828096 |
| IFEval | Instruction-level Strict Accuracy | 0,882494 |
| MATH-500 | Accuracy | 0,824 |
| GSM8K | Strict Match | 0,943897 |
| GSM8K | Accuracy | 0,943139 |
| GPQA Diamond | Accuracy | 0,434343 |
| MMLU-Pro | Accuracy | 0,746032 |

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repo pesa 22,394 GB, por lo que se recomienda un Mac con al menos 32 GB de memoria unificada para cargar los pesos con margen para el contexto y el procesador de visión.
- GPU recomendadas: Apple Silicon (series M1, M2, M3 y M4, preferiblemente Pro, Max o Ultra). No está pensado para CUDA de forma nativa.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada suficiente; para CUDA, el autor remite a la escalera GGUF separada.
- Opciones de despliegue: mlx, mlx-lm, mlx-vlm y LM Studio. Para llama.cpp, Ollama o Windows/Linux se indica usar la versión GGUF del mismo autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit | 35,1B (MoE) | no disponible | Apache 2.0 | MLX 4 bits, 22,4 GB | Fine-tune abliterated y unslop; visión; MTP |
| Qwen/Qwen3.6-35B-A3B (base) | 35,1B (MoE) | no disponible | Apache 2.0 | Pesos originales | Modelo de partida sin cirugía ni cuantización MLX |
| Tenet-35B-A3B-Qwen3.6-Unslop-v3 (padre FP8) | 35,1B (MoE) | no disponible | Apache 2.0 | FP8 | Checkpoint del que se deriva esta conversión |
| Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF | 35,1B (MoE) | no disponible | Apache 2.0 | GGUF | Misma familia para CUDA, Linux y Windows |

## Limitaciones y advertencias

- Los benchmarks son cifras declaradas por el autor y marcadas como no verificadas; no hay validación independiente.
- El proceso de abliteration elimina parte de los mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino o inapropiado sin filtros.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la reducción de respuestas de cautela que persigue el "de-slop".
- Cobertura lingüística limitada a inglés, chino y ruso; el castellano no está declarado como idioma soportado.
- No se documentan la longitud de contexto ni los parámetros activos del MoE, lo que dificulta planificar despliegues con contextos largos.
- La cuantización a 4 bits, aunque sea mixta, puede degradar tareas sensibles a la precisión; el autor solo afirma que las métricas se mantienen dentro del ruido.
- El modelo está orientado a Apple Silicon; en CUDA, Linux o Windows requiere la versión GGUF, con posibles diferencias de comportamiento.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin rechazos recae en el desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Modelo padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Versión GGUF: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI: https://doi.org/10.5281/zenodo.24705758
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
