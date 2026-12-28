# HYU-NLP-EVAL/20261017_rar-medicine_static_qwen3-4b_norm3200_impl-verl_s42_step-090

## Resumen

Este checkpoint, publicado por HYU-NLP-EVAL, es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-4B-Instruct-2507 realizada con el framework veRL (basado en FSDP). Corresponde al paso 90 de una ejecución de tipo piloto denominada `261017_medicine_static_pilot_seed42`, con semilla 42, orientada aparentemente a tareas del ámbito de la medicina. El repositorio incluye una exportación en BF16 para Transformers y un directorio `original_checkpoint/` con los archivos nativos de veRL/FSDP.

El interés de esta publicación es doble: por un lado sirve como artefacto de evaluación reproducible (identificador del run, semilla y paso documentados), y por otro permite inspeccionar cómo se comporta un ajuste fino de Qwen3-4B entrenado con veRL en un dominio específico. La ficha refleja únicamente la información disponible en la model card y en los metadatos de Hugging Face; el autor no documenta hiperparámetros, composición del dataset ni resultados de evaluación.

La relevancia actual es limitada como modelo de producción —no hay benchmarks ni idiomas declarados—, pero es útil como referencia técnica para equipos que trabajen con fine-tuning de modelos Qwen3 en el dominio sanitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4B (según el modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el export de Transformers; no se documentan otras |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (export BF16 Transformers); checkpoint nativo veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros con soporte conversacional (pipeline `text-generation`, tag `conversational`). Sobre esa base se ha aplicado un ajuste fino con veRL, un framework de reinforcement learning / post-entrenamiento que utiliza FSDP para paralelismo de datos y pesos.

La información disponible solo indica el identificador del run (`261017_medicine_static_pilot_seed42`), la semilla (42) y el checkpoint recuperado (paso 90). No se documentan el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF/DPO ni innovaciones técnicas adicionales. El repositorio conserva tanto la exportación BF16 para Transformers como los archivos nativos de veRL/FSDP, lo que permite reproducir el estado exacto del entrenamiento.

## Capacidades

- Generación de texto en modo conversacional (heredada del modelo base).
- Razonamiento multi-turno.
- Capacidades de código y matemáticas (heredadas de Qwen3-4B-Instruct-2507; no verificadas específicamente en este checkpoint).
- Soporte de tool calling / function calling (según lo esperado en la línea Qwen3-Instruct; no documentado en la model card).
- Multilingüismo: no disponible (no se declaran idiomas).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluación reproducible de fine-tuning en dominio médico: el checkpoint puede cargarse para comparar el efecto del ajuste frente al base Qwen3-4B-Instruct-2507 en la misma tarea.
- Generación de resúmenes de notas clínicas en un pipeline interno de prueba, siempre con revisión humana.
- Prototipado de asistentes conversacionales sanitarios en entornos de desarrollo, aprovechando el formato Instruct del modelo base.
- Investigación sobre técnicas de post-entrenamiento con veRL: al conservar `original_checkpoint/`, permite analizar el estado de los pesos tras 90 pasos con semilla 42.
- Benchmarking interno de robustez: uso como línea base frente a otros checkpoints de la misma serie `rar-medicine`.
- Extracción de información de textos médicos breves (extracción de entidades, preguntas-respuesta) en tareas exploratorias, no clínicas.
- Aprendizaje de pipelines de exportación/evaluación desde veRL/FSDP hacia safetensors para transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8-10 GB para los pesos (4B × 2 bytes) más overhead de activaciones KV; en cuantización 4-bit/8-bit (si se aplica sobre el checkpoint transformado) bajaría a ~2-5 GB.
- GPUs recomendadas: H100, A100 40/80 GB para uso de referencia; RTX 4090 (24 GB) y GPUs consumer de 16-24 GB pueden ejecutar el modelo en BF16 o cuantizado.
- El repositorio ocupa 25,7 GB, por lo que integra tanto el export BF16 como el checkpoint nativo veRL/FSDP (este último no se usa habitualmente para inferencia directa).
- Opciones de despliegue: transformers (library_name declarado), text-generation-inference (TGI, tag `text-generation-inference`), `endpoints_compatible` (compatible con Hugging Face Inference Endpoints). vLLM y llama.cpp no están declarados oficialmente pero probablemente compatibles tras conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (Qwen3-4B step 90, medicina) | 4B | no disponible | Apache-2.0 | Fine-tuning veRL sobre Qwen3-4B-Instruct-2507, sin benchmarks publicados |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | 256K (según documentación del modelo base) | Apache-2.0 | Modelo base; referencia directa |
| Qwen/Qwen3-4B | 4B | 32K-128K aprox. (según variante) | Apache-2.0 | Versión previa de Qwen3-4B |
| Llama 3.2 3B Instruct | 3B | 128K | Llama 3.2 Community | Alternativa de tamaño similar; licencia con restricciones |

Los datos de contexto y benchmarks del modelo base se listan por comparación; el checkpoint evaluado no declara sus propios valores.

## Limitaciones y advertencias

- No se documenta el dataset de entrenamiento, lo que impide evaluar sesgos y calidad del ajuste.
- Ausencia total de benchmarks o evaluaciones publicadas: el rendimiento real es desconocido.
- El modelo proviene de una ejecución "pilot" (paso 90), por lo que puede estar en una fase intermedia de entrenamiento y no completamente convergido.
- Riesgo de alucinación en dominio médico no cuantificado; su uso en contextos clínicos requiere validación y supervisión humana.
- Idiomas y longitud de contexto no declarados en la model card.
- Aunque la licencia es Apache-2.0, el uso sanitario real puede requerir cumplimiento regulatorio adicional (por ejemplo, normativa europea de dispositivos médicos o protección de datos).
- Repositorio con 0 descargas y 0 likes: no hay evidencia de comunidad ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/HYU-NLP-EVAL/20261017_rar-medicine_static_qwen3-4b_norm3200_impl-verl_s42_step-090
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework veRL: https://github.com/volcengine/verl
