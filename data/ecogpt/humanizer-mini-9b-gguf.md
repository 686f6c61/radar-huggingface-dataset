# ecogpt/humanizer-mini-9b-GGUF

## Resumen

EcoHuman Mini 9B (GGUF imatrix) es un modelo denso de 9B parámetros orientado a una tarea muy concreta: reescribir textos generados por IA para que suenen a escritura humana (humanizer de un solo paso). Lo publica EcoGPT (Karsten Palmer, @karsten-ml) y se obtiene por destilación del modelo profesor EcoHuman-1 (122.6B, derivado a su vez de Mistral-Large-Instruct-2411) sobre el modelo base Qwen/Qwen3.5-9B. La versión publicada en este repositorio es la cuantizada en GGUF con matriz de importancia (imatrix) específica del dominio.

La relevancia práctica del modelo está en que ofrece el comportamiento de un humanizer de 122.6B en un tamaño que cabe en una GPU de consumo (8 GB de VRAM o un Mac de 16 GB) con cuantizaciones Q4_K_M o IQ4_XS. Según la model card, en la suite de evaluación de 64 documentos retenidos el estudiante de 9B obtiene un 53.1% de aprobación conjunta frente al 48.4% del profesor, además de una mejor fidelidad mecánica (67.2% frente a 53.1%) y una retención de números de 0.986 frente a 0.889.

El modelo usa una plantilla ChatML sin etiquetas think, de modo que produce la reescritura de forma directa en vLLM, llama.cpp, Ollama, LM Studio y MLX. La licencia es la Mistral AI Research License (MRL-0.1), restringida a uso no comercial e investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.5-9B), destilado de EcoHuman-1 (122.6B) |
| Parametros totales | 8.953.803.264 (aproximadamente 8.95B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el ejemplo de llama-server usa -c 4096) |
| Tipos de cuantizacion | GGUF con imatrix de dominio: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Mistral AI Research License (MRL-0.1), uso no comercial / investigacion |
| Formato de pesos | GGUF (tambien existen variantes FP8, MLX-8bit y MLX-4bit en repos separados) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 8.95B parámetros cuya arquitectura procede de Qwen/Qwen3.5-9B (Apache 2.0). Sobre esa base se ha realizado una destilación del profesor EcoHuman-1 (122.6B, derivado de mistralai/Mistral-Large-Instruct-2411) para transferir la tarea de humanización de texto en un solo paso. Los pesos resultantes están gobernados por la MRL-0.1 por herencia del profesor, aunque la arquitectura del estudiante sea de Qwen.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card sí documenta la evaluación sobre una suite de 64 documentos escritos por IA estrictamente disjuntos del entrenamiento, puntuados con un detector calibrado propio (ecogpt/dualdet-v3-9b, descrito como sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no como puntuaciones de API en vivo), junto con comprobaciones automáticas de fidelidad mecánica (preservación de longitud, retención de números y fechas, detección de bucles y basura). Las cuantizaciones GGUF se generaron con una matriz de importancia (imatrix.dat) específica del dominio y se validaron con una puerta de humo de 16 documentos (EcoSlop-9B Smoke Gate).

## Capacidades

- Reescritura de texto en un solo paso (one-shot) para eliminar marcas de escritura generada por IA, manteniendo voz, registro y punto de vista.
- Plantilla ChatML directa sin etiquetas think: la salida es la reescritura, sin bloques de razonamiento intermedios.
- Preservación de estructura: mantiene párrafos, listas numeradas o con viñetas, encabezados de memo o sección, citas directas, URL, marcadores de posición y matices (hedges) de forma literal.
- Fidelidad factual: la instrucción recomendada exige conservar cada hecho, nombre propio, número y fecha sin añadir conocimiento externo ni afirmaciones nuevas.
- Control de longitud: la model card reporta una ratio de longitud mediana de 0.998x en la suite de evaluación, es decir, prácticamente sin expansión ni recorte.
- Detección de bucles y salida basura: 0 casos de bucles o basura en las pruebas de humo de las seis cuantizaciones.
- Capacidad multilingüe: no disponible; el modelo está etiquetado solo para inglés (en).
- Tool calling / function calling: no disponible; no se documenta soporte.
- Soporte de agentes y razonamiento multi-paso: no disponible; el diseño es de un único paso de reescritura.

## Casos de uso

- Reescritura de memorandos y correos internos: el modelo recibe el borrador generado por IA en un único mensaje de usuario y devuelve una versión con tono humano, conservando encabezados, cifras y fechas gracias a la instrucción de fidelidad y a la retención de números de 0.986 reportada.
- Procesamiento por lotes de ensayos y prosa académica: con 8 GB de VRAM y una cuantización Q4_K_M (5.29 GiB) se puede ejecutar en local sobre lotes de documentos, manteniendo la estructura de párrafos y las citas directas sin invocar APIs externas.
- Integración en pipelines editoriales: al usar ChatML sin etiquetas think y admitir llama.cpp, vLLM u Ollama, se puede encadenar como paso de post-procesado entre la generación y la publicación, con los parámetros de muestreo recomendados (temperature 0.95, top_p 0.96, min_p 0.020, presence_penalty 0.08).
- Explicadores técnicos y documentación: la puerta de humo de 16 documentos incluye explicadores técnicos; el modelo preserva URL, marcadores y matices, lo que reduce el riesgo de alterar detalles operativos al humanizar la redacción.
- Evaluación de detectores de IA en investigación: al estar bajo MRL-0.1 y acompañado de un detector calibrado propio (ecogpt/dualdet-v3-9b), sirve como banco de pruebas reproducible para estudiar la evasión de detectores en un entorno controlado y no comercial.
- Despliegue en portátiles Apple Silicon: las variantes MLX-8bit y MLX-4bit del mismo estudiante permiten ejecutar la tarea en un Mac de 16 GB, útil para revisión editorial local sin conexión.
- Filtrado previo de textos antes de su publicación: combinado con el detector dualdet-v3-9b, se puede usar en un bucle de reescritura y verificación hasta alcanzar el umbral de aprobación conjunta deseado.

## Benchmarks y rendimiento

Evaluación en la suite retenida de 64 documentos escritos por IA, un solo paso (K=1), con el detector calibrado ecogpt/dualdet-v3-9b y comprobaciones automáticas de fidelidad mecánica:

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher EcoHuman-1-FP8 (122.6B) | 31/64 (48.4%) | 52/64 (81.2%) | 31/64 (48.4%) | 53.1% | 20.3% | 0.956x | 0.889 |
| Mini 9B (GGUF imatrix) | 34/64 (53.1%) | 52/64 (81.2%) | 34/64 (53.1%) | 67.2% | 32.8% | 0.998x | 0.986 |

Puerta de humo de 16 documentos por cuantización:

| Quant | Tamano | Smoke-16 GZ5 | Smoke-16 PG41 | Smoke-16 Joint | Mech Fidelity | Loops/Bad |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 8.87 GiB | 8/16 | 12/16 | 8/16 | 56.2% | 0 |
| Q6_K | 6.85 GiB | 5/16 | 12/16 | 5/16 | 43.8% | 0 |
| Q5_K_M | 6.05 GiB | 7/16 | 11/16 | 7/16 | 50.0% | 0 |
| Q4_K_M | 5.29 GiB | 8/16 | 11/16 | 8/16 | 56.2% | 0 |
| IQ4_XS | 4.9 GiB | 8/16 | 11/16 | 8/16 | 43.8% | 0 |
| Q3_K_M | 4.36 GiB | 6/16 | 11/16 | 6/16 | 50.0% | 0 |

Advertencia: las puntuaciones EcoSlop provienen de un detector propio calibrado como sustituto de GPTZero 5.0b y Pangram 4.1, no de las APIs en vivo de esos servicios. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4.36 GiB (Q3_K_M) y 8.87 GiB (Q8_0) solo para los pesos; hay que sumar la caché KV, que depende de la longitud de contexto configurada (el ejemplo usa -c 4096).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para Q4_K_M o IQ4_XS; 12 GB o más para Q6_K y Q8_0 con contexto amplio. No hay datos específicos de rendimiento en A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, según la model card, en 8 GB de VRAM o en un Mac de 16 GB; las cuantizaciones Q4_K_M (5.29 GiB) e IQ4_XS (4.9 GiB) son las más adecuadas para ese rango.
- Opciones de despliegue: llama.cpp (llama-server con -hf), Ollama (ollama run hf.co/ecogpt/humanizer-mini-9b-GGUF:Q4_K_M), LM Studio, MLX (variantes MLX-8bit y MLX-4bit) y vLLM, según la model card.
- Latencia y throughput estimados: no disponible. Los parámetros de muestreo recomendados son temperature 0.95, top_p 0.96, min_p 0.020, presence_penalty 0.08 y tokens de parada `<|im_end|>` y `<|endoftext|>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 9B (GGUF) | 8.95B denso | No disponible | Joint Pass 53.1% en suite de 64 docs; Strict 32.8% | MRL-0.1 (no comercial) | GGUF, FP8, MLX-8bit, MLX-4bit |
| EcoHuman-1 (profesor) | 122.6B | No disponible | Joint Pass 48.4%; Strict 20.3% | MRL-0.1 (no comercial) | NVFP4 en Hugging Face |
| EcoHuman Mini 14B | Aproximadamente 14B | No disponible | No disponible | MRL-0.1 (no comercial) | GGUF, FP8, MLX-8bit, MLX-4bit |
| EcoHuman Mini 27B | Aproximadamente 27B | No disponible | No disponible | MRL-0.1 (no comercial) | GGUF, FP8, MLX-8bit, MLX-4bit |

No se dispone de datos de benchmarks de alternativas de otros autores para esta tarea en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos y las salidas están gobernados por la Mistral AI Research License (MRL-0.1), de uso exclusivamente no comercial e investigación. Cualquier uso comercial requiere una licencia comercial separada de Mistral AI.
- Obligación de atribución (MRL §2.3): todo uso permitido, derivado, benchmark o publicación debe acreditar a EcoGPT con enlaces a ecogpt.com y al repositorio ecogpt/humanizer-mini-9b-GGUF.
- Idioma: el modelo está etiquetado solo para inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinación y deriva factual: aunque la instrucción recomendada exige conservar hechos, nombres, números y citas, la retención de números es de 0.986 y la fidelidad mecánica del 67.2%, lo que implica que una fracción no trivial de las reescrituras no supera las comprobaciones automáticas.
- Dependencia de la instrucción: el comportamiento esperado se apoya en un prompt muy específico (reescritura con preservación literal de estructura y datos); fuera de ese formato no hay garantías documentadas.
- Evaluación con detector propio: las métricas EcoSlop provienen de un sustituto calibrado (dualdet-v3-9b), no de GPTZero 5.0b ni Pangram 4.1 en vivo, por lo que no deben compararse directamente con puntuaciones de API de terceros.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso; el modelo está diseñado para una única pasada de reescritura.
- Longitud de contexto no especificada: el ejemplo de despliegue usa 4096 tokens; no se documenta el máximo soportado por la arquitectura base.
- Sesgos conocidos: no disponible; no se documentan análisis de sesgo en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-9b-GGUF
- Modelo base (estudiante): https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo profesor: https://huggingface.co/ecogpt/humanizer-v195b
- Detector calibrado usado en la evaluación: https://huggingface.co/ecogpt/dualdet-v3-9b
- Variantes del estudiante 9B: https://huggingface.co/ecogpt/humanizer-mini-9b · https://huggingface.co/ecogpt/humanizer-mini-9b-FP8 · https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-8bit · https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit
- Familia EcoHuman Mini: https://huggingface.co/ecogpt/humanizer-mini-14b · https://huggingface.co/ecogpt/humanizer-mini-27b
- Flagship 122.6B: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/ · https://ecogpt.com/about
- Proyecto ecogpt.co: https://www.ecogpt.co/ · https://www.ecogpt.co/about
- Contacto de licencias comerciales: https://mistral.ai/contact/
- Licencia y aviso legal: ./LICENSE y ./NOTICE en el repositorio
