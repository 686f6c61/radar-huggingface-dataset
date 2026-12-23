# ecogpt/humanizer-mini-27b-GGUF

## Resumen

EcoHuman Mini 27B (GGUF imatrix) es un modelo denso de 27B parámetros especializado en "humanización" de texto: reescribe borradores generados por IA para que suenen a escritura humana natural, preservando hechos, cifras, estructura y citas. Lo desarrolla EcoGPT (Karsten Palmer) y se destila a partir de EcoHuman-1 (122,6B, a su vez derivado de Mistral-Large-Instruct-2411) sobre la arquitectura base Qwen/Qwen3.5-27B.

La relevancia actual radica en su enfoque de un solo paso ("one-shot") con plantilla ChatML sin etiquetas think, lo que permite inferencia inmediata en vLLM, llama.cpp, Ollama, LM Studio y MLX sin fases de razonamiento previas. El repositorio ofrece cuantizaciones GGUF con matriz de importancia específica del dominio (imatrix.dat) desde Q8_0 (26,63 GiB) hasta Q3_K_M (12,58 GiB), lo que facilita su despliegue en GPU de consumo de 24 GB o Mac de 32 GB.

Es un modelo de nicho: no es un asistente generalista, sino una herramienta de reescritura estilística orientada a mitigar la detección de texto generado por IA en memorandos, correos, ensayos y prosa técnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.5-27B) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (ejemplo de despliegue con `-c 4096`) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M (imatrix de dominio) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Mistral AI Research License (MRL-0.1), uso no comercial / solo investigación |
| Formato de pesos | GGUF (repo de 115,6 GB con múltiples cuantizaciones) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de ~26,9B parámetros que hereda la arquitectura de Qwen/Qwen3.5-27B (Apache 2.0) y se destila a partir de EcoHuman-1 (122,6B, derivado de Mistral-Large-Instruct-2411). El proceso de destilación es específico de tarea: no busca replicar capacidades generales del profesor, sino su comportamiento de reescritura humanizadora en un único paso generativo.

La plantilla es ChatML limpia y directa, sin bloques de razonamiento (etiquetas think), de modo que la salida es directamente el texto reescrito. El autor recomienda una instrucción fija que exige preservar estructura de párrafos, elementos numerados, hechos, nombres propios, fechas, citas, URL y placeholders, sin inventar detalles ni alterar la longitud. Los parámetros de muestreo sugeridos son `temperature=0.95`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.08`, con tokens de parada `<|im_end|>` y `<|endoftext|>`. Las cuantizaciones GGUF se generaron con una matriz de importancia de dominio (`imatrix.dat`) y se validaron con una compuerta de humo de 16 documentos.

## Capacidades

- Reescritura de texto en un solo paso: transforma borradores de IA en prosa con voz humana manteniendo registro, voz y punto de vista.
- Preservación de fidelidad mecánica: retención de números, fechas, citas directas, URL, placeholders y encabezados.
- Mantenimiento de estructura: conserva párrafos, listas numeradas y viñetas.
- Plantilla sin razonamiento: salida directa sin fase de pensamiento, apta para pipelines de baja latencia.
- Multilingüe: limitado a inglés según los metadatos (`language: en`).
- Capacidades de asistente general, tool calling, visión, audio o agentes: no disponibles / no documentadas en la información proporcionada.

## Casos de uso

- Humanización de memorandos y correos internos: reescribir comunicaciones corporativas generadas por IA para que suenen naturales antes de enviarlas, manteniendo cifras y fechas intactas gracias a la retención numérica del modelo (0,911 en la suite de evaluación).
- Revisión de ensayos académicos: suavizar la prosa de borradores estudiantiles generados con IA, conservando estructura de párrafos y citas textuales sin añadir afirmaciones nuevas.
- Explicaciones técnicas externas: reescribir documentación o artículos técnicos generados automáticamente para reducir marcas estilísticas de IA antes de su publicación en un blog o wiki.
- Preprocesado en pipelines de contenido: integrar el modelo como paso de post-procesado en un flujo que genera borradores con un LLM generalista y luego los pasa por EcoHuman Mini para ajustar el tono.
- Evaluación de detectores: usar el modelo como generador controlado para probar la robustez de detectores de texto IA en entornos de investigación (uso no comercial).
- Prototipado local en estaciones de trabajo: desplegar la cuantización Q4_K_M (15,59 GiB) en una GPU de 24 GB para experimentar con reescritura estilística sin depender de APIs externas.
- Investigación sobre estilometría: generar pares (borrador IA, reescritura humanizada) para estudiar qué rasgos lingüísticos cambian y cómo afectan a clasificadores.

## Benchmarks y rendimiento

Evaluación del autor sobre una suite retenida de 64 documentos con borradores escritos por IA (memorandos, ensayos, prosa académica, explicaciones técnicas), en una sola pasada (K=1). Las métricas EcoSlop GZ5 y PG41 provienen del modelo `ecogpt/dualdet-v3-9b` (sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no puntuaciones de API en vivo).

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | Joint Pass | Fidelidad mecánica | Estricto (Joint + Mech) | Ratio de longitud mediano | Retención numérica |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profesor EcoHuman-1-FP8 (122,6B) | 31/64 (48,4%) | 52/64 (81,2%) | 31/64 (48,4%) | 53,1% | 20,3% | 0,956x | 0,889 |
| Mini 27B (GGUF imatrix) | 51/64 (79,7%) | 57/64 (89,1%) | 51/64 (79,7%) | 60,9% | 42,2% | 0,823x | 0,911 |

Compuerta de humo de 16 documentos por cuantización:

| Cuant | Tamano | Smoke-16 GZ5 | Smoke-16 PG41 | Smoke-16 Joint | Fidelidad mecánica | Bucles/Errores |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 26,63 GiB | 13/16 | 15/16 | 13/16 | 50,0% | 0 |
| Q6_K | 20,57 GiB | 13/16 | 14/16 | 13/16 | 56,2% | 0 |
| Q5_K_M | 18,0 GiB | 12/16 | 14/16 | 12/16 | 43,8% | 0 |
| Q4_K_M | 15,59 GiB | 12/16 | 15/16 | 12/16 | 37,5% | 0 |
| IQ4_XS | 14,27 GiB | 11/16 | 15/16 | 11/16 | 50,0% | 0 |
| Q3_K_M | 12,58 GiB | 12/16 | 13/16 | 12/16 | 56,2% | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~12,6 GiB (Q3_K_M) hasta ~26,6 GiB (Q8_0) solo de pesos; añadir overhead de contexto KV cache (el ejemplo usa `-c 4096`).
- El autor indica que la familia de 27B está pensada para "24 GB VRAM / 32 GB Mac".
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q4_K_M o Q5_K_M; A100/H100 para Q8_0 con contexto largo; Mac Apple Silicon de 32 GB o más para Q4_K_M–Q6_K.
- Opciones de despliegue: llama.cpp (`llama-server -hf ...`), Ollama (`ollama run hf.co/...`), vLLM, LM Studio, MLX (variantes MLX-8bit y MLX-4bit en repos separados).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 27B (este) | ~26,9B denso | No disponible | Reescritura humanizadora, un paso | MRL-0.1 (no comercial) | GGUF, FP8, MLX en HF |
| EcoHuman Mini 14B (misma familia) | ~14B (no confirmado) | No disponible | Igual, menor huella (12–16 GB VRAM) | MRL-0.1 | GGUF, FP8, MLX |
| EcoHuman Mini 9B (misma familia) | ~9B (no confirmado) | No disponible | Igual, 8 GB VRAM / 16 GB Mac | MRL-0.1 | GGUF, FP8, MLX |
| EcoHuman-1 (profesor) | 122,6B | No disponible | Reescritura humanizadora | MRL-0.1 | NVFP4, FP8 |

No se dispone de comparativas frente a modelos generalistas (Qwen3.5-27B, Mistral, Llama) porque la tarea objetivo (humanización) no tiene benchmarks estándar publicados en la información disponible.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso no comercial y solo investigación; el uso comercial requiere licencia aparte de Mistral AI.
- Obligación de atribución (MRL §2.3): cualquier uso permitido, derivado, benchmark o publicación debe acreditar a EcoGPT con enlaces a ecogpt.com y al repositorio.
- Solo inglés: los idiomas soportados se limitan a `en`; no hay evidencia de calidad en otros idiomas.
- Tarea estrecha: no es un asistente generalista; no se documentan tool calling, agentes, visión ni matemáticas.
- Riesgo de alucinación: la instrucción recomienda explícitamente no inventar detalles; aun así, la fidelidad mecánica en la suite de evaluación es de 60,9% (estricto 42,2%), lo que implica que una fracción significativa de reescrituras puede alterar hechos o estructura.
- Ratio de longitud mediano de 0,823x: el modelo tiende a acortar el texto respecto al original.
- Las métricas de detección provienen de un modelo sustituto (`dualdet-v3-9b`), no de APIs reales de GPTZero o Pangram; los resultados no deben interpretarse como tasas de evasión garantizadas.
- Contexto máximo no documentado; el ejemplo de despliegue usa 4096 tokens.
- Repositorio grande (115,6 GB) con múltiples cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-27b-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-27B
- Profesor EcoHuman-1: https://huggingface.co/ecogpt/humanizer-v195b
- EcoHuman-1 NVFP4: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Detector sustituto: https://huggingface.co/ecogpt/dualdet-v3-9b
- Familia Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b · https://huggingface.co/ecogpt/humanizer-mini-9b-FP8 · https://huggingface.co/ecogpt/humanizer-mini-9b-GGUF · https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-8bit · https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit
- Familia Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b · https://huggingface.co/ecogpt/humanizer-mini-14b-FP8 · https://huggingface.co/ecogpt/humanizer-mini-14b-GGUF · https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-8bit · https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-4bit
- Familia Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b · https://huggingface.co/ecogpt/humanizer-mini-27b-FP8 · https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-8bit · https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/ · https://ecogpt.com/about
- Proyecto relacionado: https://www.ecogpt.co/ · https://www.ecogpt.co/about
- Licencia MRL: https://huggingface.co/ecogpt/humanizer-mini-27b-GGUF/blob/main/LICENSE
- Contacto comercial Mistral: https://mistral.ai/contact/
