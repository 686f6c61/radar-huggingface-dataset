# 6kuro/gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated

## Resumen

El modelo `6kuro/gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated` es una variante "abliterated" del checkpoint base `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`, publicado por el usuario 6kuro el 25 de diciembre de 2026. Se trata de una modificación derivada de la familia Gemma 4 de Google en su configuración 26B A4B IT (instruction-tuned), es decir, presumiblemente una arquitectura MoE con 26 mil millones de parámetros totales y 4 mil millones activos, aunque el dato no se detalla en la ficha del autor y la información de parámetros procede únicamente del nombre del repositorio.

La modificación principal es la eliminación direccional del comportamiento de rechazo mediante la herramienta Heretic v2.2.0.dev0, una técnica que proyecta los vectores de dirección asociados a respuestas de rechazo fuera de las matrices de pesos. El punto de partida es un checkpoint con cuantización consciente durante el entrenamiento (QAT) en formato q4_0 "unquantized", lo que significa que los pesos provienen de un flujo QAT pero se distribuyen sin cuantizar, listos para re-cuantizar o usar en precisión completa.

Es relevante porque los derivados abliterated de Gemma han sido históricamente uno de los principales casos de uso de la comunidad para eliminar restricciones en modelos open-weight, y la licencia declarada es Apache 2.0, aunque la procedencia real (Gemma de Google) suele plantear dudas sobre la aplicabilidad de esa licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (nombre del repo indica "26B-A4B", compatible con MoE) |
| Parametros totales | no disponible (el nombre sugiere 26B sin verificar) |
| Parametros activos | no disponible (el nombre sugiere 4B sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint procede de QAT q4_0 en formato unquantized) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No hay información detallada en la ficha del autor sobre la arquitectura interna. El nombre del repositorio apunta a un modelo Gemma 4 de 26B totales con 4B activos (configuración MoE), y la variante IT indica ajuste por instrucciones. El checkpoint base `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized` sugiere que Google entrenó el modelo con Quantization-Aware Training (QAT) en grupos q4_0 y posteriormente publicó los pesos en formato sin cuantizar.

La única modificación documentada es la ablación direccional aplicada con Heretic v2.2.0.dev0, que retira las direcciones de activación responsables de generar rechazos. No se especifican datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas adicionales.

## Capacidades

- Generación de texto y diálogo instructivo, heredadas del checkpoint Gemma 4 26B A4B IT base.
- El nombre del modelo indica un MoE con 4B parámetros activos, lo que debería reducir coste por token frente a un denso de tamaño equivalente.
- Comportamiento sin rechazos ante temas sensibles o restringidos por la alignment original, gracias a la ablación direccional.
- El resto de capacidades (razonamiento, código, matemáticas, tool calling, multilingüismo, posible visión o modo thinking) no están documentadas en la ficha y no se pueden confirmar.
- No se documenta soporte explícito de function calling, agentes ni modo thinking en la información proporcionada.

## Casos de uso

- Investigación sobre seguridad de LLMs: el modelo permite estudiar cómo la ablación direccional afecta a la tasa de rechazos y a la utilidad general en modelos MoE de 26B. Es adecuado porque el checkpoint está explícitamente modificado para eliminar esos comportamientos.
- Evaluación de QAT en producción: los pesos provienen de un flujo QAT q4_0 sin cuantizar, lo que permite comparar rendimiento entre el checkpoint abliterado y el original antes de cuantizar a 4 bits para servidores con GPU limitadas.
- Generación de contenido creativo sin filtros: escritores e investigadores pueden emplearlo para redacciones que el Gemma base rechazaría, con la advertencia de que la calidad suele degradar tras una ablación.
- Experimentos de red teaming: el modelo casi no rechaza, así que sirve como sujeto de pruebas para evaluar mecanismos de defensa y detección de contenido dañino.
- Despliegue local en GPUs con memoria moderada si la arquitectura MoE 4B activos se confirma: los 4B activos por token implicarían requisitos de inferencia mucho más bajos que un denso de 26B, y el checkpoint sin cuantizar se podría recomprimir a GGUF para llama.cpp.
- Filtrado y comentario de textos sensibles en entornos de moderación interna: usuarios con necesidad de anotar contenido extremo sin que el modelo se niegue a procesarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 51,6 GB en safetensors, lo que sugiere pesos en fp16 o bf16 para un modelo de ~26B parámetros; no se debe inferir con exactitud sin confirmar el tamaño real.
- Si se confirma la configuración MoE de 4B activos, en cuantización 4 bits (GGUF q4_0) el checkpoint ocuparía aproximadamente 13–14 GB, manejable en GPUs de 16–24 GB como RTX 4090 o RTX 3090, aunque esto es una estimación basada solo en el tamaño del repo y no en documentación oficial.
- Para inferencia en fp16 sin cuantizar harían falta GPUs de 40–80 GB (A100 40/80 GB, H100, L40S) o configuraciones multi-GPU.
- Opciones de despliegue: no hay documentación específica en la ficha; el formato safetensors permite cargarlo con transformers o vLLM, pero la ausencia de configuracion.json verificada y la falta de tests del autor implican que habría que verificar compatibilidad con el runtime de Gemma en cada caso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 6kuro/gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated | 26B nombres MoE, 4B activos (sin verificar) | no disponible | Apache 2.0 | Hugging Face, 60 descargas | Derivado abliterated con Heretic v2.2.0.dev0 |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized | 26B A4B | no disponible | Gemma License (terminos propios) | Hugging Face | Checkpoint base oficial |
| Otros derivados abliterated de Gemma 3 / Gemma 2 | 27B densos, 9B | 8k–128k segun version | Gemma License | Hugging Face | Antecedentes de la misma tecnica; no disponibles en el contexto de esta ficha |

## Limitaciones y advertencias

- Procedencia dudosa de la licencia: el autor declara Apache 2.0, pero el modelo deriva de Gemma 4 de Google, cuyos pesos suelen distribuirse bajo Gemma Terms of Use. La aplicabilidad de Apache 2.0 al conjunto de pesos es objetable legalmente.
- Sin verificación de parámetros ni contexto: el repositorio no incluye configuracion.json ni ficha detallada, así que el tamaño real, la ventana de contexto y la arquitectura exacta son desconocidos.
- La ablación direccional degrada la coherencia general, la alineación de seguridad y aumenta la probabilidad de alucinaciones en temas sensibles; el abliterated no es apto para producción sin supervisión humana.
- Riesgo alto de contenido inapropiado sin filtro: el modelo no muestra los rechazos del Gemma original.
- Sin benchmarks publicados: no se puede afirmar que el rendimiento en tareas estándar se mantenga tras la modificación.
- 60 descargas y 0 likes: adopción mínima, sin revisión comunitaria.
- No se recomienda usar en sistemas expuestos al público sin moderación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/6kuro/gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated
- Base referenciada en la ficha: google/gemma-4-26B-A4B-it-qat-q4_0-unquantized (no se aporta URL directa en la información disponible)
- Heretic v2.2.0.dev0: no se aporta enlace en la información disponible
