# Charlie320/zils-mini-sx8

## Resumen

zils-mini-sx8 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B, publicado por el usuario Charlie320 en Hugging Face bajo licencia Apache-2.0. Forma parte del ecosistema "Zils" orientado a la subred Bittensor 127, concretamente como "body" (cuerpo de pesos) del pool de soups denominado `d3-mini`. El modelo no es un asistente conversacional de propósito general, sino un modelo de decisión especializado en tareas con formato de examen, entrenado mediante un promedio uniforme de pesos de ocho LoRA de rango 32 aplicadas sobre el soup previo `joamCriff123/zils-mini-sx3`.

La arquitectura subyacente es la del modelo base Qwen3.5-4B, un transformer denso de aproximadamente 4.539 millones de parámetros (4,54 mil millones), distribuido en formato BF16 con pesos en safetensors (repositorio de 9,1 GB). Mantiene la torre de visión heredada del modelo padre, por lo que conserva capacidades multimodales de entrada, aunque el ajuste se ha centrado en los pesos de lenguaje.

Su relevancia es acotada y muy específica: se trata de un artefacto de investigación para el ecosistema de subredes de Bittensor, con cero descargas y cero "likes" en el momento de la consulta. No está pensado como modelo de producción generalista, sino como un eslabón en un pipeline de entrenamiento por capas (soup → fine-tunes LoRA → nuevo soup) para modelos de decisión. La información pública disponible es escasa y procede casi exclusivamente de la model card del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3.5-4B), con torre de visión del modelo padre |
| Parámetros totales | 4.539.265.536 (~4,54 mil millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de ~4,54 mil millones de parámetros, y se ha construido en dos fases. Primero se tomó el soup `joamCriff123/zils-mini-sx3` (el soup `d3-mini` de la ronda del 2026-11-09, también Apache-2.0). Sobre él se entrenaron ocho fine-tunes LoRA de rango 32, cada uno durante una época, con tasas de aprendizaje entre 5e-5 y 1e-4. Finalmente, los pesos de los ocho LoRA se promediaron de forma uniforme para producir el modelo final, manteniendo el layout de "chassis" del ecosistema Zils y la torre de visión del padre.

Los datos de entrenamiento son ítems con formato de examen (exam-format decision items) generados con la receta pública de autoría del proyecto Zils (`scripts/author_exam.py`). Cuatro de los ocho LoRA se entrenaron sobre ítems escritos por Claude Opus; los otros cuatro, sobre esos mismos ítems más ítems escritos por un modelo abierto local. Las fuentes son filas de datasets públicos: splits de entrenamiento de las familias de tareas conocidas y, para las tareas de estilo "nuevo dominio", filas de los pools públicos listados en el script (ficheros de tareas de BIG-bench y splits de otros datasets públicos, mayoritariamente de validación/test retenidos; se excluyeron las tareas de BIG-bench usadas en los exámenes semilla públicos), además de las respuestas del profesor de relay público de Zils. El autor declara explícitamente que no se usaron ítems del examen del validador ni ítems semilla públicos. No se documentan fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de decisión en formato de examen (selección de respuestas, ítems de opción múltiple y tareas de nuevo dominio).
- Capacidades de lenguaje heredadas de Qwen3.5-4B, aunque el ajuste está orientado a tareas de decisión y no a diálogo general.
- Entrada multimodal: conserva la torre de visión del modelo padre, por lo que puede procesar imágenes como entrada (no se detalla el alcance exacto de esta capacidad tras el ajuste).
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (los idiomas no están listados en la model card).
- No se documenta modo "thinking" ni etiquetas think específicas.

## Casos de uso

- Evaluación de modelos de decisión en subredes Bittensor: el modelo se usaría como "body" candidato en el pool `d3-mini` de la subred 127, comparando su rendimiento en los exámenes del validador frente a otros soups de la misma ronda.
- Investigación sobre model soups y LoRA merging: sirve como ejemplo reproducible de promediado uniforme de ocho LoRA r32 sobre un soup previo, útil para estudiar la dinámica de fusión de pesos en modelos de 4B.
- Generación de ítems de examen sintéticos: dado que se entrenó con la receta `author_exam.py`, puede usarse como generador de ítems de decisión en formato examen para ampliar datasets de entrenamiento de otros modelos del ecosistema.
- Clasificación y respuesta a preguntas de opción múltiple: por su entrenamiento específico en ítems de examen, es adecuado para tareas de selección de respuesta sobre dominios conocidos y de "nuevo dominio" definidos en los pools públicos.
- Baseline para comparativas de ajuste fino: al estar construido sobre Qwen3.5-4B con un pipeline documentado, permite medir el efecto de distintos esquemas de LoRA (ítems de Opus frente a ítems locales) sobre el rendimiento final.
- Experimentos de destilación desde modelos grandes: los ítems escritos por Claude Opus y el modelo local abierto convierten a este modelo en un caso de estudio de destilación de datos sintéticos hacia un modelo de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, en torno a 10-12 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: ~4,5-5 GB; en 4 bits: ~2,5-3 GB (estimaciones a partir del tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S, o GPUs consumer con 16 GB o más (RTX 4090, RTX 4080, RTX 3090).
- Cabe en GPU consumer: sí, en tarjetas con 12-16 GB o más en BF16; en 8 o 4 bits cabría en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp/Ollama (requiere conversión a GGUF, no incluida en el repo), transformers con safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-sx8 | ~4,54 B | no disponible | Apache-2.0 | Hugging Face (0 descargas) | Fine-tune de decisión sobre Qwen3.5-4B |
| Qwen/Qwen3.5-4B | ~4,54 B | no disponible | no disponible en esta ficha | Hugging Face | Modelo base; capacidades generales |
| joamCriff123/zils-mini-sx3 | no disponible | no disponible | Apache-2.0 | Hugging Face | Soup previo del que deriva este modelo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: diseñado para tareas de decisión con formato de examen dentro del ecosistema Zils/Bittensor, no como asistente generalista; su uso fuera de ese contexto puede degradar el rendimiento esperado.
- Datos de entrenamiento sintéticos: buena parte de los ítems fueron generados por Claude Opus y un modelo local, lo que puede introducir sesgos y errores sistemáticos de esos generadores.
- Riesgo de alucinación: no evaluado ni documentado por el autor; al ser un modelo ajustado para selección de respuestas, puede producir justificaciones incorrectas.
- Idiomas y contexto: no se especifican; no se puede garantizar un comportamiento multilingüe ni una ventana de contexto concreta más allá de la del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el autor advierte que los pesos derivan de datasets públicos cuyos términos deben revisarse antes de reutilizar el modelo o sus datos.
- Sin tracción ni validación externa: cero descargas y cero "likes" en el momento de la consulta; no hay evidencia independiente de su calidad.
- Repositorio solo de pesos: no incluye scripts de entrenamiento ni configuración de despliegue; la conversión a GGUF u otros formatos corre a cargo del usuario.
- Fecha de creación futura en los metadatos (2026-11-09): conviene verificar la integridad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Charlie320/zils-mini-sx8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Soup previo: https://huggingface.co/joamCriff123/zils-mini-sx3
