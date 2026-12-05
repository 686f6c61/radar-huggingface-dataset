# exalandru/Gemma-4-E4B-it-Quantum-MLX

## Resumen

Gemma 4 E4B-it Quantum MLX es una conversión cuantizada del modelo multimodal instruction-tuned google/gemma-4-E4B-it, publicada por el usuario exalandru bajo licencia Apache 2.0. No se trata de un modelo nuevo ni de un fine-tuning: es una redistribución de los pesos originales de Google convertidos al formato MLX para su ejecución en Apple Silicon, en tres variantes de cuantización (8, 6 y 4 bits). El autor lo posiciona como el componente "prompt rewriter" dentro de su suite de aplicaciones Quantum (Image Studio y Music Composer), donde expande una idea breve en un prompt detallado.

El modelo conserva la arquitectura completa del original: torre de lenguaje, torre de visión y torre de audio, con el language model cuantizado de forma afín (MLX-affine, group size 64) y el resto de tensores en bfloat16. El repositorio ocupa 21,1 GB en total, aunque cada variante individual pesa entre 5,15 GB (q4) y 8,88 GB (q8), compartiendo tokenizer y configuraciones en un directorio común.

Su relevancia es acotada: no aporta mejoras de calidad ni evaluación de rendimiento publicada, sino una vía práctica para ejecutar Gemma 4 E4B-it en macOS con memoria unificada de 12 GB. Es importante subrayar que no es un lanzamiento oficial de Google ni de Google DeepMind, y que el autor declara explícitamente la ausencia de entrenamiento, fine-tuning o merging.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje + torre de visión + torre de audio); detalles internos no disponibles |
| Parametros totales | no disponible (el nombre "E4B" sugiere ~4B efectivos, sin confirmar en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, 6 bits y 4 bits (MLX-affine, group size 64, base bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con manifiesto quantum-model.json por variante |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de google/gemma-4-E4B-it, un modelo multimodal que integra una torre de lenguaje, una torre de visión y una torre de audio, según describe la model card del repositorio. La conversión preserva la totalidad del modelo multimodal: los pesos de las torres de visión y audio y sus proyecciones están incluidos, aunque las aplicaciones del autor solo utilicen la interfaz de texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo original en la información proporcionada.

El trabajo de conversión se realizó con mlx-vlm 0.6.4 sobre MLX 0.32.0, aplicando cuantización afín a los pesos lineales 2D y embeddings del language model (347 tensores por variante), con group size 64 y empaquetado en uint32 más escalas y sesgos en bfloat16. El resto de tensores (norms, partes no cuantizadas de las torres de visión y audio, escalares) permanecen en bfloat16. Los pesos se re-fragmentaron (q8 y q6 en 2 shards; q4 en un único archivo) y se añadió un bloque de cuantización al config.json. No hubo entrenamiento, fine-tuning ni merging. La variante q4 es byte-idéntica al model.safetensors, índice y config.json de mlx-community/gemma-4-e4b-it-4bit.

## Capacidades

- Generación de texto y reescritura de prompts: función principal declarada por el autor, expandiendo ideas breves en prompts detallados.
- Capacidades multimodales heredadas del modelo base: torre de visión y torre de audio incluidas en los pesos, aunque las aplicaciones del autor usan solo la interfaz de texto.
- Conversación multi-turno mediante plantilla de chat (chat_template.jinja idéntica a la del upstream).
- Instrucciones en inglés: la prueba de humo validó generación de texto coherente en inglés; otros idiomas no confirmados.
- Ejecución en Apple Silicon mediante MLX y mlx-vlm.
- Soporte de tool calling, function calling, agentes o modo thinking: no disponible en la información proporcionada.
- Capacidades matemáticas o de código específicas: no disponible.

## Casos de uso

- Reescritura de prompts en estudios de imagen: el modelo recibe una idea corta del usuario y la expande en un prompt detallado para modelos de generación de imágenes, integrándose en Quantum Image Studio mediante su loader qis-rewrite.
- Composición musical asistida: dentro de Quantum Music Composer, transforma descripciones breves en instrucciones detalladas para el pipeline de generación musical.
- Prototipado local en Mac: desarrolladores que quieran probar un modelo multimodal instruction-tuned en un portátil o Mac Studio con 12 GB de memoria unificada, sin depender de la nube.
- Evaluación de cuantizaciones: las tres variantes (q8, q6, q4) permiten comparar el compromiso entre tamaño (8,88 / 7,01 / 5,15 GB) y calidad en un mismo hardware.
- Aplicaciones de escritorio offline: al ejecutarse con MLX Swift LM, encaja en apps nativas de macOS que requieran inferencia local sin conexión.
- Base para experimentación multimodal: al conservar las torres de visión y audio, sirve como punto de partida para quien quiera explorar esas modalidades con mlx-vlm 0.8.3, aunque el autor no las valide.
- Referencia de reproducibilidad: el manifiesto quantum-model.json con SHA-256 por archivo y el pin del commit upstream facilitan auditorías de procedencia en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que "no quality evaluation is published here"; la única validación es una prueba de humo de 64 tokens de texto coherente en inglés por variante.

Datos de consumo medidos en la prueba de humo (generación de 64 tokens):

| Variante | Tamano del modelo | Memoria pico (smoke test) | Memoria unificada recomendada |
|---|---|---|---|
| q8 | 8,88 GB | 8,1 GB | 12 GB |
| q6 | 7,01 GB | 6,2 GB | 12 GB |
| q4 | 5,15 GB | 4,3 GB | 12 GB |

## Requisitos de hardware

- Memoria unificada recomendada: 12 GB para cualquiera de las tres variantes, según el autor.
- Hardware objetivo: Apple Silicon (macOS) con MLX 0.32.0 o superior; no está pensado para GPU NVIDIA.
- VRAM equivalente: al usar memoria unificada, el consumo pico medido fue de 8,1 GB (q8), 6,2 GB (q6) y 4,3 GB (q4) con generación de 64 tokens.
- Cabe en equipos consumer de Apple: cualquier Mac con 12 GB o más de memoria unificada (MacBook Air/Pro, Mac mini, Mac Studio).
- Opciones de despliegue: mlx-vlm 0.8.3 (verificado por el autor; la 0.6.4 no recarga los archivos por un error de forma en la convolución de la torre de audio), MLX Swift LM a través del loader de Quantum Suite, y las aplicaciones Quantum Image Studio y Quantum Music Composer. Para PyTorch/transformers debe usarse el modelo original de Google.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B-it Quantum MLX (este) | no disponible | no disponible | MLX safetensors, Apple Silicon | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| google/gemma-4-E4B-it | no disponible | no disponible | safetensors, PyTorch/transformers | Apache 2.0, no gated | Hugging Face (oficial) |
| mlx-community/gemma-4-e4b-it-4bit | no disponible | no disponible | MLX safetensors, Apple Silicon | no disponible en la informacion | Hugging Face (comunidad) |

La comparación se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye datos de rendimiento que permitan contrastarlo con alternativas de otros desarrolladores. Frente al original de Google, este repositorio ofrece cuantización y empaquetado para MLX a cambio de perder la compatibilidad con transformers; frente a la conversión de mlx-community, la variante q4 es byte-idéntica, por lo que la diferencia práctica se reduce al empaquetado en tres variantes y al manifiesto de procedencia.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Google ni de Google DeepMind; es una conversión comunitaria de un único autor, con 0 descargas y 0 likes en el momento de la consulta.
- No se publica ninguna evaluación de calidad: la única validación es una prueba de humo de 64 tokens. El impacto de la cuantización en precisión, razonamiento o multilingüismo es desconocido.
- La cuantización de 4 bits puede degradar tareas sensibles (matemáticas, código, instrucciones largas); no hay datos que lo confirmen o descarten.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta conversión.
- Idiomas soportados no declarados; la validación se hizo solo en inglés.
- Longitud de contexto no disponible; no debe asumirse la del modelo original sin verificarla en config.json.
- La torre de audio no recarga correctamente con mlx-vlm 0.6.4 (error de forma en la convolución); se requiere 0.8.3 o el loader de Quantum Suite.
- No compatible con PyTorch/transformers: para ese stack hay que usar el modelo original.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a la licencia del upstream de Google; conviene revisar los términos de Gemma 4 antes de desplegar en producción.
- El repositorio completo pesa 21,07 GB; descargar una sola variante requiere seleccionar los archivos de q4/, q6/ u q8/ más common/.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Gemma-4-E4B-it-Quantum-MLX
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Commit upstream fijado: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Conversión de referencia mlx-community: https://huggingface.co/mlx-community/gemma-4-e4b-it-4bit
- Informe técnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
