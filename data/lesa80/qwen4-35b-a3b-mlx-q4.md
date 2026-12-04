# lesa80/Qwen4-35B-A3B-MLX-Q4

## Resumen

Qwen4-35B-A3B-MLX-Q4 es una cuantización de 4 bits en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario lesa80 para su ejecución en hardware Apple Silicon. El modelo base, de arquitectura MoE (mixture of experts) con capacidades de visión y lenguaje, ha sido convertido mediante cuantización afín de 4 bits conservando los pesos de visión en BF16, los expertos del MoE y los embeddings n-gram. El resultado ocupa 32,72 GiB en disco (35,2 GB de repositorio) y está pensado para inferencia local en Macs con chip de la serie M.

La relevancia de esta ficha radica en que permite ejecutar un modelo de gran tamaño (55.964.637.075 parámetros totales según los safetensors) en equipos de consumo de Apple, algo inviable con los pesos originales en BF16. La cuantización mantiene la torre de visión y la cabeza MTP (multi-token prediction) en BF16, lo que preserva la calidad del pipeline image-text-to-text mientras reduce el coste de memoria del backbone lingüístico.

El modelo se distribuye bajo licencia Apache 2.0 y depende de la librería MLX, con soporte declarado para MLX-VLM y vMLX. La verificación de inferencia de texto e imagen se realizó en un Apple M5 Max con MLX-VLM 0.8.2 y vMLX 1.6.88. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con torre de visión; tipo `qwen4_moe`, formato MLX |
| Parametros totales | 55.964.637.075 (según safetensors) |
| Parametros activos | 3B (según el nombre del modelo base, no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine MLX; pesos de visión en BF16; cabeza MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 32,72 GiB; repositorio de 35,2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con un total de aproximadamente 56.000 millones de parámetros y, según la nomenclatura del modelo, unos 3.000 millones de parámetros activos por token. Incluye una torre de visión que lo habilita para tareas image-text-to-text, así como embeddings n-gram y una cabeza MTP (multi-token prediction) orientada a decodificación especulativa. La cuantización realizada por lesa80 aplica cuantización afín de 4 bits a los pesos del backbone y de los expertos, manteniendo la torre de visión y la cabeza MTP en BF16 para preservar la calidad multimodal y la decodificación predictiva.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones de atención más allá de la mención a `qwen4_moe` como tipo de arquitectura en el runtime MLX.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `conversational`).
- Comprensión de imágenes y respuesta en texto (pipeline `image-text-to-text`).
- Razonamiento y respuesta a partir de entradas multimodales (imagen + texto).
- Decodificación con cabeza MTP (multi-token prediction), que requiere soporte de runtime para `qwen4_moe`.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Modo thinking explícito: no disponible en la información.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede procesar imágenes y texto en un Apple Silicon con suficiente memoria unificada, útil para prototipos de asistentes que describen capturas, diagramas o documentos escaneados sin enviar datos a la nube.
- Análisis de documentos con imágenes: al conservar la torre de visión en BF16, es adecuado para extraer información de capturas, gráficos o formularios en flujos de trabajo locales de investigación.
- Desarrollo y pruebas en Apple Silicon: sirve como banco de pruebas para pipelines MLX-VLM y vMLX, verificando la compatibilidad de `qwen4_moe` y la decodificación MTP antes de desplegar en producción.
- Prototipado de agentes multimodales: la ventana de contexto no está documentada, por lo que se usaría en conversaciones de longitud moderada con entradas de imagen puntuales.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad entre el modelo base BF16 y esta versión de 4 bits en tareas de visión y lenguaje.
- Inferencia privada en estación de trabajo: al ejecutarse localmente, permite tratar datos sensibles (imágenes médicas, documentos internos) sin salida a servicios externos, siempre que el hardware cumpla los requisitos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 32,72 GiB, por lo que se recomienda un equipo con al menos 48 GB de memoria unificada para dejar margen a KV cache y overhead del runtime; 64 GB o más es aconsejable para contextos largos.
- GPU recomendadas: Apple Silicon de gama alta (M5 Max verificado por el autor; se espera compatibilidad con M-series con memoria suficiente). No aplica a GPU NVIDIA/AMD en esta cuantización MLX.
- Cabe en GPU de consumo: solo en equipos Apple con memoria unificada alta; no cabe en GPUs de consumo con 8-24 GB de VRAM.
- Opciones de despliegue: MLX-VLM 0.8.2, vMLX 1.6.88 y el lanzador de compatibilidad incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-Q4 (esta ficha) | 55.964.637.075 totales; ~3B activos | no disponible | apache-2.0 | Hugging Face, formato MLX 4-bit |
| Qwen/Qwen4-35B-A3B (base) | 55.964.637.075 totales; ~3B activos | no disponible | apache-2.0 | Hugging Face, pesos originales |
| Otras cuantizaciones del mismo base | no disponible | no disponible | apache-2.0 (presumible) | no disponible |

No se dispone de información sobre modelos alternativos comparables en la búsqueda proporcionada; la comparativa se limita al modelo base y a esta cuantización.

## Limitaciones y advertencias

- Es una cuantización de 4 bits: puede producir degradación de calidad frente al modelo base en tareas sensibles a precisión numérica, aunque la torre de visión y la cabeza MTP se mantienen en BF16.
- Requiere soporte de runtime para `qwen4_moe`; sin él, la decodificación MTP no funcionará.
- Dependencia exclusiva del ecosistema MLX y Apple Silicon; no es portable a CUDA ni a otros backends sin reconversión.
- Sin datos publicados de benchmarks, sesgos, idiomas ni alucinación; no se puede evaluar su robustez en producción a partir de la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de validación independiente.
- El tamaño de 32,72 GiB impide su ejecución en equipos con menos de ~48 GB de memoria unificada.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/lesa80/Qwen4-35B-A3B-MLX-Q4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del modelo base referenciada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
