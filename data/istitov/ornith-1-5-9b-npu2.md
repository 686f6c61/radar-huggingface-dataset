# istitov/Ornith-1.5-9B-NPU2

## Resumen

Ornith-1.5-9B-NPU2 es una conversión no oficial, realizada por el usuario istitov, del modelo denso Ornith-1.5-9B de ornith-ai al formato Q4NX de FastFlowLM para su ejecución en las NPU AMD XDNA 2 presentes en los procesadores Ryzen AI 300 y posteriores. No se trata de un modelo nuevo ni de un fine-tune: el repositorio únicamente recuantiza y reempaqueta los pesos originales para que encajen en los kernels precompilados que FastFlowLM distribuye para la arquitectura Qwen3.5-9B, cuyo layout de tensores coincide con el del modelo base.

El modelo subyacente es un transformer denso de 9.000 millones de parámetros con capacidad multimodal de entrada (texto e imagen), construido sobre la arquitectura Qwen3.5 y descrito por ornith-ai como el resultado de preentrenamiento continuado, mid-training y post-entrenamiento sobre Qwen3.5 y Gemma 4. La familia está orientada a tareas de código y flujos agénticos. Su relevancia práctica estriba en que permite ejecutar localmente, sobre el silicio NPU de un portátil, un modelo de 9B que de otro modo requeriría una GPU dedicada, con un consumo de memoria de aproximadamente 7,6 GB y una velocidad de decodificación de unos 9,5 tokens por segundo.

La conversión es de tipo comunitario y no está afiliada a ornith-ai, Qwen, AMD ni al proyecto FastFlowLM. No es un archivo GGUF y no carga en Transformers, llama.cpp ni Ollama; su único runtime es FastFlowLM 1.0.15 o superior sobre Linux con una NPU XDNA 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, arquitectura Qwen3.5-9B (layout de tensores compatible con los kernels stock de FastFlowLM) |
| Parametros totales | 9B (aproximadamente 9.000 millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens probados; no se probaron contextos mayores (por defecto en el registro, 32.768) |
| Tipos de cuantizacion | Q4NX (formato propietario de FastFlowLM) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | Q4NX (no GGUF, no safetensors; no cargable en Transformers, llama.cpp ni Ollama) |
| Runtime | FastFlowLM 1.0.15 o superior, Linux, NPU AMD XDNA 2 |
| Tamano de descarga | 8,2 GB |
| Memoria en ejecucion | Aproximadamente 7,6 GB |
| Modalidad | Entrada texto e imagen; salida texto (pipeline image-text-to-text) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B es un transformer denso de 9B parámetros con la arquitectura Qwen3.5-9B, según indica el autor de la conversión, que señala que el layout de tensores coincide con el del modelo stock Qwen3.5-9B de FastFlowLM. Según ornith-ai, la familia Ornith se desarrolló sobre Qwen3.5 y Gemma 4 mediante preentrenamiento continuado, mid-training y post-entrenamiento, y Ornith-1.5 extiende el bucle de auto-mejora del modelo anterior. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso concreto de RLHF o DPO.

La conversión de istitov no entrena nada: recuantiza los pesos a Q4NX y los reempaqueta para que se ejecuten contra los kernels precompilados de la familia Qwen3.5-9B de FastFlowLM. Se eliminó el bloque MTP (multi-token prediction) del modelo fuente, ya que los kernels de FastFlowLM para esta familia no lo utilizan. La plantilla de chat empleada es la propia de FastFlowLM para la familia, copiada sin cambios, y difiere de la del GGUF de ornith-ai en el tratamiento del razonamiento de turnos anteriores: la de ornith-ai lo conserva en el historial de conversación y la de FastFlowLM lo omite. El registro de FastFlowLM marca el modelo como modelo con razonamiento (thinking) desactivable.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 8.192 tokens probados.
- Entrada de imágenes junto con texto (pipeline image-text-to-text).
- Razonamiento explícito desactivable: el registro de FastFlowLM lo marca como modelo con etiquetas think y permite desactivar el bloque de razonamiento; en las pruebas con los ajustes por defecto las respuestas llegaron sin bloque de razonamiento.
- Orientación a código y trabajo agéntico, según la descripción de ornith-ai de la familia Ornith.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: la familia está orientada a trabajo agéntico según ornith-ai, pero no se detallan mecanismos concretos en la información disponible.

## Casos de uso

- Asistencia de código en local sobre portátil: el modelo puede emplearse como asistente de programación dentro del propio equipo, sin GPU dedicada ni conexión a la nube, aprovechando la NPU XDNA 2 y los aproximadamente 7,6 GB de memoria; encaja en flujos de trabajo donde la confidencialidad del código impide enviarlo a servicios externos.
- Automatización agéntica de tareas de desarrollo: dado el enfoque de la familia en trabajo agéntico y su resultado reportado en SWE-bench Verified, puede integrarse en bucles de resolución de incidencias sobre repositorios, con la salvedad de que la conversión no ha sido evaluada en ese escenario.
- Procesamiento de documentación con imágenes: al aceptar entrada de texto e imagen, sirve para extraer y resumir información de capturas, diagramas o documentación escaneada en un portátil Ryzen AI.
- Servicio de inferencia local mediante `flm serve`: FastFlowLM puede exponer el modelo como endpoint local (con el nombre `ornith-1.5-9b-npu2:local`), lo que permite conectarlo a herramientas internas de chat o a pipelines de automatización que consuman una API compatible.
- Prototipado y evaluación de fine-tunes en NPU: el repositorio demuestra el procedimiento para llevar un fine-tune de la familia Qwen3.5 a la NPU mediante conversión a Q4NX y registro contra los kernels stock, útil para equipos que quieran validar sus propios modelos en hardware Ryzen AI.
- Asistente conversacional de escritorio con contexto moderado: con 8.192 tokens de contexto probados y decodificación de 9,5 tokens por segundo, es viable para diálogos multi-turno y resúmenes de documentos de extensión media en una aplicación de escritorio.

## Benchmarks y rendimiento

Los únicos datos disponibles son los reportados por ornith-ai para el modelo base antes de la conversión, medidos en contextos largos y con sus propios ajustes de muestreo. No se han publicado resultados de benchmarks del modelo convertido en la información disponible.

| Benchmark | Ornith-1.5-9B | Qwen3.5-9B |
|---|---|---|
| SWE-bench Verified | 70,6 | 53,2 |

Rendimiento de la conversión en NPU (Ryzen AI 9 HX 370, FastFlowLM 1.0.15):

| Metrica | Valor |
|---|---|
| Decodificacion | 9,5–9,6 tokens/s en respuestas de 60 tokens o mas; 7,4 tokens/s en una respuesta de seis tokens |
| Prefill | Aproximadamente 420 tokens/s en un prompt de 2.358 tokens |
| Tiempo hasta el primer token | Aproximadamente 1 s en prompts de unos 30 tokens |
| Carga del modelo | 2–3 s desde SSD interno |

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria: procesadores Ryzen AI 300 y posteriores. El modelo no funciona en GPU ni CPU convencionales.
- Memoria: aproximadamente 7,6 GB de huella en ejecución; descarga de 8,2 GB.
- No cabe en GPU de consumo porque no se ejecuta en GPU: el runtime es exclusivamente FastFlowLM sobre NPU.
- Sistema operativo: Linux; Windows no fue probado según el autor de la conversión.
- Runtime: FastFlowLM 1.0.15 o superior. Alternativa para versiones anteriores o instalaciones registradas: la herramienta comunitaria `flm-add` 0.2.0 (no probada de extremo a extremo para este repositorio).
- Despliegue: `flm run` para ejecución directa y `flm serve` para exponerlo como servicio local. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los indicados en la sección de benchmarks (9,5 tokens/s de decodificación, 420 tokens/s de prefill en el hardware de referencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-NPU2 (esta conversion) | 9B denso | 8.192 probados (32.768 por defecto en registro) | SWE-bench Verified 70,6 (reportado por ornith-ai para el base) | MIT | Hugging Face; solo NPU XDNA 2 con FastFlowLM en Linux |
| Ornith-1.5-9B (original de ornith-ai) | 9B denso | No disponible en la informacion proporcionada | SWE-bench Verified 70,6 | MIT | Hugging Face; formatos originales del autor |
| Qwen3.5-9B (stock de FastFlowLM) | 9B denso | Hasta 32.768 por defecto en el registro de FastFlowLM | SWE-bench Verified 53,2 | No disponible en la informacion proporcionada | Incluido en el catalogo de FastFlowLM para NPU |

La comparación con modelos de otras familias y mismo tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por ornith-ai, Qwen, AMD ni FastFlowLM; la calidad de la cuantización Q4NX no ha sido evaluada de forma independiente.
- Compatibilidad restringida: solo funciona en NPU AMD XDNA 2 (Ryzen AI 300 o posterior) con FastFlowLM 1.0.15 o superior en Linux; no carga en Transformers, llama.cpp, Ollama ni vLLM.
- Contexto limitado en la práctica: las pruebas se hicieron con 8.192 tokens y no se verificaron contextos mayores, aunque el registro indique 32.768 por defecto.
- Razonamiento no examinado: las pruebas usaron los ajustes por defecto, con respuestas sin bloque de razonamiento; el comportamiento del modo thinking no fue analizado.
- Plantilla de chat distinta de la del modelo original: la de FastFlowLM omite el razonamiento de turnos anteriores del historial, lo que puede alterar el comportamiento en conversaciones largas respecto al modelo de ornith-ai.
- Bloque MTP eliminado: la conversión no incluye la predicción multi-token del modelo fuente.
- Riesgo de alucinación y sesgos: no se dispone de información específica en la documentación proporcionada; aplican los riesgos habituales de un modelo de 9B cuantizado a 4 bits.
- Idiomas soportados no documentados: no se puede confirmar el rendimiento en castellano ni en otros idiomas distintos del inglés.
- Instalación mediante `flm-add` con fricción: requiere exportar variables de entorno y enlazar manualmente los kernels stock, ya que de lo contrario los modelos propios de FastFlowLM dejan de cargar; esta ruta no fue probada de extremo a extremo.
- La lista de modelos copiada por `flm-add` no se actualiza cuando FastFlowLM cambia (la model card se interrumpe en este punto).
- Licencia MIT: permite uso comercial, pero al ser una conversión comunitaria conviene verificar la licencia y condiciones del modelo base en su repositorio original.

## Enlaces

- Repositorio de la conversión: https://huggingface.co/istitov/Ornith-1.5-9B-NPU2
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Proyecto FastFlowLM: https://github.com/ROCm/FastFlowLM
- Herramienta comunitaria flm-add: https://pypi.org/project/flm-add/
