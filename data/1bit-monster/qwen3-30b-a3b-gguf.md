# 1bit-MONSTER/Qwen3-30B-A3B-GGUF

## Resumen

Repositorio de cuantización GGUF de Qwen3-30B-A3B, un modelo de lenguaje de arquitectura MoE (mixture of experts) de 30.532.122.624 parámetros totales desarrollado por Qwen y distribuido bajo licencia Apache 2.0. El autor, 1bit-MONSTER, re-aloja el fichero Q4_K_M generado por Qwen sin modificar los bytes, orientado a su motor de inferencia local (1bit engine) sobre GPU AMD Strix Halo.

El modelo base resuelve tareas de generación de texto y conversación con una ventana de contexto amplia, pero este repositorio concreto aporta un valor diferencial: métricas medidas de la propia cuantización. El autor advierte explícitamente de que el Q4_K_M queda por debajo de su umbral de calidad (87,5 % de coincidencia top-1 y KLD medio de 0,0968 frente al BF16, frente a un umbral declarado del 95 %), y recomienda usar Q8_0 o superior para producción.

Es relevante ahora porque demuestra una práctica poco habitual: publicar mediciones de degradación por cuantización junto al propio GGUF, además de re-alojar bytes sin alterar y mantener trazabilidad de la revisión del repositorio original de Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en transformer, según el modelo base Qwen3-30B-A3B |
| Parámetros totales | 30.532.122.624 (30,5 B) |
| Parámetros activos | ~3 B (aproximadamente, según la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (fichero único en el repositorio) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen/Qwen3-30B-A3B, emplea una arquitectura MoE de 30,5 B parámetros totales con alrededor de 3 B activos por token, lo que le permite mantener el rendimiento de un modelo grande con un coste de inferencia comparable al de un modelo de ~3 B. Los detalles de entrenamiento, composición del corpus, número de tokens y técnicas de alineación (RLHF/DPO) no están documentados en la información disponible del repositorio.

Este repositorio no aporta entrenamiento propio: re-aloja el GGUF Q4_K_M de Qwen sin re-cuantizar, sin convertir y sin reescribir la model card. La única aportación técnica es la medición de calidad del fichero cuantizado: 87,5 % de coincidencia top-1 y KLD medio de 0,0968 frente al BF16 del modelo base, evaluado sobre 16 × 512 tokens de wikitext-2 en CPU. Además se publican cifras de rendimiento del motor 1bit en Strix Halo con backend Vulkan (posteriormente retirado): 1230 tok/s en pp512 y 76,7 tok/s en tg128.

## Capacidades

- Generación de texto y conversación multiturno (etiqueta `conversational`).
- Inferencia local mediante ficheros GGUF en el motor 1bit (ruta HRX GPU) y compatible con herramientas que consuman GGUF estándar.
- Uso como modelo base para cuantizaciones adicionales y despliegues locales.
- Capacidades específicas de Qwen3-30B-A3B (razonamiento, código, matemáticas, tool calling) no están detalladas en este repositorio: no disponible.
- Soporte de agentes, multimodalidad, audio o modos de pensamiento: no disponible.

## Casos de uso

- Evaluación local de cuantización a 4 bits: despliegue del GGUF en GPU Strix Halo (Ryzen AI MAX+ 395) para comparar calidad y rendimiento frente a Q8_0 o BF16 en flujos de desarrollo.
- Prototipado de asistentes conversacionales: el modelo base de 30 B con ~3 B activos permite mantener calidad de conversación a coste de inferencia reducido en un entorno local.
- Inferencia en equipos con memoria unificada: con 18,6 GB de tamaño de repositorio, el GGUF cabe en configuraciones de memoria unificada tipo Strix Halo para ejecución sin GPU dedicada de gran VRAM.
- Integración en pipelines propios mediante el comando `1bit serve -m Qwen3-30B-A3B-Q4_K_M.gguf --device hrx` para servir el modelo con API local.
- Benchmarking de motores de inferencia: el repositorio publica mediciones de pp512 y tg128 útiles para calibrar throughput de decodificación y prefill del motor 1bit.
- Investigación sobre degradación de cuantización: los datos de KLD y coincidencia top-1 sirven como referencia para estudiar el impacto de Q4_K_M en modelos MoE de ~3 B activos.
- Experimentación reproductible: la trazabilidad a la revisión exacta `e4d4bafdfb96a411a163846265362aceb0b9c63a` de Qwen/Qwen3-30B-A3B-GGUF permite reproducir evaluaciones sin ambigüedad.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto de medición |
|---|---|---|
| Coincidencia top-1 vs BF16 | 87,5 % | 16 × 512 wikitext-2, CPU, 2026-11-29 |
| KLD medio vs BF16 | 0,0968 | 16 × 512 wikitext-2, CPU, 2026-11-29 |
| Umbral de calidad del autor | 95 % | Declarado para cualquier cuantización anunciada |
| pp512 (Strix Halo, Vulkan) | 1230 tok/s | Medido en 2026-09, backend retirado |
| tg128 (Strix Halo, Vulkan) | 76,7 tok/s | Medido en 2026-09, backend retirado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 18,6 GB y el fichero es Q4_K_M, por lo que se requiere al menos el tamaño del GGUF más overhead de contexto y caché.
- GPU recomendadas: GPU AMD Strix Halo (Ryzen AI MAX+ 395, Radeon 8060S) con la ruta HRX GPU del motor 1bit; otras GPU no están verificadas en el repositorio.
- Cabe en consumer GPU: no disponible de forma confirmada para GPU NVIDIA; sí en configuraciones con memoria unificada de Strix Halo según las mediciones del autor.
- Opciones de despliegue: motor 1bit (`1bit serve --device hrx`), ruta GGUF de llama.cpp; otros motores compatibles con GGUF no están verificados en la model card.
- Latencia y throughput: 1230 tok/s en prefill (pp512) y 76,7 tok/s en decodificación (tg128) sobre Strix Halo con Vulkan, con la advertencia de que ese backend se eliminó y las cifras HRX están pendientes de re-medición.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|
| 1bit-MONSTER/Qwen3-30B-A3B-GGUF | 30,5 B totales (~3 B activos) | Q4_K_M | Apache 2.0 | Este repositorio, 849 descargas |
| Qwen/Qwen3-30B-A3B (BF16) | 30,5 B totales (~3 B activos) | BF16 | Apache 2.0 | Repositorio oficial de Qwen |
| Qwen/Qwen3-30B-A3B-GGUF | 30,5 B totales (~3 B activos) | varias (incluye Q4_K_M) | Apache 2.0 | Repositorio original de Qwen, revisión `e4d4bafd` |
| Modelos comparables fuera de la familia Qwen3 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad declarada insuficiente por el propio autor: 87,5 % de coincidencia top-1 frente al umbral del 95 %, con KLD medio de 0,0968. Para uso en producción se recomienda explícitamente Q8_0 o superior.
- Cuantización Q4_K_M: la degradación afecta a la fidelidad frente al BF16 del modelo base y puede ser perceptible en tareas sensibles a precisión.
- Medidas de rendimiento no vigentes: el backend Vulkan que produjo las cifras pp512 y tg128 fue retirado del motor; los datos HRX están pendientes de re-medición.
- Longitud de contexto no documentada en el repositorio.
- Idiomas soportados no documentados en el repositorio.
- Licencia Apache 2.0 heredada del modelo base: permitida para uso comercial, pero el modelo base y su cuantización fueron producidos por Qwen, no por este autor.
- El autor no realizó la cuantización ni modificó los bytes; cualquier problema de calidad de la cuantización es responsabilidad del repositorio original de Qwen.
- Riesgo de alucinación inherente a modelos generativos de texto: no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Cuantización original de Qwen: https://huggingface.co/Qwen/Qwen3-30B-A3B-GGUF (revisión `e4d4bafdfb96a411a163846265362aceb0b9c63a`)
- Motor 1bit en GitHub: https://github.com/1bit-MONSTER/engine
- Familia de modelos 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
- Guía de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medición: https://1bit.gg/bench.html
- Notas semanales de laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
