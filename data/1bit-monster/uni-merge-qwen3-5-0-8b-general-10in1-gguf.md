# 1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF es una conversión a formato GGUF de un modelo de lenguaje denso de 0,8 mil millones de parámetros construido por inclusionAI sobre Qwen/Qwen3.5-0.8B. El modelo base surge de fusionar diez checkpoints comunitarios Apache-2.0 (cinco LLM y cinco MLLM) mediante el método CalibFlow, con el objetivo de consolidar en un único checkpoint capacidades generalistas de texto y visión que originalmente estaban repartidas entre especialistas. La versión publicada por 1bit-MONSTER elimina la torre de visión y ofrece únicamente el módulo de texto en GGUF, lo que reduce el tamaño a 1,4 GB de repositorio y permite ejecución local en CPU o GPU de gama baja.

La relevancia de esta ficha radica en que el autor documenta de forma inusualmente explícita la calidad medida de cada cuantización con `llama-perplexity --kl-divergence` sobre wikitext-2, algo poco habitual en publicaciones de GGUF. El resultado principal es que Q8_0 alcanza un 98,039 % de mismo top-1 frente a la referencia F32 y se declara cuantización recomendada, mientras que Q4_K_M cae al 83,333 % y queda marcado con una advertencia de calidad inferior al umbral del 95 % fijado por el autor.

La arquitectura soporta una ventana de contexto de 262.144 tokens con 24 capas híbridas (6 de atención completa y 18 de atención lineal gated delta-net), lo que convierte al modelo en un candidato interesante para entornos con memoria muy limitada que necesitan contexto largo. No obstante, no hay datos publicados de benchmarks de razonamiento, código o matemáticas, y el propio autor registra un fallo en la generación de llamadas a herramientas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Transformer con 6 capas de atención completa y 18 capas de atención lineal gated delta-net (`Qwen3_5ForConditionalGeneration`, tipo `qwen35`) |
| Parámetros totales | 772.845.888 (~0,77 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | GGUF Q8_0 (recomendada, 833.592.800 B) y Q4_K_M (547.311.072 B, con advertencia de calidad); referencias BF16 y F32 disponibles en el proceso de conversión |
| Idiomas soportados | No disponible (no declarados en el repositorio; heredados de Qwen/Qwen3.5-0.8B) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (también safetensors BF16 en el modelo base `inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1`) |

Detalles adicionales de arquitectura: 24 capas, dimensión oculta 1024, 8 cabezas de atención y 2 cabezas KV, 16 cabezas clave/valor de atención lineal, vocabulario de 248.320 tokens. La plantilla de chat, la configuración y el tokenizador son idénticos byte a byte al modelo base Qwen/Qwen3.5-0.8B en la revisión de origen.

## Arquitectura y entrenamiento

El modelo es un transformer híbrido que combina atención completa tradicional con capas de atención lineal basada en gated delta-net. De las 24 capas totales, 6 emplean atención completa y 18 emplean atención lineal, lo que reduce el coste computacional y de memoria asociado al procesamiento de secuencias muy largas y permite sostener un contexto declarado de 262.144 tokens en un modelo de menos de 0,8 B de parámetros.

El modelo no se ha entrenado desde cero: es el resultado de un proceso de fusión (model merging) de diez checkpoints comunitarios Apache-2.0, cinco de ellos modelos de lenguaje y cinco multimodales, aplicado con el método CalibFlow con parámetro lambda_gen = 1.0 y una variante de mínimos cuadrados iterativos con suavizado tanh en dos pasadas. La información disponible no detalla el volumen total de tokens de entrenamiento, la composición del dataset ni si los checkpoints fusionados pasaron por RLHF o DPO; tampoco se documenta decodificación especulativa ni atención lineal experimental más allá de la propia arquitectura gated delta-net. El bloque MTP (multi-token prediction) del modelo base está presente en el GGUF, pero no se ofrece como archivo separado ni con configuración específica.

La conversión a GGUF fue realizada por 1bit-MONSTER desde los safetensors BF16 del autor original en una revisión fijada, usando `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp (commit `ba8cc9a5a2155a051af9c2b2cec977bc6ffd44df`), sin reutilizar conversiones previas.

## Capacidades

- Generación de texto en modo conversacional y completado de secuencias.
- Ventana de contexto de 262.144 tokens, apta para documentos largos y conversaciones multi-turno extensas, aunque las pruebas de conversión se hicieron con `-c 4096`.
- Razonamiento generalista derivado de la fusión de diez especialistas, aunque sin benchmarks que lo cuantifiquen.
- Hereda el soporte multilingüe del modelo base Qwen/Qwen3.5-0.8B, aunque el repositorio no enumera los idiomas.
- Capacidad de llamada a herramientas limitada: el autor registra un fallo en la prueba "tool-call smoke", con salida malformada (`<  1 function=get_weather>` en lugar de `<function=...>`), por lo que no debe asumirse un function calling fiable.
- Compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- No incluye torre de visión: a pesar de que el modelo fusionado original incorporaba especialistas multimodales, esta conversión GGUF es solo de texto.

## Casos de uso

- Asistentes conversacionales ligeros en local: el modelo, con sus ~0,8 B de parámetros y su ventana de 262.144 tokens, permite mantener conversaciones de varios turnos en equipos sin GPU dedicada o con GPU integrada, usando Q8_0 para preservar calidad.
- Resumen y extracción de información en documentos largos: la ventana de contexto permite ingresar contratos, informes o artículos extensos en una sola pasada sin troceado agresivo, útil en flujos de procesamiento offline.
- Prototipado rápido y evaluación de pipeline: al ser tan pequeño y estar en GGUF, es adecuado para validar integraciones con llama.cpp, servidores compatibles y wrappers de agentes antes de escalar a un modelo mayor.
- Generación de borradores de texto de bajo coste: para tareas de autocompletado o redacción inicial en aplicaciones embebidas donde la latencia y el consumo de memoria son prioritarios.
- Investigación sobre fusión de modelos: el checkpoint sirve como estudio de caso reproducible de los efectos de CalibFlow en modelos pequeños, con métricas de divergencia KL publicadas.
- Educación y experimentación: el tamaño reducido y los archivos bien documentados (con hashes SHA-256 y referencias BF16/F32) lo hacen útil en laboratorios docentes para enseñar cuantización, evaluación de calidad y ejecución de LLM en CPU.
- Comparativa de cuantizaciones en producción local: el caso de Q8_0 frente a Q4_K_M, con datos medidos, permite ilustrar decisiones de compromiso entre tamaño de archivo y fidelidad de la salida en aplicaciones sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica únicamente métricas de fidelidad de cuantización mediante `llama-perplexity --kl-divergence` sobre wikitext-2 (8 fragmentos de 512 tokens, 2.040 tokens puntuados, CPU, 4 hilos):

| Archivo | Tamaño (B) | Mismo top-1 frente a F32 | Peor fragmento | Veredicto |
|---|---:|---:|---:|---|
| Q8_0 | 833.592.800 | 98,039 ± 0,307 % | 97,908 % | PASS — cuantización recomendada |
| Q4_K_M | 547.311.072 | 83,333 ± 0,825 % | 82,451 % | FAIL — por debajo del umbral del 95 % |
| BF16 (referencia) | 1.557.663.200 | 99,657 ± 0,130 % | 99,412 % | PASS |

También se registra una prueba con la ruta Loom local sobre un Q4_K_M con diseño dividido (24 prompts × 24 tokens, greedy, sin modo pensamiento) que obtiene un 91,892 % de mismo top-1 por posición (272/296), por debajo del umbral del 95 % del autor, y un fallo en la prueba de llamada a herramientas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,8-0,9 GB para Q8_0 y 0,55-0,6 GB para Q4_K_M en inferencia, más un margen para el contexto activo (las medidas se tomaron con 4.096 tokens de contexto).
- Cabe en cualquier GPU consumer actual y en GPU integradas, así como en CPU con llama.cpp; el autor probó en CPU con 4 hilos sin problemas.
- GPU recomendadas: no se documentan pruebas en A100, H100 ni RTX 4090; el autor publica una guía específica para AMD Strix Halo (Ryzen AI MAX+ 395, Radeon 8060S y XDNA 2 NPU) con el motor 1bit.
- Opciones de despliegue: llama.cpp (`llama-server -m ... -c 4096`), motor 1bit (`1bit serve -m ... --device hrx`), cualquier loader compatible con GGUF y endpoints de Hugging Face (etiqueta `endpoints_compatible`). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no se han publicado cifras de latencia ni de tokens por segundo; sólo se documenta que las mediciones de calidad se hicieron en CPU con 4 hilos sobre 2.040 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF (Q8_0) | 0,77 B | 262.144 | Apache-2.0 | Hugging Face (GGUF) | El de la ficha; sólo texto |
| Qwen/Qwen3.5-0.8B | ~0,8 B | 262.144 | Apache-2.0 | Hugging Face | Modelo base oficial de Qwen, sin fusión de especialistas |
| inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1 | ~0,8 B | 262.144 | Apache-2.0 | Hugging Face (safetensors BF16) | Modelo base de esta conversión, incluye especialistas multimodales fusionados |
| No disponible | — | — | — | — | No se dispone de información de otros modelos comparables en la búsqueda |

La comparativa con otros modelos de tamaño similar o de la misma categoría no está disponible en la información proporcionada, más allá de los tres anteriores.

## Limitaciones y advertencias

- La cuantización Q4_K_M no alcanza el umbral de calidad del 95 % del autor (83,333 % de mismo top-1) y queda marcada explícitamente como por debajo de nivel; no se recomienda para tareas sensibles a fidelidad.
- La prueba de llamada a herramientas falló con salida malformada (`<  1 function=get_weather>`), por lo que no debe confiarse en el function calling sin validación adicional.
- No se incluye torre de visión: cualquier petición multimodal en esta conversión GGUF no funcionará.
- No hay benchmarks de razonamiento, código, matemáticas ni evaluación multilingüe; la calidad declarada se limita a métricas de divergencia de cuantización.
- Los idiomas soportados no están documentados en el repositorio; se asumen los del modelo base Qwen/Qwen3.5-0.8B, pero conviene verificarlos antes de uso en producción.
- Riesgo de alucinación inherente a un modelo de 0,8 B de parámetros, sin datos que lo cuantifiquen.
- No hay información sobre sesgos demográficos, culturales o de contenido; al tratarse de una fusión de checkpoints comunitarios, los sesgos de cada especialista pueden persistir o amplificarse.
- Licencia Apache-2.0 (uso comercial permitido), pero sujeta a las licencias de los diez checkpoints comunitarios fusionados por el autor original; se debe conservar la atribución y los términos de licencia al redistribuir.
- La ventana de contexto declarada es de 262.144 tokens, pero las pruebas documentadas se hicieron con 4.096 tokens; el rendimiento real en contextos largos no está medido.
- El bloque MTP está presente en el GGUF pero no se ofrece configuración separada, por lo que no debe asumirse soporte de decodificación especulativa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Autor original: https://huggingface.co/inclusionAI
- Guía Strix Halo del conversor: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medición: https://1bit.gg/bench.html
- Notas semanales del laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Código del motor 1bit: https://github.com/1bit-MONSTER/engine
