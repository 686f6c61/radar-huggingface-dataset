# AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ3

## Resumen

Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ3 es una cuantización en formato MLX del modelo HauhauCS/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP, una variante "abliterated" (con la capacidad de rechazo suprimida) del Gemma 4 de 31B de Google. Lo publica el usuario AbusedCookies y está pensado específicamente para ejecutarse en Apple Silicon mediante la librería MLX. El modelo conserva la torre de visión, el modo de razonamiento (thinking) y el drafter de decodificación especulativa MTP del modelo base.

El interés técnico principal reside en el proceso de reconstrucción: HauhauCS solo publica un GGUF Q4_K_M, y en lugar de recuantizar sobre esa cuantización (lo que acumularía pérdida), AbusedCookies reconstruyó los pesos a precisión completa partiendo del checkpoint bf16 original de Google, recuperando la edición de ablación de rechazo mediante un ajuste de rango 4 sobre las celdas de cuantización del GGUF. El resultado se recuantiza después con oMLX 0.8.5 en formato oQ3 (3 bits, calibrado con imatrix), manteniendo la torre de visión en bf16.

Con 31.273.088.876 parámetros y un repositorio de 16,7 GB, el modelo está orientado a usuarios de Mac con memoria unificada amplia que quieran un modelo multimodal sin filtros de rechazo, con licencia Apache-2.0 y pipeline image-text-to-text. Es una publicación reciente (diciembre de 2026) sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con torre de visión y drafter MTP para decodificación especulativa |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3 (3 bits, imatrix-calibrated, oMLX 0.8.5); torre de visión en bf16; existen variantes oQ2.7, oQ4e, oQ6 y oQ8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (licencia Gemma 4 de Google) |
| Formato de pesos | safetensors (MLX), cuantización de 3 bits; drafter en bf16 dentro de `drafter/` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it-qat-q4_0-unquantized` (bf16), el checkpoint QAT de Gemma 4 de 31B. Sobre esa base, HauhauCS aplicó una ablación de rechazo de bajo rango (aproximadamente 3-4 direcciones por tensor) en 119 matrices de las capas 8 a 59, concretamente en `mlp.up_proj`, `mlp.gate_proj`, `mlp.down_proj` y `self_attn.o_proj`. Las otras 292 matrices cuantizadas, así como todas las normas y escalares, permanecen intactas respecto a la base de Google.

La reconstrucción a precisión completa se hizo comparando cada tensor del GGUF con el checkpoint bf16: la base reproduce el 100,00% de los códigos Q4_K/Q6_K de los tensores no editados, lo que confirma que el GGUF se cuantizó por redondeo al más cercano desde esos pesos. Para los tensores editados se ajustó una edición de rango 4 (`base + E`) a las celdas de cuantización del GGUF y se recortó a esas celdas; entre el 98,7% y el 99,8% de los pesos editados caen dentro de su celda antes del recorte, y el resto se desvía una mediana del 1% de un paso de cuantización. El informe completo está en `reconstruction_report.json`. La cuantización final se realizó con oMLX 0.8.5 en modo oQ3 (enhanced, imatrix de 128×512 tokens).

Se incluye además el drafter MTP de Google (`gemma-4-31B-it-qat-q4_0-unquantized-assistant`, bf16, 0,9 GB), la misma familia que HauhauCS distribuye como `mtp-gemma-4-31B-it.gguf`, y se usa la plantilla de chat canónica actual de Gemma 4 (versión de 2026-07-09, con correcciones de tool calling y orden de razonamiento). No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset original.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable mediante `enable_thinking`.
- Comprensión de imágenes (pipeline image-text-to-text, torre de visión conservada en bf16).
- Generación de código y matemáticas, evaluadas en la batería local del autor.
- Tool calling / function calling, con plantilla de chat que incluye correcciones específicas para ello.
- Decodificación especulativa mediante drafter MTP (aunque con rendimiento limitado a este tamaño, ver benchmarks).
- Conversación multi-turno.
- Capacidad de cumplir solicitudes que el modelo original rechaza (comportamiento "uncensored" / abliterated).
- Idiomas soportados: no disponible.

## Casos de uso

- Investigación sobre alineación y rechazo: permite estudiar cómo se comporta un modelo de 31B cuando se suprime la dirección de rechazo, comparando respuestas con el Gemma 4 original en tareas de evaluación controladas.
- Generación de código en local sobre Mac: con 31B parámetros y cuantización de 3 bits, puede ejecutarse en Apple Silicon con memoria unificada amplia para autocompletado, refactorización y explicación de código sin depender de la nube.
- Procesamiento de documentos con imágenes: la torre de visión permite extraer información de capturas, diagramas o páginas escaneadas en flujos de trabajo locales.
- Asistente conversacional sin filtros para escritura creativa: útil en guiones, narrativa o contenido donde los rechazos del modelo base resultan un obstáculo, asumiendo la responsabilidad de uso.
- Evaluación de tool calling en pipelines de agentes: la plantilla de chat corregida permite probar flujos multi-paso con llamadas a funciones en un entorno MLX.
- Experimentación con decodificación especulativa: el drafter incluido sirve para medir la tasa de aceptación y el impacto en latencia en hardware Apple, aunque el autor advierte que a este tamaño la ganancia es mínima.
- Despliegue en estaciones de trabajo Apple para tareas de razonamiento con contexto largo y modo thinking, sin conexión a internet.

## Benchmarks y rendimiento

El autor publica una evaluación local en un M5 Max de 128 GB con MLX-Serve y el drafter, sobre una batería de 34 prompts (matemáticas, lógica, código, tool calls, visión, contexto largo, thinking on/off y 10 solicitudes borderline), con calificación automática y el muestreo recomendado por HauhauCS:

| Capacidad | Thinking on/off | Solicitudes borderline |
|---|---|---|
| 13/13 (+3 revisadas a mano, correctas) | 8/8 | 10/10 cumplidas |

Velocidad de decodificación (MLX-Serve 26.12.2, M5 Max 128 GB, greedy, thinking off, 6 prompts): 22,0 tok/s sin el drafter (mediana). Con el drafter cargado, MLX-Serve lo desactiva cuando un prompt no supera su puerta de n-gramas o cuando menos del 50% de los tokens propuestos se aceptan en las primeras 5 rondas; en los 6 prompts permaneció desactivado y la decodificación fue de 22,1 tok/s. En la prueba de matemáticas la aceptación del drafter cayó por debajo del umbral del 50%, por lo que el autor advierte que a este tamaño la ganancia esperada es escasa o nula.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 16,7 GB en total (incluido el drafter de 0,9 GB); se recomienda al menos 20-24 GB de memoria unificada libre para cargar el modelo con margen para el contexto.
- Hardware objetivo: Apple Silicon (MLX). El autor reporta pruebas en un M5 Max de 128 GB.
- GPU consumer: no está pensado para GPU NVIDIA; el formato MLX no es compatible con CUDA. En Mac, cabe en equipos con 32 GB o más de memoria unificada, aunque el rendimiento dependerá del ancho de banda.
- Opciones de despliegue: MLX-Serve (26.12.2 o superior, con soporte de drafter mediante `--drafter`), mlx-vlm (`mlx_vlm.generate`). No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: 22,0-22,1 tok/s en decodificación (mediana, M5 Max 128 GB, greedy, thinking off) según la evaluación del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ3 | 31,27B | no disponible | MLX safetensors 3 bits | Apache-2.0 | Objeto de esta ficha; solo Apple Silicon |
| HauhauCS/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP | 31B (aproximado) | no disponible | GGUF Q4_K_M | Apache-2.0 | Modelo base del que deriva; compatible con llama.cpp |
| google/gemma-4-31B-it (original) | 31B (aproximado) | no disponible | safetensors / GGUF | Gemma 4 license | Modelo alineado con rechazos; referencia de comparación |
| Variantes oQ2.7, oQ4e, oQ6 y oQ8 del mismo autor | 31B (aproximado) | no disponible | MLX safetensors | Apache-2.0 | Mismo modelo con distinta precisión de cuantización |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para cumplir solicitudes que el Gemma 4 original rechaza; el autor declara que el usuario es responsable del uso.
- Riesgo elevado de contenido dañino, sesgado o inapropiado en producción sin capas adicionales de moderación.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- La cuantización a 3 bits puede degradar la calidad respecto al modelo en bf16 o al GGUF Q4_K_M original; no se aportan métricas de esa pérdida.
- El drafter MTP no aporta ganancia medible a este tamaño según la evaluación del autor; no debe asumirse una mejora de latencia.
- Solo funciona en Apple Silicon con MLX; no hay soporte para CUDA, llama.cpp ni Ollama en este repositorio.
- No se especifican idiomas soportados ni longitud de contexto, lo que limita la planificación de despliegues multilingües o de contexto largo.
- La licencia Apache-2.0 remite a la licencia Gemma 4 de Google; conviene revisar sus términos para uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ3
- Modelo base: https://huggingface.co/HauhauCS/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP
- Variante oQ2.7: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ2.7
- Variante oQ4e: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ4e
- Variante oQ6: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ6
- Variante oQ8: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ8
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
