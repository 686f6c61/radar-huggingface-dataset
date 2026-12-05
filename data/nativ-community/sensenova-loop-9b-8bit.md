# nativ-community/SenseNova-Loop-9B-8bit

## Resumen

SenseNova-Loop-9B-8bit es una conversión a MLX (cuantizada a 8 bits) del modelo multimodal SenseNova-Loop-9B, publicado por sensenova y adaptado a Apple silicon por la comunidad (nativ-community). Se trata de un modelo de visión-lenguaje (image-text-to-text) que acepta texto e imágenes como entrada y genera texto, con una arquitectura destacable: un transformer de 32 capas físicas que se ejecuta como 56 "visitas" por token (looped transformer), cada una con su propia caché. La cuantización afín de 8 bits con tamaño de grupo 64 reduce el tamaño de los pesos a unos 10,4 GB manteniendo la torre de visión en BF16 y los tensores de enrutamiento mHC en FP32 exactos respecto al checkpoint original.

Este repositorio es relevante porque permite ejecutar un modelo VLM de la familia SenseNova en Macs con Apple silicon mediante mlx-vlm, sin necesidad de GPUs dedicadas. La variante cuantizada es especialmente útil para equipos con memoria unificada moderada, y conserva el modo de razonamiento ("thinking") del modelo original. El contexto teórico del modelo base llega hasta 512K tokens, aunque la propia ficha advierte que este límite no ha sido validado en la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (32 capas físicas ejecutadas como 56 visitas, cada una con caché independiente) + torre de visión |
| Parametros totales | 9.412.959.856 |
| Parametros activos | no disponible (no consta que sea MoE; el enrutador mHC se mantiene en FP32) |
| Longitud de contexto | 512K (teórico, según el modelo base; no validado en esta conversión) |
| Tipos de cuantizacion | 8-bit afín, tamaño de grupo 64 (capas de lenguaje y embeddings); torre de visión en BF16; enrutador mHC en FP32 |
| Idiomas soportados | Inglés, chino |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX, 10,44 GB) |

## Arquitectura y entrenamiento

La característica diferencial del modelo es su arquitectura de transformer en bucle: el modelo tiene 32 capas físicas de decodificador que se ejecutan como 56 visitas por token, con una caché independiente por visita. Esta iteración de capas busca obtener mayor profundidad computacional efectiva sin aumentar proporcionalmente el número de parámetros. El modelo incorpora además un mecanismo de enrutamiento mHC (multi-head routing), cuyos 96 tensores de pesos y sesgos se conservan en FP32 y son byte-idénticos al checkpoint original en esta conversión.

Sobre los datos de entrenamiento, el número de tokens, la composición del corpus y los métodos de alineación (RLHF/DPO) no están disponibles en la información proporcionada; deben consultarse en la model card del modelo base. La conversión a MLX se realizó directamente desde el checkpoint original en FP (revisión 329a65f) con MLX 0.32.4, cuantizando a 8 bits en modo afín con grupo de 64. La puerta de bucle usada solo en entrenamiento se ha omitido en la inferencia. La ficha también menciona que un verificador especulativo fusionado de Qwen3.5 no está soportado y es rechazado por la implementación.

## Capacidades

- Generación de texto a partir de texto (conversacional, con plantilla de chat).
- Comprensión y descripción de imágenes (pipeline image-text-to-text), con soporte de múltiples imágenes por petición mediante una lista ordenada.
- Modo de razonamiento "thinking" activable mediante `enable_thinking=True` en la plantilla de chat.
- Soporte de inglés y chino.
- Contexto teórico de hasta 512K tokens (no validado en esta exportación).
- Tool calling, agentes y capacidades específicas de código o matemáticas: no disponible en la información proporcionada.

## Casos de uso

- Descripción y catalogación de imágenes en local: un usuario con un Mac de Apple silicon puede ejecutar el modelo con mlx-vlm para generar descripciones automáticas de fotografías sin enviar datos a la nube, adecuado por su naturaleza multimodal y su tamaño contenido tras la cuantización.
- Asistente conversacional multimodal en el escritorio: gracias a la plantilla de chat y al pipeline conversacional, puede integrarse en aplicaciones locales de chat que mezclen texto e imágenes.
- Análisis de documentos con imágenes: puede recibir capturas, gráficos o páginas escaneadas y responder preguntas sobre su contenido, útil para flujos de extracción de información visual.
- Procesamiento por lotes de imágenes con múltiples entradas: el soporte de varias imágenes por petición permite construir pipelines que comparen o describan conjuntos de imágenes en una sola llamada.
- Razonamiento paso a paso en tareas complejas: con `enable_thinking=True`, el modelo puede dedicar tokens de razonamiento antes de la respuesta final, útil en preguntas que requieren descomposición.
- Prototipado de VLMs en Apple silicon: al ser una conversión MLX validada con mlx-vlm, es un punto de partida directo para desarrolladores que investigan arquitecturas de transformer en bucle o comparan cuantizaciones en hardware de consumo.
- Procesamiento de contextos muy largos: el límite teórico de 512K tokens permitiría, en principio, trabajar con documentos extensos, aunque conviene validarlo antes de usarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la conversión solo incluye pruebas de humo (smoke checks): una comprobación aritmética (17 + 25 = 42) y una descripción de imagen que identificó correctamente gatos, ejecutadas en un Apple M5 Max con 128 GB de memoria unificada. Sus autores advierten explícitamente que no son una medición de calidad.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 10,44 GB; en Apple silicon con memoria unificada se recomienda al menos 16-24 GB disponibles para el modelo más la caché de contexto. La validación se realizó en un Apple M5 Max con 128 GB.
- GPU recomendadas: al ser un modelo MLX, está orientado a Apple silicon (M1/M2/M3/M4/M5). Su uso en GPUs NVIDIA no está contemplado por esta conversión; para ello habría que usar el modelo base original.
- Consumer hardware: cabe cómodamente en Macs con memoria unificada de 24 GB o más; en máquinas de 16 GB puede quedar justo con contextos largos.
- Despliegue: mlx-vlm (requiere soporte de SenseNova Loop, disponible en el PR #2752 de mlx-vlm o en la revisión validada del fork de Neywa-Labs). No se menciona soporte para vLLM, llama.cpp, Ollama o TGI en esta variante.
- Latencia y throughput: no disponibles. El verificador especulativo fusionado de Qwen3.5 no está soportado, por lo que la decodificación especulativa no puede aprovecharse en esta exportación.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidad | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-8bit (MLX) | 9.410 millones | Imagen + texto → texto | 512K (teórico, no validado) | Apache-2.0 | MLX (Apple silicon), safetensors |
| Qwen2.5-VL-7B | ~7.000 millones | Imagen + texto → texto | ~128K | Qwen (uso comercial con condiciones) | Transformers, MLX, GGUF, vLLM |
| InternVL2-8B | ~8.000 millones | Imagen + texto → texto | ~32K | MIT | Transformers, vLLM, LMStudio |

Nota: la comparativa se ofrece a título orientativo entre VLMs de tamaño similar; los datos de rendimiento frente a estos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El contexto completo de 512K tokens no ha sido validado en esta conversión; no se garantiza su comportamiento con entradas muy largas.
- Las pruebas de validación son smoke checks (una suma y una descripción de imagen), no benchmarks de calidad: no hay garantías publicadas de precisión en tareas exigentes.
- El verificador especulativo fusionado de Qwen3.5 no está soportado y es rechazado por la implementación.
- Requiere una versión de mlx-vlm con soporte específico de SenseNova Loop (PR #2752); las instalaciones estándar pueden no funcionar.
- Solo soporta inglés y chino según los metadatos; el rendimiento en castellano no está documentado.
- Los sesgos conocidos, el riesgo de alucinación y las estadísticas de seguridad del modelo base no están disponibles en esta ficha; consúltense en la model card original.
- La licencia Apache-2.0 permite uso comercial sin restricciones relevantes, pero conviene revisar los términos del modelo base sensenova/SenseNova-Loop-9B.
- Al ser una conversión de la comunidad, no cuenta con soporte oficial de sensenova para esta variante cuantizada.

## Enlaces

- Conversión MLX 8-bit: https://huggingface.co/nativ-community/SenseNova-Loop-9B-8bit
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Revisión del checkpoint original usada en la conversión: https://huggingface.co/sensenova/SenseNova-Loop-9B/tree/329a65f701ba8c48b73c30d0cbaa6f0449733673
- PR de soporte en mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm/pull/2752
- Fork de mlx-vlm validado (revisión 3e90e9d): https://github.com/Neywa-Labs/mlx-vlm.git
