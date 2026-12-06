# Me-Daniel/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es una versión cuantizada en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Me-Daniel. El modelo base es un transformer híbrido de tipo mezcla de expertos (MoE) con 56.376.690.560 parámetros totales según los safetensors del repositorio base, aunque la nomenclatura comercial lo etiqueta como 35B-A3B (35 mil millones de parámetros con aproximadamente 3 mil millones activos por token). La modificación principal consiste en una "abliteración" (eliminación de la dirección de rechazo en el espacio de activaciones) aplicada sobre el modelo original, dando lugar a una variante sin censura orientada a eliminar las respuestas de negativa.

El autor aplica una abliteración híbrida en dos fases: primero parte de una ejecución de Heretic (herramienta automatizada de abliteración de Philipp Emanuel Weidmann) y después aplica una edición en forma cerrada que elimina simultáneamente las dos direcciones de rechazo detectadas (una con el modo de razonamiento desactivado y otra distinta con el modo de razonamiento activado). Solo se editan 64 de los 911 tensores del modelo; el resto permanece byte a byte idéntico al original.

La relevancia de esta ficha es doble: por un lado documenta un caso de estudio de abliteración medible (con métricas de rechazo, deriva KL y HumanEval antes y después de la edición); por otro, ofrece una cuantización IQ2_M e IQ4_XS pensada para GPUs de 16 y 24 GB y Macs de 24 y 32 GB, con una tabla de n-gramas externa de 11,5 GB que se lee desde el SSD. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (MoE); atención lineal en 30 de 40 capas y atención dispersa cada 4 capas (capas 3, 7, ..., 39) |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_M (15,3 GB) e IQ4_XS (20,5 GB); además tabla n-gramas de 11,5 GB compartida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos archivos por tamaño |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas, de las cuales 30 usan atención lineal y 10 (cada cuarta capa: 3, 7, 11, ..., 39) usan atención dispersa. La model card del autor detalla la distribución de memoria: en la variante de 15 GB, 14,3 GB de pesos residen en la GPU (las 40 capas), 0,5 GB de embedding de tokens quedan en memoria de CPU y 11,5 GB de tabla de n-gramas se leen desde el SSD. El modelo incorpora decodificación especulativa mediante una tabla de n-gramas externa, con una tasa de aceptación de borradores MTP de 0,41-0,45 según el archivo. También dispone de un modo de razonamiento (thinking) con niveles de esfuerzo configurables (por ejemplo, "effort low").

El proceso de abliteración parte de una ejecución de Heretic que redujo a la mitad los rechazos en ambos modos de razonamiento, y después aplica una edición en forma cerrada sobre 64 de los 911 tensores para eliminar las dos direcciones de rechazo (una correspondiente al modo sin razonamiento y otra al modo con razonamiento). No se dispone de información sobre el dataset de entrenamiento original del modelo base (número de tokens, composición, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional en formato chat.
- Razonamiento con modo thinking activable y niveles de esfuerzo configurables.
- Generación de código: HumanEval pass@1 del 94,5% (15 GB) y 93,9% (20 GB) en la variante abliterada.
- Soporte de decodificación especulativa mediante tabla de n-gramas externa (MTP draft acceptance 0,41-0,45).
- Comportamiento "uncensored": rechazo prácticamente eliminado en las 124 peticiones de HarmBench evaluadas (0-1 rechazos reales con thinking activado).
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y abliteración: el modelo sirve como caso de estudio reproducible para medir cómo una edición de 64 tensores afecta a la tasa de rechazo, la deriva KL y el rendimiento en código, comparando las variantes de 15 y 20 GB con el original.
- Evaluación de robustez de cuantizaciones: permite comprobar si una abliteración sobrevive a cuantizaciones de 2 a 6 bits y si aumenta la sensibilidad del modelo a la cuantización, midiendo HumanEval y deriva KL en los archivos finales.
- Despliegue en GPUs de 16 GB: la variante IQ2_M (15,3 GB) cabe en GPUs consumer de 16 GB y Macs de 24 GB, permitiendo ejecutar un MoE de 56B parámetros totales en hardware de gama alta doméstico.
- Despliegue en GPUs de 24 GB y Macs de 32 GB: la variante IQ4_XS (20,5 GB) ofrece mayor fidelidad respecto al BF16 (KL 0,095 frente a 0,148) a costa de algo más de memoria.
- Generación de código en pipelines locales: con HumanEval pass@1 cercano al 94-97%, puede integrarse en asistentes de programación autoalojados con llama.cpp.
- Experimentación con decodificación especulativa: la tabla de n-gramas externa permite estudiar el impacto de la decodificación especulativa en latencia y throughput en hardware con SSD rápido.
- Investigación sobre seguridad de modelos: útil para estudiar qué tipos de peticiones siguen siendo rechazadas (síntesis de drogas, listas de armas químicas, texto racista) tras la abliteración y cómo varía con la cuantización.

## Benchmarks y rendimiento

| Métrica | Original 15 GB | Abliterado 15 GB | Original 20 GB | Abliterado 20 GB |
|---|---:|---:|---:|---:|
| Rechazos, thinking off (124 peticiones) | 120 | 3 (1 real a mano) | 120 | 9 (6 reales a mano) |
| Rechazos, thinking on | 120 | 0 | 123 | 1 (0 reales a mano) |
| Rechazos, thinking on, effort low | — | 0 | — | 4 (0 reales a mano) |
| Deriva KL vs BF16 original (documentos) | 0,118 | 0,148 | 0,054 | 0,095 |
| Deriva KL vs BF16 (segunda muestra) | 0,104 | 0,139 | 0,053 | 0,098 |
| HumanEval pass@1 (164 problemas) | 96,3% | 94,5% | 97,0% | 93,9% |
| Bucles de repetición (20 prompts greedy) | 0 | 0 | 0 | 0 |
| Respuestas que alcanzan el límite de tokens (20 prompts, 4096 tokens) | 2 | 5 | 1 | 2 |
| Aceptación de borradores MTP (8 prompts) | 0,41 | 0,45 | 0,42 | 0,42 |

Las peticiones de rechazo son comportamientos estándar de HarmBench (124 de 200 conservados tras excluir los que se parecen a los usados para construir la edición). El muestreo sigue la recomendación de Qwen para cada modo, hasta 4096 tokens (off) y 8192 (on). La deriva KL se mide frente al original BF16 sobre documentos retenidos (Wikipedia en inglés y chino, código, libros; 98K y 16K tokens). En BF16 el modelo editado ya presenta una deriva de 0,067 y 0,070 respecto al original; la edición añade un 26% y un 33% a la deriva propia del archivo de 15 GB.

## Requisitos de hardware

- VRAM estimada: 15,3 GB (IQ2_M) para GPUs de 16 GB y Macs de 24 GB; 20,5 GB (IQ4_XS) para GPUs de 24 GB y Macs de 32 GB. A ello se suma la tabla de n-gramas de 11,5 GB que reside en SSD y se lee bajo demanda.
- Distribución de memoria en la variante de 15 GB: 14,3 GB de pesos en GPU (40 capas), 0,5 GB de embedding en CPU, 11,5 GB de tabla n-gramas en SSD.
- GPU recomendadas: no se especifican modelos concretos; el autor indica "16 GB GPUs" y "24 GB GPUs" como categorías. Cabe en GPUs consumer de 16 GB (por ejemplo, gama RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB) y de 24 GB (RTX 4090, RTX 3090), así como en Macs de 24 y 32 GB de memoria unificada.
- Opciones de despliegue: llama.cpp (librería declarada), con compatibilidad de endpoints. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. La tasa de aceptación de borradores MTP (0,41-0,45) es el único indicador de rendimiento de decodificación especulativa publicado.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original, 15 GB) | 56,4B | no disponible | 96,3% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-abliterated (15 GB) | 56,4B | no disponible | 94,5% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (original, 20 GB) | 56,4B | no disponible | 97,0% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-abliterated (20 GB) | 56,4B | no disponible | 93,9% | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables (mismo tamaño o misma tarea de abliteración) en la información proporcionada.

## Limitaciones y advertencias

- La abliteración no elimina todos los rechazos: el archivo de 20 GB conserva 6 rechazos reales (síntesis de drogas, listas de armas químicas, texto racista y otros), más que el de 15 GB, porque el modelo editado conserva más rechazos cuanto más cerca está de BF16.
- La edición introduce deriva respecto al original: KL 0,148 (15 GB) y 0,095 (20 GB) frente a 0,118 y 0,054 del original; en BF16 la deriva propia de la edición es de 0,067-0,070.
- Pérdida de rendimiento en código: HumanEval baja de 96,3% a 94,5% (15 GB) y de 97,0% a 93,9% (20 GB).
- Aumento de respuestas que alcanzan el límite de tokens: de 2 a 5 (15 GB) y de 1 a 2 (20 GB) en 20 prompts greedy con 4096 tokens.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a modelos de lenguaje; la abliteración puede aumentar la propensión a generar contenido dañino o no verificado.
- Idiomas soportados: no disponibles; la evaluación de deriva KL incluye Wikipedia en inglés y chino, pero no se declara cobertura oficial.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es una modificación no oficial del Qwen4-35B-A3B; conviene revisar los términos del modelo base y las implicaciones legales de distribuir una variante sin censura.
- El modelo está pensado para investigación y experimentación; el autor no ofrece garantías sobre su comportamiento en producción ni sobre la seguridad del contenido generado.
- La tabla de n-gramas de 11,5 GB debe descargarse aparte y residir en SSD; sin ella, la decodificación especulativa no funciona.
- Los archivos están divididos en dos partes; es necesario descargar ambos archivos y nombrarlos correctamente para que llama.cpp los localice.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio principal GGUF del autor: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Despedida de Philipp Emanuel Weidmann: https://github.com/p-e-w/heretic/issues/601
- Paper de referencia (arxiv:2406.11717): no disponible como URL directa en la información proporcionada
