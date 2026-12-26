# Chargezen/Chargezen-PlainShape-4B-GGUF

## Resumen

Chargezen-PlainShape-4B-GGUF es un ajuste fino con LoRA (post-entrenamiento) del modelo Qwen/Qwen3.5-4B, publicado por Chargezen y empaquetado en formato GGUF para ejecución local con Ollama y llama.cpp. El modelo está especializado en dos tareas editoriales concretas: diagnosticar el defecto estructural de un párrafo (clasificación en 4 categorías de `prose_class` y banda de `slop_band`) y reescribirlo en inglés llano eliminando clichés, sin perder ningún dígito del original.

El problema que aborda es la eliminación de "slop" o prosa generada por IA: pedir a un modelo generalista de 4B que "quite el slop" suele cambiar un lote de clichés por otro o eliminar fechas y porcentajes al comprimir texto. Para cerrar esa brecha, el autor combina un hook determinista de 8 características (`[COMPUTED_PROSE_DIAGNOSTICS]`) con un entrenamiento LoRA de 110 iteraciones sobre 480 turnos del dataset PlainShapeBench-2027.

El resultado es un artefacto de 4,2 mil millones de parámetros totales que cabe en un portátil (versión Q4_K_M de 2,55 GiB) y que alcanza un 86,67% de precisión compuesta estricta en el split de test retenido (n=60), frente al 18,33% del modelo base sin adaptar y el 55,00% del modelo base con el hook pero sin post-entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-4B, ajuste fino LoRA, cuantizado en GGUF) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (en entrenamiento se usó `max_seq_length = 773`) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |
| Tamaño del repositorio | 7,2 GB |
| Cuantizaciones verificadas | `Chargezen-PlainShape-4B-Q4_K_M.gguf` (2,55 GiB), `Chargezen-PlainShape-4B-Q8_0.gguf` (4,17 GiB) |
| Dataset de entrenamiento | Chargezen/PlainShapeBench-2027 (480 turnos con grupos disjuntos) |
| Pipeline | text-generation (conversacional) |
| Compatibilidad | Endpoints-compatible, región US |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.205.751.296 parámetros totales. Sobre esa base se aplica un ajuste fino mediante LoRA de 110 iteraciones, entrenado en Apple M5 Pro con Metal, enmascarando el prompt en la pérdida y alcanzando un pico de memoria de 18,14 GB. La pérdida de validación evoluciona de 0,316856 a 0,03692. El dataset de entrenamiento son 480 turnos con grupos disjuntos extraídos de Chargezen/PlainShapeBench-2027.

La innovación técnica principal es la combinación de un hook determinista de 8 características (`[COMPUTED_PROSE_DIAGNOSTICS]`, inspirado en *The Basic Shapes of Writing*) que aporta conteos estilométricos al modelo, junto con el post-entrenamiento para evitar la fuga de palabras prohibidas (*robust*, *crucial*, *landscape*) en las reescrituras. Durante la exportación a GGUF, el autor restauró 81 tensores de RMSNorm y 24 ejes de `conv1d` a la convención de Hugging Face y verificó el resultado con `llama-simple` para comprobar la retención de conocimiento general y el formato JSON.

## Capacidades

- Generación de texto en inglés orientada a reescritura editorial en prosa llana.
- Diagnóstico estructural: emite JSON válido con `prose_class` (4 categorías) y `slop_band` (banda de severidad) junto a la reescritura `plain_rewrite`.
- Detección de clichés y estructuras de IA; la salida de `plain_rewrite` debe contener 0 clichés o envoltorios prohibidos.
- Preservación estricta de dígitos: exige conservar el 100% de los números del original sin añadir cifras alucinadas.
- Salida estructurada en JSON con esquema estricto (validación de esquema como criterio de evaluación).
- Capacidades multilingües: limitadas al inglés según los metadatos (`en`).
- Integración con el hook `[COMPUTED_PROSE_DIAGNOSTICS]` para aportar conteos estilométricos al prompt.
- Compatibilidad conversacional y uso mediante Ollama y llama.cpp.

## Casos de uso

- Reescritura editorial de párrafos inflados: el modelo diagnostica la clase de prosa y la banda de slop y devuelve una versión llana con salida JSON, adecuada para equipos de contenido que triagean borradores.
- Auditoría de textos generados por IA en pipelines de publicación: la salida estructurada (`prose_class`, `slop_band`) permite automatizar el filtrado previo a publicación sin revisión manual.
- Preservación de cifras en informes financieros o de marketing: la exigencia de conservar el 100% de los dígitos y no añadir números alucinados lo hace apto para reescribir resúmenes con fechas y porcentajes.
- Herramientas locales para Mac y Linux: el GGUF Q4_K_M de 2,55 GiB se puede ejecutar en portátiles con una sola orden (`ollama run hf.co/Chargezen/Chargezen-PlainShape-4B-GGUF:Q4_K_M`) para reescritura offline sin datos saliendo del equipo.
- Triage de borradores en navegador combinado con el clasificador ONNX: el flujo propuesto usa Chargezen-SlopMeter-10M-ONNX (8,09 ms por inferencia en el navegador) para tamizar y este modelo para reescribir los párrafos marcados.
- Documentación técnica y guías de producto: convierte texto con muletillas ("delve into", "in today's landscape") en prosa llana manteniendo las cifras y tiempos de trabajo medidos.
- Evaluación comparativa de calidad editorial: útil como referencia de línea base en experimentos de estilometría o de evaluación de post-entrenamiento sobre modelos de 4B.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a la ablación del autor sobre el split de test retenido de PlainShapeBench-2027 (n=60, decodificación greedy `temp = 0.0`). La métrica de precisión compuesta estricta exige JSON válido, coincidencia exacta en `prose_class` y `slop_band`, cero clichés y preservación del 100% de los dígitos.

| Brazo de evaluación (`temp = 0.0`, greedy) | JSON válido | Precisión compuesta estricta | Mejora vs. brazo A (IC 95% bootstrap emparejado) | McNemar exacto `p` vs. brazo C |
|---|---:|---:|---:|---:|
| Brazo A: Qwen3.5-4B base (iter 0, prompt crudo) | 98,33% | 18,33% | — | 1,000e-11 |
| Brazo B: Qwen3.5-4B base (iter 0 + `[COMPUTED_PROSE_DIAGNOSTICS]`) | 100,00% | 55,00% | +36,67% | 1,565e-04 |
| Brazo C: PlainShape-4B post-entrenado + `[COMPUTED_PROSE_DIAGNOSTICS]` | 96,67% | 86,67% | +68,33% (+55,00% a +80,00%) | — |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible. La pérdida de validación del entrenamiento pasó de 0,316856 a 0,03692.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB con Q4_K_M (2,55 GiB de pesos) y aproximadamente 4,4 GB con Q8_0 (4,17 GiB), más el margen de contexto y el KV cache.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM o memoria unificada, incluidas RTX 3060, RTX 4060, RTX 4090, A100 y H100; el autor lo ejecuta en Apple Silicon M5 Pro con Metal.
- Compatibilidad con GPU de consumo: sí, con Q4_K_M cabe cómodamente en tarjetas de consumo de gama media con 6 GB de VRAM o más, y en equipos portátiles con memoria unificada.
- Opciones de despliegue: Ollama (`ollama run hf.co/Chargezen/Chargezen-PlainShape-4B-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), llama-simple para verificación; el autor también ofrece una Space en WASM para navegador.
- Latencia y throughput: no disponibles para el modelo GGUF. Sí se menciona una latencia de 8,09 ms para el modelo auxiliar Chargezen-SlopMeter-10M-ONNX en el navegador, pero no es el LLM.
- Ventana de entrenamiento: `max_seq_length = 773`, valor a tener en cuenta al dimensionar el contexto y el uso de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-PlainShape-4B-GGUF | 4,2B | no disponible (`max_seq_length = 773` en entrenamiento) | 86,67% de precisión compuesta estricta en PlainShapeBench-2027 test (n=60) | Apache-2.0 | Hugging Face (GGUF), Ollama, llama.cpp |
| Qwen/Qwen3.5-4B (base) | 4,2B | no disponible | 18,33% en la misma métrica sin hook; 55,00% con hook | Apache-2.0 (según el modelo base declarado) | Hugging Face |
| Chargezen-SlopMeter-10M-ONNX | 10M | no disponible | 8,09 ms por inferencia en navegador (clasificación, no genera reescritura) | no disponible | Hugging Face (ONNX), Space en WASM |

No se dispone de datos de otros modelos de 4B comparables en esta tarea; la única comparación directa con cifras es la ablación de 3 brazos incluida en la propia model card.

## Limitaciones y advertencias

- La reescritura sob comprime la voz narrativa deliberada: los objetivos de entrenamiento imponen claridad en no-ficción breve (`max_seq_length = 773`) con preservación total de dígitos, por lo que transcripciones de varias páginas o diálogo creativo en un solo bloque se comprimen en exceso. La propia model card recomienda dividir documentos largos por párrafos y no aplicar el modelo a ficción ni citas legales verbatim.
- Riesgo de alucinación en cifras: aunque la evaluación mide 0 números alucinados y 100% de dígitos preservados, el 3,33% de salidas no son JSON válido según el test, lo que exige validación de esquema en producción.
- Idiomas: los metadatos declaran únicamente inglés (`en`); no hay evidencia de calidad en castellano u otros idiomas.
- Sesgos: no se han publicado análisis de sesgos en la información disponible.
- Licencia: Apache-2.0 permite uso comercial, pero el usuario debe verificar las obligaciones de atribución del modelo base Qwen/Qwen3.5-4B.
- Reputación y adopción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las cuantizaciones y métricas proceden de una única publicación del autor; se recomienda validación independiente antes de uso en producción.
- El rendimiento del 86,67% se ha medido con `temp = 0.0` greedy en un conjunto de solo 60 elementos; con muestreo aleatorio la tasa de JSON válido y de clichés podría variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-PlainShape-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Chargezen/PlainShapeBench-2027
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Clasificador auxiliar: https://huggingface.co/Chargezen/Chargezen-SlopMeter-10M-ONNX
- Space interactivo en WASM: https://huggingface.co/spaces/Chargezen/SlopMeter-and-PlainShape-Writer
- Blog de ingeniería (SLOPMeter y PlainShape en MacBook MLX): https://chargezen.com/blog/slopmeter-plainshape-strip-ai-slop-macbook-mlx
- Explora SmartyTap y Bellwether Studio: https://chargezen.com/smartytap
