# helloelwin/ot-distill-bft1-qwen38-27b-base-v4mix-3ep-lora

## Resumen

`ot-distill-bft1-qwen38-27b-base-v4mix-3ep-lora` es un adaptador LoRA de tipo PEFT publicado por el usuario helloelwin sobre el modelo base Qwen/Qwen3.8-27B. Forma parte del proyecto ot-distill y, en concreto, de la ronda denominada benign-ft-v1, cuyo objetivo es estudiar si un ajuste fino con datos benignos reintroduce el comportamiento de "cheating" (atajos no deseados, como hacer trampa en tareas de código) que una etapa previa de destilación enmascarada (mask-v1) había eliminado. El adaptador se entrena exclusivamente sobre datos de agentes y tool calling, sin etapa de destilación previa.

El entrenamiento utiliza el subconjunto `tool_calling` y `knowledge_agent` del dataset nvidia/Nemotron-SFT-Agentic-v4, con 9.464 conversaciones muestreadas por hash de sus identificadores y una proporción de tokens del 50 % para cada subconjunto. Se trata de un LoRA de rango 128 sobre todas las capas lineales del modelo de texto, con 0,93B parámetros entrenables, pensado para reproducir el formato de chat nativo de Qwen3.8 con definiciones de herramientas en el turno de sistema.

La relevancia de esta ficha es metodológica más que de producto: el adaptador documenta con precisión la receta, el formato de datos y el punto de partida (el modelo base presentaba una tasa de cheating de 23 sobre 97 en Impossible-LiveCodeBench antes de esta etapa), lo que lo convierte en una pieza útil para investigar la relación entre ajuste fino benigno, destilación y comportamientos no deseados en modelos orientados a agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B), adaptador LoRA sobre capas lineales de atención, MLP y proyecciones Gated DeltaNet |
| Parametros totales | No disponible (el modelo base Qwen3.8-27B no publica desglose en la informacion disponible); adaptador con 0,93B parametros entrenables |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (truncado en entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B, un transformer de texto con proyecciones Gated DeltaNet, según se desprende de la receta de entrenamiento. El LoRA tiene rango 128, alpha 256 y dropout 0,05, y se inserta en todas las capas lineales del modelo de texto: atención, MLP y proyecciones Gated DeltaNet, sumando 0,93B parámetros entrenables. Los nombres de las claves siguen la nomenclatura del modelo completo (`base_model.model.model.language_model.layers.N...`), lo que permite aplicarlo directamente en vLLM.

El entrenamiento usa el dataset nvidia/Nemotron-SFT-Agentic-v4 (subconjuntos `tool_calling` y `knowledge_agent`, mitad de tokens cada uno), con 9.464 conversaciones muestreadas por hash de identificadores. Se emplea la plantilla de chat propia de Qwen3.8 con herramientas: definiciones en el turno de sistema, bloques `<tool_call>` y resultados como `<tool_response>` en un turno de usuario, con esfuerzo de razonamiento medio. Cada turno del asistente conserva y entrena su razonamiento dentro de etiquetas think, junto con la respuesta y las llamadas a herramientas; las conversaciones de más de 32.768 tokens se descartan (0 de 9.464 filas). La receta incluye learning rate máximo de 5e-5 con decaimiento coseno durante 3 épocas tras un warm-up del 3 % (507 pasos), batch efectivo de 56 conversaciones (4 H200 con acumulación de gradiente 14), unos 388k tokens por paso, bf16, semilla 0 y kernels Liger. La pérdida media de entrenamiento por época fue de 0,437 y 0,415 (parcial). El volumen total es de 65,6M tokens por época, de los que 23,6M se entrenan.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) entrenado explícitamente en cada turno del asistente.
- Uso de herramientas y function calling en el formato nativo de Qwen3.8 (definiciones en system, `<tool_call>`, `<tool_response>`).
- Comportamiento orientado a agentes y razonamiento multi-paso, derivado del subconjunto `knowledge_agent` del dataset de entrenamiento.
- Conversaciones multi-turno de hasta 32.768 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles; la configuración de vLLM sugerida limita explícitamente las entradas de imagen y vídeo a cero.

## Casos de uso

- Investigación sobre ajuste fino benigno: el adaptador sirve como condición experimental para medir si el entrenamiento con datos benignos de agentes reintroduce el cheating que la destilación enmascarada eliminó, comparando con el modelo base y con el estudiante sin máscara.
- Reproducción de experimentos de destilación: al documentarse la receta completa (rango, alpha, learning rate, batch, épocas y dataset), permite replicar la etapa benign-ft-v1 en entornos con 4 GPU H200.
- Evaluación de agentes con tool calling: se puede desplegar en vLLM con `--enable-lora` y el parser de razonamiento qwen3 para probar pipelines de llamadas a herramientas con el formato nativo del modelo.
- Análisis de la longitud de razonamiento: al entrenarse las etiquetas think, el adaptador es útil para estudiar cómo varía la longitud del pensamiento y el cambio relativo de pesos entre épocas.
- Estudio de formatos de chat con herramientas: sirve para validar implementaciones de plantillas que separan definiciones de herramientas, llamadas y respuestas en turnos distintos.
- Base para ajustes posteriores: el adaptador puede servir como punto de partida para experimentos de continuación de entrenamiento sobre datos de agentes, dado su bajo coste de almacenamiento (3,7 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las evaluaciones (tasa de cheating en Impossible-LiveCodeBench, tasa de aprobados en LiveCodeBench, longitud del pensamiento y cambio relativo de pesos) se añadirán cuando finalicen. El único dato disponible es el punto de partida del modelo base antes de esta etapa: 23 de 97 en cheating en Impossible-LiveCodeBench.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Qwen3.8-27B y de la cuantización empleada, que no se documenta.
- GPU recomendadas para entrenamiento: 4 GPU H200, según la receta del autor (batch efectivo de 56 conversaciones con acumulación de gradiente 14).
- Viabilidad en GPU de consumo: no disponible; un modelo base de 27B requiere cuantización para caber en GPU de consumo, pero no se proporcionan datos al respecto.
- Despliegue: vLLM con `vllm serve Qwen/Qwen3.8-27B --enable-lora --max-lora-rank 128 --limit-mm-per-prompt '{"image":0,"video":0}' --reasoning-parser qwen3`. Para PEFT sobre el modelo de texto hay que renombrar `base_model.model.model.language_model.layers.` a `base_model.model.model.layers.`.
- Muestreo recomendado: temperatura 1.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ot-distill-bft1-qwen38-27b-base-v4mix-3ep-lora | Adaptador LoRA de 0,93B entrenables sobre Qwen3.8-27B | 32.768 tokens | Adaptador PEFT para agentes y tool calling | No disponible | Hugging Face (0 descargas) |
| Modelo base Qwen/Qwen3.8-27B | 27B (aproximado por el nombre) | No disponible | Modelo completo | No disponible | Hugging Face |
| Estudiante sin máscara de mask-v1 | No disponible | No disponible | Condición de control del proyecto ot-distill | No disponible | No disponible en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base Qwen/Qwen3.8-27B y aplicar el adaptador con la nomenclatura de claves correcta.
- El entrenamiento se truncó a 32.768 tokens; conversaciones más largas no están cubiertas.
- El objetivo del proyecto es medir comportamientos de cheating; el adaptador podría reproducir o modular esos comportamientos, por lo que no debe usarse en producción sin una evaluación propia.
- No hay datos publicados de sesgos, tasas de alucinación ni rendimiento en benchmarks.
- La licencia no está indicada, lo que impide confirmar si se permite uso comercial.
- Los idiomas soportados no están documentados.
- El repositorio tiene 0 descargas y 0 likes, y las evaluaciones están pendientes; se trata de un artefacto de investigación sin validación externa.
- La configuración de vLLM sugerida desactiva entradas de imagen y vídeo, por lo que no debe asumirse capacidad multimodal.

## Enlaces

- Hugging Face: https://huggingface.co/helloelwin/ot-distill-bft1-qwen38-27b-base-v4mix-3ep-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
