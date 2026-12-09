# donedynamics/Qwen3.8-27B-heretic-VL-MLX-4bit

## Resumen

Qwen3.8-27B-heretic-VL-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX de un modelo multimodal de 27.781 millones de parámetros, derivado a su vez de Qwen/Qwen3.8-27B mediante un proceso de "abliteración" (eliminación quirúrgica del comportamiento de rechazo). El autor de esta conversión es el usuario donedynamics, mientras que el modelo base heretic proviene de trohrbaugh. El resultado es un modelo image-text-to-text que conserva el torre de visión intacto y está optimizado para ejecutarse en Apple Silicon mediante la librería mlx-vlm.

El modelo resuelve el problema de desplegar un modelo multimodal de gran tamaño en hardware de consumo Apple, manteniendo tanto el codificador visual como la cabeza de predicción multi-token (MTP) de Qwen. Con 15,0 GB en 3 shards y un pico de memoria de 19,2 GB, es viable en equipos con memoria unificada abundante. La relevancia actual radica en que combina tres tendencias: cuantización agresiva con preservación de capacidades, decodificación especulativa integrada y eliminación de alineación de seguridad para casos de uso que requieren respuestas sin filtros.

La arquitectura subyacente es un transformer Qwen3.5 con torre de visión y cabeza MTP; el contexto soportado alcanza al menos 128K tokens según las pruebas de rendimiento publicadas. La licencia Apache 2.0 permite uso comercial, aunque la naturaleza "abliterated" exige evaluación propia antes de exponerlo a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 multimodal (torre de visión + tower de lenguaje + cabeza MTP) |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | al menos 128K tokens (probado hasta 128K) |
| Tipos de cuantizacion | 4-bit (4,695 bits/peso); existen variantes 6-bit, 8-bit y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 3 shards, 15,0 GB; incluye `model-mtp.safetensors` separado |
| Libreria | mlx-vlm |
| Tamano del repo | 16,4 GB |
| Tensores | 2180 (333 pertenecen a `vision_tower`) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.5 con dos componentes principales: una torre de visión (333 tensores de los 2180 totales) y una torre de lenguaje. Adicionalmente incorpora una cabeza de predicción multi-token (MTP) compuesta por una capa densa de 15 tensores, tomada del repositorio fuente heretic. Esta cabeza actúa como modelo borrador para decodificación especulativa: propone varios tokens por adelantado y el modelo completo los verifica en un solo forward pass, de modo que los borradores aceptados cuestan un paso en lugar de varios.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. Lo que sí se documenta es el proceso de abliteración aplicado por trohrbaugh sobre Qwen/Qwen3.8-27B, que elimina el comportamiento de rechazo sin añadir alineación nueva. Esta conversión MLX no modifica el comportamiento del modelo: solo cambia formato y precisión, y conserva la cabeza MTP tal como fue liberada. La plantilla de chat soporta los parámetros `enable_thinking` y `reasoning_effort`, con el modo de razonamiento activado por defecto.

## Capacidades

- Generación de texto y razonamiento multi-turno con modo "thinking" activable y ajuste de esfuerzo de razonamiento.
- Comprensión de imágenes: lectura de formas, colores, posiciones y texto en imágenes (verificado por el autor con una imagen de prueba que contenía tres figuras geométricas, una leyenda y un código alfanumérico).
- Respuestas sin rechazo: al estar abliterado, responde a prompts que un modelo alineado declinaría.
- Predicción multi-token con decodificación especulativa, que acelera la generación entre 2,28x y 6,24x según el caso.
- Soporte de contexto largo, probado hasta 128K tokens.
- Integración con API compatible con OpenAI mediante oMLX.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Análisis de documentos escaneados con OCR y extracción de campos: el modelo lee texto dentro de imágenes de forma fiable (verificado con códigos alfanuméricos) y combina esa lectura con razonamiento sobre el contenido, útil para digitalizar facturas, formularios o tickets en local.
- Asistente de accesibilidad visual en Mac: descripción de imágenes, lectura de gráficos o interpretación de capturas de pantalla directamente en el dispositivo, sin enviar datos a la nube, gracias a los 19,2 GB de pico de memoria que caben en un Mac Studio o MacBook Pro de gama alta.
- Generación y edición de código con contexto largo: con 128K tokens de ventana y MTP activado (hasta 238,7 tok/s en tareas de copia-edición), es adecuado para refactorizaciones sobre repositorios extensos en un flujo de trabajo local.
- Investigación sobre alineación y seguridad: al ser un modelo abliterado, sirve para estudiar qué comportamientos se eliminan con la abliteración y cómo afecta al rendimiento en tareas neutras, comparándolo con el Qwen3.8-27B original.
- Procesamiento por lotes de imágenes con texto en un pipeline local: la velocidad de prefill (303-331 tok/s) y la generación acelerada por MTP permiten clasificar o describir lotes de imágenes en una sola máquina Apple.
- Prototipado de agentes multimodales sin conexión: la API compatible con OpenAI de oMLX permite montar un servidor local que recibe imágenes y texto, útil para demos y pruebas de concepto en entornos sin acceso a internet.
- Transcripción y razonamiento sobre capturas de interfaces: dado que el modelo lee texto en pantalla con precisión, puede emplearse para auditar interfaces, extraer datos de dashboards o generar documentación a partir de capturas.

## Benchmarks y rendimiento

El autor publica pruebas de velocidad y aceptación de borradores MTP, pero no resultados de benchmarks académicos (MMLU, HumanEval, GSM8K). Se presentan los datos de rendimiento disponibles:

| Prompt | Thinking | MTP off | MTP on | Aceleracion | Aceptacion de borradores |
|---|---|---|---|---|---|
| 4K | off | 37,8 tok/s | 132,8 tok/s | 3,52x | 89% |
| 4K | default | 36,6 tok/s | 111,6 tok/s | 3,05x | 83% |
| 32K | off | 33,9 tok/s | 107,9 tok/s | 3,18x | 89% |
| 32K | default | 34,0 tok/s | 77,5 tok/s | 2,28x | 76% |
| 128K | off | 25,3 tok/s | 71,8 tok/s | 2,84x | 90% |
| 128K | default | 25,4 tok/s | 63,3 tok/s | 2,49x | 81% |
| copy edit | off | 38,3 tok/s | 238,7 tok/s | 6,24x | 100% |

Medido en un Mac Studio M3 Ultra con 512 GB de memoria unificada, macOS 26.5.2, mlx-vlm 0.6.13, con un prompt multimodal de 470 tokens. El procesamiento de prompt se mantuvo en 303-331 tok/s en todas las variantes. Comparativa entre cuantizaciones del mismo autor:

| Build | Tamano | Bits/peso | Generacion | Pico de memoria |
|---|---|---|---|---|
| 4-bit | 15,0 GB | 4,695 | 38,9 tok/s | 19,2 GB |
| 6-bit | 21,3 GB | 6,661 | 29,2 tok/s | 27,0 GB |
| 8-bit | 27,5 GB | 8,627 | 23,1 tok/s | 34,7 GB |
| bf16 | 51,0 GB | 16 | 13,2 tok/s | 55,8 GB |

No se han publicado resultados de benchmarks académicos en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 19,2 GB de pico para la variante 4-bit (unos 4-6 GB por encima del hermano solo-texto, debido a la torre de visión y las activaciones de parches de imagen).
- Hardware de referencia: Mac Studio M3 Ultra con 512 GB de memoria unificada; cualquier Apple Silicon con al menos 24 GB de memoria unificada podría ejecutar la variante 4-bit, aunque el rendimiento variará.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato MLX está pensado para Apple Silicon; no se documenta soporte en CUDA.
- Opciones de despliegue: `mlx-vlm` (obligatorio para conservar visión), oMLX (`omlx serve`) con API compatible con OpenAI, y `mlx-lm` 0.32.0 o superior solo para el tower de texto (descarta la visión).
- Latencia y throughput: 38,9 tok/s sin MTP y hasta 132,8 tok/s con MTP en prompts de 4K; 25,3 tok/s sin MTP y 71,8 tok/s con MTP en 128K; prefill de 303-331 tok/s.
- Advertencia de versión: `mlx-lm` 0.31.x o inferior interpreta la cabeza MTP como un checkpoint sin convertir, desplaza los pesos de normalización y genera basura; es necesario actualizar antes de cargar el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-VL-MLX-4bit | 27,78B | 128K+ | Si | Apache 2.0 | MLX 4-bit | Abliterado, MTP, Apple Silicon |
| Qwen3.8-27B-heretic-MLX-4bit (hermano texto) | 27,78B | 128K+ | No | Apache 2.0 | MLX 4-bit | Sin torre de visión, 4-6 GB menos de pico |
| Qwen/Qwen3.8-27B (original) | 27,78B | no disponible | Si | Apache 2.0 | safetensors | Alineado, con rechazos de seguridad |
| Variantes 6-bit / 8-bit / bf16 del mismo autor | 27,78B | 128K+ | Si | Apache 2.0 | MLX | Mas precision, menos velocidad y mas memoria |

No se dispone de datos de benchmarks académicos para comparar el rendimiento en tareas de razonamiento o código con modelos de la misma categoría.

## Limitaciones y advertencias

- Modelo abliterado: responde a prompts que un modelo alineado rechazaría; no incorpora filtros de seguridad. Es responsabilidad del desplegador aplicar su propio filtrado si el caso de uso lo requiere.
- Riesgo de alucinación: no se documenta una evaluación específica; como todo modelo generativo, puede producir información falsa, especialmente en tareas de razonamiento largo.
- Divergencia con MTP: la decodificación especulativa no produce salidas idénticas al modo sin MTP. En la prueba del autor, dos respuestas greedy coincidieron solo en los primeros 584 de 1566 caracteres; esto puede afectar a la reproducibilidad.
- Contexto e idiomas: se desconoce la lista exacta de idiomas soportados; las pruebas están en inglés. El contexto probado llega a 128K, pero no se documenta el máximo oficial.
- Dependencia de versión: usar `mlx-lm` 0.31.x o inferior con este checkpoint produce salidas corruptas; es imprescindible `mlx-lm` 0.32.0+ o `mlx-vlm`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base heretic puede arrastrar obligaciones de atribución; conviene revisar la licencia del repositorio fuente.
- Solo Apple Silicon: el formato MLX no es portable a CUDA ni a CPU x86 sin conversión adicional.
- Modo thinking activado por defecto: consume tokens antes de la respuesta; con presupuestos pequeños de `max_tokens` puede devolver solo razonamiento.
- Datos de rendimiento limitados: las cifras provienen de una sola máquina, una sola ejecución y un solo prompt; son orientativas, no un benchmark riguroso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-4bit
- Modelo base heretic: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Hermano solo-texto 4-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
- Variante 6-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-6bit
- Variante 8-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-8bit
- Variante bf16: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-bf16
- Libreria mlx-vlm: no disponible como enlace directo en la informacion
- oMLX: `brew install jundot/omlx/omlx` (repositorio no enlazado en la informacion)
