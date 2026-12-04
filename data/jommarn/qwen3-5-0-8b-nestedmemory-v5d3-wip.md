# Jommarn/Qwen3.5-0.8B-NestedMemory-v5d3-wip

## Resumen

Qwen3.5-0.8B-NestedMemory-v5d3-wip es un checkpoint experimental derivado del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario Jommarn en Hugging Face. Forma parte del proyecto NestedMemory, una línea de investigación que busca implementar memoria personal a largo plazo directamente dentro de la capa de memoria del propio modelo, con un tamano fijo y sin recurrir a RAG (retrieval-augmented generation). El autor lo describe explicitamente como un trabajo en curso y no como una release: se trata de una ejecución intermedia de investigación conservada para su análisis.

El modelo no es un modelo completo en el sentido habitual. El repositorio contiene principalmente pesos de la capa de memoria (archivos con sufijo `_mem.pt`, de unos 50 MB), que deben combinarse con el state dict del checkpoint público `unified_nested_L18_v5b_blank.pt` del proyecto para reconstruir el modelo funcional. El tamano total del repositorio es de 1,6 GB. La licencia declarada es Apache 2.0 y el modelo base es Qwen3.5-0.8B, un transformer de aproximadamente 800 millones de parametros del que no se detallan especificaciones adicionales en la informacion disponible.

La relevancia de este checkpoint es fundamentalmente investigadora: explora si un modelo compacto puede mantener y actualizar memoria persistente en una capa dedicada sin necesidad de infraestructura de recuperacion externa. Al no existir descargas ni resultados publicados de benchmarks en la informacion proporcionada, su interes practico en produccion es limitado, pero puede servir como referencia metodologica para quienes investigan memoria en modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B) con capa de memoria anidada de tamano fijo |
| Parametros totales | Aproximadamente 800 millones (heredados del modelo base; la capa de memoria anade unos 50 MB de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-0.8B, un transformer de unos 800 millones de parametros. La innovacion del proyecto NestedMemory consiste en una capa de memoria de tamano fijo que el modelo escribe y lee internamente, de modo que la memoria personal a largo plazo reside en los propios pesos de esa capa en lugar de en un indice externo recuperado mediante RAG. El checkpoint v5d3 corresponde a una ejecucion intermedia de investigacion (work in progress) del proyecto, y los pesos publicados son unicamente los de la capa de memoria; el modelo completo se obtiene actualizando el state dict del checkpoint base `unified_nested_L18_v5b_blank.pt` con el archivo `_mem.pt` correspondiente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre tecnicas adicionales de decodificacion o atencion. El autor indica que los resultados de evaluacion estan en el directorio `results/` del repositorio, pero no se han proporcionado sus valores.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.5-0.8B.
- Memoria personal a largo plazo escrita y leida dentro de una capa de memoria de tamano fijo, sin RAG.
- Actualizacion del estado de memoria mediante la combinacion de pesos (`_mem.pt`) sobre el checkpoint base.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre memoria en modelos de lenguaje: el checkpoint permite reproducir y analizar el comportamiento de una capa de memoria de tamano fijo frente a enfoques basados en RAG, combinando `_mem.pt` con el state dict base.
- Experimentos de memoria personal persistente: util para estudiar como un modelo de 0,8B retiene y actualiza informacion de usuario a lo largo de sesiones sin infraestructura de recuperacion externa.
- Reproducibilidad de resultados academicos: el directorio `results/` del repositorio facilita la comparacion con ejecuciones previas del proyecto NestedMemory.
- Prototipado en entornos con recursos limitados: al partir de un modelo de 800 millones de parametros, puede ejecutarse en hardware modesto para pruebas de concepto de memoria interna.
- Analisis de degradacion y estabilidad: al ser un checkpoint intermedio, sirve para estudiar la evolucion de la capa de memoria entre versiones del proyecto (v5b frente a v5d3).
- Base para fine-tuning posterior: el state dict combinado puede servir como punto de partida para nuevas ejecuciones del proyecto, siempre con fines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona que los resultados de evaluacion se encuentran en el directorio `results/` del repositorio, pero no se han proporcionado sus valores numericos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del modelo base (aproximadamente 800 millones de parametros), en precision FP16 requeriria del orden de 1,6 GB solo para pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: no disponible; al distribuirse solo en formato PyTorch (`.pt`) y requerir la combinacion con un state dict externo, no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-NestedMemory-v5d3-wip | ~0,8B | No disponible | Apache 2.0 | Pesos parciales (`_mem.pt`) | Checkpoint experimental de investigacion |
| Qwen3.5-0.8B (modelo base) | ~0,8B | No disponible | No disponible | Modelo completo público | Sin capa de memoria anidada |
| NestedMemory-v5b (mismo proyecto) | ~0,8B | No disponible | Apache 2.0 | State dict base `unified_nested_L18_v5b_blank.pt` | Version previa del proyecto |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental y work in progress: el propio autor lo califica como "not a release"; no debe usarse en produccion.
- Distribucion incompleta: solo se publican los pesos de la capa de memoria; es imprescindible combinar con el state dict `unified_nested_L18_v5b_blank.pt` para obtener un modelo funcional.
- Sin datos de evaluacion publicados en la informacion disponible: no es posible verificar calidad, sesgos ni robustez.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no se han publicado analisis especificos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial segun los terminos de dicha licencia, aunque el caracter experimental del checkpoint desaconseja cualquier despliegue real.
- Sin descargas ni validacion comunitaria: cero descargas y cero likes en el momento de la consulta, lo que reduce la evidencia externa sobre su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jommarn/Qwen3.5-0.8B-NestedMemory-v5d3-wip
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint base del proyecto (referenciado en la model card): `Jommarn/Qwen3.5-0.8B-NestedMemory-v5b/unified_nested_L18_v5b_blank.pt`
- Resultados de evaluacion: directorio `results/` del repositorio del modelo
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada
