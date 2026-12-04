# Jommarn/Qwen3.5-0.8B-NestedMemory-v5d2-wip

## Resumen

Qwen3.5-0.8B-NestedMemory-v5d2-wip es un checkpoint experimental derivado de Qwen/Qwen3.5-0.8B, publicado por el usuario Jommarn dentro del proyecto NestedMemory. No se trata de un lanzamiento oficial, sino de una ejecución intermedia de investigación conservada para análisis. Su objetivo es explorar la incorporación de memoria personal a largo plazo escrita y leída dentro de la propia capa de memoria del modelo, con un tamaño fijo y sin recurrir a RAG.

El modelo parte de una base de 0,8 mil millones de parámetros, lo que lo sitúa en la gama ultraligera, apta para prototipado rápido y despliegue en hardware modesto. La innovación declarada no está en el transformer base, sino en el mecanismo de memoria anidada que el autor añade en la capa L18, según se deduce de los nombres de fichero publicados.

La relevancia de esta ficha es acotada: al tratarse de un work in progress con cero descargas y cero likes en el momento de la consulta, debe interpretarse como material de investigación reproducible más que como un modelo listo para producción. La información pública disponible es escasa y muchos parámetros técnicos no están documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-0.8B) con capa de memoria anidada experimental en L18 |
| Parametros totales | 0,8 mil millones (base); capa de memoria adicional de ~50 MB en ficheros `_mem.pt` |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en formato `.pt`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state dict (`.pt`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer de Qwen3.5-0.8B, sobre el que el autor superpone un mecanismo de memoria anidada (nested memory) localizado en la capa L18. Según la model card, la memoria personal se escribe y se lee dentro de la propia capa de memoria del modelo, con un tamaño fijo y sin componentes externos de recuperación tipo RAG. Los pesos de esa capa se publican por separado en ficheros con sufijo `_mem.pt` de aproximadamente 50 MB, que deben combinarse con el state dict base `unified_nested_L18_v5b_blank.pt` del checkpoint previo v5b mediante una actualización de diccionario en PyTorch.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. Tampoco se detalla si el transformer base fue modificado en su atención o en sus capas feed-forward, ni si se introdujeron técnicas como decodificación especulativa o atención lineal. La etiqueta `experimental` y la designación `wip` confirman que el entrenamiento no está finalizado.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base Qwen3.5-0.8B, aunque no se documentan evaluaciones específicas en esta ficha.
- Memoria personal a largo plazo integrada en la capa L18, con tamaño fijo y sin recuperación externa.
- Escritura y lectura de recuerdos dentro del propio modelo, según la descripción del proyecto NestedMemory.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados en la model card.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre memoria persistente en modelos pequeños: el checkpoint permite reproducir el experimento de memoria anidada en la capa L18 y analizar cómo evoluciona la escritura y lectura de recuerdos frente al checkpoint v5b.
- Reproducción de resultados: los ficheros de `results/` incluidos en el repositorio permiten contrastar las métricas del autor combinando `_mem.pt` con el state dict base, lo que resulta útil para validar la metodología.
- Prototipado de asistentes con memoria de usuario en hardware de consumo: al partir de 0,8B parámetros, el modelo puede ejecutarse en GPUs modestas para experimentar con memorización de preferencias sin infraestructura de RAG.
- Estudio de alternativas a RAG: sirve para comparar empíricamente una memoria interna de tamaño fijo frente a pipelines de recuperación externa en tareas de diálogo multi-turno.
- Base para fine-tuning posterior: al estar bajo Apache 2.0, puede utilizarse como punto de partida para ajustes orientados a dominios concretos con memoria personalizada.
- Docencia y divulgación: su tamaño reducido y su naturaleza experimental lo hacen adecuado para explicar mecanismos de memoria en transformers en cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que las evaluaciones se encuentran en el directorio `results/` del repositorio, pero no se incluyen cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,8B en precisión FP16 requiere aproximadamente 1,6 GB de pesos; en cuantización de 8 bits bajaría a unos 0,8 GB y en 4 bits a unos 0,4 GB, aunque no se distribuyen pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) debería poder alojar el modelo en FP16; para experimentación con lotes mayores se recomienda RTX 4090 o A100.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas con 4 GB o más, dado el tamaño del checkpoint (1,6 GB en el repositorio).
- Opciones de despliegue: al distribuirse únicamente como state dict de PyTorch, la carga requiere scripts propios en Python con PyTorch; no hay soporte directo documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-0.8B-NestedMemory-v5d2-wip | 0,8B | no disponible | Apache 2.0 | Repositorio experimental, 0 descargas |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | no disponible en esta ficha | Modelo público de referencia |
| Jommarn/Qwen3.5-0.8B-NestedMemory-v5b | 0,8B | no disponible | Apache 2.0 (presumible) | Checkpoint previo del mismo proyecto |

La comparación con alternativas de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint work in progress: no es un lanzamiento estable y puede contener pesos incompletos o inconsistencias respecto al checkpoint v5b.
- Requiere combinar manualmente `_mem.pt` con `unified_nested_L18_v5b_blank.pt`; una carga directa del repositorio no produce un modelo funcional por sí sola.
- Sin datos publicados sobre sesgos, alucinación o robustez; al derivar de Qwen3.5-0.8B, hereda los sesgos del modelo base, no documentados aquí.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento multilingüe adecuado.
- Longitud de contexto no documentada: no se recomienda su uso en tareas que requieran ventanas largas sin validación previa.
- Formato de pesos exclusivamente PyTorch: no hay conversiones a GGUF ni safetensors, lo que limita su integración en herramientas de inferencia estándar.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluación y el estado experimental desaconsejan su despliegue en producción.
- Cero descargas y cero likes en el momento de la consulta: no existe validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jommarn/Qwen3.5-0.8B-NestedMemory-v5d2-wip
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint previo del proyecto: https://huggingface.co/Jommarn/Qwen3.5-0.8B-NestedMemory-v5b
