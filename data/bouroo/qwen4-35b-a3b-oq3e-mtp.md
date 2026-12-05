# bouroo/Qwen4-35B-A3B-oQ3e-mtp

## Resumen

Qwen4-35B-A3B-oQ3e-mtp es una cuantizacion mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. El checkpoint original combina 35.000 millones de parametros totales con 3.000 millones activos por token, e incorpora un codificador de vision, un modulo de prediccion multi-token (MTP) y una tabla de embeddings n-gram de gran tamano. Esta version, publicada por el usuario bouroo, aplica la herramienta de cuantizacion oQ (oMLX v0.8.5) para reducir el peso del modelo a 30,9 GB en disco con un promedio efectivo de 4,344 bits por peso.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de 35B en hardware Apple Silicon con memoria unificada, algo que el checkpoint en BF16 no permite de forma practica. La cuantizacion asigna bits por sensibilidad medida de cada capa (3, 4, 5, 6 y 8 bits) y mantiene el codificador de vision en BF16 para preservar la calidad multimodal. La tabla n-gram se cuantiza a 4 bits con grupo 32 y puede descargarse a SSD mediante la opcion SSD N-gram Offload de oMLX, reduciendo el consumo en memoria a 18,1 GB.

El modelo esta pensado para inferencia local en Mac con la libreria MLX, con soporte de texto e imagen (pipeline image-text-to-text) y licencia Apache 2.0 heredada del modelo base. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks publicados por el autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual streams; incluye codificador de vision y cabecera MTP |
| Parametros totales | 56.823.261.843 (35,038B backbone de lenguaje + 20,480B n-gram + 0,447B vision + 0,859B MTP) |
| Parametros activos | 3B (backbone de lenguaje, segun el modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3e mixta: affine 3/4/5/6/8 bits con grupo 64 o 128; n-gram affine 4 bits grupo 32; tensores restantes y vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), requiere Trust Remote Code |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos que combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuertas (Gated Residual streams). El checkpoint incluye cuatro componentes diferenciados: el backbone de lenguaje (35,038B parametros), una tabla de embeddings n-gram de 20,480B parametros, un codificador de vision de 0,447B y una cabecera de prediccion multi-token (MTP) de 0,859B. La cabecera MTP habilita decodificacion especulativa multi-token, lo que puede aumentar el throughput de generacion respecto a la decodificacion autorregresiva clasica.

La cuantizacion oQ3e asigna el numero de bits por capa segun la sensibilidad medida empiricamente, y redondea cada grupo con una matriz de importancia (1024 muestras x 512 tokens) y un reajuste de escala y sesgo por minimos cuadrados ponderados. El resultado es un promedio de 3,808 bits por peso en el backbone de lenguaje y 4,344 bits por peso en el checkpoint completo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento general en el backbone de lenguaje MoE con 3B parametros activos.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de vision incluido.
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor throughput.
- Uso de tabla de embeddings n-gram para mejorar la coherencia de secuencias largas o repetitivas (segun la nomenclatura del checkpoint).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada: al ocupar 18,1 GB con SSD N-gram Offload y 30,9 GB sin el, el modelo cabe en equipos Apple Silicon de 32 GB o mas y permite ejecutar un MoE multimodal de 35B sin GPU dedicada, usando la libreria MLX.
- Analisis de documentos con imagenes: el codificador de vision en BF16 permite procesar capturas, diagramas o formularios junto con texto en un unico prompt, util para extraccion de datos de facturas o informes escaneados en local.
- Prototipado de asistentes multimodales sin conexion: al ejecutarse en local con MLX, sirve para desarrollar y probar flujos de conversacion texto-imagen sin enviar datos a la nube, relevante en entornos con requisitos de privacidad.
- Generacion aumentada por recuperacion (RAG) sobre corpus propios: el backbone de 3B activos y la tabla n-gram permiten mantener respuestas coherentes en contextos largos, integrable en pipelines de busqueda semantica ejecutados en el mismo Mac.
- Evaluacion comparativa de cuantizaciones: al ser un checkpoint oQ3e con distribucion de bits documentada, sirve para medir la perdida de calidad frente al modelo base BF16 en tareas de vision y lenguaje, como referencia para decidir el nivel de cuantizacion en produccion.
- Investigacion sobre decodificacion especulativa: la cabecera MTP incluida permite experimentar con prediccion multi-token y medir su impacto en latencia y throughput frente a decodificacion clasica en MLX.
- Despliegue de demos interactivas en portatiles Apple: con 18,1 GB de pesos y KV cache adicional, un MacBook Pro de 36 GB o mas puede servir una demo multimodal local sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 30,9 GB (28,7 GiB) con la tabla n-gram en memoria; 18,1 GB (16,8 GiB) con SSD N-gram Offload activado. El KV cache y los buffers de ejecucion se suman a estas cifras.
- Hardware objetivo: Apple Silicon con memoria unificada. Se requiere un equipo con al menos 32 GB para el modo con offload y 48-64 GB para el modo con tabla n-gram en memoria, considerando el KV cache.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable, el checkpoint es MLX y esta pensado para Apple Silicon; no se documenta soporte en CUDA.
- Opciones de despliegue: libreria MLX y oMLX v0.8.5 o superior (necesario para SSD N-gram Offload). Requiere activar Trust Remote Code porque el tokenizador y el chat rendering ejecutan codigo Python incluido en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-mtp (este) | 56,8B totales / 3B activos | no disponible | Apache 2.0 | safetensors MLX, 4,344 bits/peso | Cuantizacion mixta oQ3e, vision en BF16, MTP y n-gram |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (backbone) | no disponible | Apache 2.0 | safetensors BF16 | Modelo original sin cuantizar; mayor peso en disco, sin offload de n-gram |
| Otras cuantizaciones MLX del mismo base | no disponible | no disponible | Apache 2.0 | MLX | No se dispone de datos de alternativas comparables en la informacion proporcionada |

No se dispone de informacion sobre otros modelos de la misma categoria con los que comparar rendimiento, contexto o throughput.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el chat rendering ejecutan codigo Python del repositorio, lo que implica un riesgo de seguridad si no se revisa el codigo antes de cargar el modelo.
- Cuantizacion agresiva: el backbone de lenguaje promedia 3,808 bits por peso, lo que puede degradar la calidad en tareas sensibles (matematicas, codigo, razonamiento largo) frente al modelo base en BF16.
- El codificador de vision se mantiene en BF16, por lo que el consumo de memoria no se reduce en esa parte.
- La tabla n-gram de 12,8 GB domina el consumo: sin SSD N-gram Offload el modelo no cabe en equipos de 32 GB.
- Riesgo de alucinacion: no se dispone de evaluaciones publicadas de fidelidad para esta cuantizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las restricciones del modelo base, que no se detallan en la informacion proporcionada.
- Solo soportado en MLX/Apple Silicon; no hay soporte documentado para CUDA, vLLM, llama.cpp u Ollama.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria de la calidad de la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bouroo/Qwen4-35B-A3B-oQ3e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Mejora oQe (PR #4930): https://github.com/jundot/omlx/pull/4930
- Refinamiento de redondeo oQe (PR #5292): https://github.com/jundot/omlx/pull/5292
