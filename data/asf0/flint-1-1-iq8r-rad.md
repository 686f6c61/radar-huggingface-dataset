# asf0/flint-1.1-IQ8R-rad

## Resumen

Flint 1.1 IQ8R Radiance es una conversión no oficial del modelo Flint 1.1 de RecursiveSI a un único contenedor `.rad` para el motor de inferencia radiance, orientado a hardware AMD con arquitectura RDNA4 y ROCm. Se trata de una cuantización W8A8 en formato IQ8R que reduce el checkpoint original en bf16 a 37,93 GiB, manteniendo en bf16 el router, las normas, los sumideros de atención y los embeddings. El modelo subyacente es un MoE de 39,8B parámetros totales con aproximadamente 2,5B activos, diseñado específicamente para agentes de programación con razonamiento y llamadas a herramientas.

La relevancia de esta ficha radica en que el modelo original apunta a un nicho muy concreto (agentes de código con tool calling) y esta conversión demuestra un camino de despliegue en GPUs AMD de consumo profesional, un terreno tradicionalmente menos cubierto que el ecosistema CUDA. El contenedor incluye la plantilla de chat y la configuración del Flint 1.0, idénticas según el autor, lo que simplifica la migración entre versiones.

No obstante, la información publicada por el autor de la conversión es escasa: no se detallan benchmarks propios, no hay datos de calibración en la cuantización y no se especifican los idiomas soportados. La ficha refleja fielmente lo disponible y marca explícitamente los datos ausentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, con atención, dos capas densas y un experto compartido; 256 expertos enrutados por capa |
| Parametros totales | 39,8B |
| Parametros activos | ~2,5B |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de serving del autor) |
| Tipos de cuantizacion | IQ8R W8A8: int8 con escala u8 por fila y 256 de K bajo escala bf16 por fila; expertos enrutados int8 con escala bf16 por (fila, 128 de K); lm_head int8; router, normas, sumideros de atención y embeddings en bf16; rotación Hadamard cada 128 de K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (radiance), 37,93 GiB; SHA-256 incluido en `flint-1.1-iq8r.rad.sha256` |

## Arquitectura y entrenamiento

El modelo base Flint 1.1 es un transformer con arquitectura de mezcla de expertos: 39,8B parámetros totales y aproximadamente 2,5B activos por token, con 256 expertos enrutados por capa, dos capas densas y un experto compartido. La model card de la conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información corresponde al modelo original y no se reproduce aquí.

La innovación técnica de esta ficha es la cuantización IQ8R aplicada por radiance: atención, capas densas, experto compartido y lm_head en int8 con escalas por fila, y los 256 expertos enrutados en int8 sobre una rejilla rotada por la transformada de Hadamard cada 128 de K. El router, las normas, los sumideros de atención y los embeddings permanecen en bf16. La conversión no emplea datos de calibración y no incluye decodificación especulativa (el soporte de Flint en radiance no tiene ruta de drafter). La conversión se realizó con `rad-convert` sobre el checkpoint bf16 de Recursive, sin modificar los pesos antes de cuantizar.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento: la model card recomienda conservar el `reasoning_content` devuelto en el historial de la conversación.
- Programación y agentes de código: el modelo está etiquetado como `coding` y `agent`.
- Llamadas a herramientas: las tool calls en estilo OpenAI se parsean correctamente a través del parser de Flint de radiance.
- Razonamiento multi-paso para problemas complejos: el autor recomienda al menos 32.768 tokens de salida en problemas difíciles.
- Conversaciones multi-turno con contexto largo: hasta 262.144 tokens configurados.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes de programación autónomos: el modelo puede ejecutar bucles de razonamiento y tool calling sobre repositorios, usando su ventana de 262.144 tokens para mantener el contexto de varios ficheros y el historial de acciones.
- Asistencia en IDE con contexto de proyecto: con 2,5B parámetros activos por token, el coste de inferencia por paso es bajo en relación con el tamaño total, lo que permite integrarlo en flujos interactivos de autocompletado y refactorización.
- Automatización de revisión de código en CI/CD: el soporte de tool calls permite invocar linters, tests y herramientas de análisis, y devolver resultados estructurados dentro del pipeline.
- Resolución de incidencias con razonamiento extendido: la recomendación de hasta 32.768 tokens de salida encaja con tareas de depuración que requieren explorar hipótesis y verificar pasos intermedios.
- Despliegue en infraestructura AMD: al estar empaquetado para radiance sobre RDNA4 y ROCm, permite servir el modelo en GPUs Radeon AI PRO R9700 sin depender del ecosistema CUDA.
- Servicio multi-usuario con contexto largo: la configuración de ejemplo admite `max-num-seqs: 8` con caché KV en int8, adecuada para un pequeño equipo de desarrollo que comparta el endpoint.
- Evaluación comparativa de cuantizaciones: el contenedor sirve para medir la pérdida de calidad de IQ8R frente al bf16 original en tareas de código, aunque el autor aún no ha publicado esos resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que los resultados de QualityBench frente a Flint 1.0 se añadirán más adelante. Los únicos datos de rendimiento publicados son de serving: carga en 13 s y decodificación de ~128 tok/s con concurrencia 1 sobre dos R9700 limitadas a 210 W, idéntico a Flint 1.0 convertido con la misma receta.

## Requisitos de hardware

- VRAM estimada: ~21 GiB por tarjeta en la configuración probada de dos GPUs con contexto de 262.144 tokens y caché KV en int8.
- El contenedor completo ocupa 37,93 GiB; el plugin de Flint en radiance soporta tamaños de tensor-parallel 1 y 2. Con tp=2 cada tarjeta aloja 128 expertos completos por capa.
- GPUs probadas: dos AMD Radeon AI PRO R9700 (gfx1201, RDNA4) con ROCm.
- No hay datos publicados sobre ejecución en una sola GPU ni sobre GPUs de consumo doméstico; el motor radiance está orientado a RDNA4 y ROCm, por lo que no se contempla CUDA en esta conversión.
- Motor de despliegue: radiance 2.4.1. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: carga de 13 s; ~128 tok/s en decodificación con concurrencia 1 en la configuración de dos R9700 a 210 W.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Flint 1.1 IQ8R (esta ficha) | 39,8B totales, ~2,5B activos | 262.144 | Apache 2.0 | `.rad` / radiance, AMD RDNA4 | Cuantización W8A8 sin calibración; ~128 tok/s en 2×R9700 |
| Flint 1.1 bf16 (original) | 39,8B totales, ~2,5B activos | no disponible en esta ficha | Apache 2.0 | safetensors bf16 | Checkpoint de referencia; benchmarks en su model card |
| Flint 1.0 IQ8R (misma receta) | no disponible | no disponible | Apache 2.0 | `.rad` / radiance | Mismo rendimiento de decodificación según el autor; QualityBench pendiente |

No se dispone de datos suficientes para comparar con alternativas de otros autores en la misma categoría.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha ni respaldada por Recursive, autora del modelo original.
- Sin datos de calibración en la cuantización IQ8R: la pérdida de calidad frente al bf16 no está cuantificada públicamente.
- Sin decodificación especulativa: el soporte de Flint en radiance no incluye ruta de drafter, lo que limita el throughput frente a despliegues con speculator.
- Ecosistema restringido: el formato `.rad` solo se ejecuta en radiance sobre AMD RDNA4 y ROCm; no hay soporte documentado para CUDA ni para motores convencionales.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe sin consultar la model card original.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones específicas para esta conversión; deben asumirse los del modelo base.
- El historial de razonamiento debe conservarse entre turnos para reproducir el comportamiento recomendado; descartarlo puede degradar la calidad en tareas de agente.
- La licencia Apache 2.0 permite uso comercial, pero el aviso de conversión no oficial debe tenerse en cuenta en la trazabilidad del despliegue.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que no hay validación comunitaria de la conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asf0/flint-1.1-IQ8R-rad
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
