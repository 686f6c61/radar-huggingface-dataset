# Flick01/Qwythos-9B-Claude-Mythos-5-1M-GGUF

## Resumen

Qwythos-9B-Claude-Mythos-5-1M es un modelo de lenguaje de 8.953.803.264 parámetros (aproximadamente 9B) desarrollado por Empero, construido sobre la arquitectura Qwen3.5 y post-entrenado con más de 500 millones de tokens de trazas de razonamiento de tipo Claude Mythos / Claude Fable, con cadenas de pensamiento generadas internamente mediante la herramienta `rethink` del autor. Según la model card, supera al modelo base Qwen3.5-9B en evaluación emparejada con +34 puntos en MMLU, +30 puntos en gsm8k-strict y +19 puntos en gsm8k-flex.

Esta ficha corresponde concretamente a la versión cuantizada en GGUF publicada por el usuario Flick01 a partir del modelo base `empero-ai/Qwythos-9B-Claude-Mythos-5-1M`. El paquete está pensado para ejecutarse en llama.cpp, Ollama, LM Studio, jan y KoboldCpp, e incluye cuantizaciones Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16, variantes con cabeza MTP (multi-token prediction) para decodificación especulativa por borrador y un proyector de visión (`mmproj`) en F16 para entrada de imágenes.

Su relevancia radica en que combina tres características poco habituales en un modelo de 9B cuantizable en consumo: una ventana de contexto declarada de 1.048.576 tokens mediante escalado de RoPE por YaRN activado por defecto, function calling nativo según la especificación Qwen3.5 y una torre de visión heredada de Qwen3.5-9B, todo bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (el fabricante indica post-entrenamiento sobre Qwen3.5-9B); incluye cabeza MTP opcional en las variantes MTP |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) vía YaRN rope-scaling activado por defecto |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16, tanto en versión normal como en versión con MTP; proyector de visión mmproj en F16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp y runtimes compatibles); también mmproj GGUF para visión |

Tamaños de los archivos publicados en el repositorio (96,2 GB en total): Q4_K_M 5,24 GiB / 5,63 GB (recomendado por defecto), Q5_K_M 6,02 GiB / 6,47 GB, Q6_K 6,85 GiB / 7,36 GB, Q8_0 8,87 GiB / 9,53 GB, BF16 16,69 GiB / 17,92 GB; variantes MTP con 5,48 / 6,26 / 7,09 / 9,11 / 17,14 GiB respectivamente; `mmproj-Qwythos-9B-Claude-Mythos-5-1M-F16.gguf` 0,86 GiB / 0,92 GB.

## Arquitectura y entrenamiento

El modelo base Qwythos-9B es un transformer de la familia Qwen3.5-9B sometido a post-entrenamiento de parámetros completos (full-parameter) sobre más de 500 millones de tokens de trazas de alta calidad de Claude Mythos / Claude Fable. Las cadenas de pensamiento de esos datos fueron generadas internamente por Empero mediante su herramienta `rethink`. La model card menciona además que las cuantizaciones publicadas son la revisión "fixed v3".

Una innovación técnica destacable en esta distribución GGUF es la restauración de la cabeza MTP compatible con Qwen3.5 dentro del propio archivo, utilizable en compilaciones recientes de llama.cpp con `--spec-type draft-mtp` para decodificación especulativa con borrador (por ejemplo, `--spec-draft-n-max 6`). Adicionalmente, el modelo incorpora escalado RoPE YaRN por defecto para habilitar el contexto de 1M tokens y soporte nativo de function calling conforme a la especificación de Qwen3.5.

La ruta de visión proviene de la torre de Qwen3.5-9B y se mantuvo congelada durante el SFT, que fue solo de texto; por tanto, el comportamiento visual es idéntico al del modelo base y el `mmproj` es intercambiable con cualquier `mmproj-*.gguf` de la comunidad para Qwen3.5-9B. No se especifican en la información disponible el número de tokens de pre-entrenamiento ni detalles de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento con trazas de cadena de pensamiento entrenadas específicamente para tareas de razonamiento.
- Generación de código y resolución de problemas matemáticos; la model card cita mejoras en gsm8k-strict y gsm8k-flex frente a Qwen3.5-9B.
- Function calling nativo según la especificación Qwen3.5, integrable en flujos con herramientas.
- Capacidad multimodal de imagen a texto: descripción detallada de imágenes, OCR (impreso y manuscrito), lectura de gráficos y tablas, comprensión de UI y documentos y razonamiento espacial básico, según las capacidades documentadas de Qwen3.5-9B.
- Comportamiento "uncensored" declarado en las etiquetas del repositorio.
- Casos de uso declarados en etiquetas para ciberseguridad, biomedicina y flujos agénticos.
- Ventana de contexto de 1M tokens para conversaciones o documentos extensos.
- Compatibilidad con plantilla de chat estándar de Qwen3.5 y API compatible con OpenAI en llama-server (`/v1/chat/completions`, incluyendo forma estándar de vision API).
- Decodificación especulativa mediante MTP en las variantes MTP (requiere build reciente de llama.cpp).

## Casos de uso

- Atención al cliente multi-turno: con 1.048.576 tokens de contexto, el modelo puede mantener historiales extensos y documentos de referencia largos en la misma conversación sin truncar, y responder en inglés de forma conversacional.
- Generación de código asistida por herramientas: el function calling nativo permite conectar el modelo a editores, APIs o pipelines de CI/CD y pedirle que invoque funciones externas en inglés.
- Análisis de documentos e imágenes: usando el `mmproj` F16 junto con un quant de texto, se puede hacer OCR y extracción de datos de tablas y facturas, así como comprensión de capturas de interfaz para automatización de tareas.
- Asistente de razonamiento técnico y matemático: el post-entrenamiento sobre trazas de cadena de pensamiento y las mejoras declaradas en gsm8k permiten usar el modelo para problemas de matemáticas y análisis paso a paso.
- Investigación en ciberseguridad y biomedicina: las etiquetas del repositorio apuntan a estos dominios; se puede desplegar localmente para resúmenes técnicos, análisis de documentación y preguntas de dominio en inglés.
- Flujos agénticos y multi-paso: la combinación de tool calling, contexto de 1M tokens y decodificación especulativa MTP permite orquestar agentes que planifican, llaman herramientas y consolidan resultados.
- Despliegue local en consumo: con Q4_K_M (5,63 GB) se puede ejecutar en una GPU de gama entusiasta o con descarga parcial a RAM usando llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible con números absolutos. La model card únicamente reporta deltas frente al modelo base Qwen3.5-9B:

| Benchmark | Diferencia frente a Qwen3.5-9B |
|---|---|
| MMLU | +34 puntos |
| gsm8k-strict | +30 puntos |
| gsm8k-flex | +19 puntos |

No consta la puntuación absoluta del modelo ni comparativas con otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada según cuantización (solo pesos): aproximadamente 5,6 GB para Q4_K_M, 6,5 GB para Q5_K_M, 7,4 GB para Q6_K, 9,5 GB para Q8_0 y 17,9 GB para BF16. Añadir 0,92 GB si se usa el mmproj F16 para visión y espacio para la caché KV del contexto elegido.
- Con contexto de 1M tokens, la caché KV puede crecer de forma sustancial; en la práctica conviene usar contextos menores (la propuesta de ejemplo de la model card usa `-c 16384`) o cuantización de caché KV.
- GPU recomendadas: no hay recomendaciones explícitas en la información disponible. Por tamaño, las variantes Q4 a Q8 caben en GPUs de consumo con 8-12 GB (por ejemplo RTX 3060 Ti, RTX 4070, RTX 4090) y las BF16 requieren aproximadamente 18-20 GB (RTX 4090 o GPUs de datacenter como A100/H100 si se busca mayor cabida de contexto).
- En consumer GPU: Q4_K_M es viable en GPUs de 8 GB o más.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli`), Ollama, LM Studio, jan y KoboldCpp. La API HTTP de llama-server es compatible con OpenAI y acepta imágenes por URL o base64.
- Latencia y throughput: no disponibles. Las variantes MTP pueden acelerar la generación mediante decodificación especulativa si el runtime lo soporta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwythos-9B-Claude-Mythos-5-1M-GGUF (este) | 8,95B | 1.048.576 tokens (YaRN) | Apache 2.0 | GGUF en Hugging Face | Deltas reportados: +34 MMLU, +30 gsm8k-strict, +19 gsm8k-flex frente al base |
| Qwen3.5-9B (modelo base) | ~9B | no disponible en la información | no disponible en la información | no disponible en la información | Referencia de comparación del autor; la model card solo publica deltas |
| Otros modelos de ~9B multimodal con GGUF | no disponible | no disponible | no disponible | no disponible | No hay datos suficientes en la información para comparar |

Se indica explícitamente que no se dispone de datos de rendimiento absoluto del modelo base ni de terceros comparables en la información proporcionada; por tanto, la comparativa completa queda como no disponible.

## Limitaciones y advertencias

- Sesgos: no disponibles en la información; el entrenamiento sobre trazas de "Claude Mythos / Claude Fable" puede heredar sesgos de esos datos, pero no se documentan análisis.
- Alucinación: el modelo usa razonamiento paso a paso y etiquetas think; no hay evidencia publicada de mitigaciones, por lo que conviene validar salidas en producción.
- Idioma: solo inglés declarado (`en`); el rendimiento en castellano no está documentado.
- Visión congelada: la torre de visión no se ajustó durante el SFT, por lo que sus capacidades visuales son exactamente las de Qwen3.5-9B y no mejoran el razonamiento sobre imágenes.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base (`empero-ai/Qwythos-9B-Claude-Mythos-5-1M`) y de Qwen3.5 si se redistribuye.
- MTP: las variantes MTP requieren compilaciones recientes de llama.cpp con soporte de draft-mtp; si el runtime no lo soporta deben usarse los archivos "fixed v3" normales.
- Contexto 1M: es una ventana declarada por configuración YaRN, pero el consumo real de memoria y la calidad efectiva a 1M tokens no se han validado en la información disponible.
- Cuantización: Q4_K_M es la opción recomendada por defecto; las cuantizaciones más agresivas no están publicadas y las más altas (Q8_0, BF16) requieren más VRAM.
- Repositorio recién creado (0 descargas, 1 like en el momento de la consulta) por un tercero (`Flick01`) a partir del modelo base de Empero; revisar los hashes y la trazabilidad antes de uso productivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Flick01/Qwythos-9B-Claude-Mythos-5-1M-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Empero: https://empero.org
- llama.cpp: https://github.com/ggml-org/llama.cpp
