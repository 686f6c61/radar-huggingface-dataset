# kingjones777/Rewrite3-27B-SuperRoc-GGUF

## Resumen

Rewrite3-27B-SuperRoc-GGUF es una cuantización en formato GGUF con precisión ROCm-FP4 del modelo aikexue170/rewrite3-27b-bf16, publicada por el usuario kingjones777. El modelo base, de 27B parámetros según su denominación, está ajustado específicamente para la reescritura de texto de novelas web en chino. Esta build está optimizada para ejecutarse en Super Roc, un motor de inferencia local diseñado para el chip AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con memoria unificada de 128 GB.

La relevancia de esta ficha radica en que demuestra un caso práctico de despliegue de un modelo de 27B en hardware consumer de gama alta con memoria unificada, empleando cuantización FP4 sobre ROCm y decodificación especulativa con drafter MTP. El archivo GGUF ocupa aproximadamente 15,3 GB, lo que permite cargar el modelo completo en los 128 GB de memoria del Strix Halo y mantener un contexto de hasta 131.072 tokens. Se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, detalles no publicados) |
| Parámetros totales | 27B (según denominación del modelo; no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens (cargado y verificado en Super Roc) |
| Tipos de cuantización | ROCm-FP4 (Q4_0 con imatrix, formato GGUF) |
| Idiomas soportados | no disponible (el modelo base está ajustado para chino; se reporta perplejidad en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único: Rewrite3-27B-MTP-Q4_0-ROCmFP4-FAST-imatrix.gguf, 15.309.796.928 bytes) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base aikexue170/rewrite3-27b-bf16 ni sobre su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). La model card de esta cuantización no incluye esos datos.

Lo que sí se documenta es el proceso de cuantización: se ha generado un GGUF con cuantización Q4_0 y matriz de importancia (imatrix) en formato ROCm-FP4, con soporte de decodificación especulativa mediante un drafter MTP (multi-token prediction). La perplejidad medida sobre un documento técnico en inglés de 11.000 tokens (contexto 4096) es de 5,33, frente a 5,30 del Q4_K_M estándar del mismo modelo, lo que indica una pérdida mínima de calidad respecto a la cuantización convencional. El modelo base está ajustado para reescritura de novelas web en chino.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Reescritura de texto, especialmente orientada a novelas web en chino según el modelo base.
- Modo de razonamiento (thinking) activable por petición mediante `chat_template_kwargs.enable_thinking`; por defecto desactivado en el comando de ejemplo.
- Soporte de tool calling: se reportan 7/8 llamadas correctas en modo required y 7/8 en modo auto.
- Decodificación especulativa con drafter MTP para acelerar la generación.
- Prompt lookup y caché de prompt (se reportan 6.961 tokens cacheados de 6.986 en el segundo turno).
- Capacidad multilingüe: no confirmada; el modelo base está ajustado para chino y se reporta perplejidad en inglés, pero no hay lista oficial de idiomas.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Reescritura de novelas web en chino: el modelo base está específicamente ajustado para esta tarea, por lo que puede emplearse para reformular, pulir o reescribir capítulos manteniendo coherencia narrativa con contextos largos de hasta 131.072 tokens.
- Asistente conversacional local en estación de trabajo con Strix Halo: el modelo cabe en los 128 GB de memoria unificada del Ryzen AI Max+ 395 y ofrece 22,71 tok/s de generación en p1k y 66,28 tok/s en p8k, suficiente para uso interactivo.
- Automatización de edición de contenido técnico: la perplejidad de 5,33 sobre un documento técnico en inglés indica que el modelo maneja texto técnico con calidad razonable, útil para tareas de reformulación de documentación.
- Agentes con tool calling: el soporte medido de 7/8 llamadas correctas permite integrar el modelo en flujos de agente que requieran invocar funciones o APIs, aunque con una tasa de fallo no despreciable.
- Procesamiento de documentos largos: con 131.072 tokens de contexto cargados, el modelo puede resumir o reescribir documentos extensos en una sola pasada, aprovechando la caché de prompt para turnos sucesivos.
- Inferencia local sin GPU dedicada: al ejecutarse sobre memoria unificada del Strix Halo, permite desplegar un modelo de 27B en un equipo sin tarjeta gráfica discreta, usando Super Roc como motor o Lemonade como interfaz.
- Generación de código: se reportan 29,1 tok/s en generación de código (media de 2 prompts), lo que lo hace viable para asistencia de código local, aunque no hay benchmarks de calidad de código publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son métricas de inferencia medidas en Super Roc 0.20.1 sobre Ryzen AI Max+ 395 con 128 GB:

| Métrica | Valor |
|---|---|
| Tiempo de carga | 17 s |
| Prompt tok/s (p1k) | 584,0 |
| Prompt tok/s (p8k) | 597,2 |
| Generación tok/s (p1k) | 22,71 |
| Generación tok/s (p8k) | 66,28 |
| Generación de código tok/s | 29,1 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Caché de prompt turno 2 (cacheado / total) | 6.961 / 6.986 tokens |
| Contexto cargado | 131.072 tokens |
| Drafter | MTP |
| Perplejidad (documento técnico inglés, 11K tokens, ctx 4096) | 5,33 (Q4_K_M estándar: 5,30) |

## Requisitos de hardware

- VRAM/memoria estimada: el archivo GGUF ocupa 15,3 GB; se necesita al menos esa cantidad de memoria más overhead para el contexto (131.072 tokens cargados en la medición). En Strix Halo se usa memoria unificada de 128 GB.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) es el hardware objetivo y el único con velocidades publicadas. Hay una build preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- GPU consumer: cabe en el Strix Halo con 128 GB de memoria unificada. En GPUs con menos memoria que el modelo, Super Roc puede mantener algunas capas en memoria del sistema a menor velocidad. No hay datos para RTX 4090 u otras GPU consumer con memoria discreta.
- Opciones de despliegue: Super Roc (motor principal, comando `superroc serve`), Lemonade (interfaz con `lemonade pull` y `lemonade chat`), y presumiblemente llama.cpp/ggml por ser formato GGUF, aunque no se documenta explícitamente.
- Latencia y throughput: 22,71 tok/s de generación en p1k, 66,28 tok/s en p8k, 584-597 tok/s de prompt processing, 17 s de carga. Medido con una petición a la vez.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Rewrite3-27B-SuperRoc-GGUF | 27B (no verificado) | 131.072 tokens | Apache 2.0 | GGUF, solo para Super Roc/ROCm | Cuantización FP4 para Strix Halo |
| aikexue170/rewrite3-27b-bf16 (modelo base) | 27B (no verificado) | no disponible | no disponible | BF16, Hugging Face | Modelo original sin cuantizar |
| Q4_K_M estándar del mismo modelo | 27B (no verificado) | no disponible | no disponible | GGUF | Perplejidad 5,30 frente a 5,33 de esta build |

No se dispone de datos de otros modelos comparables de la misma categoría (reescritura de novelas web en chino) en la información proporcionada.

## Limitaciones y advertencias

- El modelo base está ajustado para reescritura de novelas web en chino; su rendimiento en otras tareas o idiomas puede ser limitado y no está documentado.
- No hay lista oficial de idiomas soportados; la perplejidad en inglés se reporta como métrica de calidad de la cuantización, no como capacidad multilingüe confirmada.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o alucinación; como modelo generativo de 27B, el riesgo existe y debe mitigarse en producción.
- La cuantización FP4 introduce una pérdida mínima de calidad (perplejidad 5,33 frente a 5,30), pero puede afectar a tareas sensibles a la precisión numérica.
- El soporte de tool calling tiene una tasa de fallo medida de 1/8 en los modos required y auto; no es fiable al 100 %.
- Las velocidades publicadas son exclusivas de Strix Halo (Ryzen AI Max+ 395) con Super Roc 0.20.1 y una petición a la vez; en otras GPU o con concurrencia el rendimiento puede degradarse.
- Las builds preview para RDNA 3, RDNA 3.5 y RDNA 4 no tienen velocidades publicadas ni garantía de funcionamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base tiene su propia licencia no documentada en esta ficha; conviene verificar la licencia de aikexue170/rewrite3-27b-bf16 antes de uso comercial.
- El tamaño de parámetros (27B) no está verificado y no debe inferirse VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Rewrite3-27B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/aikexue170/rewrite3-27b-bf16
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Build preview para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX (formatos ROCm-FP4): https://github.com/charlie12345/ROCmFPX
