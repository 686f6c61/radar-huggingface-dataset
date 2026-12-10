# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-Q4-uniform

## Resumen

Qwen3.8-Flash-Next-heretic-Magma-MLX-Q4-uniform es una cuantizacion no oficial para Apple MLX de un modelo de lenguaje derivado de Qwen3.8-Flash-Next. La cadena de procedencia es la siguiente: Qwen (Alibaba) publico el modelo original Qwen3.8-Flash-Next; el usuario trohrbaugh lo "descensuro" mediante la herramienta Heretic (una tecnica de abliteration que elimina las direcciones de rechazo del espacio de activaciones), dando lugar a trohrbaugh/Qwen3.8-Flash-Next-heretic-2; y darrellbest ha empaquetado ese checkpoint en formato MLX de 4 bits con un layout especifico denominado qwen4_exp, compatible con mlx-serve y con magma-mlx.

El modelo pesa 133.195.562.899 parametros (unos 133 mil millones) segun los tensores safetensors, con un repositorio de 75,3 GB. Se trata de un modelo de arquitectura de mezcla de expertos (MoE), a juzgar por las referencias a "expertos enrutados" y "expertos compartidos" en la model card, y dispone de una tabla n-gram (PLE) de 51 mil millones de parametros y una cabeza MTP (multi-token prediction) que se distribuyen por separado. La cuantizacion es de 4,7 bits por peso en promedio, calibrada especificamente para uso en programacion y agentes.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas cuantizaciones MLX disponibles de un modelo de 133B con capacidad de ejecucion en hardware Apple Silicon; por otro, advierte de que se trata de un modelo abliterated, es decir, con las salvaguardas de rechazo eliminadas, lo que incrementa notablemente la probabilidad de que cumpla peticiones daninas. El autor lo declara explicitamente y exime a Qwen y a los autores de Heretic de cualquier responsabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion hibrida (lineal + completa), tabla n-gram PLE y cabeza MTP; derivado de Qwen3.8-Flash-Next |
| Parametros totales | 133.195.562.899 (unos 133B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4,7 bpw (routed experts 4-bit affine group 64 con imatrix; resto de Linear 8-bit; embed_tokens 4-bit; norms y tensores pequenos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license: other en HF) |
| Formato de pesos | safetensors en layout MLX `qwen4_exp` (compatible con mlx-serve y magma-mlx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-Flash-Next, un transformer de mezcla de expertos con atencion hibrida: la model card menciona capas con atencion lineal (`out_proj`) y capas con atencion completa (`o_proj`) en el rango de capas 32-47. Incorpora ademas una tabla n-gram de tipo PLE (probablemente "probabilistic lookup embedding" o similar) de 51 mil millones de parametros y una cabeza MTP (multi-token prediction) para decodificacion especulativa. La tabla n-gram y la cabeza MTP son byte-identicas al modelo original de Qwen, segun la comparacion tensor a tensor realizada por el autor.

El proceso de abliteration de Heretic (fork personalizado v1.3.0+custom de trohrbaugh) modifico unicamente 26 tensores de los cientos del modelo: las proyecciones `down_proj` de expertos enrutados y compartidos de las capas 31-35, y las proyecciones de salida de atencion (`o_proj` / `out_proj`) de las capas 32-47. El resto de tensores es byte-identico al original. La cuantizacion MLX se realizo con la imatrix recalculada del checkpoint heretic en bf16, usando el layout iQ-MLX de ddalcu. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.8-Flash-Next.
- Generacion de codigo y uso en pipelines de agentes, segun la calibracion declarada por el autor ("calibrated for coding and agent use").
- Capacidad de decodificacion especulativa mediante la cabeza MTP y la tabla n-gram PLE (si se descarga el archivo `ngram_table.bin` correspondiente).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible, pero plausible dado el uso declarado para agentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo "thinking" o etiquetas think: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Asistencia de programacion en local sobre Apple Silicon: el modelo puede generar y completar codigo en un Mac con memoria unificada suficiente, gracias al formato MLX y a la calibracion orientada a coding declarada por el autor.
- Agentes autonomos en el escritorio: la cabeza MTP y la tabla n-gram permiten decodificacion especulativa, lo que reduce la latencia en bucles de agente de varios pasos sobre hardware Apple.
- Prototipado de pipelines de razonamiento multi-paso: el contexto y la arquitectura MoE permiten manejar tareas de planificacion y descomposicion, siempre que se verifiquen las salidas por el riesgo de alucinacion.
- Investigacion sobre abliteration y seguridad: el modelo sirve como caso de estudio para medir como la eliminacion de direcciones de rechazo afecta a las tasas de cumplimiento de peticiones daninas, comparandolo con el original.
- Generacion de texto creativo sin filtros: util para escritura de ficcion o guiones donde el modelo original rechazaria contenido sensible, asumiendo la responsabilidad legal y etica del usuario.
- Evaluacion comparativa de cuantizaciones MLX: permite medir la degradacion de calidad (KL, tasas de rechazo) entre el checkpoint bf16 heretic y esta version de 4,7 bpw en hardware Apple.
- Despliegue en entornos air-gapped: al ser un modelo local con pesos abiertos (bajo licencia Qwen), puede ejecutarse sin conexion en estaciones de trabajo con suficiente memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la evaluacion (KL y puntuaciones de rechazo en Apple Silicon) esta pendiente y que se anadira a la model card; los numeros medidos para los mismos pesos en llama.cpp estan en el repositorio GGUF, que no forma parte de la informacion proporcionada.

## Requisitos de hardware

- VRAM / memoria unificada estimada: el repositorio ocupa 75,3 GB en disco; se requiere al menos esa cantidad de memoria unificada para cargar los pesos cuantizados, mas overhead. La tabla n-gram se mapea en memoria desde disco (`ngram_table.bin`), por lo que consume disco, no memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada de 96 GB o superior (M2 Ultra, M3 Ultra, M4 Max con 128 GB). No es ejecutable en GPUs NVIDIA/AMD por el formato MLX.
- Cabe en consumer GPU: no en el sentido tradicional; solo en equipos Apple con memoria unificada muy alta (Mac Studio, MacBook Pro de gama alta).
- Opciones de despliegue: mlx-serve (ddalcu) y magma-mlx (Magma). No compatible con vLLM, llama.cpp, Ollama ni TGI por el layout MLX especifico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-heretic-Magma-MLX-Q4-uniform (este) | 133B | no disponible | MLX safetensors | Qwen Community 1.0 | HF, 0 descargas |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 (base) | 133B (bf16) | no disponible | safetensors bf16 | Qwen Community 1.0 | HF |
| Qwen/Qwen3.8-Flash-Next (original) | 133B | no disponible | safetensors | Qwen Community 1.0 | HF |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: cumple peticiones daninas con mucha mas frecuencia que el original, segun advierte el propio autor. No debe usarse en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones que lo cuantifiquen en esta cuantizacion.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base Qwen.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Qwen Community 1.0: obliga a mantener el aviso; los productos con mas de 100 millones de usuarios activos mensuales o 20 millones de dolares de ingresos mensuales deben mostrar el nombre del modelo; el uso como Model-as-a-Service o asistente de IA empresarial requiere licencia adicional de Qwen.
- Evaluacion pendiente: el autor no ha publicado KL ni tasas de rechazo en Apple Silicon; la calidad de la cuantizacion de 4,7 bpw no esta verificada formalmente.
- Requiere descargar por separado la tabla n-gram (`ngram_table.bin`) desde otro repositorio; sin ella, el modelo pierde la decodificacion especulativa.
- Compatibilidad limitada: solo funciona con mlx-serve y magma-mlx; no es portable a otros runtimes.
- Modelo no oficial: no esta afiliado ni respaldado por Qwen, Alibaba ni los autores de Heretic.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-Q4-uniform
- Modelo base (abliterated): https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Tabla n-gram: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- mlx-serve (layout MLX): https://github.com/ddalcu/mlx-serve
