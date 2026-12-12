# mr-andrey-isachenko/Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF es una cuantización GGUF del ajuste fino Tenet-32B-Qwen3-Unslop-v2, derivado del modelo base Qwen/Qwen3-32B. El autor, mr-andrey-isachenko, publica esta variante orientada a ejecución local con llama.cpp, Ollama, LM Studio y Jan, aplicando una receta de cuantización mixta "CKA-protected" en lugar de un pase uniforme de `llama-quantize`. El modelo se presenta como un fine-tune quirúrgico de "de-refusal" y "de-slop" (eliminación de rechazos y de respuestas de relleno) mediante el motor Lancet del autor.

El modelo conserva la arquitectura transformer densa de Qwen3-32B, con 32.762.123.264 parámetros totales y licencia Apache-2.0. Está etiquetado para uso conversacional, generación de código, flujos agénticos y tool calling, y declara soporte de inglés, chino y ruso. Su relevancia actual radica en que ofrece una alternativa de pesos abiertos ejecutable en hardware de consumo mediante cuantización, con evaluación publicada en IFEval, MATH-500, GSM8K, GPQA Diamond y MMLU-Pro.

El repositorio ocupa 123,9 GB e incluye múltiples niveles de cuantización GGUF. Los resultados de benchmarks proceden de la evaluación del autor sobre el checkpoint padre en FP8 con vLLM, no verificados de forma independiente, por lo que deben interpretarse como datos declarados y no auditados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-32B) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (receta mixta CKA-protected; niveles concretos no detallados, se menciona Q4_K_M) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-32B: un transformer denso de aproximadamente 32,7 mil millones de parámetros. Sobre ese checkpoint, el autor aplica un fine-tune denominado Unslop-v2 mediante su motor Lancet, descrito como un proceso quirúrgico de eliminación de rechazos ("de-refusal") y de respuestas de relleno ("de-slop"). No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset, aunque se referencian tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un pipeline que combina datos de contraste, evaluación tipo arena y RLVR (reinforcement learning con verificación) orientado a consultas SQL e incidentes.

La innovación técnica declarada más destacable es la receta de cuantización "CKA-protected" de precisión mixta, que sustituye al pase uniforme de `llama-quantize` con el objetivo de preservar mejor las activaciones y reducir la degradación de calidad respecto a la cuantización estándar. No se especifican en la información disponible detalles sobre RLHF, DPO ni sobre técnicas de atención lineal o decodificación especulativa.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de problemas matemáticos (evaluado en MATH-500 y GSM8K).
- Generación de código, según las etiquetas del repositorio.
- Tool calling y function calling (etiqueta "tool-use").
- Flujos agénticos y razonamiento multi-paso (etiqueta "agentic").
- Capacidades multilingües limitadas a inglés, chino y ruso según la model card.
- Ejecución local mediante llama.cpp, Ollama, LM Studio y Jan.
- Orientación a consultas SQL e incidentes (dataset Tenet-Incident-SQL-RLVR).

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno en inglés, chino o ruso desplegado con Ollama o llama.cpp, sin dependencia de servicios en la nube, gracias a su formato GGUF y licencia Apache-2.0.
- Generación de código en entornos con restricciones de red: al ejecutarse localmente con llama.cpp o LM Studio, permite autocompletado y generación de funciones en estaciones de trabajo aisladas o air-gapped.
- Automatización de consultas SQL: el entrenamiento sobre Tenet-Incident-SQL-RLVR sugiere uso en la generación y depuración de consultas SQL en herramientas internas de análisis de datos.
- Agentes con tool calling: la etiqueta "agentic" y el soporte de function calling permiten integrarlo en orquestadores que requieran llamadas a APIs o ejecución de acciones encadenadas.
- Procesamiento de documentación técnica multilingüe: con soporte declarado de inglés, chino y ruso, puede emplearse para resumir o traducir documentación técnica entre esos idiomas.
- Evaluación e investigación de alineación: al ser un fine-tune de "de-refusal", resulta útil para estudiar el comportamiento de rechazo y la calidad de instrucciones en modelos abiertos, comparándolo con el Qwen3-32B original.
- Despliegue en hardware de consumo: la disponibilidad de cuantizaciones GGUF permite ejecutarlo en GPUs de gama alta para consumidores, facilitando prototipado sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor (evaluados sobre el checkpoint padre en FP8 con vLLM, no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,844732 |
| IFEval | Instruction-level Strict Accuracy | 0,888489 |
| MATH-500 | Accuracy | 0,748 |
| GSM8K | Strict Match | 0,809704 |
| GSM8K | Accuracy | 0,921911 |
| GSM8K | Flexible Extract | 0,921911 |
| GPQA Diamond | Accuracy | 0,40404 |
| GPQA Diamond | Zero-shot Accuracy | 0,40404 |
| MMLU-Pro | Accuracy | 0,654762 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para un modelo denso de 32,7 mil millones de parámetros, las cuantizaciones GGUF de 4 bits rondan los 18-20 GB y las de 8 bits superan los 32 GB, aunque el autor no publica cifras exactas por nivel.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, se requieren GPUs con al menos 24 GB de VRAM para cuantizaciones de 4 bits (por ejemplo, RTX 3090 o RTX 4090) y GPUs de centro de datos (A100, H100) para precisiones mayores.
- ¿Cabe en GPU de consumo? Sí, en cuantizaciones bajas sobre GPUs de 24 GB o superiores; el autor menciona el nivel Q4_K_M como opción de ejecución rápida.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF:Q4_K_M`), LM Studio, Jan y vLLM (usado para las evaluaciones).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF | 32,7 B (denso) | no disponible | Apache-2.0 | GGUF | Fine-tune de de-refusal y de-slop sobre Qwen3-32B |
| Qwen/Qwen3-32B | 32,7 B (denso) | no disponible | Apache-2.0 | safetensors | Modelo base original, sin ajuste de rechazo |
| Tenet-32B-Qwen3-Unslop-v2 | 32,7 B (denso) | no disponible | Apache-2.0 | no disponible | Checkpoint padre FP8 del que deriva esta cuantización |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son datos declarados por el autor y no han sido verificados de forma independiente; además se midieron sobre el checkpoint padre en FP8, no sobre esta cuantización GGUF concreta.
- El fine-tune de "de-refusal" puede reducir la tasa de rechazos ante peticiones sensibles, lo que incrementa el riesgo de generar contenido inapropiado o dañino si no se aplican salvaguardas externas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación.
- Idiomas limitados a inglés, chino y ruso; el rendimiento en castellano no está evaluado ni declarado.
- La longitud de contexto no se especifica en la información disponible, lo que dificulta planificar despliegues que dependan de ventanas largas.
- La receta de cuantización "CKA-protected" es propia del autor y no ha sido validada de forma externa; la degradación real respecto al checkpoint padre es desconocida.
- Aunque la licencia es Apache-2.0, conviene revisar los términos del modelo base Qwen3-32B y de los datasets empleados antes de un uso comercial.
- El repositorio incluye material promocional y enlaces a servicios de pago del autor; no deben confundirse con especificaciones técnicas del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Checkpoint padre: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI del paper v4: https://doi.org/10.5281/zenodo.24945467
- DOI del informe de sistemas: https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Colección HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
