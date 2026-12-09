# master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-8bit

## Resumen

Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-8bit es una cuantización en 8 bits (MLX, `group_size=64`, affine) del modelo base Jumping-Coder-Agent-Qwen3.5-9B-Uncensored, publicado por el usuario master-is-six en Hugging Face. Se trata de un derivado del linaje Qwen3.5 de 9B parámetros, afinado específicamente para tareas de agente de código (coding agent), con soporte de tool calling estricto en JSON, y sometido a un proceso de "abliteration" (eliminación de rechazos) más post-entrenamiento agéntico multi-etapa. Su propósito es ofrecer un modelo de código y agente que pueda ejecutarse localmente en Apple Silicon con un consumo de memoria contenido.

El modelo está empaquetado en formato MLX, la librería de Apple para inferencia en chips de la serie M, y está pensado para su uso con `mlx-lm`/`mlx-vlm` y servidores compatibles con OpenAI como el que expone `mlx_lm.server`. Con 9.409.813.744 parámetros reales (según safetensors) y un repositorio de 10,4 GB, la build de 8 bits ocupa aproximadamente 9,71 GiB en disco, lo que la sitúa en el rango de equipos con 16-24 GB de memoria unificada.

La relevancia de esta ficha radica en que combina tres elementos poco habituales en un mismo artefacto: una cuantización de alta fidelidad para hardware Apple, un ajuste orientado a agentes de código con tool calling y una eliminación deliberada de mecanismos de rechazo. Todo ello bajo licencia Apache-2.0 y con un pipeline declarado de image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (linaje Qwen3.5; detalles de atención no disponibles) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit, affine, `group_size=64` (existen builds MLX 4-bit, MLX 6-bit y GGUF `imatrix` en la misma familia) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); el repositorio pesa 10,4 GB y la build ocupa 9,71 GiB en disco |

## Arquitectura y entrenamiento

El modelo es un transformer del linaje Qwen3.5 con 9.409.813.744 parámetros totales, según los tensores publicados en safetensors. La model card no detalla la configuración interna de capas, cabezas de atención ni el tipo de atención empleado; tampoco especifica la longitud de contexto nativa. El pipeline declarado es image-text-to-text, lo que indica que el modelo base incorpora un codificador visual y es multimodal, aunque la cuantización MLX se distribuye con la etiqueta `mlx` y las instrucciones de arranque apuntan a `mlx_lm.server` (y opcionalmente `mlx-vlm`).

El proceso de entrenamiento descrito por el autor combina dos fases: primero una "abliteration" de baja distorsión, orientada a eliminar respuestas de rechazo sin degradar en exceso las capacidades del modelo, y después un post-entrenamiento agéntico de código en múltiples etapas ("Full Multi-Stage Agentic Coding Post-Training"). La model card cita resultados de 0/12 en rechazos, 10/10 en tool calling JSON estricto, 81,1% en HumanEval y 75,6% en HumanEval+. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO; esos datos no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento general, con especial énfasis en código.
- Tool calling / function calling con salida JSON estricta (el autor reporta 10/10 en su evaluación de tool calling).
- Comportamiento de agente multi-paso, orientado a flujos tipo Claude Code, Cline u OpenCode.
- Capacidades multimodales heredadas (pipeline image-text-to-text), aunque no se detalla su alcance en esta build.
- Soporte multilingüe limitado a inglés y chino según la model card.
- Modo "uncensored"/abliterated: el autor declara 0/12 rechazos en su conjunto de prueba.
- Integración con LM Studio y con el servidor de `mlx-lm`.

## Casos de uso

- Asistente de código en local para macOS: el modelo se ejecuta con `mlx_lm.server` en un Mac con 16-24 GB de memoria unificada, sirviendo como backend de extensiones de editor o CLI de agente sin enviar código a la nube.
- Automatización de tareas de refactorización: gracias a su tool calling JSON estricto, puede encadenar lecturas de ficheros, ediciones y ejecuciones de tests dentro de un bucle agéntico.
- Integración en pipelines de CI/CD: como servidor compatible con la API de OpenAI, puede conectarse a herramientas que esperan ese contrato para generar parches o revisiones automáticas.
- Prototipado de agentes sobre Apple Silicon: útil para investigadores que necesitan un modelo de 9B con capacidades de agente y sin dependencia de GPU NVIDIA.
- Generación de tests unitarios y documentación técnica a partir de código existente, aprovechando su ajuste específico en HumanEval/HumanEval+.
- Evaluación de robustez y seguridad: al ser un modelo abliterated, sirve para estudiar el comportamiento de sistemas sin capas de rechazo en entornos controlados de red teaming.
- Flujos multimodales ligeros (capturas de pantalla, diagramas) si se usa con `mlx-vlm`, aunque el autor no detalla esta ruta en la model card.

## Benchmarks y rendimiento

| Benchmark | Resultado reportado |
|---|---|
| HumanEval | 81,1% |
| HumanEval+ | 75,6% (+2,4 pp según el autor) |
| Tool calling JSON estricto | 10/10 |
| Tasa de rechazo | 0/12 |

No se han publicado en la información disponible resultados de MMLU, GSM8K, MATH ni comparativas numéricas con modelos de referencia. Los datos anteriores proceden de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- Memoria unificada recomendada: 16-24 GB en Apple Silicon para la build de 8 bits (9,71 GiB en disco).
- Equipos objetivo: Mac con chip M1, M2, M3 o M4; el autor indica que para Mac de 8 GB conviene usar la variante MLX 4-bit o GGUF.
- GPU dedicadas: no aplica de forma nativa; para NVIDIA/Windows se ofrece la build GGUF `imatrix` (5,0-9,1 GiB).
- Despliegue: `mlx-lm` y `mlx-vlm` (servidor incluido), LM Studio, y la build GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-8bit | 9,41B | no disponible | MLX 8-bit | Apache-2.0 | Abliterated, agéntico, HE 81,1% |
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored (BF16) | 9,41B | no disponible | safetensors | Apache-2.0 | Modelo base sin cuantizar |
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF | 9,41B | no disponible | GGUF imatrix | Apache-2.0 | Variante para llama.cpp/Ollama |
| Qwen3.5-9B (original) | ~9B | no disponible | safetensors | no disponible | Referencia del linaje; sin abliteration |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: la eliminación de rechazos puede aumentar la probabilidad de contenido dañino, sesgado o inseguro; no es recomendable su despliegue en producción orientada al público sin filtros adicionales.
- Riesgo de alucinación inherente a modelos de 9B, especialmente en tareas de código donde puede inventar APIs o dependencias.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Longitud de contexto no especificada en la model card; conviene verificarla empíricamente antes de usarla en flujos con contexto largo.
- Los benchmarks (HumanEval, tool calling, rechazos) proceden del propio autor y no han sido verificados de forma independiente.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad legal y ética derivada del comportamiento sin rechazos.
- El pipeline image-text-to-text sugiere multimodalidad, pero la model card no detalla su funcionamiento en esta build MLX; verificar antes de confiar en ella.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-8bit
- Modelo base BF16: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-6bit
- Manifiesto del modelo: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-8bit/blob/main/MODEL_MANIFEST.json
- Fichero llms.txt: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-8bit/blob/main/llms.txt
