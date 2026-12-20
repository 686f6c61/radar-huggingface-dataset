# ecogpt/humanizer-mini-9b-FP8

## Resumen

EcoGPT Humanizer Mini 9B (FP8 Dynamic) es un modelo denso de 9B parámetros derivado de Qwen/Qwen3.5-9B y destilado a partir de EcoGPT Humanizer v195b (122,6B), desarrollado por Karsten Palmer para EcoGPT. Su propósito específico es reescribir textos generados por IA para que suenen a escritura humana natural, preservando hechos, cifras, estructura y estilo del borrador original en una sola pasada.

El modelo emplea una plantilla ChatML directa sin modo de razonamiento (sin etiquetas think), lo que permite obtener la reescritura inmediatamente en vLLM, llama.cpp, Ollama, LM Studio y MLX. Se distribuye en formato FP8 dinámico con compresión mediante compressed-tensors, con un tamaño de repositorio de 12,8 GB y 9.409.813.744 parámetros totales.

Su relevancia radica en que traslada las capacidades de un modelo profesor de 122,6B a un estudiante de 9B que cabe en 8 GB de VRAM o en un Mac de 16 GB, con métricas de fidelidad mecánica superiores al profesor (71,9% frente a 53,1%) y retención de números del 98,7% frente al 88,9% del profesor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5) |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (configurado en el ejemplo de vLLM) |
| Tipos de cuantización | FP8 dinámico (compressed-tensors); familia con variantes GGUF, MLX-8bit y MLX-4bit |
| Idiomas soportados | Inglés (en) |
| Licencia | MRL-0.1 (Mistral AI Research License, solo uso no comercial / investigación) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un transformer denso basado en Qwen/Qwen3.5-9B (arquitectura original Apache 2.0) sobre el que se ha realizado destilación desde el profesor EcoGPT Humanizer v195b, un modelo de 122,6B derivado a su vez de mistralai/Mistral-Large-Instruct-2411. La destilación se orientó a una tarea concreta: la reescritura humanizadora en una sola pasada (one-shot), sin bloques de razonamiento intermedios.

La plantilla de chat es ChatML directa sin etiquetas think, de modo que el modelo emite la reescritura de forma inmediata. El autor recomienda parámetros de muestreo específicos: temperature=0.95, top_p=0.96, min_p=0.020, presence_penalty=0.08, con tokens de parada `<|im_end|>` y `<|endoftext|>`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reescritura de textos generados por IA para que suenen a escritura humana natural, en una sola pasada.
- Preservación de hechos, nombres propios, números, fechas, citas directas, URL, marcadores de posición y encabezados de sección del borrador original.
- Mantenimiento de la estructura de párrafos, listas numeradas y viñetas.
- Conservación del idioma, voz, registro y punto de vista del texto original.
- Generación de texto conversacional en inglés.
- No dispone de modo de razonamiento (sin etiquetas think); el autor lo describe explícitamente como non-thinking.
- No se documentan capacidades de tool calling, function calling, agentes ni visión en la información disponible.

## Casos de uso

- Reescritura de memorandos y correos corporativos: el modelo recibe un borrador generado por IA y devuelve una versión con voz humana manteniendo cifras, fechas y encabezados, adecuado por su alta retención de números (98,7%).
- Edición de ensayos y prosa académica: útil para publicaciones o trabajos estudiantiles donde se quiere reducir el rastro estilístico de IA sin alterar citas ni datos, gracias a la instrucción de preservar citas directas y hechos textualmente.
- Explicadores técnicos: reescritura de documentación o artículos técnicos manteniendo la estructura de secciones y los términos técnicos, con una ratio de longitud mediana de 0,978x (prácticamente idéntica al original).
- Pipeline de publicación automatizada: integrable en vLLM con prefix caching para procesar lotes de borradores en un flujo de CI/CD editorial, con una sola llamada por documento.
- Despliegue en hardware modesto: al caber en 8 GB de VRAM o en un Mac de 16 GB, es adecuado para prototipos locales de humanización sin depender de API externas.
- Evaluación comparativa de detectores de IA: el modelo sirve como generador controlado en pruebas internas con detectores calibrados (DualDet), dado que el autor publica métricas reproducibles sobre un conjunto de 64 documentos.
- Filtrado de estilo en plataformas de contenido: normalización de textos enviados por usuarios que hayan sido generados con asistentes, preservando la información factual y la estructura.

## Benchmarks y rendimiento

Evaluación sobre 64 borradores AI held-out (memorandos, correos, ensayos, prosa académica, explicadores técnicos), puntuados con el detector calibrado ecogpt/dualdet-v3-9b (sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no puntuaciones de API en vivo), más comprobaciones mecánicas automáticas:

| Modelo | DualDet GZ5 Pass | DualDet PG41 Pass | DualDet Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher v195b-FP8 (122,6B) | 31/64 (48,4%) | 52/64 (81,2%) | 31/64 (48,4%) | 53,1% | 20,3% | 0,956x | 0,889 |
| Mini 9B (FP8 Dynamic) | 32/64 (50,0%) | 52/64 (81,2%) | 32/64 (50,0%) | 71,9% | 32,8% | 0,978x | 0,987 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB en FP8 dinámico (según el autor, "runs on 8 GB VRAM / 16 GB Mac").
- GPU recomendadas: no especificadas por el autor; el formato FP8 requiere GPU con soporte FP8 (H100, L40S, RTX 4090 con kernels compatibles) o bien usar las variantes GGUF/MLX para otras plataformas.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB o más con soporte de cuantización FP8; las variantes GGUF y MLX-4bit amplían la compatibilidad a Macs de 16 GB.
- Opciones de despliegue: vLLM (ejemplo oficial con `--max-model-len 4096 --enable-prefix-caching`), llama.cpp, Ollama, LM Studio y MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Strict Joint+Mech) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoGPT Humanizer Mini 9B FP8 | 9,4B | 4096 | 32,8% | MRL-0.1 (no comercial) | Hugging Face, FP8/GGUF/MLX |
| EcoGPT Humanizer v195b FP8 (profesor) | 122,6B | no disponible | 20,3% | MRL-0.1 (no comercial) | Hugging Face, NVFP4 |
| EcoGPT Humanizer Mini 14B / 27B | 14B / 27B | no disponible | no disponible | MRL-0.1 (no comercial) | Hugging Face, FP8/GGUF/MLX |

No se dispone de datos de modelos comparables de otros autores para esta tarea concreta de humanización en la información proporcionada.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso exclusivamente no comercial y de investigación; cualquier uso comercial requiere licencia separada de Mistral AI.
- Obligación de atribución (MRL §2.3): todo uso, derivado, benchmark o publicación debe acreditar a EcoGPT con enlaces a ecogpt.com y al modelo.
- Solo inglés: el modelo está etiquetado únicamente para el idioma inglés, aunque la instrucción recomienda mantener el idioma original.
- Riesgo de alucinación: aunque el prompt recomienda no inventar detalles, no se documentan garantías formales de fidelidad factual más allá de las comprobaciones mecánicas.
- Métricas de evaluación basadas en un detector calibrado propio (dualdet-v3-9b), no en APIs de terceros en vivo (GPTZero, Pangram); los resultados pueden no trasladarse a otros detectores.
- Contexto limitado a 4096 tokens en la configuración recomendada, lo que restringe borradores largos.
- Sin modo de razonamiento: no es adecuado para tareas que requieran cadena de pensamiento explícita.
- El modelo base Qwen3.5-9B es Apache 2.0, pero los pesos destilados quedan sujetos a la licencia del profesor (Mistral), lo que condiciona su redistribución y uso.
- Sin datos publicados de sesgos, latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-9b-FP8
- Modelo profesor: https://huggingface.co/ecogpt/humanizer-v195b
- Detector calibrado: https://huggingface.co/ecogpt/dualdet-v3-9b
- Variante 9B sin cuantizar: https://huggingface.co/ecogpt/humanizer-mini-9b
- Variante GGUF: https://huggingface.co/ecogpt/humanizer-mini-9b-GGUF
- Variante MLX-8bit: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit
- Flagship NVFP4: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Estudio EcoGPT: https://ecogpt.com/study
- Contacto comercial Mistral AI: https://mistral.ai/contact/
