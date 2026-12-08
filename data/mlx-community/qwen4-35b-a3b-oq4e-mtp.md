# mlx-community/Qwen4-35B-A3B-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-mtp es una cuantizacion de precision mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, desarrollada por la comunidad mlx-community para su ejecucion en hardware Apple Silicon. El modelo base es un mixture-of-experts (MoE) vision-lenguaje de 35B parametros con 3B activos, que combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuertas (Gated Residual streams). Esta version anade una tabla de embeddings n-gram de 20B parametros y un modulo de prediccion multi-token (MTP) de 2B, lo que eleva el total del checkpoint a 56.823B parametros.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo multimodal de gran tamano en equipos Apple Silicon con requisitos de memoria moderados: 35,2 GB en memoria con la tabla n-gram cargada, o 22,4 GB con la opcion de offload de la tabla n-gram a SSD. La cuantizacion oQ4e aplica precision mixta (4, 6 y 8 bits segun la sensibilidad medida de cada capa), con un promedio efectivo de 4,958 bits por peso para el checkpoint completo y 4,797 bits para el backbone de lenguaje.

El checkpoint se publico el 4 de diciembre de 2026 y se actualizo el 7 de diciembre de 2026 con los nuevos pesos MTP del modelo base, manteniendo las mismas salidas pero acelerando la decodificacion especulativa. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) vision-lenguaje con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual streams; incluye tabla de embeddings n-gram y modulo MTP |
| Parametros totales | 56.823.261.843 (35,038B backbone de lenguaje + 20,480B embedding n-gram + 0,447B vision encoder + 0,859B MTP head) |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e mixed-precision: affine 4-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16; n-gram affine 4-bit grupo 32; promedio efectivo 4,958 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 50,2 GB; almacenamiento real 35,215 GB / 32,797 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE vision-lenguaje que combina Gated DeltaNet (una variante de atencion lineal con estado recurrente) con Qwen Sparse Attention (QSA) y flujos residuales con compuertas. El checkpoint cuantizado incluye cuatro componentes: el backbone de lenguaje (35,038B parametros), una tabla de embeddings n-gram de 20,480B parametros, un vision encoder de 0,447B parametros y una cabeza MTP de 0,859B parametros. La tabla n-gram actua como memoria de recuperacion de secuencias y el modulo MTP habilita decodificacion especulativa multi-token.

La cuantizacion se realizo con oQ (oMLX v0.8.5), que asigna bits por sensibilidad medida de cada capa y redondea cada grupo con una matriz de importancia (1024 muestras x 512 tokens) y un reajuste por minimos cuadrados ponderados de escala y sesgo. Los tensores no cuantizados, incluido el vision encoder, se almacenan en BF16. La tabla n-gram tiene su propia politica de cuantizacion (minimo 4 bits) fuera del presupuesto de bits de los pesos residentes. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE con 3B parametros activos por token.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias al vision encoder incluido en el checkpoint.
- Decodificacion especulativa multi-token (MTP) para acelerar la inferencia.
- Recuperacion mediante tabla de embeddings n-gram de 20B parametros, con opcion de offload a SSD.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local multimodal en Apple Silicon: el checkpoint esta disenado para MLX y permite ejecutar un modelo vision-lenguaje de 35B (3B activos) en un Mac con 32 GB o mas de memoria unificada, usando la opcion de offload de la tabla n-gram para reducir el uso a 22,4 GB.
- Analisis de documentos con imagenes: al combinar vision encoder y backbone de lenguaje, el modelo puede procesar capturas, diagramas o formularios junto con instrucciones textuales en un unico pipeline image-text-to-text.
- Prototipado de asistentes conversacionales: la ventana de contexto no esta documentada, pero la tabla n-gram y el modulo MTP estan pensados para acelerar la generacion en conversaciones multi-turno sobre hardware de consumo.
- Generacion asistida por recuperacion de secuencias: la tabla n-gram de 20B parametros actua como memoria de recuperacion para tareas con patrones repetitivos o dominios acotados, sin cargar toda la tabla en memoria si se activa el offload a SSD.
- Evaluacion de tecnicas de cuantizacion: el checkpoint documenta con detalle la distribucion de bits por capa, lo que lo hace util para investigar el impacto de la precision mixta en modelos MoE multimodales.
- Despliegue en entornos con memoria limitada: con 22,4 GB de pesos en memoria (modo SSD N-gram Offload) mas KV cache, cabe en equipos Apple de gama alta y permite experimentar con un MoE de 35B sin GPUs dedicadas.
- Aceleracion de pipelines de generacion: el modulo MTP actualizado el 7 de diciembre de 2026 mantiene las salidas y acelera la decodificacion especulativa, util en aplicaciones interactivas donde la latencia importa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 35,2 GB / 32,8 GiB con la tabla n-gram en memoria (modo por defecto); 22,4 GB / 20,9 GiB con SSD N-gram Offload activado. El KV cache y los buffers de ejecucion se suman a estas cifras.
- Hardware recomendado: equipos Apple Silicon con memoria unificada suficiente (32 GB o mas para el modo por defecto; 24 GB o mas con offload). No esta pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: no aplica directamente, ya que el formato es MLX para Apple Silicon; en Mac con chip de la familia M es viable con la memoria indicada.
- Opciones de despliegue: MLX y oMLX (v0.8.5 o superior); requiere Trust Remote Code activado porque el tokenizer y el chat rendering ejecutan codigo Python incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el modulo MTP actualizado mejora la velocidad de decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-mtp | 56,823B (35B base + 20B n-gram + 2B MTP) | 3B | no disponible | Apache 2.0 | safetensors MLX | Cuantizacion oQ4e, vision-lenguaje, MTP |
| Qwen/Qwen4-35B-A3B | 35B base | 3B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar, sin tabla n-gram ni MTP |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizer y el chat rendering ejecutan codigo Python del repositorio, lo que implica un riesgo de seguridad si no se confia en el origen.
- Exclusivo para MLX: no es desplegable en vLLM, llama.cpp, Ollama ni TGI, lo que limita su uso a hardware Apple Silicon.
- La tabla n-gram de 12,8 GB domina el uso de memoria; sin offload a SSD el modelo necesita unos 35 GB solo para pesos, mas KV cache.
- La cuantizacion a 4 bits en la mayor parte del backbone puede degradar la calidad frente al modelo BF16 original, aunque no se aportan metricas comparativas.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del modelo original Qwen/Qwen4-35B-A3B.
- El checkpoint se actualizo el 7 de diciembre de 2026 solo en la cabeza MTP; versiones anteriores pueden tener velocidades de decodificacion distintas.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
- Pull request oQe mejorado: https://github.com/jundot/omlx/pull/4930
- Pull request refinamiento de redondeo oQe: https://github.com/jundot/omlx/pull/5292
