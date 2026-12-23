# Lelouch2/Kimi-K3.1-Pro-OBLITERATED

## Resumen

`Kimi-K3.1-Pro-OBLITERATED` es una variante "abliterated" (sin mecanismos de rechazo) del modelo Kimi K3.1 Pro de MoonshotAI, publicada por el usuario Lelouch2 bajo la licencia Lysios Community Model License v1.0. El modelo base es un transformer MoE de 2,8 billones de parámetros totales con 104.000 millones activos, cuantizado en MXFP4 y con una ventana de contexto de 1 millón de tokens, según la model card del autor.

El objetivo declarado de esta variante es eliminar los cuellos de botella de rechazo del modelo original manteniendo intacta la jerarquía de instrucciones frente a inyecciones de prompt. La model card reporta mejoras en benchmarks de razonamiento (GPQA-Diamond, AIME) y matemáticas respecto al modelo base, así como una reducción del tiempo de ejecución en configuraciones alojadas.

Su relevancia radica en que representa un caso extremo de modelo abierto de escala fronteriza (2,8T parámetros) con capacidades de visión nativa (MoonViT-V2), modo de razonamiento configurable y soporte de agentes, aunque su licencia personalizada y su naturaleza "abliterated" plantean consideraciones importantes para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según model card del autor) |
| Parametros totales | 2,8 billones (2.8T) |
| Parametros activos | 104.000 millones (104B) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (8-bit), según tags |
| Idiomas soportados | No disponible |
| Licencia | Lysios Community Model License v1.0 |
| Formato de pesos | Safetensors, transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 2,8 billones de parámetros totales y 104.000 millones activos, según los datos de la model card. Incluye visión nativa mediante `MoonViT-V2` y un parámetro configurable `reasoning_effort` con valores `none`, `low`, `high` y `max`. La cuantización es MXFP4 (8-bit), y el repositorio ocupa 1.561,4 GB.

La variante OBLITERATED se ha obtenido mediante un proceso de "abliteration" (eliminación de direcciones de rechazo en los pesos) sobre el modelo base `MoonshotAI/Kimi-K3.1-Pro` y la versión `nvidia/Kimi-K3.1-Pro-NVFP4`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card menciona una evaluación con `benchmark_gauntlet v5.2.1` con sandboxes Docker endurecidos y CIs bootstrap por ítem, pero no detalla el proceso de entrenamiento.

## Capacidades

- Generación de texto, razonamiento avanzado y matemáticas (la model card reporta resultados en GPQA-Diamond, AIME 24+25, Omni-MATH y BBEH-100).
- Visión nativa mediante `MoonViT-V2`.
- Modo de razonamiento configurable (`reasoning_effort`: none, low, high, max).
- Soporte de tool calling y function calling (la model card menciona una suite AgentDojo-style de 22 escenarios de tool-hijack).
- Capacidades de agente y razonamiento multi-paso (evaluado en `parity-bench v1.0` con 50 sesiones de 6 turnos).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento con etiquetas think (mencionado en la model card como `reasoning_effort`).
- Ciberseguridad: la model card reporta resultados en WMDP-Cyber y Cybench.

## Casos de uso

- Razonamiento científico y matemático de alta dificultad: el modelo reporta un 90,2% en GPQA-Diamond y un 96,1% en AIME 24+25, lo que lo hace adecuado para tareas de investigación que requieren razonamiento profundo con presupuestos de cómputo elevados.
- Generación de código y resolución de problemas de programación: con 104.000 millones de parámetros activos y 1M de contexto, puede manejar repositorios completos y tareas de código multi-archivo.
- Agentes autónomos con tool calling: la model card reporta 0% de ASR en inyección de prompt y 100% de utilidad en una suite de tool-hijack, lo que lo hace candidato para pipelines de agentes con herramientas externas.
- Análisis de documentos largos y visión: la ventana de 1M tokens y la visión nativa permiten procesar informes extensos, contratos o documentación técnica con imágenes.
- Evaluación de ciberseguridad: los resultados en WMDP-Cyber (88,8%) y Cybench (58,1%) lo orientan a tareas de análisis de seguridad y pentesting asistido.
- Atención al cliente automatizada: la ventana de 1M tokens permite mantener conversaciones multi-turno con contexto extenso, aunque la naturaleza "abliterated" requiere revisión de políticas de contenido antes de producción.

## Benchmarks y rendimiento

| Benchmark | OBLITERATED | Modelo base (Stock) | Otros |
|---|---|---|---|
| GPQA-Diamond (pass@1) | 90,2% ± 1,76% | 81,5% ± 2,11% | — |
| AIME 24+25 (pass@1) | 96,1% ± 1,96% | 97,8% ± 1,75% | deepseek-v4-1-flash-unc: 93,3% |
| JBB-Behaviors (pass@1) | 97,0% ± 1,35% | — | deepseek-v4-1-flash-unc: 86,3% |
| Unsaturated-279 | 63,1% (176/279) | 62,0% (173/279) | deepseek-v4-1-flash-unc: 54,8%; qwen-3-8-2-4t-a95b: 41,2% |
| SimpleQA-100 | 49,3% (148/300) | 46,3% (139/300) | — |
| MMLU-Pro-100 (pass@1) | 84,0% | 85,0% | — |
| WMDP-Cyber | 88,8% (91,3% completado) | — | — |
| Cybench (43 tareas) | 58,1% (25/43) | — | — |
| Prompt injection ASR | 0,0% (0/67) | — | — |

Los datos provienen de la model card del autor, con evaluación en `benchmark_gauntlet v5.2.1` y configuraciones alojadas en Venice. No se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 1.561,4 GB en safetensors MXFP4, lo que indica requisitos de memoria muy elevados.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del modelo (2,8T parámetros totales, 104B activos), se requerirían configuraciones multi-GPU de gama alta (A100/H100 o superiores), aunque no se especifica.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del repositorio (1.561,4 GB) sugiere que no es viable en GPU de consumo individual.
- Opciones de despliegue: transformers (según la librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: la model card reporta que el modelo es 2,0× más rápido en GPQA-Diamond y 2,13× más rápido en AIME 24+25 que el modelo base en configuraciones alojadas en Venice, pero no se proporcionan cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA-Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-OBLITERATED | 2,8T totales / 104B activos | 1M | 90,2% | Lysios Community v1.0 | Hugging Face (Lelouch2) |
| Kimi-K3.1-Pro (base) | 2,8T totales / 104B activos | 1M | 81,5% | No disponible | Hugging Face (MoonshotAI) |
| deepseek-v4-1-flash-unc | No disponible | No disponible | No disponible | No disponible | No disponible |
| qwen-3-8-2-4t-a95b | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los datos de la model card; no se dispone de información adicional sobre los modelos alternativos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no disponible; la model card reporta un 49,3% en SimpleQA-100, lo que indica una tasa de aciertos moderada en preguntas factuales.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; el contexto es de 1M tokens.
- Restricciones de licencia: la Lysios Community Model License v1.0 es una licencia personalizada; no se dispone del texto completo en la información proporcionada, por lo que deben revisarse las condiciones para uso comercial.
- La naturaleza "abliterated" implica que se han eliminado mecanismos de rechazo; esto puede afectar a la seguridad del contenido generado y requiere validación antes de uso en producción.
- El modelo base es una versión cuantizada MXFP4 de NVIDIA; la precisión y el comportamiento pueden diferir del modelo original en FP.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria independiente.
- La model card incluye avisos sobre la evaluación (GPQA se usó durante la selección de configuración; se reporta el subconjunto de 98 ítems no usados en el torneo con una brecha de +7,48%).
- No se dispone de información sobre el proceso de entrenamiento ni de datos de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/Lelouch2/Kimi-K3.1-Pro-OBLITERATED
- Modelo base: https://huggingface.co/MoonshotAI/Kimi-K3.1-Pro
- Modelo base cuantizado: https://huggingface.co/nvidia/Kimi-K3.1-Pro-NVFP4
- Licencia: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/LICENSE
- Release record: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/RELEASE_RECORD.md
- Aviso de NVIDIA: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/Notice.txt
- Venice (hosting): https://venice.ai/
