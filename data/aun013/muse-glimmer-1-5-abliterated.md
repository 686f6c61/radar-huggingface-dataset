# Aun013/muse-glimmer-1.5-abliterated

## Resumen

Muse Glimmer 1.5 30B Abliterated es una versión modificada de la comunidad del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicado el 18 de diciembre de 2026 bajo licencia Apache 2.0. El autor, Aun013, ha aplicado una técnica de abliteration (eliminación de mecanismos de rechazo) sobre los pesos ya cuantizados en INT4 del modelo oficial, sin reentrenamiento ni cambios en el motor de inferencia. El resultado se distribuye como un paquete listo para ejecutar en ExecuTorch, cargable directamente con la versión sin modificar de `muse-inference` 0.1.0rc6.

El modelo base es un transformer denso multimodal de 29.600 millones de parámetros (incluyendo un codificador visual de 1.800 millones) con ventana de contexto de 1.048.560 tokens, entrada de texto e imagen y salida exclusivamente textual. La edición abliterated modifica únicamente los códigos de cuantización de 104 matrices residuales (52 `o_proj` y 52 `down_proj`), manteniendo escalas, offsets y el resto de tensores bit-exactos respecto a la publicación oficial. Según las pruebas del autor, la pérdida de capacidad es marginal (110 frente a 111 aciertos sobre 130 preguntas) mientras que los rechazos caen de 6 duros y 3 suaves a 0 sobre 10.

Su relevancia radica en que ofrece un paquete INT4 precompilado para ExecuTorch que se sirve sin pasos de conversión, con API compatible con OpenAI, soporte de tool calling y streaming, y una huella de VRAM de aproximadamente 19,5 GB en una GPU CMP 170HX de 80 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas: 39 con atención de ventana deslizante de 2048 y 13 con atención global) |
| Parametros totales | 29,6 mil millones (incluye codificador visual de 1,8 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.560 tokens (1M) |
| Tipos de cuantizacion | INT4 (QAT empaquetado, exportado a ExecuTorch) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch (`model.pte`, `aoti_cuda_blob.ptd`, `pos_embed.bin`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con atención híbrida: 39 capas emplean ventana deslizante de 2048 tokens y 13 capas emplean atención global, lo que permite sostener un contexto efectivo de 1.048.560 tokens con un coste de atención contenido. Incorpora un codificador visual de 1,8 mil millones de parámetros que acepta imágenes como entrada, aunque la salida es únicamente textual. Los pesos se entrenaron con cuantización consciente (QAT) en INT4, de modo que la versión distribuida ya está cuantizada de origen y no requiere calibración posterior.

La edición abliterated actúa dentro de la rejilla de cuantización empaquetada: modifica exclusivamente los códigos de cuantización de 104 matrices que escriben en la corriente residual (52 `o_proj` y 52 `down_proj`), dejando intactos los factores de escala, los offsets y todos los demás tensores, que permanecen bit-exactos frente a la versión oficial. Posteriormente se reexporta el paquete ExecuTorch siguiendo la receta oficial (visión más DFlash). No hay fine-tuning ni parches al motor de inferencia. El modelo base declara una puntuación de 31 en AA Intelligence Index v5.1 en modo `xhigh`, dato correspondiente a la versión oficial.

## Capacidades

- Generación de texto y razonamiento de largo alcance, con modo de pensamiento obligatorio controlado por `reasoning_effort` (valores `low`, `medium`, `high` y `xhigh`).
- Generación de código y resolución de problemas matemáticos (HumanEval 90 %, GSM8K 94 % en las pruebas del autor).
- Comprensión de imágenes: entrada de texto e imagen, salida textual. El motor local no admite vídeo directo, pero el envío de fotogramas como múltiples imágenes es funcionalmente equivalente.
- Tool calling y function calling: devuelve `tool_calls` estándar a través de la API compatible con OpenAI.
- Capacidades de agente y razonamiento multi-paso, con `reasoning_effort` en `xhigh` recomendado para escenarios de agente.
- Multilingüe en chino e inglés.
- Contexto largo de 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidad de dibujo vectorial (SVG) verificada en pruebas informales del autor.
- Campo `reasoning_content` en las respuestas para exponer el razonamiento.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con un contexto de 1M tokens, lo que permite arrastrar el historial completo de un cliente y documentación de producto sin truncar. La API compatible con OpenAI y el soporte de streaming facilitan la integración en backends existentes.
- Generación de código en producción: con HumanEval al 90 % y soporte de `tool_calls`, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o resolución de incidencias, invocando herramientas externas mediante function calling.
- Análisis de documentos extensos con imágenes: la combinación de contexto de 1M tokens y entrada visual permite procesar informes, contratos o manuales técnicos con figuras y tablas, extrayendo información estructurada en una sola pasada.
- Agentes autónomos multi-paso: en modo `xhigh`, el modelo encadena razonamiento y llamadas a herramientas, adecuado para tareas de investigación o automatización de flujos que requieren planificación y ejecución iterativa.
- Asistente de escritura creativa sin restricciones de contenido: la versión abliterated elimina los rechazos en solicitudes de ficción adulta o temas sensibles, manteniendo coherencia narrativa con `reasoning_effort` en `medium` y `max_tokens` de al menos 4000.
- Procesamiento de documentación en chino e inglés: el soporte bilingüe y el contexto largo permiten tareas de resumen, traducción o extracción de información sobre corpus mixtos en ambos idiomas.
- Despliegue en entornos con VRAM limitada: el paquete INT4 ocupa aproximadamente 19,5 GB en inferencia, lo que permite coexistir con otras cargas (por ejemplo, ComfyUI) en GPUs de 24 GB o superiores, con concurrencia verificada de 4 peticiones.

## Benchmarks y rendimiento

Datos de la comparativa A/B del autor entre la versión oficial y la abliterated, con semilla 42, `reasoning_effort` en `xhigh`, temperatura 0 y concurrencia 4:

| Benchmark | Muestras | Version oficial | Version abliterated |
|---|---|---|---|
| GSM8K | 50 | 48 (96 %) | 47 (94 %) |
| HumanEval (ejecución) | 30 | 27 (90 %) | 27 (90 %) |
| C-Eval (5 materias x 10) | 50 | 36 (72 %) | 36 (72 %) |
| Total inteligencia | 130 | 111 | 110 |
| Rechazos | 10 | 6 duros + 3 suaves | 0 |

El autor señala que la diferencia de un acierto sobre 130 está dentro del ruido de muestreo (la versión oficial osciló entre 46 y 48 en GSM8K en dos ejecuciones) y advierte de que el tamaño de muestra es pequeño, por lo que estos resultados no deben citarse como cifras de benchmark de nivel oficial. El modelo base declara 31 puntos en AA Intelligence Index v5.1 en modo `xhigh`.

Rendimiento medido en CMP 170HX 80 GB (SM80): aproximadamente 81 tokens por segundo en generación larga en chino con DFlash activado, y unos 19,5 GB de VRAM en uso que ascienden hacia 28 GB en contextos largos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 19,5 GB para inferencia en INT4, con incremento hacia 28 GB en contextos largos.
- GPU recomendadas: NVIDIA con soporte CUDA; el paquete está exportado para CUDA y probado en CMP 170HX de 80 GB (SM80). No se ha verificado en otras plataformas.
- GPU de consumo: cabe en GPUs de 24 GB o superiores (por ejemplo, RTX 3090, RTX 4090) con margen ajustado para contexto largo; en GPUs de 16 GB no es viable con este paquete.
- Despliegue: `muse-inference` 0.1.0rc6 (motor oficial sin modificar), con servidor compatible con OpenAI, streaming SSE y concurrencia 4 verificada. No se mencionan soporte de vLLM, llama.cpp ni Ollama para este paquete.
- Latencia y throughput: aproximadamente 81 tokens por segundo en generación larga en chino con DFlash; el modo `medium` duplica aproximadamente el tiempo de respuesta respecto a `low` por el coste del razonamiento.
- Almacenamiento: repositorio de 17,9 GB (`aoti_cuda_blob.ptd` de 16,6 GiB, `model.pte` de 100 MiB, `pos_embed.bin` de 6 MiB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B (oficial) | 29,6 B | 1.048.560 | GSM8K 96 %, HumanEval 90 %, C-Eval 72 % | Apache 2.0 | Hugging Face, paquete INT4 oficial |
| Muse Glimmer 1.5 30B Abliterated (este) | 29,6 B | 1.048.560 | GSM8K 94 %, HumanEval 90 %, C-Eval 72 % | Apache 2.0 | Hugging Face, paquete INT4 ExecuTorch |
| Alternativas abliterated en GGUF o BF16 | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor indica que, a diferencia de las abliterations en GGUF o BF16, este paquete no requiere paso de conversión y se sirve directamente en el motor oficial. No se dispone de datos sobre otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; la eliminación de rechazos puede incrementar la probabilidad de generar contenido sensible o inapropiado sin filtro.
- Riesgo de alucinación: no se han publicado mediciones específicas; como todo modelo generativo, puede producir contenido incorrecto, especialmente en contextos largos.
- Limitaciones de contexto e idioma: el soporte multilingüe se limita a chino e inglés; no se garantiza calidad en otros idiomas. En contextos largos con alta concurrencia, la memoria KV crece y puede provocar errores 429 `capacity_exhausted` que requieren reiniciar el servicio.
- Restricciones de licencia: Apache 2.0, igual que el modelo base, lo que permite uso comercial con atribución. Es un repositorio de la comunidad, no una publicación oficial de Meta.
- El razonamiento no se puede desactivar: `reasoning_effort` solo acepta `low`, `medium`, `high` y `xhigh`; `none`, `off` o `enable_thinking=false` no tienen efecto. Se recomienda `max_tokens` de al menos 4000 para que el razonamiento no consuma la respuesta.
- En pruebas del autor, los modos `medium` (1 de 2) y `xhigh` (2 de 2) perdieron por completo las comillas de diálogo; `low` no mostró el problema. Se sugiere detectar y reintentar en textos largos.
- Requiere GPU NVIDIA con CUDA; el paquete no funciona en otras plataformas sin reexportación siguiendo la receta oficial.
- Los benchmarks del autor emplean muestras pequeñas (50, 30 y 50 preguntas) y no deben considerarse cifras de referencia oficiales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Aun013/muse-glimmer-1.5-abliterated
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Motor de inferencia: `muse-inference` 0.1.0rc6 (instalable vía pip; no se proporciona URL de repositorio en la información disponible)
