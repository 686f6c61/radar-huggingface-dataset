# Akshay-Akula/kev-9b-mlx-8bit

## Resumen

Kev-9B para MLX en 8 bits es una redistribución del modelo Kev-9B de jaredpalmer, empaquetada como modelo autónomo para mlx-lm en Apple Silicon. Kev-9B es un modelo de decisión construido sobre Qwen3.5-9B-Base: un adaptador LoRA fusionado en el backbone más una cabeza de puntero (`head.pt`) que produce probabilidades calibradas para tareas de decisión. Esta versión concreta, publicada por Akshay-Akula, no entrena ni modifica nada: fusiona el adaptador, redondea a bf16 y cuantiza a 8 bits con `quantize_model` de mlx-lm (afín, tamaño de grupo 64, 8,5 bits por peso).

El resultado es un paquete de 8.953.801.728 parámetros (unos 8,95 mil millones) en formato MLX safetensors, con un tamaño de repositorio de 9,5 GB. La motivación es práctica: la ruta LoRA original de Kev en MLX tarda 43,8 s en cargar y consume 30,1 GB de pico, mientras que esta build 8-bit carga en 1,9 s con 9,9 GB de pico, manteniendo la precisión (0,891 frente a 0,893 en 300 registros de desarrollo).

Es relevante para quienes despliegan Kev en Macs con memoria unificada limitada: permite ejecutar el modelo de decisión con la mitad de memoria y una décima parte del tiempo de carga, a costa de un único cambio de respuesta argmax en 300 registros. La licencia Apache-2.0 se hereda tanto del adaptador y la cabeza de Kev como de Qwen3.5-9B-Base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B-Base) con adaptador LoRA fusionado y cabeza de puntero para decisiones |
| Parametros totales | 8.953.801.728 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (afín, group size 64, 8,5 bits por peso); también se publica una build bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), cabeza de puntero en `head.pt` (fp32) |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-9B-Base (revisión `68c46c4b`), un transformer denso de unos 8,95 mil millones de parámetros. Sobre él se aplica el adaptador LoRA de Kev-9B (revisión `db029f08`), que se fusiona en fp32 sobre CPU, se redondea una vez a bf16 y después se cuantiza. La cabeza de puntero de Kev (`head.pt`) se mantiene sin cambios en fp32, incluyendo su temperatura ajustada, y es la que convierte las representaciones del backbone en probabilidades de decisión calibradas.

No se ha entrenado ni modificado nada en esta redistribución: es el Kev-9B público reempaquetado. La fusión del adaptador replica la que sirve el propio backend MLX de Kev. El proceso se realizó con `kev.mlx_export`, un módulo de exportación pequeño añadido al repositorio de Kev. La carga requiere dos adiciones al repositorio de Kev incluidas en `code/`: `mlx_export.py` y `mlx_model.patch`, que lee el hidden size desde la norma final para que una tabla de embeddings cuantizada siga dimensionando correctamente la cabeza de puntero. Probado contra Kev `0588f85`.

## Capacidades

- Modelo de decisión: produce probabilidades calibradas para registros de decisión mediante la cabeza de puntero, no solo texto generado.
- Interfaz de serving de Kev: `MLXDecisionModel` con métodos `probs` y `encode` para puntuar registros.
- Backbone de lenguaje completo Qwen3.5-9B-Base subyacente (generación de texto y representaciones), aunque el uso previsto es la puntuación de decisiones.
- Compatible con `mlx_lm.utils.load_model` para el backbone; la cabeza de puntero requiere el loader añadido.
- Cuantización 8-bit con precisión casi idéntica a bf16 (0,891 frente a 0,893 de accuracy en 300 registros).
- Soporte de tool calling, agentes o visión: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Puntuación de decisiones en producción sobre Apple Silicon: usar `model.probs(model.encode(tok, record))` para obtener probabilidades calibradas de cada registro, aprovechando la carga en 1,9 s y el pico de 9,9 GB para arrancar servicios rápidamente en un M4 Max.
- Despliegue en Macs con memoria unificada de 16-32 GB: la build 8-bit (9,9 GB de pico) cabe donde la ruta LoRA original (30,1 GB) no lo haría, permitiendo ejecutar el modelo de decisión en estaciones de trabajo consumer.
- Clasificación y enrutamiento de registros con umbrales calibrados: la desviación máxima de probabilidad frente a bf16 es 0,12 con solo 1 cambio de argmax en 300, adecuada para umbrales de decisión establecidos sobre la versión bf16.
- Evaluación por lotes de registros de desarrollo: a 0,38 s por registro, procesar lotes de cientos de registros en minutos, con la misma velocidad que bf16 y 4-bit porque la puntuación es prefill limitado por cómputo, no por lectura de pesos.
- Prototipado e investigación de modelos de decisión: cargar el modelo en 1,9 s facilita ciclos de iteración rápidos en notebooks y scripts sobre macOS.
- Servicio local con la interfaz de Kev: integrar `MLXDecisionModel` en aplicaciones existentes de Kev sin reentrenar, manteniendo la cabeza de puntero y su temperatura originales.

## Benchmarks y rendimiento

Medido en un M4 Max (64 GB) sobre 300 registros limpios de desarrollo de decision-v7:

| Build | max \|dp\| vs bf16 | Cambios de argmax | Accuracy | s / registro | Carga | Pico MLX |
|---|---|---|---|---|---|---|
| bf16 | 0 | 0 | 0,893 | 0,40 | 3,8 s | 17,5 GB |
| Ruta LoRA MLX de Kev | 0,0000 | 0 | 0,893 | 0,40 | 43,8 s | 30,1 GB |
| 8-bit (recomendada) | 0,12 | 1 | 0,891 | 0,38 | 1,9 s | 9,9 GB |
| 4-bit | 0,54 | 11 | 0,889 | 0,38 | 1,1 s | 5,9 GB |

La build bf16 da exactamente las mismas respuestas que la ruta MLX propia de Kev, con una décima parte del tiempo de carga y la mitad de memoria. La 8-bit vuelve a reducir la memoria a la mitad a cambio de una respuesta cambiada de cada 300. La 4-bit cambia aproximadamente 1 de cada 27 respuestas y desplaza algunas probabilidades hasta 0,54, demasiado para umbrales calibrados. La velocidad es la misma en las tres porque puntuar un registro está limitado por el cómputo de prefill, no por la lectura de pesos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,9 GB de pico MLX para la build 8-bit; 5,9 GB para 4-bit; 17,5 GB para bf16.
- Hardware de referencia: Apple M4 Max con 64 GB de memoria unificada (mediciones de la model card).
- Cabe en Macs consumer con memoria unificada de 16 GB o más para la build 8-bit (9,9 GB de pico); la 4-bit (5,9 GB) amplía el margen.
- GPU NVIDIA (A100, H100, RTX 4090): no aplica, el paquete es específico de MLX y Apple Silicon.
- Opciones de despliegue: mlx-lm (`mlx_lm.utils.load_model` para el backbone) más el loader de Kev (`kev.mlx_export.load`) para la cabeza de puntero; requiere clonar el repositorio de Kev y aplicar `code/mlx_model.patch`.
- Latencia y throughput: 0,38 s por registro en 8-bit (0,40 s en bf16) sobre M4 Max; carga del modelo en 1,9 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (300 registros) | Memoria pico | Licencia |
|---|---|---|---|---|---|
| Kev-9B MLX 8-bit (este) | 8,95 B | no disponible | 0,891 | 9,9 GB | Apache-2.0 |
| Kev-9B MLX bf16 | 8,95 B | no disponible | 0,893 | 17,5 GB | Apache-2.0 |
| Kev-9B MLX 4-bit | 8,95 B | no disponible | 0,889 | 5,9 GB | Apache-2.0 |
| Kev-9B ruta LoRA MLX | 8,95 B | no disponible | 0,893 | 30,1 GB | Apache-2.0 |

No se dispone de datos de otros modelos de decisión comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización 8-bit introduce una desviación máxima de probabilidad de 0,12 frente a bf16 y 1 cambio de argmax en 300 registros; para umbrales muy ajustados conviene validar contra la build bf16.
- La build 4-bit no es adecuada para umbrales calibrados: desplaza probabilidades hasta 0,54 y cambia unas 11 respuestas de 300.
- Es un reempaquetado, no un modelo nuevo: cualquier limitación de Kev-9B o de Qwen3.5-9B-Base se hereda sin cambios.
- Requiere aplicar un parche (`code/mlx_model.patch`) y copiar `code/mlx_export.py` al repositorio de Kev; el PR jaredpalmer/kev#302 está en revisión, por lo que la interfaz puede cambiar.
- Dependencia de Apple Silicon y MLX: no es desplegable en CUDA ni en hardware NVIDIA sin conversión adicional.
- Idiomas soportados, longitud de contexto y sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación del backbone lingüístico: no cuantificado en la información disponible; el uso previsto es puntuación de decisiones, no generación libre.
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribución a Kev-9B y Qwen3.5-9B-Base (`source-README.md` y `source-provenance.json` incluidos en el repositorio).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Akshay-Akula/kev-9b-mlx-8bit
- Modelo base Kev-9B: https://huggingface.co/jaredpalmer/kev-9b
- Repositorio de Kev: https://github.com/jaredpalmer/kev
- mlx-lm: https://github.com/ml-explore/mlx-lm
- PR de integración en Kev: https://github.com/jaredpalmer/kev/pull/302
