# florent1levrai/300M-Disaster

## Resumen

Disaster-300M es un modelo de lenguaje de 300 millones de parámetros publicado por el usuario florent1levrai en Hugging Face bajo licencia MIT. A diferencia de la mayoría de proyectos de IA, su objetivo declarado no es ofrecer un asistente útil o fiable, sino servir como modelo deliberadamente mediocre con fines de entretenimiento. La model card lo describe explícitamente como un "joke-model" y advierte de que no debe esperarse razonamiento lógico, respuestas útiles ni conversaciones coherentes.

El modelo se distribuye en formato safetensors y GGUF, con un total real de 300.555.264 parámetros y un tamaño de repositorio de 1,8 GB. Está etiquetado como compatible con endpoints y con la arquitectura llama, aunque no se especifican detalles sobre la longitud de contexto, los idiomas soportados ni el proceso de entrenamiento.

Su relevancia es limitada desde el punto de vista técnico o de producción: se trata de una pieza de experimentación y humor, no de una herramienta para tareas reales. Esta ficha lo documenta con rigor precisamente para dejar claro qué es y qué no es, y para que ningún equipo lo confunda con un modelo desplegable en entornos serios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | llama (según tags; detalles no disponibles) |
| Parámetros totales | 300.555.264 |
| Parámetros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF disponible (variantes concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La información disponible indica que el modelo sigue la arquitectura llama, con 300 millones de parámetros totales, pero no se detalla el número de capas, la dimensión del modelo, el número de cabezas de atención ni la longitud de contexto. Tampoco se especifica si emplea atención estándar o alguna variante, ni si incorpora innovaciones técnicas como decodificación especulativa o atención lineal.

No hay datos sobre el corpus de entrenamiento: se desconoce el número de tokens, la composición del dataset, si hubo fases de ajuste supervisado, RLHF o DPO, y si el entrenamiento fue desde cero o un fine-tuning sobre una base existente. La model card no menciona ningún proceso de alineación ni evaluación sistemática, lo que es coherente con su naturaleza de modelo de broma.

## Capacidades

- Generación de texto libre, con resultados descritos por el autor como potencialmente sin sentido e impredecibles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles (no se declaran idiomas).
- No se documenta modo thinking, visión, audio ni ninguna capacidad especial.
- El propio autor advierte de que no deben esperarse respuestas útiles, razonamiento lógico ni conversaciones con sentido.

## Casos de uso

- Pruebas de humo de infraestructura: sirve para validar pipelines de carga de safetensors o GGUF, servidores de inferencia y endpoints sin consumir recursos de modelos grandes, dado su tamaño reducido de 300M.
- Docencia y divulgación: útil para mostrar en clase o charlas qué aspecto tiene un modelo de lenguaje mal entrenado y contrastarlo con modelos alineados.
- Investigación sobre detección de texto generado: puede emplearse como ejemplo de salida de baja calidad para calibrar clasificadores o filtros.
- Pruebas de robustez de aplicaciones: permite verificar cómo se comporta un front-end o un sistema de moderación ante respuestas incoherentes o sin sentido.
- Experimentación con cuantización: al ofrecer pesos en GGUF, sirve para probar flujos de conversión y despliegue en llama.cpp u Ollama con un modelo pequeño.
- Entretenimiento y demos: adecuado para demostraciones informales o proyectos de humor donde la imprevisibilidad es parte del atractivo.
- Benchmarking de latencia en hardware modesto: su tamaño permite medir throughput en GPUs de gama baja o incluso en CPU como referencia base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en FP16, unos 0,6 GB para los pesos (300M parámetros × 2 bytes); en cuantización de 4 bits, del orden de 0,15-0,2 GB, más el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o incluso una GTX 1650 pueden alojarlo con holgura.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, y también en CPU.
- Opciones de despliegue: llama.cpp y Ollama por la disponibilidad de GGUF; también es posible cargarlo con transformers en Python a partir de los safetensors. vLLM y TGI no están confirmados para esta arquitectura concreta.
- Latencia y throughput: no disponibles; por tamaño, se espera una latencia muy baja en hardware consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Disaster-300M | 300M | no disponible | MIT | Hugging Face | Modelo de broma, sin benchmarks |
| SmolLM2-360M (HuggingFaceTB) | 360M | 8K (según su model card) | Apache 2.0 | Hugging Face | Modelo pequeño con entrenamiento documentado |
| Qwen2.5-0.5B | 500M | 32K (según su model card) | Apache 2.0 | Hugging Face | Modelo pequeño orientado a uso real |
| TinyLlama-1.1B | 1,1B | 2K (según su model card) | Apache 2.0 | Hugging Face | Referencia de modelos pequeños con benchmarks |

La comparación es desigual por diseño: los alternativos están pensados para uso real y publican evaluaciones, mientras que Disaster-300M renuncia explícitamente a cualquier expectativa de calidad. Los datos de contexto y licencia de los modelos alternativos provienen de sus respectivas model cards públicas.

## Limitaciones y advertencias

- El autor declara que el modelo es intencionadamente malo: las respuestas pueden ser incoherentes, sin sentido o impredecibles.
- No apto para producción ni para tareas que requieran fiabilidad, razonamiento o precisión factual.
- Riesgo elevado de alucinación y de contenido sin sentido por diseño, no como defecto corregible.
- No se documentan idiomas soportados, por lo que el comportamiento multilingüe es desconocido.
- No se documenta la longitud de contexto, lo que impide planificar conversaciones multi-turno o documentos largos.
- Sesgos conocidos: no disponibles; al no documentarse el dataset de entrenamiento, no puede evaluarse su sesgo.
- Licencia MIT: permite uso comercial y modificación, pero eso no implica idoneidad técnica; el uso comercial de un modelo de broma no está recomendado.
- No hay benchmarks ni evaluaciones publicadas, por lo que cualquier decisión basada en rendimiento carece de base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/florent1levrai/300M-Disaster
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
