# jungseob/GLANCE-Qwen2.5-VL-7B

## Resumen
GLANCE-Qwen2.5-VL-7B es un cabezal de borrador (*draft head*) de difusión por bloques diseñado para decodificación especulativa sin pérdida sobre el modelo objetivo Qwen/Qwen2.5-VL-7B-Instruct. Lo desarrolla el grupo de investigación de Jungseob Lee (Universidad de Corea, proyecto GLANCE) y se publica bajo licencia MIT. No es un modelo generativo autónomo: es un componente que acelera la inferencia del modelo objetivo congelado y sin modificar.

El componente tiene 1.230 millones de parámetros en bf16, 5 capas y un tamaño de bloque de 16 tokens. Lee los estados ocultos fusionados de visión y lenguaje de las capas 1, 7, 13, 19 y 25 del modelo objetivo, rellena un bloque completo de tokens borrador en una sola pasada y convierte las marginales por posición en un árbol de candidatos amplio (presupuesto 63, rama k=8) que el objetivo verifica en una única pasada. A temperatura 0 la salida es idéntica token a token a la decodificación voraz del objetivo.

Su relevancia radica en que reduce las pasadas del modelo objetivo por ronda a una sola (frente a tres de ViSpec) manteniendo la exactitud de la decodificación voraz, lo que se traduce en una mayor longitud de aceptación por pasada y, por tanto, en mayor rendimiento efectivo en tareas de visión-lenguaje como OCR y VQA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal de borrador por difusión de bloques (DFlashDraftModel), 5 capas |
| Parametros totales | 1.230 millones (bf16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la hereda del modelo objetivo Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | No disponible (el modelo se distribuye en bf16; cuantizaciones adicionales no especificadas) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El cabezal es un modelo de difusión por bloques de 5 capas que se acopla al modelo objetivo Qwen2.5-VL-7B-Instruct congelado. En cada ronda de decodificación especulativa, el cabezal lee los estados ocultos fusionados de visión y lenguaje del objetivo en las capas 1, 7, 13, 19 y 25, y en una sola pasada rellena un bloque de 16 tokens borrador. Las distribuciones marginales por posición del bloque se transforman en un árbol de candidatos de presupuesto 63 con rama k=8, que el objetivo verifica en una única pasada. Este diseño sigue la estela de DFlash (arXiv:2602.06036), que el artículo cita como base del estilo de borrador.

El entrenamiento se realizó desde cero durante 7 épocas con un tamaño de lote global de 48, usando 26.180 filas de salidas voraces del propio modelo objetivo sobre 8.000 prompts de subtitulado, 8.000 de TextVQA y 10.180 de OCR (DocVQA, ChartQA, InfoVQA), disjuntos de los prompts de evaluación. La innovación clave es el uso de los estados ocultos multimodales del objetivo como entrada del borrador, lo que permite un borrador de una sola pasada por bloque en lugar de varias pasadas autoregresivas, manteniendo la propiedad de decodificación especulativa sin pérdida (verificada con auditoría en fp32 con cero divergencias respecto a la decodificación voraz en ocho prompts por tarea).

## Capacidades
- Generación de texto condicionada a imagen a través del modelo objetivo Qwen2.5-VL-7B-Instruct (el cabezal por sí solo no genera).
- Decodificación especulativa sin pérdida: a temperatura 0 la salida coincide token a token con la decodificación voraz del objetivo.
- Borrador por bloques de 16 tokens con árbol de candidatos de presupuesto 63 y rama k=8.
- Aceleración de tareas de visión-lenguaje: subtitulado de imágenes, VQA (TextVQA, InfoVQA) y OCR (DocVQA, ChartQA).
- Integración con Transformers mediante `trust_remote_code` y con el paquete `glance` para el bucle completo de decodificación especulativa.
- No dispone de tool calling, modo de razonamiento ni capacidades de audio propias; dependen íntegramente del modelo objetivo.

## Casos de uso
- Aceleración de pipelines de OCR documental: el cabezal permite al objetivo Qwen2.5-VL-7B-Instruct procesar documentos (DocVQA, ChartQA, InfoVQA) con una longitud de aceptación de 3,12 a 4,72 tokens por pasada del objetivo, reduciendo el número de pasadas necesarias para generar la respuesta.
- Servicio de VQA en producción: en un despliegue de preguntas y respuestas sobre imágenes, el cabezal mantiene la salida voraz exacta del objetivo mientras reduce las pasadas del modelo grande, lo que baja el coste por consulta en GPUs con presupuesto ajustado.
- Subtitulado automático de imágenes a escala: con una longitud de aceptación de 4,00 tokens por pasada en subtitulado, el sistema puede generar descripciones de imágenes con menor latencia que la decodificación voraz estándar del objetivo.
- Evaluación comparativa de decodificación especulativa: sirve como referencia reproducible (el repositorio de GitHub permite reproducir los resultados del artículo) para investigar métodos de borrador en modelos de visión-lenguaje.
- Integración en servidores de inferencia compatibles con text-generation-inference: los tags del repositorio indican compatibilidad con endpoints, lo que permite desplegar el objetivo con el cabezal en infraestructura estándar de HF.
- Investigación en decodificación especulativa multimodal: el cabezal es un componente reutilizable para estudiar árboles de candidatos, presupuestos y tasas de aceptación en modelos de visión-lenguaje con objetivos congelados.

## Benchmarks y rendimiento
Longitud de aceptación (tokens confirmados por pasada del objetivo) sobre Qwen2.5-VL-7B con decodificación voraz, según la tabla principal del artículo. GLANCE usa el árbol de presupuesto 63.

| Borrador (pasadas de borrador por ronda) | Parametros | Caption | TextVQA | InfoVQA | DocVQA | ChartQA | Sin perdida |
|---|---:|---:|---:|---:|---:|---:|---|
| ViSpec, cabezal publicado (3) | 0,35B | 3,34 | **3,26** | 3,21 | 3,04 | 3,59 | exacto, auditado |
| **GLANCE (1)** | 1,23B | **4,00** | 2,61 | **3,47** | **3,12** | **4,72** | **exacto, auditado** |

GLANCE acepta bloques más largos que el cabezal publicado de ViSpec en cuatro de las cinco tareas con una pasada de borrador por ronda en lugar de tres. La auditoría en fp32 no encuentra divergencias respecto a la decodificación voraz en ocho prompts por tarea. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- El cabezal pesa 1,23B parámetros en bf16 (unos 2,5 GB en disco, según el tamaño del repositorio), por lo que requiere aproximadamente 2,5 GB de VRAM adicionales sobre el modelo objetivo.
- El modelo objetivo Qwen2.5-VL-7B-Instruct necesita aproximadamente 15-16 GB en bf16 para inferencia; el conjunto completo (objetivo + cabezal) ronda los 18 GB en bf16.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para el conjunto completo en bf16; en GPUs de 16 GB sería necesario cuantizar el objetivo.
- Cabe en GPU de consumo (RTX 4090, RTX 3090 de 24 GB) si se ejecuta el objetivo en bf16 junto con el cabezal.
- Opciones de despliegue: Transformers con `trust_remote_code` para cargar el cabezal; el paquete `glance` (instalable desde git) para el bucle de decodificación especulativa; los tags indican compatibilidad con text-generation-inference y endpoints. No se especifican soportes para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles de forma absoluta; el artículo reporta `stats.tau` (longitud de aceptación) y `stats.ms_per_token` en tiempo de ejecución, pero no se publican cifras concretas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (aceptacion media) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| GLANCE-Qwen2.5-VL-7B (este) | 1,23B | Heredado del objetivo | Caption 4,00; TextVQA 2,61; InfoVQA 3,47; DocVQA 3,12; ChartQA 4,72 | MIT | Hugging Face (37 descargas) |
| ViSpec (cabezal publicado) | 0,35B | Heredado del objetivo | Caption 3,34; TextVQA 3,26; InfoVQA 3,21; DocVQA 3,04; ChartQA 3,59 | No disponible | No disponible en la informacion |
| Decodificacion voraz del objetivo (sin borrador) | 7B (objetivo) | Contexto del objetivo | 1 token por pasada | Licencia Qwen2.5-VL | Hugging Face |

GLANCE es más grande que el cabezal de ViSpec (1,23B frente a 0,35B) pero supera su longitud de aceptación en cuatro de cinco tareas con una sola pasada de borrador por ronda. Frente a la decodificación voraz sin borrador, la ganancia es el número de tokens aceptados por pasada del objetivo (entre 2,61 y 4,72 según la tarea).

## Limitaciones y advertencias
- No es un modelo autónomo: requiere el modelo objetivo Qwen/Qwen2.5-VL-7B-Instruct congelado y sin modificar; no puede usarse solo para generar texto.
- La garantía de salida idéntica a la decodificación voraz solo se cumple a temperatura 0; a temperaturas mayores el comportamiento de muestreo no está documentado en la información disponible.
- El rendimiento es inferior al cabezal de ViSpec en TextVQA (2,61 frente a 3,26), por lo que la elección del borrador depende de la tarea.
- El entrenamiento se realizó sobre salidas voraces del objetivo en subtitulado, TextVQA y OCR; el rendimiento fuera de esos dominios no está documentado.
- No se especifican sesgos conocidos ni riesgos de alucinación propios del cabezal; estos heredan del modelo objetivo.
- El uso del modelo objetivo está sujeto a la licencia de Qwen2.5-VL, distinta de la licencia MIT del cabezal.
- La carga requiere `trust_remote_code=True` o la instalación del paquete `glance` desde el repositorio de GitHub, lo que implica ejecutar código de terceros.
- El repositorio tiene 37 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada.

## Enlaces
- Hugging Face: https://huggingface.co/jungseob/GLANCE-Qwen2.5-VL-7B
- Modelo objetivo: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Artículo (arXiv): https://arxiv.org/abs/2609.00355
- Artículo DFlash (arXiv): https://arxiv.org/abs/2602.06036
- Repositorio GitHub: https://github.com/js-lee-AI/GLANCE
- Página del proyecto: https://js-lee-ai.github.io/GLANCE/
- Proyecto DFlash: https://z-lab.ai/projects/dflash/
- Checkpoint relacionado (Qwen3-VL-8B): https://huggingface.co/jungseob/Qwen3-VL-8B-GLANCE-b16
