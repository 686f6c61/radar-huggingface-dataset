# mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2

## Resumen

Tenet-24B-Mistral3.1-Unslop-v2 es un ajuste fino (fine-tune) del modelo Mistral-Small-3.1-24B-Instruct-2503 desarrollado por un laboratorio de investigación independiente de una sola persona (mr-andrey-isachenko). El modelo aplica lo que el autor denomina "cirugía Lancet": una intervención sobre el subespacio de direcciones de rechazo que preserva la norma de los pesos, seguida de un proceso de GRPO con compuertas (gated unslop GRPO) para reducir respuestas evasivas y verbosidad excesiva. El resultado se exporta como checkpoint FP8 (E4M3) listo para proveedores de inferencia.

La arquitectura subyacente es la de Mistral-Small-3.1, un transformer multimodal (image-text-to-text) de 24.011.361.280 parámetros totales, según los pesos en safetensors. El modelo conserva la torre de visión del modelo base y añade capacidades orientadas a uso agéntico: tool calling, razonamiento multi-paso y generación de código y SQL. El repositorio no requiere código personalizado ni `trust_remote_code`, lo que facilita su despliegue directo en vLLM, proveedores de OpenRouter, GGUF y MLX.

Su relevancia actual radica en que ofrece una alternativa "des-rechazada" (de-refused) y menos verbosa de un modelo de 24B con licencia Apache-2.0, publicada con cuantizaciones oficiales protegidas (GGUF y MLX-4bit) y con un conjunto de benchmarks abiertos ejecutados sobre vLLM. Está pensado para desarrolladores que necesitan un modelo de tamaño medio con contexto amplio, capacidades multimodales y comportamiento menos restrictivo en tareas de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Mistral-Small-3.1; incluye torre de visión |
| Parametros totales | 24.011.361.280 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | FP8 (E4M3) oficial; GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0); MLX-4bit (Strata-MLX mixta con capas a 6 bits) |
| Idiomas soportados | en, zh, ru (según model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal, 62,5 GB); GGUF y MLX en repositorios complementarios |

## Arquitectura y entrenamiento

El modelo parte de Mistral-Small-3.1-24B-Instruct-2503, un transformer multimodal con torre de visión que procesa entradas de imagen y texto. Sobre esa base, el autor aplica el motor "Lancet", descrito como una cirugía de subespacio bi-proyectada que preserva la norma: en lugar de una ablación ingenua de la dirección de rechazo, se proyecta y elimina esa dirección manteniendo la ortogonalidad del subespacio y la norma de los pesos. Posteriormente se realiza un ajuste con GRPO con compuertas ("gated unslop GRPO") para reducir respuestas evasivas y el estilo verboso, y se finaliza con una exportación a FP8 (E4M3).

El entrenamiento utiliza tres datasets propios del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset. El autor advierte que los cuantizadores automáticos de terceros comprimen uniformemente las compuertas del router y degradan la ortogonalidad del subespacio de Lancet, por lo que recomienda usar las cuantizaciones oficiales protegidas por CKA. No se menciona decodificación especulativa ni atención lineal entre las innovaciones.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (evaluado en GSM8K y MATH-500).
- Generación de código y SQL (dataset Tenet-Incident-SQL-RLVR).
- Tool calling y function calling (etiquetas agentic, tool-use).
- Razonamiento agéntico multi-paso.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, torre de visión conservada).
- Multilingüe en inglés, chino y ruso.
- Comportamiento "des-rechazado" y menos verboso gracias a la cirugía Lancet y al GRPO de unslop.
- Compatibilidad con vLLM, OpenRouter, GGUF (llama.cpp, Ollama, LM Studio) y MLX en Apple Silicon.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con capacidad multimodal (puede recibir capturas o imágenes del usuario) y un comportamiento menos evasivo, adecuado para flujos de soporte donde se requiere respuesta directa.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar parches, con cuantización FP8 para servir en vLLM con menor huella de memoria.
- Asistente agéntico con herramientas: su entrenamiento en tool-use y razonamiento multi-paso permite construir agentes que encadenan llamadas a APIs, consultas SQL y acciones sobre sistemas.
- Análisis de incidencias y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere especialización en generar y depurar consultas SQL a partir de descripciones de incidentes, útil en equipos de datos y SRE.
- Procesamiento de documentos con imagen: al conservar la torre de visión, puede extraer información de capturas, formularios o gráficos y responder preguntas sobre ellos.
- Despliegue en hardware de consumo: las cuantizaciones oficiales GGUF (Q4_K_M, Q5_K_M) y MLX-4bit permiten ejecutarlo en Ollama, LM Studio o llama.cpp en equipos con VRAM limitada o Apple Silicon.
- Razonamiento matemático asistido: con un 89,8 % de acierto en GSM8K, es adecuado para tutores o asistentes de resolución de problemas aritméticos paso a paso.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, 3.566 prompts; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,757856 |
| IFEval | Instruction-level Strict Accuracy | 0,827338 |
| MATH-500 | Accuracy | 0,512 |
| GSM8K | Strict Match | 0,851403 |
| GSM8K | Accuracy | 0,898408 |
| GSM8K | Flexible Extract | 0,898408 |
| GPQA Diamond | Accuracy (zero-shot) | 0,393939 |
| MMLU-Pro | Accuracy | 0,634921 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada: el repo FP8 ocupa 62,5 GB, por lo que la inferencia en FP8 requiere del orden de 24-30 GB de VRAM (pesos más caché KV y overhead). Las cuantizaciones GGUF reducen el requisito: Q4_K_M ronda los 14-15 GB y Q5_K_M los 17-18 GB aproximadamente (estimación orientativa, no confirmada en la información).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP8; para GGUF Q4_K_M basta una RTX 4090 o incluso GPUs de 16 GB con contexto reducido.
- Cabe en GPU de consumo: sí, mediante las cuantizaciones GGUF oficiales (Q4_K_M, Q5_K_M) en RTX 4090, 4080 y similares, y mediante MLX-4bit en Apple Silicon con memoria unificada.
- Opciones de despliegue: vLLM (recomendado por el autor), proveedores de OpenRouter, llama.cpp, Ollama, LM Studio y MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-24B-Mistral3.1-Unslop-v2 | 24,0B | no disponible | Apache-2.0 | Fine-tune des-rechazado y multimodal con FP8, GGUF y MLX oficiales |
| mistralai/Mistral-Small-3.1-24B-Instruct-2503 | 24B | no disponible | Apache-2.0 | Modelo base; comportamiento más restrictivo y verboso |
| Alternativas de 24B de la misma categoría | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente; deben tomarse con cautela.
- La cirugía de des-rechazo puede aumentar la probabilidad de respuestas a solicitudes que el modelo base rechazaría, con implicaciones de seguridad y cumplimiento normativo.
- Riesgo de alucinación inherente a los modelos de 24B, especialmente en GPQA Diamond (39,4 %) y MATH-500 (51,2 %), donde el rendimiento es moderado.
- Idiomas soportados limitados a inglés, chino y ruso según la model card; el rendimiento en castellano no está documentado.
- La longitud de contexto no se especifica en la información disponible; conviene verificarla en la configuración del modelo base.
- El autor advierte que las cuantizaciones automáticas de terceros degradan el subespacio de Lancet; se recomienda usar solo las cuantizaciones oficiales.
- Licencia Apache-2.0 permite uso comercial, pero el usuario es responsable del cumplimiento de las políticas de contenido aplicables.
- Proyecto mantenido por una sola persona; el soporte y la continuidad no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- Repositorio GGUF: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF
- Pesos MLX-4bit: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Space de auditoría: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Colección Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- PyPI: https://pypi.org/project/tenet-lab/
- Sitio web: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- DOI: https://doi.org/10.5281/zenodo.24705758
