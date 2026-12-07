# mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1

## Resumen

Tenet-32B-Qwen2.5-Unslop-v1 es un ajuste fino del modelo Qwen2.5-32B-Instruct desarrollado por un laboratorio de investigación independiente de una sola persona (mr-andrey-isachenko). El modelo aplica una técnica propietaria denominada Lancet, que realiza una cirugía de subespacios en las representaciones internas para eliminar la dirección de rechazo (refusal direction) preservando la norma de las activaciones, seguida de un pase de optimización por preferencias (GRPO) orientado a eliminar el estilo de prosa redundante y moralizante que el autor denomina "slop".

El modelo mantiene la arquitectura transformer densa del Qwen2.5-32B-Instruct original, con 32.763.876.352 parámetros totales, y se distribuye como checkpoint en FP8 (E4M3) listo para proveedores, sin código personalizado ni necesidad de `trust_remote_code`. Está orientado a uso como asistente conversacional, generación de código, tool calling y flujos agénticos, con soporte declarado para inglés, chino y ruso.

Su relevancia actual radica en que ofrece un punto de partida de 32B con licencia Apache 2.0, desplegable directamente en vLLM, OpenRouter, llama.cpp, Ollama y MLX, y con una escalera de cuantizaciones GGUF oficiales publicada en un repositorio complementario. No obstante, los benchmarks publicados son escasos y no verificados, por lo que debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), fine-tune de Qwen2.5-32B-Instruct |
| Parámetros totales | 32.763.876.352 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen2.5-32B-Instruct soporta 32.768 tokens, dato no confirmado para este fine-tune) |
| Tipos de cuantización | FP8 (E4M3) en el repo principal; GGUF IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0 en el repositorio complementario |
| Idiomas soportados | Inglés, chino, ruso (declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP8) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-32B-Instruct, un transformer denso con atención estándar y sin mezcla de expertos. Sobre esa base se aplica el motor Lancet, descrito por el autor como una cirugía de subespacios bi-proyectada que preserva la norma: la dirección de rechazo se identifica tanto en la proyección de entrada (residual stream) como en la de salida (unembedding), se elimina de forma bidireccional y se restaura exactamente la norma residual para mantener las magnitudes de activación en la variedad original.

Tras la cirugía se ejecuta un pase de GRPO (Group Relative Policy Optimization) con recompensas condicionadas que penalizan patrones de "slop" (prosa recargada, vocabulario tipo "tapestry", preámbulos moralizantes) solo en las regiones donde la cirugía debilitó el circuito de rechazo, con el objetivo de reforzar el razonamiento y la capacidad de código en lugar de degradarlos. El autor menciona tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento estructurado y respuesta a instrucciones con formato (IFEval).
- Generación de código y tareas de tipo SQL (dataset Tenet-Incident-SQL-RLVR).
- Tool calling y function calling, con etiquetas de la familia Qwen2.
- Flujos agénticos y razonamiento multi-paso (tag "agentic").
- Capacidades multilingües en inglés, chino y ruso.
- Estilo de escritura creativa sin rechazos ni prosa redundante (según EQ-Bench Creative Writing & Slop, con tasa de slop y rechazo de 0).
- Compatibilidad con vLLM, TGI, llama.cpp, Ollama, LM Studio, MLX y proveedores de OpenRouter.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Asistente conversacional de atención al cliente: el modelo puede mantener diálogos multi-turno y responder sin rechazos espurios ante consultas benignas, gracias a la cirugía Lancet que reduce las negativas por falso positivo.
- Generación de código en pipelines de CI/CD: su soporte de tool calling y su orientación a coding permiten integrarlo como agente que propone parches, ejecuta comandos y valida resultados dentro de un flujo automatizado.
- Análisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste específico para diagnosticar fallos y generar consultas SQL correctivas en entornos de operaciones.
- Escritura creativa y marketing: la tasa declarada de slop y rechazo de 0 en EQ-Bench lo hace adecuado para generar textos sin preámbulos moralizantes ni vocabulario recargado, útil en copywriting y narrativa.
- Despliegue en local con Ollama o LM Studio: las cuantizaciones GGUF oficiales (Q4_K_M, Q5_K_M, Q6_K, Q8_0) permiten ejecutarlo en estaciones de trabajo con GPU de consumo, sin depender de la nube.
- Servicio de inferencia en vLLM para proveedores: el checkpoint FP8 E4M3 sin `trust_remote_code` se integra directamente en vLLM y en proveedores de OpenRouter, reduciendo el coste de VRAM frente a BF16.
- Evaluación de instrucciones y formato: con un 75% de precisión estricta a nivel de prompt en IFEval, puede usarse como generador de respuestas con formato controlado en tareas de extracción y clasificación.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en Tenet OpenEvals con vLLM:

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,75 |
| IFEval | Instruction-level Strict Accuracy | 0,84127 |
| GSM8K | Strict Match | 0,225 |
| GSM8K | Accuracy | 0,225 |
| GSM8K | Flexible Extract | 0,675 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,0 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible. El dato de GSM8K con coincidencia estricta de 0,225 es notablemente bajo para un modelo de 32B y conviene contrastarlo con evaluaciones propias antes de confiar en él para tareas matemáticas.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP8 (E4M3) alrededor de 33 GB de pesos, más overhead de KV cache; en BF16 serían unos 65 GB.
- Cuantizaciones GGUF: Q4_K_M aproximadamente 19-20 GB, Q5_K_M unos 23 GB, Q6_K unos 27 GB, Q8_0 unos 35 GB (estimaciones según el tamaño del repo de 65,5 GB y la escalera publicada).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para FP8; para GGUF Q4_K_M es viable en una RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_M o Q5_K_M en tarjetas de 24 GB; Q8_0 requiere 40 GB o más.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama, LM Studio, MLX y proveedores de OpenRouter.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-32B-Qwen2.5-Unslop-v1 | 32,76B | No disponible | Apache 2.0 | Fine-tune con cirugía Lancet y GRPO; FP8 y GGUF oficiales |
| Qwen2.5-32B-Instruct | 32,5B | 32.768 tokens | Apache 2.0 | Modelo base; benchmarks públicos amplios y verificados |
| Qwen2.5-Coder-32B-Instruct | 32,5B | 32.768 tokens | Apache 2.0 | Especializado en código; referencia para tareas de programación |
| Gemma-2-27B-it | 27B | 8.192 tokens | Gemma license | Alternativa de tamaño similar con licencia más restrictiva |

La comparación directa con el modelo base es la más relevante: Tenet modifica el comportamiento de rechazo y el estilo, pero los benchmarks publicados no permiten confirmar que mantenga el rendimiento del Qwen2.5-32B-Instruct original en matemáticas o código.

## Limitaciones y advertencias

- Los benchmarks publicados son escasos, no verificados y proceden del propio autor; el resultado de GSM8K (0,225 en coincidencia estricta) es bajo y sugiere posible degradación en razonamiento matemático.
- La cirugía de rechazo puede aumentar la probabilidad de generar contenido que el modelo base rechazaría; el autor declara explícitamente que el uso ofensivo, malware o contenido ilegal queda fuera de alcance, pero la mitigación depende de la implementación del despliegue.
- Riesgo de alucinación inherente a los modelos de 32B; no se han publicado evaluaciones de factualidad.
- Idiomas limitados a inglés, chino y ruso; el castellano no está declarado como idioma soportado.
- La longitud de contexto no se confirma en la información disponible; conviene verificar la configuración del tokenizador y del modelo antes de usarlo con contextos largos.
- Las cuantizaciones de terceros pueden degradar el subespacio Lancet según el autor; se recomienda usar únicamente la escalera GGUF oficial.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con documentación técnica limitada.
- El proyecto depende de un único autor; la continuidad del mantenimiento y de las actualizaciones no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Sitio web: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Space de auditoría FP8: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Colección Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- DOI: https://doi.org/10.5281/zenodo.24705758
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
