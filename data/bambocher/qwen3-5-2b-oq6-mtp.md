# bambocher/Qwen3.5-2B-oQ6-mtp

## Resumen

Qwen3.5-2B-oQ6-mtp es una cuantización mixta del modelo Qwen3.5-2B, publicada por el usuario bambocher en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos orientada a la inferencia eficiente en hardware Apple Silicon mediante MLX. El checkpoint combina capas en 6 bits afines, 8 bits afines y BF16, con un promedio efectivo de 8,090 bits por peso, lo que reduce el almacenamiento a 2,142 GiB para los 2.274 millones de parámetros lógicos.

El modelo base Qwen3.5-2B pertenece a la familia Qwen 3.5 de Alibaba, de la que no se aportan detalles en la información disponible. La ficha del checkpoint indica que incluye tres componentes diferenciados: el modelo de lenguaje (1,882B parámetros lógicos), un módulo de visión (0,331B) y una cabeza MTP (multi-token prediction, 0,061B). Esta última es una innovación orientada a la decodificación especulativa, que permite predecir varios tokens por paso y acelerar la generación.

Su relevancia actual es doble: por un lado, demuestra el ecosistema de cuantización comunitaria sobre MLX para modelos pequeños con capacidades multimodales y decodificación especulativa; por otro, su tamaño compacto (2,3 GB en disco) lo hace desplegable en equipos con memoria unificada modesta. La licencia no está declarada en la información disponible, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5) con cabeza MTP y módulo de visión |
| Parametros totales | 2.274.069.824 (2,274B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta oQ: affine 6-bit grupo 64, affine 8-bit grupo 64 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería mlx) |
| Bits efectivos por peso | 8,090 (promedio del checkpoint) |
| Tamano en disco | 2,142 GiB de pesos (repo de 4,6 GB) |
| Componentes | LM 1,882B / Vision 0,331B / MTP head 0,061B |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su pertenencia a la familia Qwen 3.5 y de la presencia de un módulo de visión y una cabeza MTP. La cabeza MTP (multi-token prediction) es un componente de decodificación especulativa que predice varios tokens futuros en paralelo para acelerar la inferencia, y en este checkpoint ocupa 0,061B parámetros lógicos almacenados en 0,057 GiB.

El proceso de cuantización sí está documentado: se realizó con oQ de oMLX v0.7.3, una técnica de precisión mixta que asigna distintos formatos según la sensibilidad de cada tensor. El 76,621% de los pesos lógicos (1,742B) se almacena en affine 6-bit con grupo 64 (6,50 bits/peso efectivos), el 8,412% (0,191B) en affine 8-bit (8,50 bits/peso) y el 14,967% (0,340B) se mantiene en BF16 (16 bits/peso). No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: el modelo base Qwen 3.5 está orientado a tareas de lenguaje general, aunque la información disponible no detalla capacidades específicas.
- Procesamiento de visión: el checkpoint incluye un módulo de visión de 0,331B parámetros, lo que indica soporte de entrada multimodal de imágenes.
- Decodificación especulativa: la cabeza MTP permite generar varios tokens por paso, reduciendo la latencia en comparación con la decodificación autorregresiva estándar.
- Inferencia en Apple Silicon: la librería MLX y el formato de cuantización están optimizados para memoria unificada de chips Apple (M1, M2, M3, M4 y posteriores).
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Prototipado local en Mac: el checkpoint ocupa 2,142 GiB y se ejecuta con MLX, por lo que permite probar un modelo multimodal de 2,3B parámetros en un MacBook con 16 GB de memoria unificada sin depender de la nube.
- Asistentes de escritorio con entrada de imágenes: el módulo de visión integrado permite construir aplicaciones que reciban capturas de pantalla o fotos y generen descripciones o respuestas textuales, todo en local.
- Generación de texto de baja latencia: la cabeza MTP acelera la decodificación, lo que resulta adecuado para aplicaciones interactivas donde la latencia por token es crítica, como autocompletado o chat en tiempo real.
- Investigación en cuantización: el checkpoint sirve como caso de estudio de la técnica oQ de oMLX, con una distribución documentada de bits por componente, útil para comparar estrategias de precisión mixta.
- Evaluación de decodificación especulativa: la separación explícita de la cabeza MTP permite medir su impacto en throughput frente a la decodificación estándar en hardware Apple.
- Experimentación educativa: su tamaño reducido y su licencia no declarada lo hacen apto para entornos de aprendizaje y pruebas académicas, no para producción comercial sin aclarar antes la licencia.
- Prototipos de pipelines multimodales: combinando el LM y el módulo de visión se pueden construir demos de captioning o respuesta a preguntas sobre imágenes en un solo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 2,142 GiB; con overhead de activaciones y contexto, se recomienda un mínimo de 6-8 GB de memoria unificada para inferencia cómoda.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX. No se indica compatibilidad con CUDA ni con GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier Mac con al menos 8 GB de memoria unificada; el tamaño es también compatible con GPUs de consumo con 8 GB o más si se convirtieran los pesos a otro runtime, aunque no se documenta esa ruta.
- Opciones de despliegue: MLX y oMLX son las vías documentadas. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles; la cabeza MTP está diseñada para reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-2B-oQ6-mtp | 2,274B | no disponible | Sí (0,331B) | no disponible | safetensors MLX |
| Qwen3.5-2B (base) | ~2B | no disponible | no disponible | no disponible | no disponible |
| Qwen2.5-VL-3B | ~3B | no disponible | Sí | no disponible | safetensors |
| SmolVLM-2B | ~2B | no disponible | Sí | no disponible | safetensors |

No se dispone de datos de rendimiento comparables para estos modelos en la información proporcionada; la comparativa se limita a parámetros y disponibilidad de visión.

## Limitaciones y advertencias

- Licencia no declarada: no se puede garantizar el uso comercial del checkpoint ni del modelo base sin consultar la licencia original de Qwen 3.5.
- Idiomas no declarados: se desconoce el soporte multilingüe real del modelo base.
- Contexto no declarado: se desconoce la ventana de contexto máxima, lo que impide planificar aplicaciones con documentos largos.
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño; no se han publicado evaluaciones de fidelidad.
- Cuantización agresiva: el 76,6% de los pesos está en 6 bits, lo que puede degradar tareas de precisión numérica o razonamiento complejo frente al modelo en BF16.
- Dependencia de MLX: el checkpoint está empaquetado para MLX; usarlo en otros runtimes requiere conversión y no está documentado.
- Repo pequeño y sin tracción: 38 descargas y 0 likes en la fecha de consulta, lo que implica poca validación comunitaria.
- Actualización reciente: la model card indica una recuantización el 2026-11-12 con oMLX v0.7.3; las copias anteriores deben descartarse.
- Sin datos de benchmarks: no hay evidencia publicada de calidad o rendimiento que respalde su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/bambocher/Qwen3.5-2B-oQ6-mtp
- Repositorio oMLX (herramienta de cuantización): https://github.com/jundot/omlx
