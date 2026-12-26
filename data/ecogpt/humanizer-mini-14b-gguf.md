# ecogpt/humanizer-mini-14b-GGUF

## Resumen

EcoHuman Mini 14B (GGUF imatrix) es un modelo de lenguaje denso de 14.768.307.200 parámetros (~14,8B) especializado en reescritura de texto para "humanizar" borradores generados por IA. Lo desarrolla EcoGPT: Karsten Palmer (@karsten-ml) destila EcoHuman-1 (un modelo profesor de 122,6B) sobre la base de Qwen/Qwen3-14B, por lo que hereda la arquitectura de tipo transformer denso de Qwen3 y su plantilla ChatML no-thinking.

El modelo resuelve un problema muy concreto: reescribir un borrador manteniendo hechos, nombres propios, números, fechas, citas, URL y estructura de párrafos, pero cambiando el estilo para que no suene a texto generado por máquina. Este repositorio distribuye únicamente cuantizaciones GGUF (imatrix) para su uso con llama.cpp, Ollama, LM Studio y vLLM, con una ventana práctica sugerida de 4096 tokens.

Es relevante ahora por su enfoque de un solo paso (K=1), sin bloques de razonamiento ni etiquetas think, y por medir su rendimiento con un detector propio (dualdet-v3-9b) y comprobaciones automáticas de fidelidad mecánica, lo que permite desplegarlo en hardware de consumo (cuantizaciones de entre 7,55 y 14,62 GiB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen/Qwen3-14B, destilado de EcoHuman-1 (122,6B) |
| Parámetros totales | 14.768.307.200 (~14,8B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (valor recomendado en los ejemplos de uso; no se documenta un máximo oficial) |
| Tipos de cuantización | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (Q3_K_M descartada tras degradación); MLX aparte en repos separados |
| Idiomas soportados | Inglés (en) |
| Licencia | Other, con license_name "mrl" (enlace LICENSE en el repo) |
| Formato de pesos | GGUF (imatrix) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer denso de 14,8B parámetros, y se destila a partir de EcoHuman-1, un profesor de 122,6B clasificado en la model card como FP8. El resultado es una destilación de un solo paso (one-shot) orientada a la tarea de humanización de texto, con plantilla ChatML directa de tipo no-thinking: no emite bloques de razonamiento y responde con la reescritura de forma inmediata. La model card menciona etiquetas think únicamente para indicar que no se emplean.

Las cuantizaciones GGUF se generaron con un fichero imatrix específico de dominio (`imatrix.dat`) y se filtraron mediante una prueba de humo de 16 documentos (EcoSlop-9B Smoke Gate); la cuantización Q3_K_M quedó excluida por degradación (joint 3/16). No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reescritura de texto en un solo paso para que suene a escritura humana, conservando voz, registro y punto de vista.
- Preservación de fidelidad mecánica: estructura de párrafos, elementos numerados o con viñetas, hechos, nombres propios, números, fechas, citas directas, URL, marcadores de posición y encabezados.
- Escritura en inglés en varios géneros: memorandos y correos de trabajo, ensayos, prosa académica de estudiantes y explicaciones técnicas.
- Plantilla ChatML sin modo de razonamiento, lo que reduce latencia al no generar tokens intermedios.
- Compatible con endpoints (etiqueta endpoints_compatible en el Hub).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Reescritura de correos y memorandos internos: se pasa el borrador generado por IA como mensaje de usuario y el modelo devuelve una versión con estilo humano manteniendo cifras, fechas, nombres y encabezados, algo crítico en comunicación corporativa donde un número alterado rompe el documento.
- Revisión de trabajos académicos: se reescribe la prosa de estudiantes conservando citas directas, URL y estructura de secciones, lo que facilita pasar revisiones de estilo sin tocar el contenido factual.
- Redacción de documentación técnica para desarrolladores: el modelo reescribe explicaciones técnicas con register conversacional y mantiene elementos de lista y bloques de referencia, útil para guías y fichas de producto.
- Procesamiento por lotes en pipelines editoriales: al ser GGUF y no-thinking, se puede servir con llama.cpp en modo servidor y procesar documentos secuencialmente con baja sobrecarga por llamada.
- Ejecución local en portátiles Apple Silicon y estaciones de trabajo con una sola GPU: las cuantizaciones Q4_K_M (8,38 GiB) e IQ4_XS (7,55 GiB) permiten humanización de borradores en máquinas de consumo sin depender de API de terceros.
- Filtro previo a publicación en plataformas educativas o de contenido: el modelo actúa como paso de estilo para que los textos generados asistidamente no suenen mecánicos, manteniendo las salvaguardas y avisos del original.

## Benchmarks y rendimiento

Evaluación sobre 64 borradores escritos por IA, estrictamente disjuntos, en modo de una sola pasada (K=1), puntuados con el detector ecogpt/dualdet-v3-9b (sustituto calibrado, no puntuaciones en vivo de GPTZero 5.0b ni Pangram 4.1) más comprobaciones de fidelidad mecánica:

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profesor EcoHuman-1-FP8 (122,6B) | 31/64 (48,4%) | 52/64 (81,2%) | 31/64 (48,4%) | 53,1% | 20,3% | 0,956x | 0,889 |
| Mini 14B (GGUF imatrix) | 24/64 (37,5%) | 44/64 (68,8%) | 24/64 (37,5%) | 75,0% | 28,1% | 0,95x | 0,936 |

Evaluación por cuantización sobre la prueba de humo de 16 documentos (Smoke-16):

| Quant | Fichero | Tamaño | GZ5 | PG41 | Joint | Mech Fidelity | Loops/Bad |
|---|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | EcoHuman-Mini-14B-Q8_0.gguf | 14,62 GiB | 9/16 | 11/16 | 9/16 | 37,5% | 0 |
| Q6_K | EcoHuman-Mini-14B-Q6_K.gguf | 11,29 GiB | 5/16 | 9/16 | 5/16 | 56,2% | 0 |
| Q5_K_M | EcoHuman-Mini-14B-Q5_K_M.gguf | 9,79 GiB | 6/16 | 9/16 | 6/16 | 43,8% | 0 |
| Q4_K_M | EcoHuman-Mini-14B-Q4_K_M.gguf | 8,38 GiB | 4/16 | 11/16 | 4/16 | 31,2% | 0 |
| IQ4_XS | EcoHuman-Mini-14B-IQ4_XS.gguf | 7,55 GiB | 3/16 | 8/16 | 3/16 | 50,0% | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia en GGUF: 7,55 GiB (IQ4_XS) y 8,38 GiB (Q4_K_M) como mínimos; 14,62 GiB para Q8_0, sumando la memoria de caché KV correspondiente a 4096 tokens.
- Cabe en GPU de consumo: sí con Q4_K_M e IQ4_XS en tarjetas de 12-16 GB (por ejemplo RTX 4070 Ti/4080/4090); Q5_K_M y Q6_K se sitúan en el rango de 16-24 GB.
- GPU de datacenter o profesional recomendadas para cuantizaciones altas: A100, H100, L40S o RTX 4090 para Q8_0 con contexto completo.
- Mapas MLX separados para Apple Silicon: humanizer-mini-14b-MLX-4bit (8,32 GB) para Mac de 16 GB y humanizer-mini-14b-MLX-8bit (15,70 GB) para Mac de 24-32 GB; se recomienda mlx >= 0.33.0 y mlx-lm >= 0.32.2.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (ollama run hf.co/ecogpt/humanizer-mini-14b-GGUF:Q4_K_M), LM Studio, vLLM y MLX en Apple Silicon.
- Latencia y throughput: no se publican cifras de throughput para este modelo GGUF; la model card cita 48,8 tok/s en M5 Pro para el modelo humanizer-mini-9b-MLX-4bit, no directamente extrapolables al 14B.
- Parámetros de decodificación recomendados: temperature 0,95; top_p 0,96; min_p 0,020; presence_penalty 0,08; tokens de parada <|im_end|> y <|endoftext|>.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 14B (este) | 14,8B denso | 4096 recomendado | Humanización de borradores IA, un paso | Other (mrl) | Hugging Face, GGUF y MLX |
| EcoHuman-1-FP8 (profesor) | 122,6B | No disponible | Humanización de borradores IA, un paso | No disponible | Hugging Face (ecogpt/humanizer-v195b) |
| EcoHuman Mini 9B (MLX) | ~9B | No disponible | Misma familia, menor tamaño | No disponible | Hugging Face (MLX) |
| EcoHuman Mini 27B (MLX) | ~27B | No disponible | Misma familia, mayor tamaño | No disponible | Hugging Face (MLX) |
| Qwen/Qwen3-14B (base) | 14,8B denso | No disponible en la información aportada | Modelo generalista de texto/razonamiento | No disponible en la información aportada | Hugging Face |

No se dispone de datos de comparación con humanizadores de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no se documenta soporte multilingüe, por lo que reescribir borradores en castellano requiere traducción previa o un modelo distinto.
- Riesgo de alucinación: el modelo puede inventar detalles si se le pide mejoras de contenido; el prompt recomendado prohíbe explícitamente añadir información, pero no lo garantiza mecánicamente.
- La métrica de "humanización" se mide con un detector propio (dualdet-v3-9b) declarado como sustituto calibrado de GPTZero 5.0b y Pangram 4.1; los resultados no equivalen a puntuaciones reales de esas APIs.
- La licencia "mrl" (Other) no se detalla en la información disponible: hay que revisar el fichero LICENSE del repositorio antes de un uso comercial.
- La ventana práctica recomendada es de 4096 tokens; documentos más largos requieren fragmentación y pueden perder coherencia global.
- La destilación reduce calidad frente al profesor: el Joint Pass cae del 48,4% al 37,5% en la suite de 64 documentos.
- El tamaño del repositorio es de 55,5 GB por incluir varias cuantizaciones; la descarga debe seleccionar un único fichero GGUF.
- Q3_K_M fue retirada por degradación de calidad; no usar más allá de IQ4_XS si importa la fidelidad.
- El uso de este tipo de modelos para evadir detectores de IA puede tener implicaciones éticas, académicas o legales según el contexto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-14b-GGUF
- Modelo profesor EcoHuman-1: https://huggingface.co/ecogpt/humanizer-v195b
- Detector EcoSlop/dualdet-v3-9b: https://huggingface.co/ecogpt/dualdet-v3-9b
- Variante MLX 4-bit: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-8bit
- Variante MLX 9B: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit
- Variante MLX 27B: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit
- Detector MLX 4-bit: https://huggingface.co/ecogpt/dualdet-v3-9b-MLX-4bit
- Sitio de EcoGPT: https://ecogpt.com/
- Versión en francés del sitio: https://ecogpt.com/fr
- Proyecto de huella ambiental de IA: https://www.ecogpt.co/
- Página "About" de ecogpt.co: https://www.ecogpt.co/about
- Pull request de MLX con optimización de memoria de atención deslizante: https://github.com/ml-explore/mlx/pull/5214
