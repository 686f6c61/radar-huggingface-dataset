# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-8bit

## Resumen

Qwen3.8-Flash-Next-heretic-Magma-MLX-8bit es una cuantizacion comunitaria no oficial en formato MLX de 8 bits del modelo trohrbaugh/Qwen3.8-Flash-Next-heretic-2, que a su vez es una version "abliterated" (descensurada) del Qwen3.8-Flash-Next de Alibaba. El autor de esta ficha es darrellbest, que no tiene relacion con Qwen, Alibaba ni con los autores de Heretic. El modelo conserva la arquitectura y los pesos del modelo base, con la unica diferencia de la cuantizacion uniforme de 8 bits en grupos de 64 y el formato de checkpoint `qwen4_exp` de mlx-serve.

El modelo resuelve el problema de ejecutar un modelo de gran tamano (aproximadamente 128.800 millones de parametros) en hardware Apple Silicon mediante cuantizacion MLX, manteniendo una tabla n-gram (PLE) completa en BF16 de 102 GB que se incluye en el repositorio. La relevancia actual radica en que permite a desarrolladores en Mac probar un modelo de escala grande con capacidades de codigo y agentes, aunque la evaluacion de calidad (KL y refusal scores) esta pendiente en Apple Silicon.

La abliteracion aplicada por Heretic modifica solo 26 tensores de los 128.800 millones de parametros: las `down_proj` de expertos y expertos compartidos de las capas 31-35 y las proyecciones de salida de atencion (`o_proj` y `out_proj` de atencion lineal) de las capas 32-47. El resto de tensores, incluida la tabla n-gram y la cabeza MTP, son byte a byte identicos al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y atencion lineal hibrida, layout `qwen4_exp` de MLX |
| Parametros totales | 128.799.735.699 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits uniforme, grupo de 64 (unica variante en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (MLX), tabla n-gram en BF16 (`ngram_table.bin`, 102 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un transformer con mezcla de expertos que combina capas de atencion completa con capas de atencion lineal, e incluye una cabeza de prediccion multi-token (MTP) y una tabla n-gram (PLE) de 102 GB en BF16. La cuantizacion de darrellbest aplica 8 bits uniformes con grupo de 64 sobre los tensores densos y los expertos enrutados, partiendo del checkpoint BF16 del modelo heretic y usando una imatrix recalculada especificamente para el modelo abliterated.

El proceso de abliteracion de Heretic (fork personalizado v1.3.0+custom de trohrbaugh) modifica unicamente 26 tensores: las `down_proj` de expertos y expertos compartidos de las capas 31-35, y las proyecciones de salida de atencion (`o_proj` y `out_proj` de atencion lineal) de las capas 32-47. El resto de pesos, incluida la tabla n-gram y la cabeza MTP, permanecen byte a byte identicos al modelo original de Qwen. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen3.8-Flash-Next.
- Generacion de codigo y uso en entornos de agentes, segun la calibracion declarada por el autor ("calibrated for coding and agent use").
- Capacidad de razonamiento multi-paso y agentes, por la arquitectura del modelo base.
- Tabla n-gram (PLE) de 102 GB que se lee por filas mapeadas en memoria, lo que permite un acceso eficiente a contexto extendido sin coste en memoria unificada.
- Cabeza MTP (multi-token prediction) identica al modelo original.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Desarrollo asistido por codigo en Mac: el modelo se puede cargar en mlx-serve o magma-mlx en Apple Silicon y usarse para autocompletado, refactorizacion y generacion de tests, aprovechando la calibracion especifica para codigo declarada por el autor.
- Agentes autonomos en local: la arquitectura del modelo base y la cabeza MTP permiten razonamiento multi-paso; el formato MLX facilita su integracion en pipelines de agentes que corren en hardware Apple.
- Procesamiento de contexto largo: la tabla n-gram mapeada en memoria permite manejar ventanas de contexto amplias sin consumir memoria unificada adicional, util para analisis de documentos extensos o repositorios completos.
- Experimentacion en investigacion: al ser una cuantizacion de 8 bits con evaluacion pendiente, es adecuado para estudios comparativos de calidad entre cuantizaciones y para medir el efecto de la abliteracion en modelos MoE grandes.
- Evaluacion de seguridad y alineamiento: al ser un modelo abliterated, sirve para estudiar el comportamiento de modelos descensurados y medir tasas de refusal frente al modelo original.
- Despliegue en estaciones de trabajo Apple: con 239,7 GB de repositorio y una tabla n-gram de 102 GB, encaja en estaciones con NVMe rapido y memoria unificada amplia (por ejemplo, Mac Studio con 192 GB o superior), para tareas de inferencia por lotes o prototipado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la evaluacion (KL y refusal scores en Apple Silicon) esta pendiente y que las metricas medidas para los mismos pesos en formato GGUF estan en el repositorio GGUF correspondiente.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos en 8 bits ocupan aproximadamente 128,8 GB (128.799.735.699 parametros a 1 byte por parametro), mas overhead de activaciones y cache KV; se recomienda al menos 160 GB de memoria unificada para inferencia comoda.
- La tabla n-gram (`ngram_table.bin`, 102 GB en BF16) se mapea en memoria y se lee por filas, por lo que no consume memoria unificada pero requiere disco NVMe rapido.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (Mac Studio M2/M3 Ultra con 192 GB o superior). No se documenta soporte para GPU NVIDIA en este repositorio, ya que el formato es MLX.
- Cabe en consumer GPU: no en el sentido tradicional; requiere hardware Apple Silicon de gama alta con memoria unificada de al menos 160 GB.
- Opciones de despliegue: mlx-serve (ddalcu, MIT) y magma-mlx. El autor indica que ambos leen la tabla BF16 sin cuantizar.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-8bit | 128.799.735.699 | no disponible | MLX safetensors 8 bits | Qwen Community 1.0 | Hugging Face, 1 descarga |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 | no disponible | no disponible | BF16 (modelo base) | Qwen Community 1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | safetensors | Qwen Community 1.0 | Hugging Face |
| darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable | tabla n-gram cuantizada (4/6/8 bits) | no aplica | MLX | Qwen Community 1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: cumple peticiones daninas con mucha mas frecuencia que el modelo original; el autor advierte explicitamente que la responsabilidad de uso recae en el usuario.
- Cuantizacion de 8 bits: introduce perdida de calidad respecto al BF16; el autor no ha publicado aun las metricas de KL y refusal en Apple Silicon.
- Evaluacion pendiente: no hay benchmarks publicados para esta variante MLX; las metricas del repositorio GGUF corresponden a los mismos pesos pero en otro runtime.
- Licencia Qwen Community 1.0: obliga a mantener el aviso; productos con mas de 100 millones de usuarios activos mensuales o 20 millones de dolares de ingresos mensuales deben mostrar el nombre del modelo; el uso como Model-as-a-Service o AI Work Assistant requiere licencia separada de Qwen.
- Requisitos de hardware elevados: 239,7 GB de repositorio y 102 GB de tabla n-gram hacen inviable el despliegue en la mayoria de equipos consumer.
- Idiomas soportados no documentados en esta ficha; no se puede confirmar cobertura multilingue.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas para esta cuantizacion.
- Modelo no oficial: no esta afiliado ni respaldado por Qwen, Alibaba ni los autores de Heretic.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-8bit
- Modelo base (abliterated): https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- mlx-serve (layout MLX): https://github.com/ddalcu/mlx-serve
- Tabla n-gram cuantizada alternativa: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable
- Apple MLX: https://github.com/ml-explore/mlx
