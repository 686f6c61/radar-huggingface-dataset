# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-5bit

## Resumen

Qwen3.8-Flash-Next-heretic-Magma-MLX-5bit es una cuantizacion comunitaria de 5 bits del modelo trohrbaugh/Qwen3.8-Flash-Next-heretic-2, que a su vez es una version "abliterated" (decensurada) de Qwen/Qwen3.8-Flash-Next. El autor de esta ficha es darrellbest, que no tiene relacion con Qwen, Alibaba ni con los autores de Heretic. El modelo conserva la arquitectura original de Qwen3.8-Flash-Next (denominada qwen4_exp en el layout de MLX) y pesa 128.799.735.699 parametros totales, con un repositorio de 191,6 GB.

La particularidad tecnica de esta publicacion es doble. Por un lado, aplica la tecnica de abliteration mediante la herramienta Heretic (fork personalizado v1.3.0+custom), que modifica unicamente 26 tensores del modelo original: los `down_proj` de expertos y expertos compartidos de las capas 31-35 y las proyecciones de salida de atencion (`o_proj` / `out_proj` de atencion lineal) de las capas 32-47. Por otro, ofrece una cuantizacion uniforme de 5 bits con grupo 64 ponderada por imatrix, en el layout `qwen4_exp` de mlx-serve, pensada para ejecutarse en Apple Silicon mediante MLX.

El modelo es relevante para quienes necesitan ejecutar un modelo de gran tamano en hardware Apple con un nivel de censura reducido, aunque su naturaleza abliterated implica que cumple solicitudes daninas con mucha mas frecuencia que el original, lo que traslada toda la responsabilidad de uso al operador. Incluye la tabla n-gram (PLE) completa en BF16 de 102 GB como fichero `ngram_table.bin`, mapeada en memoria y leida por filas, de modo que consume disco y no memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_exp (layout MLX de mlx-serve); transformer con atencion lineal y expertos (MoE) segun los tensores descritos |
| Parametros totales | 128.799.735.699 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits uniforme, grupo 64, ponderada por imatrix; tabla n-gram en BF16 (bits: 16) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (MLX), mas `ngram_table.bin` en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de gran escala con componentes de mezcla de expertos (MoE) y atencion lineal, a juzgar por los tensores modificados por Heretic: expertos enrutados y compartidos (`down_proj`) y proyecciones de salida de atencion (`o_proj` y `out_proj` de atencion lineal). La cuantizacion se ha realizado sobre el checkpoint bf16 del modelo heretic, usando la imatrix recalculada del autor (descrita en el repositorio GGUF). Los tensores densos y los expertos enrutados provienen de ese checkpoint bf16.

La innovacion principal de esta publicacion no es el entrenamiento, sino la modificacion selectiva: Heretic altera solo 26 tensores respecto al original, manteniendo byte a byte el resto, incluida la tabla n-gram (PLE) de 102 GB y la cabeza MTP (multi-token prediction). La tabla n-gram se incluye completa en BF16 y se mapea en memoria, leyendo unas pocas filas por token; el modelo puede ejecutarse de forma autonoma descargando este repositorio. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen3.8-Flash-Next.
- Generacion de codigo: la cuantizacion esta calibrada explicitamente para uso en programacion y agentes.
- Soporte de agentes y razonamiento multi-paso: el modelo base esta orientado a uso agentico y la calibracion imatrix se ajusto a ese perfil.
- Cabeza MTP (multi-token prediction) conservada byte a byte respecto al original, lo que puede habilitar decodificacion especulativa o generacion multi-token.
- Tabla n-gram (PLE) completa en BF16, que aporta senal de prediccion adicional leida por filas durante la inferencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision o audio: no disponible.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion en local sobre Apple Silicon: el modelo esta calibrado para codigo y agentes, y el layout MLX permite cargarlo en mlx-serve o magma-mlx para autocompletar, refactorizar y explicar codigo sin salir del equipo.
- Desarrollo de agentes autonomos en estaciones de trabajo Mac: la cabeza MTP y la tabla n-gram facilitan la generacion multi-token, util para bucles de agente con muchas llamadas cortas.
- Investigacion sobre abliteration y seguridad: al conocerse exactamente que 26 tensores difieren del original, sirve para estudiar el efecto de la abliteration en las capas 31-47 sobre la tasa de rechazo y la calidad.
- Evaluacion comparativa de cuantizaciones: al existir variantes de tabla n-gram en 8, 6 y 4 bits en el repositorio hermano, permite medir el compromiso entre disco y calidad en el mismo conjunto de pesos.
- Procesamiento de documentos largos con contexto extendido: si el modelo base soporta ventanas amplias, la tabla n-gram mapeada en memoria permite mantener el contexto sin penalizar la memoria unificada.
- Despliegue de un asistente sin conexion en entornos con requisitos de privacidad: al ejecutarse de forma autonoma con los pesos descargados, no requiere llamadas a servicios externos.
- Prototipado rapido de aplicaciones de chat en Mac: la integracion con mlx-serve y magma-mlx reduce la friccion de puesta en marcha frente a stacks CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion esta pendiente: los packs se construyeron en una maquina Linux/CUDA y se anadiran puntuaciones KL y de rechazo en Apple Silicon. El repositorio GGUF del mismo autor contiene las cifras medidas para los mismos pesos en llama.cpp, pero no se incluyen en esta ficha.

## Requisitos de hardware

- VRAM/unified memory: no disponible de forma exacta. El repositorio ocupa 191,6 GB, de los cuales 102 GB corresponden a la tabla n-gram en BF16; la tabla se mapea en memoria y se lee por filas, por lo que consume disco rapido (NVMe) y no memoria unificada. Los pesos cuantizados a 5 bits deben residir en memoria unificada.
- GPU recomendadas: el modelo esta pensado para Apple Silicon mediante MLX; no se documentan GPU NVIDIA en esta publicacion (la evaluacion se hizo en CUDA, pero el formato es MLX).
- Cabe en GPU consumer: no disponible. Por el tamano de pesos y la tabla n-gram, requiere un Mac con memoria unificada amplia y almacenamiento NVMe rapido; no se especifica el minimo.
- Opciones de despliegue: mlx-serve (acepta la tabla BF16 sin cuantizar) y magma-mlx de Magma. Tambien existe el repositorio GGUF del mismo autor para llama.cpp.
- Latencia y throughput: no disponibles. La lectura de unas pocas filas de la tabla n-gram por token hace que el rendimiento dependa de la velocidad del NVMe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-5bit | 128.799.735.699 | no disponible | 5 bits MLX + tabla BF16 | qwen-community-1.0 | Hugging Face, MLX |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 | no disponible | no disponible | bf16 | qwen-community-1.0 (heredada) | Hugging Face |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | original | qwen-community-1.0 | Hugging Face |
| darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable | tabla n-gram en 8/6/4 bits | no aplica | 8, 6 y 4 bits | no disponible | Hugging Face |

Las alternativas directas son el checkpoint bf16 heretic del que deriva y el modelo original de Qwen; el repositorio de tabla n-gram cuantizada permite reducir el espacio en disco a costa de calidad. No se dispone de datos de rendimiento para comparar numericamente.

## Limitaciones y advertencias

- Modelo abliterated: cumple solicitudes daninas con mucha mas frecuencia que el original; la responsabilidad de uso recae integramente en el operador.
- No es oficial: cuantizacion comunitaria no afiliada ni respaldada por Qwen, Alibaba ni los autores de Heretic.
- Evaluacion pendiente: no hay puntuaciones KL ni de rechazo en Apple Silicon; el comportamiento puede diferir del medido en llama.cpp.
- Licencia Qwen Community License 1.0: exige mantener el aviso; un producto con mas de 100 millones de usuarios activos mensuales o 20 millones de dolares de ingresos mensuales debe mostrar el nombre del modelo; el uso como Model-as-a-Service o asistente de IA empresarial requiere licencia separada de Qwen.
- La tabla n-gram en BF16 ocupa 102 GB de disco y requiere NVMe rapido; sustituirla por una cuantizada reduce calidad.
- Idiomas soportados, contexto maximo y sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-5bit
- Modelo base heretic: https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- mlx-serve: https://github.com/ddalcu/mlx-serve
- Tabla n-gram cuantizada: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable
- Apple MLX: https://github.com/ml-explore/mlx
