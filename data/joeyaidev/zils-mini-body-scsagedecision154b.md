# joeyAIDev/zils-mini-body-scsagedecision154b

## Resumen

Zils d3-mini body (ID `joeyAIDev/zils-mini-body-scsagedecision154b`) es una publicación de pesos sin modificar de `internlm/Sage-Decision-1.5-4B`, un modelo de decisión afinado a partir de `Qwen/Qwen3.5-4B`. El autor, joeyAIDev, lo sube como "cuerpo" (body) para un proceso de mezcla de modelos (model soup) dentro de la subnet Zils, etiquetado con `zils`, `d3-mini` y `decision-model`.

No se trata de un entrenamiento nuevo: la model card indica explícitamente que los pesos son idénticos a la revisión `871cbf67bcf0cbb44c84e2126248024875b3c5c5` del modelo base de InternLM. Su interés es principalmente operativo: sirve como componente reutilizable en pipelines de mezcla o evaluación de modelos de decisión y permite rastrear la procedencia de los pesos con licencia Apache 2.0.

La arquitectura heredada es la de Qwen3.5-4B (transformer denso de la familia Qwen 3.5), con el prefijo de pipeline `qwen3_5` en los metadatos. El repositorio ocupa 9,1 GB en formato safetensors, coherente con pesos de precisión alta de un modelo de ~4B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, prefijo de pipeline `qwen3_5`) |
| Parametros totales | Aproximadamente 4B (según el nombre del modelo base `Sage-Decision-1.5-4B`; recuento no verificado) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `Qwen/Qwen3.5-4B` realizado por InternLM y publicado como `internlm/Sage-Decision-1.5-4B`. La model card de esta réplica no documenta detalles de arquitectura interna, composición del dataset de entrenamiento, número de tokens vistos ni si se aplicaron técnicas de alineamiento como RLHF o DPO. Tampoco se especifican innovaciones técnicas particulares más allá de las propias de la familia Qwen3.5.

El propósito declarado del modelo base es actuar como "decision model", es decir, un modelo orientado a tareas de decisión o clasificación estructurada dentro de un flujo de razonamiento. La publicación de joeyAIDev no añade entrenamiento: reproduce los pesos de la revisión indicada para usarlos como componente de una mezcla (soup) en la subnet Zils. No hay información sobre hiperparámetros, recetas de mezcla ni evaluaciones intermedias.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados de Qwen3.5-4B.
- Capacidad orientada a decisión (decision modeling) según la etiqueta `decision-model` del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Mezcla de modelos (model soup) en la subnet Zils: el repositorio se publica explícitamente como "body" para combinar con otros checkpoints; se usaría como componente base en scripts de fusión de pesos (por ejemplo, con mergekit) para producir variantes del modelo de decisión.
- Evaluación comparativa de fine-tunes de Qwen3.5-4B: al conservar los pesos originales de Sage-Decision-1.5-4B, sirve como referencia de control frente a otras variantes afinadas o mezcladas.
- Clasificación y decisiones estructuradas: el modelo base está etiquetado como `decision-model`, por lo que puede emplearse en tareas de enrutamiento, selección de acciones o puntuación de alternativas en pipelines de agentes.
- Reproducibilidad de experimentos: al fijar la revisión exacta (`871cbf67bcf0cbb44c84e2126248024875b3c5c5`), permite reconstruir resultados de mezclas previas con trazabilidad completa.
- Punto de partida para fine-tuning adicional: con licencia Apache 2.0 y pesos en safetensors, es un checkpoint válido para continuar el entrenamiento en tareas específicas de decisión.
- Despliegue interno de bajo coste: un modelo de ~4B parámetros puede servirse en una única GPU consumer con cuantización, adecuado para prototipos de decisión en entornos con presupuesto limitado (sujeto a verificar el contexto real del modelo base).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de ~4B parámetros, cabría esperar aproximadamente 8-9 GB en FP16/BF16 y 2,5-3 GB en cuantización de 4 bits, pero estos valores no están confirmados por la model card.
- GPU recomendadas: no disponible. Por tamaño, sería desplegable en GPUs consumer como RTX 4090 o RTX 3090 en cuantización, y en A100/H100 sin problema, pero no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente sí en cuantización 4/8 bits, aunque no está documentado.
- Opciones de despliegue: no disponible. Al usar safetensors con prefijo `qwen3_5`, sería compatible con frameworks que soporten la arquitectura Qwen3.5 (vLLM, TGI, transformers), pero no se confirma en la información.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Zils d3-mini body (este) | ~4B (no verificado) | No disponible | Apache 2.0 | Réplica sin cambios de Sage-Decision-1.5-4B; uso en mezclas Zils |
| internlm/Sage-Decision-1.5-4B | ~4B | No disponible | Apache 2.0 | Modelo base original; mismo contenido de pesos |
| Qwen/Qwen3.5-4B | ~4B | No disponible | No disponible en esta ficha | Modelo original sobre el que se afina Sage-Decision |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: los pesos son idénticos a los de `internlm/Sage-Decision-1.5-4B`; cualquier limitación del modelo base aplica sin cambios.
- No hay información sobre sesgos conocidos, idiomas soportados ni comportamiento multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de ~4B, es esperable un riesgo relevante en tareas abiertas, pero no hay mediciones.
- Longitud de contexto no documentada, lo que impide planificar usos con ventanas largas sin verificar el modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor declara no tener afiliación ni respaldo de InternLM; conviene revisar LICENSE y NOTICE del repositorio.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en el mismo minuto: no hay evidencia de uso en producción ni validación comunitaria.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, AWQ, GPTQ), por lo que el despliegue en herramientas como llama.cpp u Ollama requeriría conversión manual.
- El recuento de parámetros no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/joeyAIDev/zils-mini-body-scsagedecision154b
- Modelo base: https://huggingface.co/internlm/Sage-Decision-1.5-4B
- Revisión fijada del modelo base: `871cbf67bcf0cbb44c84e2126248024875b3c5c5`
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
