# charlesapetersen/archive-suite-seg-qwen3.5-2b-8bit

## Resumen

El modelo `archive-suite-seg-qwen3.5-2b-8bit` es un ajuste fino especializado del modelo base Qwen3.5 2B de Alibaba, desarrollado por el usuario charlesapetersen para la segmentación de documentos en colecciones de archivo digitalizadas. Su función concreta es recibir una ventana de siete páginas fotografiadas junto con su texto OCR y determinar, para cada frontera entre páginas consecutivas, si comienza un documento nuevo. La respuesta se devuelve en formato JSON con una decisión y un nivel de confianza por cada hueco analizado.

El modelo se distribuye en formato MLX cuantizado a 8 bits, pensado para ejecutarse localmente en ordenadores Apple Silicon. Con 2.213.241.664 parámetros y un peso aproximado de 2,5 GB en disco, está diseñado para integrarse en la aplicación Archive Processor de la suite Archive Suite, que lo sirve mediante `mlx-vlm` y lo descarga automáticamente en la primera petición.

La relevancia de este modelo radica en su carácter de herramienta de nicho: demuestra un caso de uso práctico de ajuste fino con LoRA sobre un modelo multimodal pequeño para automatizar una tarea concreta de procesamiento documental, con métricas de rendimiento publicadas por el autor y una licencia permisiva Apache 2.0. No obstante, su rendimiento está claramente condicionado por el dominio de entrenamiento (fondos documentales estadounidenses del siglo XX de un único propietario).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5 2B |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX, aproximadamente 9,6 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5 2B, un transformer multimodal de tipo image-text-to-text. Sobre esta base se aplicó un ajuste fino con LoRA de rango 16 durante una época, que posteriormente se fusionó en los pesos del modelo. El conjunto de entrenamiento estuvo compuesto por 5.885 ventanas de páginas procedentes de fotografías de archivo de un único propietario. Solo se utilizaron ventanas en las que todas las fronteras tenían la misma etiqueta según dos fuentes: un modelo profesor de mayor tamaño (Qwen3.5 27B) y las etiquetas de carpetas del propio propietario. El objetivo de entrenamiento fue la respuesta del modelo profesor. En el 29% de las ventanas se omitió el texto de las páginas.

Tras el ajuste fino, el modelo se convirtió a 8 bits con mlx-vlm 0.7.4, resultando en aproximadamente 9,6 bits por peso y un tamaño de 2,5 GB. Los pesos no incluyen imágenes ni texto de las páginas originales. La tarea concreta es la segmentación documental: dada una ventana de siete páginas con su texto OCR, el modelo emite un JSON con una decisión y una confianza por cada frontera entre páginas.

## Capacidades

- Segmentación de documentos de archivo: determina si comienza un documento nuevo en cada frontera entre páginas consecutivas de una ventana de siete páginas.
- Procesamiento multimodal de entrada: acepta imágenes de páginas fotografiadas junto con su texto OCR.
- Salida estructurada en JSON con decisión y confianza por cada hueco analizado.
- Integración con `mlx-vlm` para servir el modelo mediante `mlx_vlm.server`.
- Ejecución local en Apple Silicon mediante la librería MLX.
- Capacidad conversacional y de image-text-to-text heredada del modelo base Qwen3.5 2B.
- No se documentan capacidades de tool calling, agentes, matemáticas o razonamiento multi-paso en la información disponible.

## Casos de uso

- Digitalización de fondos documentales: el modelo se integra en la aplicación Archive Processor para segmentar automáticamente colecciones de páginas fotografiadas en documentos lógicos, reduciendo el trabajo manual de revisión de fronteras.
- Procesamiento local en Mac: al ejecutarse con MLX en Apple Silicon, permite segmentar archivos sin enviar imágenes ni texto a servicios en la nube, lo que resulta adecuado para material con restricciones de privacidad.
- Preprocesado de pipelines de OCR: tras extraer el texto de las páginas, el modelo decide dónde empieza cada documento, alimentando etapas posteriores de indexación o catalogación.
- Asistencia a archiveros y bibliotecarios: la salida JSON con confianzas permite priorizar qué fronteras revisar manualmente, aunque el propio autor advierte que las confianzas no ayudan a localizar errores.
- Prototipado de flujos de segmentación documental: sirve como referencia para equipos que quieran construir soluciones similares con modelos pequeños ajustados por LoRA.
- Investigación sobre ajuste fino multimodal: el modelo documenta un caso completo de destilación desde un modelo profesor mayor (Qwen3.5 27B) a uno pequeño, con métricas publicadas.

## Benchmarks y rendimiento

El autor publica métricas de segmentación propias, no benchmarks estándar (MMLU, HumanEval, GSM8K). La métrica es el porcentaje de páginas que acaban en un documento con exactamente las páginas correctas, sin revisión humana.

| Conjunto de prueba | Páginas | Este modelo | Gemini 3.8 Flash |
|---|---:|---:|---:|
| Cajas de desarrollo (Dean, Deaver, Herrnstein), build 8 bits en M3 Pro | 551 | 90,3% | 90,7% |
| Cajas de test bloqueadas (Stanton, RG 165), precisión completa, evaluado una vez | 363 | 78,8% | 88,8% |

Además, el autor indica que en un M3 Pro de 18 GB el modelo tarda unos 18 segundos por ventana de siete páginas (aproximadamente 6 segundos por página) y alcanza un pico de 4,4 GB de memoria. No se ha medido en un Mac de 8 GB. Las confianzas no ayudan a localizar errores: para alcanzar el 98% de páginas correctas tras revisión, una persona debe revisar unos 80 huecos por cada 100 páginas.

## Requisitos de hardware

- VRAM/memoria estimada: pico de 4,4 GB en un Apple M3 Pro de 18 GB según el autor.
- GPU recomendadas: Apple Silicon (M3 Pro medido); no se documentan GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 8 GB de memoria unificada, aunque el autor no ha medido el rendimiento en un Mac de 8 GB.
- Opciones de despliegue: `mlx-vlm` (`mlx_vlm.server --port 8080`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 18 segundos por ventana de siete páginas (unos 6 segundos por página) en un M3 Pro.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en segmentación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| archive-suite-seg-qwen3.5-2b-8bit | 2,21 B | no disponible | 90,3% (desarrollo), 78,8% (test bloqueado) | Apache 2.0 | Hugging Face, formato MLX |
| Qwen3.5 2B (base) | 2 B | no disponible | no disponible (no especializado en segmentación) | Apache 2.0 | Hugging Face |
| Gemini 3.8 Flash | no disponible | no disponible | 90,7% (desarrollo), 88,8% (test bloqueado) | propietaria | API en la nube |

La comparación con Gemini 3.8 Flash procede de las propias mediciones del autor. No se dispone de datos de otros modelos especializados en segmentación documental en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado con colecciones de un único propietario, mayoritariamente documentos gubernamentales y políticos estadounidenses del siglo XX. En fondos que no ha visto, el autor estima que está unos diez puntos por detrás de los mejores modelos en la nube.
- Riesgo de error en fronteras: en el test bloqueado solo el 78,8% de las páginas acaban en el documento correcto, por lo que requiere revisión humana.
- Las confianzas no son fiables para localizar errores; el autor recomienda revisar todas las fronteras propuestas.
- El modelo solo se ha evaluado en Apple Silicon con MLX; no hay datos de rendimiento en otras plataformas.
- Idiomas soportados no documentados; el entrenamiento se centró en material en inglés estadounidense.
- Longitud de contexto no documentada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento fuera de su dominio de entrenamiento.
- No se documentan resultados en benchmarks estándar de razonamiento, código o matemáticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/charlesapetersen/archive-suite-seg-qwen3.5-2b-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Resultados completos de segmentación (referenciados por el autor): `ArchiveProcessor/segbench-results/seg-students.md` y `options.json` en el repositorio Archive Suite
- Librería de despliegue: `mlx-vlm` (pip install mlx-vlm)
