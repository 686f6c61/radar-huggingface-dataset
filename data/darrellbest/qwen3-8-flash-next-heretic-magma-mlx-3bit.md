# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-3bit

## Resumen

`darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-3bit` es una cuantización comunitaria en 3 bits (formato MLX) de un modelo Qwen3.8-Flash-Next previamente "abliterado" (decensurado) mediante la herramienta Heretic. El modelo original lo desarrolla Qwen (Alibaba); la abliteración la firma trohrbaugh y la cuantización la publica darrellbest. No guarda relación oficial con Qwen, Alibaba ni con los autores de Heretic.

La relevancia de esta ficha es doble: por un lado documenta un checkpoint de inferencia en Apple Silicon (librería `mlx`, layout `qwen4_exp` compatible con mlx-serve y magma-mlx); por otro, advierte de que se trata de un modelo abliterado, es decir, con los mecanismos de rechazo parcialmente eliminados, lo que incrementa de forma notable la probabilidad de que cumpla peticiones dañinas.

El repositorio ocupa 159,5 GB e incluye la tabla n-gram (PLE) completa en BF16 de 102 GB, que se mapea en memoria y se lee por filas, de modo que consume disco y no memoria unificada. El autor indica que la evaluación de calidad (KL y tasas de rechazo) en Apple Silicon está pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal en parte de las capas, mezcla de expertos (MoE) y tabla n-gram (PLE); layout MLX `qwen4_exp` |
| Parametros totales | no disponible (el recuento del Hub no está verificado y no debe usarse para inferir tamaño) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits uniforme, grupo afín de 64 (convención mlx-lm), con imatrix en expertos y tensores densos; tabla n-gram en BF16 (16 bits) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`license: other`, `license_name: qwen-community-1.0`) |
| Formato de pesos | safetensors (MLX), más `ngram_table.bin` en BF16 |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un transformer con mezcla de expertos que incorpora atención lineal en determinadas capas y una tabla n-gram (PLE) de 102 GB, además de una cabeza MTP (multi-token prediction). La cuantización se aplica sobre el checkpoint bf16 de la versión heretic, usando una imatrix recalculada para ese checkpoint; los tensores densos y los expertos enrutados se cuantizan a 3 bits con grupo 64.

La abliteración de Heretic (fork personalizado v1.3.0+custom de trohrbaugh) modifica 26 tensores respecto al original: las proyecciones `down_proj` de expertos y expertos compartidos de las capas 31 a 35, y las proyecciones de salida de atención (`o_proj` / `out_proj` de atención lineal) de las capas 32 a 47. El resto de tensores es idéntico byte a byte, incluida la tabla n-gram (los 128 fragmentos comparados) y la cabeza MTP. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados de Qwen3.8-Flash-Next.
- Codificación y uso como agente: la cuantización se calibró específicamente para uso en programación y agentes.
- Tabla n-gram (PLE) de gran tamaño que el modelo consulta por token; el autor la describe como parte integral del comportamiento del modelo.
- Cabeza MTP presente e idéntica al original, lo que permite decodificación multi-token si el runtime la aprovecha.
- Compatibilidad con los runtimes mlx-serve y magma-mlx (magma-mlx acepta la tabla BF16 sin cuantizar).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, modo thinking o visión: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint está en formato MLX y se carga en mlx-serve o magma-mlx, por lo que es adecuado para ejecutar el modelo en Macs con memoria unificada amplia sin depender de CUDA.
- Evaluación de cuantizaciones: útil para comparar la pérdida de calidad (KL) de 3 bits frente a las variantes de 4, 6 y 8 bits de la tabla n-gram publicadas por el mismo autor.
- Investigación sobre abliteración: permite estudiar el efecto de eliminar los mecanismos de rechazo en un modelo grande, comparando el checkpoint heretic con el Qwen3.8-Flash-Next original.
- Asistentes de programación en local: el autor indica que la cuantización se calibró para código y agentes, de modo que encaja en flujos de autocompletado o edición de código en máquinas Apple.
- Despliegue de agentes multi-paso: la presencia de la cabeza MTP y del layout `qwen4_exp` permite integrarlo en pipelines de agentes servidos por mlx-serve.
- Pruebas de robustez y red-teaming: al ser un modelo abliterado, sirve para medir tasas de cumplimiento de peticiones dañinas en entornos controlados de evaluación de seguridad.
- Sustitución de la tabla n-gram por versiones cuantizadas: permite reducir el espacio en disco de 102 GB a versiones de 8, 6 o 4 bits cuando el almacenamiento es limitado, a costa de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor señala que la evaluación (KL y tasas de rechazo) en Apple Silicon está pendiente y remite al repositorio GGUF para las métricas medidas en llama.cpp con los mismos pesos.

## Requisitos de hardware

- VRAM/memoria unificada: no disponible de forma exacta; el repositorio ocupa 159,5 GB, de los cuales 102 GB corresponden a la tabla n-gram en BF16, que se mapea en memoria y se lee por filas, por lo que consume disco y no memoria unificada.
- Almacenamiento: se recomienda NVMe rápido para la tabla n-gram; es posible sustituirla por versiones cuantizadas (8, 6 o 4 bits) para ahorrar disco.
- GPU recomendadas: no disponibles; el formato MLX está orientado a Apple Silicon (memoria unificada), no a GPU NVIDIA.
- GPU de consumo: no aplica en el sentido habitual; requiere un Mac con memoria unificada suficiente, cuyo mínimo no se especifica.
- Opciones de despliegue: mlx-serve (MIT) y magma-mlx; el autor indica que los packs se construyeron en Linux/CUDA y que la evaluación en Apple Silicon está pendiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-3bit | no disponible | no disponible | sin benchmarks publicados | Qwen Community License 1.0 | MLX, 3 bits, 159,5 GB |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 | no disponible | no disponible | no disponible | Qwen Community License 1.0 | checkpoint bf16 base de esta cuantización |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Qwen Community License 1.0 | modelo original sin abliterar |
| darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX | no disponible | no disponible | no disponible | Qwen Community License 1.0 | repositorio unificado con todas las builds MLX |

## Limitaciones y advertencias

- Modelo abliterado: cumple peticiones dañinas con mucha más frecuencia que el original; el usuario es responsable de su uso.
- Cuantización no oficial y comunitaria: no está afiliada ni respaldada por Qwen, Alibaba ni los autores de Heretic.
- Evaluación pendiente: no hay métricas de KL ni de tasas de rechazo en Apple Silicon; los números medidos solo existen para llama.cpp en el repositorio GGUF.
- Licencia Qwen Community License 1.0: hay que conservar el aviso; los productos con más de 100 millones de usuarios activos mensuales o 20 millones de dólares de ingresos mensuales deben mostrar el nombre del modelo; los servicios de Model-as-a-Service o asistente de IA requieren licencia separada de Qwen antes del uso comercial.
- La tabla n-gram en BF16 ocupa 102 GB de disco; sustituirla por versiones cuantizadas reduce la calidad.
- El repositorio está pendiente de verificación frente al repositorio unificado `darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX`, que el autor indica como destino final.
- Idiomas soportados, contexto y parámetros no están documentados en la información disponible.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-3bit
- Modelo base (abliterado): https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio unificado MLX: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX
- Tabla n-gram cuantizada: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable
- Heretic: https://github.com/p-e-w/heretic
- mlx-serve: https://github.com/ddalcu/mlx-serve
