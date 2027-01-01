# 335ibro/oathburn-j2s9-ghost-gpu

## Resumen

`335ibro/oathburn-j2s9-ghost-gpu` es un checkpoint de generación de texto publicado en Hugging Face por el usuario `335ibro`, con arquitectura Transformer decoder y 134.515.008 parámetros totales según los metadatos del Hub (0,3 GB de tamaño de repositorio). La model card del repositorio describe el modelo SmolLM2 de la familia SmolLM2 (135M, 360M y 1.7B) desarrollada por Hugging Face, por lo que el checkpoint parece corresponder al tamaño de 135M, aunque el identificador del repositorio no coincide con el nombre canónico `HuggingFaceTB/SmolLM2-135M`.

El modelo está orientado a tareas de generación de texto y conversación en inglés, con soporte declarado de seguimiento de instrucciones, reescritura de texto, resumen y, en la variante de 1.7B, function calling. Su relevancia principal es la de un modelo compacto ejecutable en dispositivo (CPU, GPU de consumo e incluso entornos embebidos) con licencia Apache 2.0, lo que facilita su integración en productos y pipelines sin restricciones comerciales.

La información disponible es limitada: el repositorio no registra descargas ni likes, y la model card procede de la familia SmolLM2 en lugar de documentar específicamente este checkpoint. Los datos de benchmarks y entrenamiento que se citan a continuación corresponden a SmolLM2-135M según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (según la model card de SmolLM2) |
| Parametros totales | 134.515.008 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (la model card cita la variante "SmolLM2-135M-8k" en la tabla de evaluación) |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos safetensors en bfloat16/float16 según la model card) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

Arquitectura Transformer decoder, con pesos en precisión bfloat16 y entrenamiento realizado en 64 GPU H100 mediante el framework nanotron. Según la model card, la familia SmolLM2 se entrenó con 2 billones (2T) de tokens procedentes de una combinación diversa de conjuntos de datos: FineWeb-Edu, DCLM y The Stack, junto con conjuntos filtrados propios. La variante instruct se obtuvo con fine-tuning supervisado (SFT) sobre conjuntos públicos y propios, seguido de Direct Preference Optimization (DPO) con UltraFeedback.

La model card indica que el modelo instruct incorpora además datos de Argilla (como Synth-APIGen-v0.1) para tareas de reescritura, resumen y function calling (esta última solo para la variante de 1.7B). No se documentan innovaciones técnicas adicionales específicas de este checkpoint, ni si el repositorio `oathburn-j2s9-ghost-gpu` es un fine-tuning del modelo base, una cuantización o una copia renombrada.

## Capacidades

- Generación de texto en inglés con arquitectura causal.
- Seguimiento de instrucciones y conversación multiturno (pipeline `text-generation`, tag `conversational`).
- Reescritura de texto y resumen.
- Razonamiento y conocimiento general básico, según la model card de SmolLM2.
- Soporte de function calling declarado únicamente para la variante de 1.7B; no se confirma para este checkpoint de 135M.
- Capacidades multilingües limitadas al inglés.
- No se declaran capacidades de visión, audio, modo de razonamiento extendido ni agentes multipaso.

## Casos de uso

- Generación de texto en el dispositivo: el modelo de 134M de parámetros ocupa alrededor de 270 MB en bfloat16 y se puede ejecutar en CPU, portátiles sin GPU dedicada o dispositivos con memoria restringida, lo que lo hace adecuado para asistentes embebidos sin conexión.
- Autocompletado y sugerencias en editores: su tamaño reducido permite latencias bajas en entornos locales y una integración sencilla con la librería `transformers`.
- Clasificación y etiquetado de texto como tarea auxiliar: puede usarse en pipelines de preprocesado o etiquetado semiautomático donde el coste de inferencia sea crítico.
- Prototipado rápido de aplicaciones conversacionales: sirve como modelo de referencia para validar interfaces de chat y flujos de `text-generation-inference` antes de pasar a modelos mayores.
- Generación de resúmenes cortos o reescrituras de párrafos en inglés: la model card menciona específicamente tareas de reescritura y resumen en la variante instruct.
- Experimentación académica y de investigación: con licencia Apache 2.0 y 134M de parámetros, es un candidato para estudiar técnicas de alineación (SFT y DPO) o de cuantización con requisitos de cómputo mínimos.
- Evaluación de infraestructura de despliegue: por su tamaño, se puede usar para probar configuraciones de vLLM, TGI, llama.cpp u Ollama en entornos locales antes de escalar a modelos de mayor tamaño.

## Benchmarks y rendimiento

Los datos proceden de la model card de la familia SmolLM2 y comparan SmolLM2-135M con SmolLM-135M.

Modelo base preentrenado:

| Metrica | SmolLM2-135M-8k | SmolLM-135M |
|---|---|---|
| HellaSwag | 42.1 | 41.2 |
| ARC (media) | 43.9 | 42.4 |
| PIQA | 68.4 | 68.4 |
| MMLU (cloze) | 31.5 | 30.2 |
| CommonsenseQA | 33.9 | 32.7 |
| TriviaQA | 4.1 | 4.3 |
| Winogrande | 51.3 | 51.3 |
| OpenBookQA | 34.6 | 34.0 |
| GSM8K (5-shot) | 1.4 | 1.0 |

Modelo instruct:

| Metrica | SmolLM2-135M-Instruct | SmolLM-135M-Instruct |
|---|---|---|
| IFEval (media prompt/inst) | 29.9 | 17.2 |
| MT-Bench | 1.98 | 1.68 |
| HellaSwag | 40.9 | 38.9 |
| ARC (media) | 37.3 | 33.9 |
| PIQA | 66.3 | 64.0 |
| MMLU (cloze) | 29.3 | 28.3 |
| BBH (3-shot) | 28.2 | 25.2 |
| GSM8K (5-shot) | 1.4 | 1.4 |

No se han publicado benchmarks específicos del repositorio `335ibro/oathburn-j2s9-ghost-gpu` en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 270 MB en bfloat16/float16 para 134.515.008 parámetros. En FP32 serían aproximadamente 540 MB; en cuantización de 8 bits, en torno a 135 MB, y en 4 bits, alrededor de 70 MB (estimaciones calculadas a partir del número de parámetros; la model card indica una huella de 723,56 MB para el modelo de referencia en su ejemplo de uso con `torch.bfloat16` y `device_map="auto"`).
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM, incluidas GTX 1050/1650, RTX 3050, RTX 4060, RTX 4090, A100, H100 y GPUs integradas. Para este tamaño no se requiere hardware de centro de datos.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU comerciales de los últimos años, y también en CPU.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (tag `text-generation-inference`), `endpoints_compatible`; vLLM, llama.cpp y Ollama son compatibles con arquitecturas tipo Llama/Transformer decoder, aunque no se declaran explícitamente en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada. Con 134M de parámetros en una GPU de consumo se esperan tasas de centenares a miles de tokens por segundo, pero no hay cifras publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MMLU cloze) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 335ibro/oathburn-j2s9-ghost-gpu | 134.515.008 | no disponible | no disponible (el modelo de referencia SmolLM2-135M obtiene 31.5 en base y 29.3 en instruct) | Apache 2.0 | Hugging Face, 0 descargas |
| SmolLM2-135M (HuggingFaceTB) | 135M | 8k (variante citada como SmolLM2-135M-8k) | 31.5 base / 29.3 instruct | Apache 2.0 | Hugging Face, ampliamente difundido |
| SmolLM-135M | 135M | no disponible | 30.2 base / 28.3 instruct | Apache 2.0 | Hugging Face |
| SmolLM2-360M | 360M | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo está entrenado y orientado principalmente a inglés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Riesgo elevado de alucinación: con 134M de parámetros, el conocimiento factual es muy limitado (TriviaQA 4.1 y GSM8K 1.4 en la variante base). No debe usarse como fuente de información fiable.
- Puede reproducir sesgos presentes en los datos de entrenamiento (FineWeb-Edu, DCLM, The Stack, UltraFeedback).
- La model card no documenta las limitaciones específicas de este checkpoint renombrado ni si se ha modificado respecto al modelo original.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, siempre que se conserve la atribución y el aviso de licencia.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2027-01-01: no existe evidencia de validación por parte de la comunidad. Conviene verificar la integridad de los pesos y la coincidencia con el modelo original antes de usarlo en producción.
- El identificador del repositorio y el contenido de la model card no coinciden con el nombre canónico del modelo (SmolLM2-135M), lo que sugiere que puede tratarse de una derivación, un renombrado o un experimento no documentado.
- El contexto máximo efectivo no está confirmado para este checkpoint; la model card menciona 8k en la variante evaluada, pero no se especifica en los metadatos del Hub.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/335ibro/oathburn-j2s9-ghost-gpu)
- [Paper de SmolLM2 (arXiv:2502.02737)](https://arxiv.org/abs/2502.02737)
- [Dataset SFT smol-smoltalk](https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk)
- [Código de fine-tuning (alignment-handbook)](https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2)
- [Dataset UltraFeedback](https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized)
- [Dataset Synth-APIGen-v0.1 (Argilla)](https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1)
- [Framework nanotron](https://github.com/huggingface/nanotron/tree/main)
- [Herramienta lighteval](https://github.com/huggingface/lighteval)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
