# L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt es un pack de pesos cuantizados en Q8_0 del modelo Qwen4-35B-A3B-Unbound v2.0, una edición sin censura del Qwen4-35B-A3B desarrollada por nokeep y convertida por L3Digital para el motor de inferencia Basalt. El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales, 3.000 millones activos, 40 capas y 256 expertos por capa, con capacidad nativa de lectura de texto e imágenes y una ventana de contexto de 1.048.576 tokens.

El pack empaqueta en un único archivo de 58,0 GiB (62,3 GB) los pesos cuantizados, el codificador visual y dos drafters (DFlash 2 y el drafter MTP propio del modelo) para decodificación especulativa. Requiere una GPU NVIDIA Blackwell y Basalt 0.10.0 compilado con la familia `qwen4exp`. Su relevancia radica en que, según las mediciones del autor, esta conversión Q8_0 queda ligeramente más cerca de los pesos BF16 originales que el pack MXFP8 de nokeep (divergencia KL media inferior en 0,0070 y 0,0069 con dos referencias), a costa de una velocidad de prefill entre un 18% y un 28% menor.

La ficha describe el pack tal como lo publica su autor; los datos de arquitectura, entrenamiento y benchmark proceden de la model card y de los metadatos de Hugging Face, y todo lo no documentado se indica como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 40 capas, 256 expertos por capa; codificador visual incluido |
| Parámetros totales | 35B |
| Parámetros activos | 3B |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantización | Q8_0 (expertos enrutados, proyecciones de atención y experto compartido, cabeza de salida; una escala por cada 32 pesos); tabla n-gram en Q8_0 |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt pack (formato propio del motor Basalt; no es safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros totales con 3B activos, distribuidos en 40 capas con 256 expertos cada una, según la model card. Incluye un codificador visual que permite entrada de imagen y texto (pipeline `image-text-to-text`), además de un drafter MTP propio del modelo y el drafter DFlash 2 para decodificación especulativa, ambos empaquetados en el mismo archivo que los pesos. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO; esos datos figuran como no disponibles.

La innovación técnica principal del pack es la cuantización Q8_0 con doble drafter integrado y una tabla n-gram (el embedding grande por capa del modelo, que Basalt lee desde SSD) también en Q8_0. Según las mediciones del autor, la decodificación especulativa está activada por defecto y no alteró la salida en 7 de 7 prompts greedy. El modelo base es una edición "uncensored" de Qwen4-35B-A3B publicada por nokeep, versión 2.0, de la que este pack es una conversión independiente no avalada por el equipo Qwen, nokeep, RadixArk ni el autor de Basalt.

## Capacidades

- Generación de texto con modo de razonamiento (thinking) activable y desactivable.
- Entrada multimodal de imagen y texto (image-text-to-text).
- Tool calling y function calling: 96, 91 y 90 aciertos sobre 100 en tres ejecuciones de tool-eval-bench.
- Razonamiento de múltiples pasos y uso en agentes, con recuperación de hechos verificada en prompts de 8.176, 131.098 y 1.000.306 tokens (un intento cada uno).
- Capacidades multilingües con soporte declarado de inglés, chino y multilingüe.
- Decodificación especulativa integrada (drafters DFlash 2 y MTP) activada por defecto.
- Edición sin censura ("uncensored"): 2 de 100 respuestas de rechazo tal como se sirve el modelo y 12 de 100 con thinking desactivado, según dos modelos juez.
- 28 de 28 comprobaciones funcionales superadas (texto, thinking on/off, herramientas e imágenes).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener historiales largos y documentos de referencia sin truncar; el soporte de tool calling permite consultar sistemas de pedidos o CRM.
- Generación de código en producción: con 93,3% en HumanEval (thinking off) y soporte de function calling, puede integrarse en pipelines de CI/CD para revisión, generación de tests o autocompletado asistido.
- Análisis de documentos extensos con imágenes: la combinación de ventana de 1M tokens y codificador visual permite procesar informes, facturas o planos con texto y figuras en una sola pasada.
- Agentes autónomos de múltiples pasos: el razonamiento con thinking y el tool calling lo hacen apto para flujos donde el modelo planifica, invoca herramientas y verifica resultados.
- Resolución de problemas matemáticos y científicos: 97,0% en los primeros 200 problemas de GSM8K y 87,9% en GPQA Diamond (174 de 198) con thinking off, adecuado para asistencia técnica o educativa.
- Investigación sobre cuantización y fidelidad de pesos: el pack sirve como referencia Q8_0 para comparar divergencia KL frente a BF16 y frente a packs MXFP8 o NVFP4.
- Despliegue en un solo nodo con GPU Blackwell de 96 GB: el modelo cabe en una RTX PRO 6000 Blackwell con 36.776 MiB de VRAM tras la carga, lo que facilita servir el modelo completo en una máquina.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA Diamond | 87,9% (174 de 198) | Una ejecución; pack MXFP8 de nokeep: 85,9% |
| GSM8K (primeros 200) | 97,0% | Thinking off |
| HumanEval | 93,3% | Thinking off |
| Tool-eval-bench | 96, 91 y 90 de 100 | Tres ejecuciones |
| Rechazos (refusals) | 2 de 100 tal como se sirve; 12 de 100 con thinking off | Dos modelos juez |
| Comprobaciones funcionales | 28 de 28 | Texto, thinking, herramientas, imágenes |
| Divergencia KL media vs BF16 | 0,0070 y 0,0069 menor que MXFP8 | Dos referencias |
| Acuerdo de siguiente token vs BF16 | 98,0% (agéntico), 96,4% (código), 95,0% (texto neutro) | Posiciones con el mismo token más probable |

Rendimiento medido en RTX PRO 6000 Blackwell (96 GB), Basalt 0.10.0:

| Métrica | MXFP8 (nokeep) | Q8_0 (este pack) |
|---|---:|---:|
| Descarga | 55,6 GiB | 58,0 GiB |
| VRAM tras carga (contexto 1.048.576, caché vacía) | 35.880 MiB | 36.776 MiB |
| Prefill a profundidad 0 / 32.768 / 131.072 tokens | 11.822 / 26.537 / 30.653 tok/s | 9.266 / 22.447 / 24.370 tok/s |
| Decode con DFlash 2 a las mismas profundidades | 552 / 386 / 364 tok/s | 413 / 362 / 361 tok/s |

No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores.

## Requisitos de hardware

- VRAM estimada: 36.776 MiB tras la carga con contexto configurado para 1.048.576 tokens y caché vacía; la memoria crece a medida que se llena la caché. RAM del host: 29,6 GiB residentes tras la carga.
- GPU recomendadas: NVIDIA Blackwell; el autor probó en una RTX PRO 6000 Blackwell de 96 GB.
- No cabe en GPU de consumo: el pack de 58,0 GiB y los 36,7 GiB de VRAM mínimos exceden las tarjetas consumer actuales.
- Opciones de despliegue: exclusivamente el motor Basalt 0.10.0 compilado con la familia `qwen4exp`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 9.266 a 24.370 tokens/s según profundidad de contexto; decode de 361 a 413 tokens/s con DFlash 2. El pack MXFP8 de nokeep lee prompts entre un 18% y un 28% más rápido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v2.0 Q8_0 Basalt (este pack) | 35B totales / 3B activos | 1.048.576 | GPQA 87,9%; GSM8K 97,0%; HumanEval 93,3%; prefill 9.266–24.370 tok/s | Apache 2.0 | Basalt pack, 58,0 GiB |
| Qwen4-35B-A3B-Unbound MXFP8 Basalt (nokeep) | 35B / 3B | 1.048.576 | GPQA 85,9%; prefill 11.822–30.653 tok/s; decode 552 tok/s a profundidad 0 | Apache 2.0 | Basalt pack, 55,6 GiB |
| Qwen4-35B-A3B-Unbound NVFP4 Basalt (nokeep) | 35B / 3B | no disponible | no disponible | Apache 2.0 | Basalt pack |
| Qwen4-35B-A3B-Basalt (sin editar, jesdga) | 35B / 3B | no disponible | no disponible | no disponible | Basalt pack |

La diferencia medible entre este pack y el MXFP8 de nokeep es de fidelidad (KL media inferior en 0,0070 y 0,0069) y de velocidad (el MXFP8 es más rápido en prefill). En GPQA Diamond, tool calling, GSM8K, HumanEval y rechazos no hubo diferencia medible.

## Limitaciones y advertencias

- El modelo base es una edición "uncensored": presenta solo 2 de 100 rechazos tal como se sirve y 12 de 100 con thinking off, lo que implica riesgo de generar contenido sensible o inapropiado sin filtros; no es apto para aplicaciones con requisitos de moderación estrictos sin capas adicionales.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks publicados no incluyen métricas de factualidad general.
- Requiere hardware muy específico: GPU NVIDIA Blackwell y Basalt 0.10.0 con la familia `qwen4exp`; no hay soporte documentado en otros motores (vLLM, llama.cpp, Ollama, TGI).
- El contexto de 1.048.576 tokens exige memoria creciente de caché; la medición de VRAM corresponde a caché vacía.
- Conversión independiente de L3Digital, no avalada por el equipo Qwen, nokeep, RadixArk ni el autor de Basalt; la validez de los pesos se comprobó por muestreo contra el checkpoint.
- Los resultados de GPQA Diamond, GSM8K, HumanEval y rechazos provienen de una única ejecución en algunos casos; el autor no reporta intervalos de confianza.
- Idiomas: soporte declarado de inglés, chino y multilingüe; el rendimiento en español no está medido en la información disponible.
- Licencia Apache 2.0 en el pack, pero la model card no detalla restricciones adicionales derivadas de la edición uncensored del modelo base.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt
- Modelo base (nokeep): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Packs Basalt de nokeep: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Colección de packs Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Modelo sin editar en Basalt (jesdga): https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Packs Q8_0 de ajgazin (v1.2): https://huggingface.co/ajgazin/Qwen4-35B-A3B-Unbound-Q8_0-Basalt
- Packs Q8_0 de ajgazin (v1.4): https://huggingface.co/ajgazin/Qwen4-35B-A3B-Unbound-v1.4-Q8_0-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Sitio de nokeep: https://nokeep.ai
