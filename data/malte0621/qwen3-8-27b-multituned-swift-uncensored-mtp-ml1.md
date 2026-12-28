# Malte0621/Qwen3.8-27B-MultiTuned-Swift-Uncensored-MTP-ML1

## Resumen

Qwen3.8-27B-MultiTuned-Swift-Uncensored-MTP-ML1 es un paquete de pesos cuantizados en formato ML1 (MultiLLama V1) y proyectores de visión multimodales para el modelo Qwen3.8-27B-MultiTuned-Swift-Uncensored-MTP, un VLM híbrido de 27B parámetros derivado de Qwen/Qwen3.8-27B (Apache-2.0) mediante fine-tuning y post-entrenamiento con "abliteration" (eliminación de rechazos) por el autor Malte0621. El modelo original es un transformer híbrido de 48 capas Gated DeltaNet más 16 capas de atención completa, con una cabeza especulativa MTP (Multi-Token Prediction), lo que combina atención lineal con atención completa para contexto largo y decodificación especulativa.

La contribución concreta de esta release es la cuantización guiada por sensibilidad de Fisher con TQ (Trellis Quantization) y NQ (NanoQuant low-rank binary), ofrecida en tres niveles (Q5.65bpw, Q3.77bpw y Q1.88bpw) más dos proyectores de visión (BF16 y F16). Es relevante para desarrolladores que quieran desplegar un modelo de 27B multimodal en GPUs de consumo (desde 8 GB con la variante Q1.88bpw hasta 24 GB con la Q5.65bpw, prácticamente sin pérdida de fidelidad según los datos del autor). La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 48 capas Gated DeltaNet + 16 capas de atención completa + 1 cabeza MTP especulativa; torre de visión congelada (proyector multimodal) |
| Parametros totales | 27.320.697.856 (lenguaje + MTP, 770 tensores) + 460.700.000 (proyector de visión, 334 tensores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ML1 con TQ (Trellis Quantization): Q5.65bpw, Q3.77bpw, Q1.88bpw (esta última con NQ); proyectores de visión BF16 y F16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | .ml1 (MultiLLama V1), compatible con transformers |
| Tamano del repositorio | 40,5 GB |
| Modalidades | image-text-to-text (visión + texto) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida poco habitual: de las 64 capas del decoder, 48 son capas Gated DeltaNet (atención lineal recurrente de tipo delta) y 16 son capas de atención completa (full attention), combinación diseñada para reducir el coste de atención en contextos largos manteniendo calidad de recuperación. Se añade una cabeza MTP para decodificación especulativa, que permite predecir varios tokens por paso de inferencia. El modelo es multimodal: incorpora un proyector de visión de 460,7M parámetros (334 tensores) congelado bit a bit respecto a la torre de visión del modelo base.

El modelo parte de Qwen/Qwen3.8-27B (Apache-2.0) y ha pasado por post-entrenamiento/fine-tuning por Malte0621 con asistencia de agentes de IA (Gemini, Claude Code), incluyendo modificación "abliterated"/"uncensored" para reducir los rechazos de contenido. El chat template incrustado en los pesos está parcheado según la corrección de Unsloth e incluye rol `developer`, fusión de mensajes de sistema, tool calling en XML, `reasoning_effort` y `preserve_thinking`. La cuantización se realizó con la herramienta MLlama (mllama 1.6.5) usando asignación de sensibilidad de Fisher, recalibración secuencial (`128 × 2048` de calibración y `8 × 512` de sensibilidad KL de Fisher) y dataset de calibración `wiki.txt` (2.505.800 tokens). No se han publicado datos sobre número de tokens de entrenamiento del fine-tuning ni sobre si se usó RLHF o DPO; los scripts de entrenamiento y reproducción no están incluidos en la release.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo de razonamiento configurable mediante `reasoning_effort` y `preserve_thinking`.
- Comprensión de imágenes (pipeline image-text-to-text) con soporte de visión completo gracias a los proyectores incluidos.
- Generación de código y capacidades "coding" y "agentic" declaradas en los tags del modelo.
- Tool calling / function calling en formato XML, integrado en el chat template (rol `developer`, fusiono de mensajes de sistema).
- Decodificación especulativa nativa mediante la cabeza MTP incluida como tensores preservados en el cuantizado.
- Comportamiento "uncensored"/"abliterated": menor aplicación de filtros de rechazo por fine-tuning del autor.
- Idiomas: solo inglés según la metadata.

## Casos de uso

- Asistente de programación en local: el modelo puede desplegarse en una RTX 4090 con la cuantización Q5.65bpw (19,3 GB) y usarse como copiloto de código con tool calling XML, manteniendo casi toda la calidad BF16 (98,05 % de mismo top-1).
- Comprensión de UI y capturas en pipelines de automatización: el soporte image-text-to-text permite enviar capturas de pantalla y extraer descripciones, texto o acciones, integrándose en flujos de agentes.
- Agentes multimodales multi-paso: la combinación de tool calling XML y cabeza MTP (que acelera la generación) es adecuada para bucles de agente con varias llamadas a herramientas por iteración.
- Análisis de documentos escaneados o charts en contexto de oficina: procesar imágenes junto con instrucciones largas en inglés, usando la variante Q3.77bpw (12,9 GB) en GPUs de 16 GB.
- Despliegue en hardware modesto para experimentación: la variante Q1.88bpw (6,4 GB) permite cargar el modelo en GPUs de 8 GB para pruebas de concepto, aceptando una degradación notable (73,18 % de mismo top-1).
- Investigación sobre cuantización extrema: la release incluye métricas de PPL y KLD frente al BF16 (6.391171 PPL) y checksums de cada fichero, útil como referencia reproducible para evaluar TQ/NQ.
- Generación de contenido sin filtros restrictivos en entornos controlados: el post-entrenamiento abliterated reduce rechazos, útil en investigación de seguridad o generación literaria, siempre con revisión humana.
- Servir el modelo en un entorno compatible con transformers y checkpoints locales: la librería declarada es transformers, con pipeline image-text-to-text.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de cuantización (PPL y KLD frente al BF16 sin cuantizar, sobre `Qwen3.8-27B-calibration-v6.txt`, 100 fragmentos × 512 de contexto, 25.500 tokens evaluados):

| Cuantizacion | Tamaño | PPL | KLD medio | KLD mediana | Mismo top-1 | Notas |
|---|---|---|---|---|---|---|
| BF16 (referencia) | no disponible | 6.391171 | — (referencia 6.384397) | — | 100 % | Modelo sin cuantizar |
| Q5.65bpw | 19,3 GB (17,99 GiB) | 6.390570 | 0,003792 | 0,000723 | 98,05 % | Prácticamente sin pérdida; cabe en GPU de 24 GB o más |
| Q3.77bpw | 12,9 GB (11,99 GiB) | 6.441729 | 0,025373 | 0,007911 | 93,99 % | Buena fidelidad; cabe en GPU de 16 GB o más |
| Q1.88bpw | 6,4 GB (6,00 GiB) | 8.796746 | 0,439300 | 0,220707 | 73,18 % | Degradación apreciable en código y razonamiento; para GPU de 8 GB |

Los proyectores de visión `mmproj-BF16.ml1` (931,9 MB, 888,74 MiB) y `mmproj-F16.ml1` (928,4 MB, 885,36 MiB) son idénticos en arquitectura (334 tensores, 460,7M parámetros) y se diferencian solo en precisión.

## Requisitos de hardware

- VRAM estimada de inferencia (pesos + overhead de contexto):
  - Q1.88bpw: ~6,4 GB de pesos, viable en GPU de 8 GB.
  - Q3.77bpw: ~12,9 GB de pesos, viable en GPU de 16 GB.
  - Q5.65bpw: ~19,3 GB de pesos, viable en GPU de 24 GB.
  - Proyector de visión: ~0,9 GB adicional si se usa multimodal.
- GPUs recomendadas: RTX 3090/4090 (24 GB) para Q5.65bpw; RTX 4080/RTX 4060 Ti 16 GB o A4000 para Q3.77bpw; RTX 3060 12 GB o RTX 4060 8 GB para Q1.88bpw; A100/H100 para BF16 completo o cuantizado con contexto largo y mayor throughput.
- Opciones de despliegue: checkpoints en formato .ml1 para la librería transformers (pipeline image-text-to-text). Otras opciones como vLLM, llama.cpp u Ollama no están documentadas para el formato ML1 en la información disponible; el autor menciona una herramienta propia MLlama (`mllama`) para calcular PPL/KLD/checksums y la cuantización, con descarga "próximamente" y no open-source todavía.
- Latencia y throughput estimados: no disponibles (solo se publica el dato de fidelidad, no de velocidad).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-MultiTuned-Swift-Uncensored-MTP-ML1 | 27,3B + 0,46B visión | No disponible | PPL 6.391171 (BF16 de referencia); KLD según cuantización | Apache-2.0 | Hugging Face (esta release) |
| Qwen/Qwen3.8-27B (base) | 27B (según autor) | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Malte0621/Qwen3.8-27B-MultiTuned-Swift-Uncensored-MTP (BF16) | 27,3B + 0,46B visión | No disponible | PPL 6.391171 | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de 27B de la misma categoría (por ejemplo, otros VLM de ~27B o modelos de coding de tamaño similar), dado que la información proporcionada no incluye resultados de MMLU, HumanEval u otros.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Es un modelo "uncensored"/"abliterated": puede producir contenido sensible o inapropiado con mayor facilidad; se requiere filtrado y supervisión en producción.
- El cuantizado Q1.88bpw presenta una degradación significativa (KLD medio 0,439300 y solo 73,18 % de mismo top-1); no recomendado para código o razonamiento exigente.
- Riesgo de alucinación propio de modelos de lenguaje instruidos, agravado por la cuantización agresiva en el nivel bajo; no se han publicado evaluaciones de veracidad.
- La longitud de contexto máxima no se declara en la metadata ni en la model card; no infieras valores altos sin verificación.
- Los scripts de entrenamiento y reproducción no están incluidos en la release, lo que limita la reproducibilidad del fine-tuning (aunque los checksums de cuantización sí están publicados).
- La herramienta MLLama no es open-source y su descarga está "próximamente"; el formato .ml1 puede quedar atado a sus herramientas.
- Aviso legal: aunque la licencia base es Apache-2.0, el uso del modelo base y de esta derivada queda sujeto a las condiciones de Apache-2.0 (atribución, aviso de licencia y de cambios); no se especifican condiciones adicionales del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Malte0621/Qwen3.8-27B-MultiTuned-Swift-Uncensored-MTP-ML1
- Modelo base del fine-tuning (BF16): https://huggingface.co/Malte0621/Qwen3.8-27B-MultiTuned-Swift-Uncensored-MTP
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Herramienta MLLama: descarga "próximamente", sin repositorio público disponible en la información.
