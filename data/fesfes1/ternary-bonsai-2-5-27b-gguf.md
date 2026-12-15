# fesfes1/Ternary-Bonsai-2.5-27B-GGUF

## Resumen

Ternary Bonsai 2.5 27B es un modelo de lenguaje causal de 27.360 millones de parametros derivado de Qwen3.8-27B, publicado por Prism ML en formato GGUF y cuantizado en pesos ternarios (valores {-1, 0, +1} con una escala FP16 compartida por cada grupo de 128 pesos). El resultado es un modelo de 1,76 bits por peso que ocupa 5,93 GB frente a los 53,8 GB de la version FP16, es decir, unas nueve veces menos, manteniendo la arquitectura de atencion hibrida de Qwen3.8-27B y una ventana de contexto de 262.000 tokens.

La version 2.5 se centra en tareas agenticas y de uso de herramientas: segun la model card, iguala practicamente a la version FP16 en cinco benchmarks de tool calling (77,2 de media frente a 77,7) y alcanza el 90 % del rendimiento FP16 en programacion agentica. Se distribuye bajo licencia Apache 2.0 y esta pensado para ejecutarse en llama.cpp (CUDA, Metal, CPU, SYCL) y en MLX, con variantes MTP que incorporan una cabeza de prediccion multi-token para decodificacion especulativa.

El repositorio `fesfes1/Ternary-Bonsai-2.5-27B-GGUF` es una publicacion de terceros que empaqueta los pesos del modelo de Prism ML; no consta que el autor del repositorio sea el desarrollador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de atencion hibrida (~75 % atencion lineal / ~25 % atencion completa), MLP SwiGLU, RoPE, RMSNorm |
| Parametros totales | 27,36B (24,35B de lenguaje en 64 bloques + 0,47B de torre de vision en 27 bloques + 2,54B de embeddings y lm-head) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.000 tokens |
| Tipos de cuantizacion | Ternaria g128 (1,76 bits por peso, 5,93 GB en PTQ1_0); el pack GGUF incluye PTQ1_0 y PQ2_0, ademas de Q2_0 para llama.cpp estandar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tambien MLX en los repositorios de Prism ML |

## Arquitectura y entrenamiento

El modelo hereda de Qwen3.8-27B una arquitectura de atencion hibrida en la que aproximadamente el 75 % de las capas usan atencion lineal y el 25 % atencion completa, con MLP SwiGLU, RoPE y RMSNorm. Ademas del bloque de lenguaje (64 bloques), el modelo incluye una torre de vision de 27 bloques y un embedding/lm-head de 2,54B de parametros. La ventana de contexto es de 262.000 tokens.

La innovacion principal es el formato de pesos ternario g128: cada peso toma un valor de {-1, 0, +1} y comparte un unico factor de escala FP16 por cada grupo de 128 pesos, lo que aporta log2(3) ≈ 1,585 bits de informacion por valor. Los pesos se almacenan en una base rotada: cada matriz se transforma por bloques mediante una rotacion ortogonal de Hadamard antes de la asignacion ternaria, y el runtime aplica la transformacion equivalente a las activaciones. La rotacion se integra en los pesos almacenados en tiempo offline, por lo que no anade bits ni trafico de pesos adicional. La model card no indica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con dos niveles de esfuerzo configurables: `xhigh` (por defecto, el mas preciso) y `medium`.
- Uso de herramientas (tool calling / function calling) de nivel comparable a FP16 segun la model card.
- Trabajo agentico de horizonte largo: la version 2.5 esta optimizada para tareas multi-paso con herramientas.
- Programacion agentica: edicion de codigo y resolucion de tareas de ingenieria (SWE-bench Verified, Terminal-Bench 2.1, DeepSWE).
- Capacidad de vision: el modelo incluye una torre de vision de 27 bloques, aunque la model card no detalla las tareas multimodales soportadas.
- Decodificacion especulativa mediante variantes MTP con cabeza de prediccion multi-token (aceleracion de 1,5-1,8x en GPUs NVIDIA).
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de automatizacion de tareas de desarrollo: el modelo resuelve tareas de ingenieria de software de multiples pasos (75,6 en SWE-bench Verified y 60,1 en Terminal-Bench 2.1 segun la model card) y puede integrarse en pipelines que ejecutan comandos, leen ficheros y aplican parches con contexto de hasta 262.000 tokens.
- Atencion al cliente con uso de herramientas: con 77,2 de media en cinco benchmarks de tool calling, puede gestionar conversaciones multi-turno que consultan sistemas externos (pedidos, cuentas, tickets) manteniendo el historial completo dentro de la ventana de contexto.
- Despliegue en portatiles y equipos de sobremesa: al ocupar 5,93 GB en PTQ1_0 y ejecutarse en llama.cpp con CUDA, Metal o CPU, es viable en GPUs de consumo y en Apple Silicon, lo que permite asistentes locales sin conexion.
- Inferencia en el borde o entornos con memoria limitada: el modelo cabe en menos de 10 GB, por lo que puede desplegarse en servidores pequenos o dispositivos con memoria unificada donde un modelo de 27B en FP16 no cabria.
- Procesamiento de documentos largos: la ventana de 262.000 tokens permite analizar repositorios de codigo completos, expedientes o libros en una sola pasada sin troceado agresivo.
- Servicio de alto rendimiento con decodificacion especulativa: las variantes MTP alcanzan unos 300 tokens/s en H200 y B200 segun la model card, adecuado para aplicaciones interactivas con muchos usuarios concurrentes.
- Evaluacion e investigacion de cuantizacion extrema: el formato ternario g128 con rotacion de Hadamard es un caso de estudio reproducible para investigar el impacto de la cuantizacion de 1,76 bits en tareas agenticas.

## Benchmarks y rendimiento

| Benchmark | Ternary Bonsai 2.5 27B | Qwen3.8-27B FP16 | GSQ-RCO IQ3_XXS (1,7x mayor) |
|---|---|---|---|
| Media de tool calling (τ²-Bench, τ³-Bench, BFCL v3, BFCL v4, AppWorld) | 77,2 | 77,7 | 75,3 |
| SWE-bench Verified | 75,6 | 60,8 (Bonsai 2) | no disponible |
| Terminal-Bench 2.1 | 60,1 | 52,8 (Bonsai 2) | no disponible |
| DeepSWE | 27,0 | 0 (Bonsai 2) | no disponible |
| Media general (5 categorias, 16 benchmarks) | 82,1 | 84,3 | no disponible |
| Programacion agentica (agregado) | 90 % del rendimiento FP16 | 100 % | 54,2 frente a 55,5 en codigo |

La model card indica que la version 2.5 mejora la programacion agentica del 63 % al 90 % respecto a Bonsai 2, y que la decodificacion es entre 2,3 y 3,0 veces mas rapida que en el lanzamiento de Bonsai 2 en seis de las siete GPUs NVIDIA medidas, con unos 300 tokens/s en H200 y B200 usando MTP. No se han publicado en la informacion disponible resultados detallados por benchmark individual ni cifras de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 6 GB para los pesos en PTQ1_0 (5,93 GB) mas el espacio de la cache KV y el overhead del runtime; con contexto de 262.000 tokens la cache KV puede superar ampliamente el tamano de los pesos, por lo que conviene dimensionarla segun la longitud real de las secuencias.
- GPUs recomendadas: H200 y B200 para maximo rendimiento (unos 300 tokens/s con MTP segun la model card); cualquier GPU NVIDIA con CUDA y al menos 8-10 GB de VRAM para uso general.
- GPU de consumo: cabe en GPUs de consumo con 8 GB o mas de VRAM en la cuantizacion PTQ1_0; en Apple Silicon se ejecuta mediante Metal o MLX.
- Opciones de despliegue: llama.cpp (CUDA, Metal, CPU, SYCL) con los ficheros Q2_0 en el repositorio upstream y PTQ1_0 en revision upstream; forks de Prism ML de llama.cpp (CUDA + Metal), MLX y mlx-swift; MLX en Python y Swift.
- Latencia y throughput: 1,5-1,8x de aceleracion en decodificacion con las variantes MTP en GPUs NVIDIA; 2,3-3,0x mas rapido que en el lanzamiento de Bonsai 2 en seis de siete GPUs NVIDIA medidas; unos 300 tokens/s en H200 y B200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B | 27,36B | 262K | Ternario g128, 1,76 bits/peso, 5,93 GB (PTQ1_0) | Apache 2.0 | GGUF en este repo; MLX en repos de Prism ML |
| Qwen3.8-27B (FP16) | 27B | 262K | FP16, 53,8 GB | no disponible en la informacion | Modelo base en Hugging Face |
| GSQ-RCO IQ3_XXS | no disponible | no disponible | ~1,7x mayor que Bonsai 2.5 | no disponible | GGUF de terceros |
| Bonsai 2 27B | 27B | no disponible | Ternario g128 | Apache 2.0 | GGUF y MLX en repos de Prism ML |

Frente a la version FP16 del modelo base, Bonsai 2.5 reduce el tamano unas nueve veces con una perdida de 2,2 puntos en la media general (82,1 frente a 84,3) y de 0,5 puntos en tool calling (77,2 frente a 77,7). Frente a GSQ-RCO IQ3_XXS, que es 1,7 veces mayor, gana en tool calling (77,2 frente a 75,3) y queda ligeramente por detras en codigo (54,2 frente a 55,5).

## Limitaciones y advertencias

- La cuantizacion ternaria de 1,76 bits por peso implica una perdida medible de capacidad general: 82,1 frente a 84,3 en FP16 segun la model card.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion en la informacion disponible; como en cualquier modelo de lenguaje, conviene validar las salidas en tareas criticas.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento en castellano ni en otros idiomas distintos del ingles.
- El repositorio pertenece a un autor de terceros (`fesfes1`) con 0 descargas y 0 likes en el momento de la consulta; no consta verificacion por parte de Prism ML ni de Qwen. Para produccion conviene contrastar los pesos con los repositorios oficiales de Prism ML.
- Los ficheros PTQ1_0 requieren el fork de llama.cpp de Prism ML y estan en revision upstream; solo los Q2_0 funcionan en llama.cpp estandar.
- La cache KV para el contexto maximo de 262.000 tokens puede consumir mas memoria que los propios pesos; hay que planificar el despliegue con cuidado.
- La torre de vision esta presente en la arquitectura, pero la model card no documenta las capacidades multimodales ni los formatos de imagen admitidos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base Qwen3.8-27B.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fesfes1/Ternary-Bonsai-2.5-27B-GGUF
- Web de Prism ML: https://prismml.com
- Whitepaper de Bonsai 2.5 27B: https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-2-5-27b-whitepaper.pdf
- Whitepaper de Bonsai 2 27B: https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-2-27b-whitepaper.pdf
- Demo y ejemplos: https://github.com/PrismML-Eng/Bonsai-demo
- Fork de llama.cpp (CUDA + Metal): https://github.com/PrismML-Eng/llama.cpp
- Fork de MLX (Apple Silicon): https://github.com/PrismML-Eng/mlx
- Fork de mlx-swift (iOS/macOS): https://github.com/PrismML-Eng/mlx-swift
- Discord: https://discord.gg/prismml
