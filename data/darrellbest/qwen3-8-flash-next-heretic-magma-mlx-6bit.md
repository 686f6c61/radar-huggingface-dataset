# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-6bit

## Resumen

Qwen3.8-Flash-Next-heretic-Magma-MLX-6bit es una cuantizacion no oficial en 6 bits, formato MLX, de un modelo Qwen3.8-Flash-Next al que se le ha aplicado "abliteration" (eliminacion de rechazos) mediante la herramienta Heretic. El repositorio lo publica el usuario darrellbest, que unicamente cuantiza el checkpoint bf16 ya modificado por trohrbaugh; no es un modelo entrenado desde cero ni cuenta con respaldo de Qwen/Alibaba ni de los autores de Heretic.

El modelo conserva la arquitectura original de Qwen3.8-Flash-Next, incluyendo una tabla n-gram (PLE) de 102 GB en BF16 y una cabeza MTP, ambas identicas byte a byte al modelo original. La cuantizacion es uniforme de 6 bits con grupos de 64 y ponderacion por imatrix, en el layout `qwen4_exp` de mlx-serve, y esta calibrada para uso en programacion y agentes. Su relevancia radica en que permite ejecutar en Apple Silicon (via MLX) una variante sin censura de un modelo grande, con la tabla n-gram mapeada en memoria desde NVMe.

El repo ocupa 207,6 GB e incluye la tabla n-gram completa, por lo que es autonomo pero exige almacenamiento rapido. La licencia es Qwen Community License 1.0, con restricciones para productos de gran escala y para servicios gestionados (MaaS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.8-Flash-Next (con atencion lineal en capas 32-47 y tabla n-gram PLE); no se detalla mas |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits uniforme, grupo 64, ponderada por imatrix (tabla n-gram incluida en BF16; existen variantes 8/6/4 bits de la tabla en otro repo) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`) |
| Formato de pesos | MLX safetensors, layout `qwen4_exp` de mlx-serve, mas `ngram_table.bin` en BF16 |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un transformer con atencion lineal en las capas 32-47 y una tabla n-gram (PLE) de 102 GB en BF16, ademas de una cabeza MTP. La modificacion de Heretic (fork personalizado v1.3.0+custom de trohrbaugh) afecta a 26 tensores: los `down_proj` de expertos y expertos compartidos de las capas 31-35, y las proyecciones de salida de atencion (`o_proj` / `out_proj` de atencion lineal) de las capas 32-47. El resto de tensores, incluida la tabla n-gram completa (128 shards comparados) y la cabeza MTP, son identicos byte a byte al original.

La cuantizacion de este repositorio se aplica sobre el checkpoint bf16 de Heretic con una imatrix recalculada para Heretic; los tensores densos y los expertos enrutados se cuantizan a 6 bits uniformes con grupo 64. No hay datos publicados sobre tokens de entrenamiento, composicion del dataset ni si el modelo original uso RLHF o DPO. La evaluacion de calidad (KL y tasas de rechazo) en Apple Silicon esta pendiente; el repo GGUF del mismo autor tiene numeros medidos en llama.cpp.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Qwen3.8-Flash-Next (no se detallan capacidades especificas).
- Programacion y uso en agentes: la cuantizacion esta explicitamente calibrada para coding y uso agentico.
- Modo "uncensored": al estar abliterado, cumple peticiones daninas con mucha mas frecuencia que el original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y agentes: inferido por la calibracion, sin detalle tecnico.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Asistencia de programacion local en Apple Silicon: el modelo puede cargarse con mlx-serve o magma-mlx en un Mac con NVMe rapido y usarse como copiloto de codigo, aprovechando la calibracion imatrix orientada a coding.
- Agentes autonomos en local: al estar calibrado para uso agentico y soportar el layout de mlx-serve, puede integrarse en pipelines de agentes que ejecutan herramientas en la maquina del desarrollador sin depender de la nube.
- Investigacion sobre abliteration: util para estudiar el efecto de eliminar rechazos en 26 tensores concretos comparando respuestas con el modelo original Qwen3.8-Flash-Next.
- Evaluacion de cuantizacion 6 bits: sirve para medir la degradacion (KL) de una cuantizacion uniforme de 6 bits con grupo 64 frente al bf16 de Heretic, una vez se publiquen las metricas en Apple Silicon.
- Despliegue con tabla n-gram cuantizada: si el disco es limitado, se puede sustituir `ngram_table.bin` por las variantes 8/6/4 bits del repo NgramTable y ejecutar en equipos con menos almacenamiento.
- Experimentacion con modelos sin censura en entornos controlados: para pruebas de robustez y red-teaming, con la advertencia de que el modelo cumple peticiones daninas con mayor frecuencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las metricas de KL y rechazo en Apple Silicon estan pendientes y remite al repo GGUF para los numeros medidos en llama.cpp.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible (el recuento de parametros no esta verificado y no se debe inferir del tamano del repo).
- Almacenamiento: 207,6 GB de repo; la tabla n-gram de 102 GB se mapea en memoria y se leen pocas filas por token, por lo que conviene NVMe rapido.
- GPU recomendadas: no disponible; el formato MLX esta pensado para Apple Silicon (memoria unificada).
- Cabe en GPU consumer: no disponible; en Mac depende de la memoria unificada, no confirmada.
- Opciones de despliegue: mlx-serve (layout `qwen4_exp`) y magma-mlx (Magma); el repo GGUF equivalente permite llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-6bit | no disponible | no disponible | 6 bits MLX | Qwen Community 1.0 | Hugging Face (56 descargas) |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 | no disponible | no disponible | bf16 | Qwen Community 1.0 (heredada) | Hugging Face |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | original | Qwen Community 1.0 | Hugging Face |

No se dispone de datos de rendimiento para comparar; la diferencia principal es el grado de cuantizacion (bf16 frente a 6 bits MLX) y la presencia de abliteration.

## Limitaciones y advertencias

- Modelo abliterado: cumple peticiones daninas con mucha mas frecuencia que el original; el usuario es responsable de su uso.
- Cuantizacion no oficial: no esta respaldada por Qwen/Alibaba ni por los autores de Heretic.
- Evaluacion pendiente: no hay metricas de KL ni de tasas de rechazo en Apple Silicon; la calidad de la cuantizacion 6 bits no esta verificada en esta plataforma.
- Licencia Qwen Community 1.0: productos con mas de 100M de usuarios activos mensuales o 20M USD de ingresos mensuales deben mostrar el nombre del modelo; los negocios de Model-as-a-Service o AI Work Assistant requieren licencia separada de Qwen.
- Tamano de repo muy grande (207,6 GB) por la tabla n-gram en BF16; requiere almacenamiento y ancho de banda de disco elevados.
- Idiomas, contexto y capacidades multilingues no documentados; riesgo de alucinacion no cuantificado.
- El repo tiene un aviso de que todos los builds MLX de heretic se trasladan a un repositorio unico; este repositorio permanecera hasta verificar la carpeta correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-6bit
- Modelo base (abliterado): https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Heretic: https://github.com/p-e-w/heretic
- mlx-serve: https://github.com/ddalcu/mlx-serve
- Repositorio unificado MLX: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX
- Tablas n-gram cuantizadas: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable
