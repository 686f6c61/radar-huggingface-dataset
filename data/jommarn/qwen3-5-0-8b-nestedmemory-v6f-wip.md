# Jommarn/Qwen3.5-0.8B-NestedMemory-v6f-wip

## Resumen

Qwen3.5-0.8B-NestedMemory-v6f-wip es un checkpoint experimental derivado de Qwen/Qwen3.5-0.8B, publicado por el usuario Jommarn dentro de un proyecto de investigación denominado NestedMemory. No se trata de un lanzamiento estable, sino de una ejecución intermedia de investigación conservada para análisis, tal y como indica el propio autor en la model card. El modelo base es un transformer de 0,8 mil millones de parámetros de la familia Qwen3.5, sobre el que se ha aplicado un ajuste fino orientado a incorporar una capa de memoria personal de largo plazo escrita y leída dentro de la propia capa de memoria del modelo, con tamaño fijo y sin recuperación aumentada (RAG).

La propuesta técnica es relevante porque explora una vía alternativa a los sistemas de memoria basados en bases de datos vectoriales: en lugar de recuperar fragmentos externos, la información persistente se almacena en pesos dedicados dentro de la red. El repositorio ocupa 1,6 GB e incluye únicamente los pesos de la capa de memoria (archivos `_mem.pt`, de unos 50 MB), que deben combinarse con el state dict del checkpoint público v5b para reconstruir el modelo completo.

Al ser un work in progress sin descargas ni likes, su interés es fundamentalmente de investigación. No hay información publicada sobre idiomas soportados, pipeline de inferencia ni resultados de benchmarks más allá de la carpeta `results/` mencionada en la model card, por lo que cualquier evaluación de producción debe considerarse preliminar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B) con capa de memoria anidada de tamaño fijo |
| Parametros totales | 0,8 mil millones (modelo base); la capa de memoria añade ~50 MB de pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en formato PyTorch `.pt`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state dict (`.pt`); requiere fusión con `unified_nested_L18_v5b_blank.pt` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros. Sobre esa base, el proyecto NestedMemory introduce una capa de memoria de tamaño fijo que se escribe y se lee dentro de la propia red, en lugar de depender de un índice externo tipo RAG. El checkpoint v6f-wip corresponde a una ejecución intermedia de ajuste fino; los archivos `_mem.pt` contienen exclusivamente los pesos de esa capa de memoria, y el modelo completo se reconstruye cargando el state dict del checkpoint v5b (`unified_nested_L18_v5b_blank.pt`) y actualizándolo con los pesos nuevos mediante `sd.update(...)`.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco detalla innovaciones adicionales como decodificación especulativa o atención lineal. El único elemento diferencial documentado es el mecanismo de memoria anidada de tamaño fijo, que el autor describe como memoria personal de largo plazo integrada en la capa de memoria del modelo.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base Qwen3.5-0.8B.
- Memoria personal de largo plazo almacenada en pesos dedicados, sin necesidad de RAG ni de base de datos vectorial externa.
- Escritura y lectura de información persistente dentro de la capa de memoria del propio modelo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre memoria en modelos: el checkpoint sirve para analizar cómo se comporta una capa de memoria de tamaño fijo frente a arquitecturas con recuperación externa, comparando la calidad de la información persistida.
- Reconstrucción y auditoría del pipeline: dado que los pesos `_mem.pt` deben fusionarse con el state dict v5b, el modelo es útil para validar el procedimiento de carga y la reproducibilidad de los experimentos del proyecto NestedMemory.
- Experimentos de personalización ligera: al tratarse de un modelo de 0,8B, permite probar la retención de preferencias o datos de usuario en la capa de memoria sin desplegar infraestructura de RAG.
- Prototipado de asistentes con memoria acotada: en escenarios donde el contexto persistente es pequeño y fijo, la capa de memoria evita el coste de indexación y búsqueda vectorial.
- Evaluación comparativa de checkpoints: la carpeta `results/` permite contrastar esta ejecución intermedia con versiones anteriores del proyecto para estudiar la evolución del entrenamiento.
- Docencia y divulgación: como ejemplo didáctico de ajuste fino experimental sobre un modelo pequeño con licencia Apache 2.0, útil para explicar mecanismos de memoria interna en transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que los resultados de evaluación se encuentran en la carpeta `results/` del repositorio, pero no se proporcionan cifras concretas de MMLU, HumanEval, GSM8K ni de otras pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,8B en precisión completa (FP16) requiere aproximadamente 1,6 GB de pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits bajaría a ~0,8 GB y en 4 bits a ~0,4 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM debería poder alojar el modelo en FP16; para cuantizaciones de 4 bits bastaría con 2-3 GB.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, siempre que se reconstruya correctamente el state dict completo.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el formato `.pt` requiere cargar los pesos con PyTorch y fusionarlos manualmente antes de servir el modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-NestedMemory-v6f-wip | 0,8B (+ ~50 MB de memoria) | No disponible | Apache 2.0 | Checkpoint experimental en HF | Work in progress, requiere fusión manual de pesos |
| Qwen3.5-0.8B (base) | 0,8B | No disponible | Apache 2.0 | Modelo público en HF | Sin capa de memoria anidada |
| Qwen3.5-0.8B-NestedMemory-v5b | 0,8B | No disponible | Apache 2.0 | Checkpoint público en HF | Versión anterior del proyecto, usada como base para la fusión |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental y work in progress: el propio autor indica explícitamente que no es un lanzamiento y que se conserva solo para análisis.
- No es un modelo autónomo: los archivos `_mem.pt` contienen únicamente los pesos de la capa de memoria y deben fusionarse con el state dict de v5b para obtener el modelo completo; cargarlos por separado produce un modelo inválido.
- Sin datos de benchmarks ni de evaluación reproducibles en la información disponible, por lo que no puede recomendarse para producción.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada; al ser un ajuste fino sobre un modelo de 0,8B, es previsible que persista el riesgo del modelo base.
- Limitaciones de contexto e idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-0.8B conviene verificar las condiciones del modelo base.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.
- El repositorio no incluye pipeline declarado, lo que complica su integración directa con frameworks de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jommarn/Qwen3.5-0.8B-NestedMemory-v6f-wip
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint previo del proyecto (v5b): https://huggingface.co/Jommarn/Qwen3.5-0.8B-NestedMemory-v5b
