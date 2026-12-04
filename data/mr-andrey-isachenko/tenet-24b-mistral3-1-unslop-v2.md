# mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2

## Resumen

Tenet-24B-Mistral3.1-Unslop-v2 es un ajuste fino del modelo Mistral-Small-3.1-24B-Instruct-2503 desarrollado por un laboratorio independiente unipersonal (mr-andrey-isachenko). El modelo aplica una tecnica propietaria denominada Lancet, que realiza una cirugia de subespacio con preservacion de norma y proyeccion bidireccional para eliminar la direccion de rechazo tanto en la proyeccion de entrada (residual stream) como en la de salida (unembedding), restaurando exactamente la norma residual. El resultado es un modelo "abliterated" y "uncensored" que conserva las magnitudes de activacion y las distribuciones de tokens posteriores.

Sobre esa base se aplica un proceso de "unslop" mediante GRPO con compuertas (gated unslop GRPO), orientado a reducir respuestas genericas y verbosas, y se exporta como checkpoint FP8 (E4M3) listo para proveedores. El modelo mantiene la arquitectura multimodal Mistral 3.1 (image-text-to-text) del modelo base, con 24.011.361.280 parametros totales y licencia Apache 2.0.

Es relevante para desarrolladores que necesitan un modelo de 24B con capacidades agenticas, tool calling y codigo, sin las restricciones de rechazo del modelo original, y con pesos ya optimizados para despliegue en vLLM y proveedores tipo OpenRouter. El repositorio no requiere codigo personalizado ni `trust_remote_code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Mistral 3.1), image-text-to-text |
| Parametros totales | 24.011.361.280 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) oficial; GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0); MLX-4bit |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 E4M3); GGUF y MLX en repositorios companeros |

## Arquitectura y entrenamiento

El modelo parte de Mistral-Small-3.1-24B-Instruct-2503, un transformer multimodal con capacidad de procesamiento de imagen y texto. Sobre esa base se aplica el motor Lancet, descrito como una cirugia de subespacio con preservacion de norma y proyeccion bidireccional: se identifica la direccion de rechazo en las proyecciones de entrada y salida, se elimina el componente en ambas direcciones y se restaura la norma residual de forma exacta. Segun la model card, esto mantiene las magnitudes de activacion y las distribuciones de tokens en la variedad (on-manifold), a diferencia de la ablacion ingenua.

El ajuste se completa con un proceso de unslop mediante GRPO con compuertas, entrenado sobre datasets propios del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El checkpoint final se exporta en FP8 (E4M3) sin codigo personalizado, sin `auto_map` y sin necesidad de `trust_remote_code`. La model card advierte que los cuantizadores automaticos de terceros comprimen uniformemente las compuertas del router y degradan la ortogonalidad del subespacio de Lancet, por lo que recomienda usar los GGUF oficiales con proteccion CKA.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas (resultados declarados en GSM8K, MATH-500, GPQA Diamond y MMLU-Pro).
- Generacion de codigo, con enfasis en SQL segun el dataset Tenet-Incident-SQL-RLVR.
- Tool calling y function calling (etiquetas agentic y tool-use).
- Flujos agenticos y razonamiento multi-paso.
- Procesamiento de imagen y texto (pipeline image-text-to-text heredado del modelo base).
- Multilingue en ingles, chino y ruso.
- Modo sin rechazo (abliterated/uncensored) con preservacion de la estructura de razonamiento y JSON, segun el autor.
- Compatible con vLLM y proveedores tipo OpenRouter sin codigo personalizado.

## Casos de uso

- Generacion de SQL en produccion: el ajuste incluye un dataset especifico de incidentes SQL (Tenet-Incident-SQL-RLVR), lo que lo hace adecuado para asistentes que traducen lenguaje natural a consultas y depuran errores en pipelines de datos.
- Agentes de automatizacion con tool calling: al soportar function calling y razonamiento multi-paso, puede orquestar llamadas a APIs en flujos de trabajo internos donde el rechazo del modelo base interrumpiria tareas legitimas.
- Atencion al cliente sin filtros excesivos: conversaciones multi-turno en las que el modelo debe tratar temas sensibles (reclamaciones, contenido medico administrativo) sin rechazos genericos, manteniendo el formato de respuesta.
- Asistencia de codigo en CI/CD: integrable en vLLM para revision de parches, generacion de tests y explicacion de errores, con pesos FP8 que reducen el coste de servir el modelo.
- Procesamiento de documentos con imagen: al heredar la capacidad image-text-to-text de Mistral 3.1, puede extraer y resumir informacion de capturas, formularios o diagramas.
- Investigacion sobre alineacion y abliteration: util como referencia para estudiar el efecto de la cirugia de subespacio en el comportamiento del modelo, con benchmarks publicados sobre 3.566 prompts.
- Despliegue local en Apple Silicon: los pesos MLX-4bit permiten ejecutar el modelo en memoria unificada de Mac mediante LM Studio.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,757856 |
| IFEval | Instruction-level Strict Accuracy | 0,827338 |
| MATH-500 | Accuracy | 0,512 |
| GSM8K | Strict Match | 0,851403 |
| GSM8K | Accuracy | 0,898408 |
| GSM8K | Flexible Extract | 0,898408 |
| GPQA Diamond | Accuracy | 0,393939 |
| GPQA Diamond | Zero-shot Accuracy | 0,393939 |
| MMLU-Pro | Accuracy | 0,634921 |

## Requisitos de hardware

- VRAM estimada: en FP8 (E4M3) el checkpoint ronda los 24 GB de pesos, por lo que se necesitan aproximadamente 26-30 GB de VRAM para inferencia con contexto moderado; en Q4_K_M el peso baja a unos 14-15 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 6000 Ada para FP8; para cuantizaciones GGUF, RTX 4090 (24 GB) puede ejecutar Q4_K_M y Q5_K_M con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB solo con cuantizaciones mas agresivas y contexto limitado.
- Opciones de despliegue: vLLM (formato nativo FP8), llama.cpp, Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio y MLX en Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-24B-Mistral3.1-Unslop-v2 | 24,0B | no disponible | Apache 2.0 | Ajuste abliterated con GRPO; FP8 oficial, GGUF y MLX |
| Mistral-Small-3.1-24B-Instruct-2503 | 24,0B | no disponible | Apache 2.0 | Modelo base con alineacion estandar y rechazos |
| Gemma 3 27B Instruct | 27B | no disponible | Gemma license | Alternativa multimodal de tamano similar, con restricciones de uso |
| Qwen2.5 32B Instruct | 32,6B | no disponible | Apache 2.0 | Alternativa de mayor tamano y contexto extendido |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- El modelo es abliterated/uncensored: puede generar contenido que el modelo base rechazaria, lo que exige filtros propios en produccion.
- Solo declara soporte para ingles, chino y ruso; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible.
- Los cuantizadores automaticos de terceros pueden degradar el subespacio de Lancet; se recomienda usar los GGUF oficiales con proteccion CKA.
- El modelo es mantenido por un laboratorio unipersonal, con menor garantia de soporte a largo plazo.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en dominios regulados.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Space de auditoria FP8 y abliteration: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Coleccion Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF
- MLX-4bit oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit
- Notebook Colab: https://github.com/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24705758
