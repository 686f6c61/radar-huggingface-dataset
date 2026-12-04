# FactorialGenrativeModals/ada-4b

## Resumen

Ada 4B es una redistribución renombrada del modelo `prism-ml/Ternary-Bonsai-2-4B-gguf` de Prism ML, publicada por el usuario FactorialGenrativeModals bajo licencia Apache-2.0. No es un modelo base original: se trata de los mismos pesos ternarios redistribuidos con un nombre nuevo, un system prompt propio y unos valores por defecto de inferencia modificados (pensamiento extendido desactivado, contexto limitado a 4.096 tokens). El modelo se presenta como un asistente general de 4B parámetros de la línea "Ada", bautizado en honor a Ada Lovelace.

Técnicamente es un transformer de 4.205.751.296 parámetros (4,2B) cuantizado en formato ternario Q2_0, distribuido como GGUF para su uso con Ollama y llama.cpp. El modelo base declara una ventana de contexto de hasta 262K tokens, aunque esta distribución la recorta a 4.096 tokens por defecto para priorizar la velocidad. Incluye un proyector de visión (`mmproj.gguf`) que habilita entrada de imágenes si se usa con un runtime compatible.

Su relevancia es limitada pero concreta: ofrece un asistente conversacional extremadamente ligero (repo de 1,6 GB) que puede ejecutarse en CPU, con soporte de tool calling y visión, bajo licencia permisiva. Es un ejemplo de cómo la cuantización ternaria permite desplegar modelos de 4B en hardware muy modesto, a costa de una pérdida de calidad factual y aritmética notable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base: Ternary-Bonsai-2-4B; renderer/parser qwen3.5) |
| Parámetros totales | 4.205.751.296 (4,2B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K en el modelo base; 4.096 tokens por defecto en esta distribución |
| Tipos de cuantización | Q2_0 (ternaria, 2 bits); no se aplicó cuantización adicional |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`ada-4b-4B-Q2_0.gguf`, `mmproj.gguf`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que se trata de un transformer con pesos ternarios (Q2_0) y que utiliza el renderer y parser de qwen3.5 en Ollama, lo que sugiere una estructura compatible con la familia Qwen 3.5. El modelo base declara capacidad de visión mediante un proyector multimodal separado (`mmproj.gguf`) y soporte de tool use.

No se han publicado en la información proporcionada datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El modelo base incorpora un modo de pensamiento extendido (etiquetas think) que esta distribución desactiva por defecto mediante el system prompt (`/no_think`) y el flag `--hidethinking` de Ollama. Los cambios introducidos por el redistribuidor son exclusivamente de configuración: renombrado, system prompt de identidad y valores por defecto de inferencia (temperatura baja, límite de `num_predict`, contexto reducido).

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento básico y respuesta a preguntas factuales simples.
- Generación de código (funciones sencillas en Python, entre otros).
- Aritmética elemental (con errores frecuentes si el pensamiento extendido está desactivado).
- Visión: entrada de imágenes mediante `mmproj.gguf` y runtime compatible.
- Tool calling / function calling (declarado en la model card).
- Modo de pensamiento extendido (etiquetas think), desactivado por defecto en esta distribución.
- Identidad configurada como "Ada 4B" mediante system prompt; instruido para no reclamar ser Qwen, ChatGPT u otro modelo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional en local para equipos sin GPU: el modelo corre en CPU a velocidades de 21-47 tok/s según la tarea, lo que lo hace viable en portátiles y servidores modestos para chat de propósito general.
- Autocompletado y ayuda de escritura: con contexto de 4.096 tokens y baja latencia, sirve para redacción asistida y resúmenes de textos cortos en entornos con recursos limitados.
- Generación de snippets de código: útil para funciones simples y boilerplate en pipelines de desarrollo, siempre con revisión humana dado el riesgo de error del cuantizado ternario.
- Pruebas de concepto de tool calling: permite validar integraciones de function calling y agentes ligeros antes de migrar a modelos mayores, gracias a su soporte declarado de tool use.
- Clasificación y extracción de información con imágenes: usando el proyector de visión, puede etiquetar o describir imágenes sencillas en aplicaciones de demostración.
- Despliegue en dispositivos edge o embebidos: su tamaño de 1,6 GB y su naturaleza ternaria permiten ejecutarlo en hardware con poca memoria, como Raspberry Pi o mini-PC, para tareas de asistencia offline.
- Educación y experimentación: buen banco de pruebas para estudiar el impacto de la cuantización ternaria en la calidad frente a modelos de 4B en FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente mediciones locales en CPU con el pensamiento desactivado:

| Prompt | Resultado | Velocidad |
|---|---|---|
| Who are you? Answer in one sentence. | "I am Ada 4B, a general assistant designed for balanced every" | 21,7 tok/s |
| What is 17*23? Answer with the number only. | "391" | 34,2 tok/s |
| What is the capital of France? One word. | "Paris" | 47,0 tok/s |
| Write a Python function that returns the sum of a list. | `def sum_list(lst): return sum(lst)` | 27,8 tok/s |

La propia model card documenta una inconsistencia relevante: con pensamiento desactivado, `17 * 23` devolvió `491` (0,7 s, 4 tokens), mientras que con pensamiento activado devolvió `391` (13 s, 165 tokens). Estas cifras provienen de una única máquina con CPU y no son representativas de otros entornos.

## Requisitos de hardware

- VRAM/RAM estimada: el repo pesa 1,6 GB, por lo que la inferencia cabe holgadamente en 2-3 GB de memoria (el proyector de visión añade unos cientos de MB adicionales).
- GPU recomendadas: no requiere GPU; funciona en CPU. Con GPU, cualquier tarjeta con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.) es suficiente. Para mayor throughput, A100 o H100 no aportan ventaja significativa dado el cuello de botella del cuantizado ternario y el tamaño del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU.
- Opciones de despliegue: Ollama (requiere versión 0.40.6 o superior por el renderer qwen3.5) y llama.cpp con soporte de qwen3.5 / ternary Bonsai. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: medidos en CPU en la model card, entre 21,7 y 47,0 tok/s según la tarea; con pensamiento extendido activado, la latencia sube notablemente (13 s para una multiplicación).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Ada 4B | 4,2B | 262K (base) / 4.096 (defecto) | Ternaria Q2_0 (GGUF) | Apache-2.0 | Redistribución de Ternary-Bonsai-2-4B con prompt propio |
| prism-ml/Ternary-Bonsai-2-4B-gguf | 4,2B | 262K | Ternaria Q2_0 (GGUF) | Apache-2.0 | Modelo base original; mismas capacidades sin el system prompt de Ada |
| Qwen 3.5 4B (referencia del renderer) | ~4B | no disponible | Múltiples (GGUF, safetensors) | no disponible | Familia cuyo parser/renderer usa Ada 4B; comparación directa no disponible en la información |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría. La comparación más directa es con el propio modelo base, del que Ada 4B solo difiere en nombre, system prompt y valores por defecto de inferencia.

## Limitaciones y advertencias

- La cuantización ternaria de 2 bits degrada la calidad: se esperan errores factuales y aritméticos, documentados en la propia model card (por ejemplo, `491` en lugar de `391` con pensamiento desactivado).
- El system prompt fija identidad y estilo, pero no mejora la fiabilidad factual del modelo.
- El contexto por defecto está recortado a 4.096 tokens frente a los 262K del modelo base; para tareas de contexto largo hay que reconfigurar el runtime.
- La visión requiere `mmproj.gguf` y un runtime compatible; sin él, la entrada de imágenes no funciona.
- El pensamiento extendido está desactivado por defecto por velocidad; para matemáticas, lógica o código donde la precisión importa, hay que activarlo (`think: true` o quitar `--hidethinking`), con el coste de latencia asociado.
- Requiere Ollama 0.40.6+ o una build reciente de llama.cpp con soporte de qwen3.5 / ternary Bonsai; versiones antiguas no funcionarán.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse la atribución a Prism ML y el aviso de cambios (archivos LICENSE y NOTICE).
- No está afiliado ni respaldado por Prism ML; es una redistribución de terceros.
- Los idiomas soportados no están documentados, lo que impide garantizar un rendimiento multilingüe uniforme.
- No se han publicado benchmarks estándar; las únicas métricas son mediciones locales en una sola máquina con CPU.
- Para producción con requisitos de precisión, este modelo no es adecuado sin una capa de verificación externa.

## Enlaces

- Hugging Face: https://huggingface.co/FactorialGenrativeModals/ada-4b
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
