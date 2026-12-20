# brainworkup/Nanbeige4.3-3B-oQ8e

## Resumen

Nanbeige4.3-3B-oQ8e es una cuantización de precisión mixta del modelo Nanbeige 4.3 de 3B parámetros, publicada por el usuario brainworkup en Hugging Face. La cuantización se ha realizado con la herramienta oQ (oMLX v0.8.7), un esquema de cuantización mixta orientada al ecosistema MLX de Apple, lo que permite ejecutar el modelo en hardware con memoria unificada de Apple Silicon. El checkpoint resultante ocupa 4,431 GB (4,126 GiB) y se almacena en formato safetensors con un promedio efectivo de 8,500 bits por peso, lo que lo sitúa entre una cuantización de 8 bits y un modelo en bf16.

La relevancia de esta ficha radica en que se trata de una conversión comunitaria (0 descargas, 0 likes en el momento de la consulta) de un modelo base de terceros, con metadatos incompletos: no se declara licencia, ni idiomas, ni pipeline. El repositorio incluye código personalizado (`custom_code`) y requiere la librería `mlx`, por lo que no es directamente portable a otros runtimes sin reconversión.

Al tratarse de una cuantización derivada, las capacidades del modelo son las del Nanbeige 4.3-3B original; esta ficha documenta exclusivamente los datos verificables del checkpoint publicado y marca como "no disponible" todo lo que no aparece en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nanbeige 4.3; arquitectura no documentada en la model card) |
| Parámetros totales | 4,170B (pesos lógicos según la model card; el recuento de parámetros del repo no está verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Afine 8-bit con grupo de 64 (99,997% de los pesos) y BF16 (0,003%); promedio efectivo 8,500 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `mlx`, con `custom_code`) |
| Tamaño del repositorio | 4,5 GB (checkpoint: 4,431 GB / 4,126 GiB) |
| Fecha de creación | 2026-12-20 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base Nanbeige 4.3-3B: no se especifica si es un transformer denso, MoE, SSM o híbrido, ni el número de capas, dimensión oculta o mecanismo de atención. Tampoco se documentan los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF, DPO u otras técnicas de alineación). Toda esta información debe consultarse en la ficha del modelo base original, que no forma parte de la información proporcionada.

Lo único documentado es el proceso de cuantización: se aplicó oQ (oMLX v0.8.7), un esquema de cuantización mixta que asigna 8 bits con grupo de 64 a prácticamente la totalidad de los pesos lógicos (4,170B, el 99,997%) y mantiene en BF16 un 0,003%. El resultado es un promedio efectivo de 8,500 bits por peso y un almacenamiento total de 4,126 GiB. El checkpoint está etiquetado con `custom_code`, lo que implica que la carga requiere código específico incluido en el repositorio y no es compatible con cargadores genéricos de safetensors.

## Capacidades

- Generación de texto: capacidad esperable del modelo base, no documentada en la model card.
- Razonamiento, código y matemáticas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución en Apple Silicon mediante MLX: sí, es la única capacidad confirmada por la librería declarada (`mlx`).

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint está empaquetado para MLX y ocupa 4,126 GiB, por lo que puede cargarse en equipos con memoria unificada de 8 GB o más, usando el runtime de Apple en lugar de CUDA.
- Evaluación de esquemas de cuantización mixta: el reparto 8-bit/grupo 64 con un 0,003% en BF16 permite estudiar el compromiso entre tamaño y fidelidad frente al modelo base en bf16.
- Prototipado de aplicaciones de texto en entornos de desarrollo macOS: al no requerir GPU dedicada, sirve para pruebas rápidas de pipelines de generación antes de desplegar en servidores.
- Investigación sobre modelos de 3-4B parámetros: útil como punto de comparación en estudios de eficiencia de memoria y latencia en hardware de consumo.
- Integración en flujos de trabajo con oMLX: el checkpoint se generó con oMLX v0.8.7 y puede reutilizarse con las mismas herramientas de conversión y carga.
- Base para reconversión a otros formatos: los pesos safetensors pueden servir de partida para generar versiones GGUF u otras cuantizaciones, siempre que se resuelva el `custom_code` del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 4,126 GiB de pesos en disco; en memoria unificada de Apple Silicon se necesita al menos esa cantidad más el overhead de KV cache y activaciones (no documentado). No se infiere VRAM a partir del recuento de parámetros no verificado.
- GPU recomendadas: no disponible; el formato MLX está orientado a Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra). No hay soporte CUDA documentado para este checkpoint.
- ¿Cabe en GPU de consumo? En Apple Silicon con 8 GB o más de memoria unificada, previsiblemente sí; en GPUs NVIDIA de consumo no es directamente utilizable sin reconversión.
- Opciones de despliegue: MLX (librería declarada) y oMLX v0.8.7 (herramienta de cuantización). vLLM, llama.cpp, Ollama y TGI no están soportados de forma nativa para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparación rigurosa. La siguiente tabla recoge únicamente los datos verificables del checkpoint frente a la referencia genérica del modelo sin cuantizar:

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-oQ8e | 4,170B (lógicos) | no disponible | 8-bit afine, grupo 64 (8,500 bits/peso) | no disponible | Hugging Face, MLX |
| Nanbeige 4.3-3B (base) | no disponible en la información | no disponible | bf16 (presumible) | no disponible | no disponible en la información |

No se identifican alternativas comparables con datos suficientes en la información proporcionada.

## Limitaciones y advertencias

- Metadatos incompletos: la model card no declara licencia, idiomas, pipeline ni arquitectura; no debe asumirse ningún uso comercial permitido sin verificar la licencia del modelo base.
- Repositorio comunitario sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la confianza en su validación por terceros.
- Dependencia de `custom_code`: la carga requiere código incluido en el repositorio; auditar dicho código antes de ejecutarlo en producción.
- Exclusividad de runtime: el formato MLX limita el despliegue a Apple Silicon; no es directamente ejecutable en servidores con GPUs NVIDIA.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse empíricamente antes de usar el modelo en aplicaciones sensibles.
- Contexto e idiomas desconocidos: no se puede garantizar el comportamiento en ventanas largas ni en castellano.
- Cuantización de 8 bits: introduce una pérdida de fidelidad frente al modelo en bf16 que no ha sido medida ni publicada.
- Fecha de creación futura (2026-12-20): conviene verificar la procedencia y la integridad del repositorio antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/brainworkup/Nanbeige4.3-3B-oQ8e
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
- Modelo base Nanbeige 4.3-3B: no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
