# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-Q4-uniform

## Resumen

Qwen3.8-Flash-Next-heretic-Magma-MLX-Q4-uniform es una cuantizacion no oficial de la comunidad sobre un modelo Qwen "abliterado" (decensurado). El modelo base es `trohrbaugh/Qwen3.8-Flash-Next-heretic-2`, que a su vez deriva de `Qwen/Qwen3.8-Flash-Next` tras aplicarle la herramienta Heretic (fork v1.3.0+custom) para eliminar los mecanismos de rechazo. El autor de esta ficha, darrellbest, solo realiza la cuantizacion en formato MLX, calibrada para uso en programacion y agentes.

El modelo es un transformer de tipo Mixture-of-Experts con 133.195.562.899 parametros totales (unos 133,2 mil millones) y una tabla n-gram (PLE) de 102 GB que se mantiene en BF16 e identica byte a byte al modelo original de Qwen. La cuantizacion emplea un layout iQ-MLX de 4,7 bits por peso (bpw) segun la convencion de ddalcu: expertos enrutados a 4 bits con grupo afin de 64 pesos, el resto de capas lineales a 8 bits, embeddings a 4 bits y normas en bf16.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas cuantizaciones MLX publicadas de un Qwen de gran tamano con soporte para tablas n-gram completas; por otro, advierte de que el proceso de abliteracion incrementa de forma sustancial la probabilidad de que el modelo cumpla peticiones daninas, lo que exige una evaluacion de riesgos previa a cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion lineal hibrida y tabla n-gram (PLE); layout `qwen4_exp` de mlx-serve |
| Parametros totales | 133.195.562.899 (133,2 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4,7 bpw iQ-MLX: expertos enrutados 4-bit affine group 64 (imatrix), resto de lineales 8-bit, embed_tokens 4-bit, normas y tensores pequenos bf16; tabla n-gram incluida en BF16 (`bits: 16`) |
| Idiomas soportados | no disponibles |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`), con las restricciones descritas en la seccion de limitaciones |
| Formato de pesos | safetensors (MLX), tabla n-gram en `ngram_table.bin` (BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de tipo Mixture-of-Experts con atencion lineal hibrida en parte de sus capas y una tabla n-gram (PLE) de 102 GB que actua como memoria asociativa de tokens. La cuantizacion conserva esa tabla en BF16 de forma identica byte a byte al original (los 128 shards fueron comparados), por lo que el modelo puede ejecutarse de forma autonoma una vez descargado el repositorio. El autor indica que la tabla se mapea en memoria (memory-mapped) y solo se leen unas pocas filas por token, de modo que ocupa disco pero no memoria unificada si se mantiene en una unidad NVMe rapida.

El proceso de abliteracion de Heretic afecta a 26 tensores del modelo original: los `down_proj` de expertos y expertos compartidos de las capas 31 a 35, y las proyecciones de salida de atencion (`o_proj` y `out_proj` de atencion lineal) de las capas 32 a 47. El resto de tensores son byte a byte identicos al modelo original. La cuantizacion se realizo a partir del checkpoint bf16 heretico, con la imatrix recalculada por el autor del modelo base (descrita en el repositorio GGUF). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original. La evaluacion de la cuantizacion (KL y tasas de rechazo) esta pendiente segun la model card; el autor remite al repositorio GGUF para las metricas medidas de los mismos pesos en llama.cpp.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo Qwen3.8-Flash-Next subyacente.
- Generacion de codigo y tareas de programacion, ya que la cuantizacion esta calibrada explicitamente para coding y uso con agentes.
- Soporte de tool calling y function calling (capacidad del modelo base; no se detalla en la model card de esta cuantizacion).
- Razonamiento multi-paso y flujos de agente, segun la orientacion declarada del pack.
- Tabla n-gram (PLE) de 102 GB para recuperacion asociativa de tokens, incluida en el repositorio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.
- Al ser un modelo abliterado, responde a peticiones que el modelo original rechazaria; esto es una capacidad tecnica y a la vez un riesgo (ver limitaciones).

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para autocompletar, refactorizar y revisar codigo, ya que la cuantizacion esta calibrada con imatrix para cargas de programacion y conserva las capas de atencion a 8 bits.
- Asistentes de agente multi-paso: su naturaleza MoE con tabla n-gram permite mantener cadenas de razonamiento largas y llamadas a herramientas; se usaria como motor de un orquestador de agentes en local sobre Apple Silicon.
- Investigacion sobre alineacion y seguridad: al ser una version abliterada con solo 26 tensores modificados, sirve como caso de estudio controlado para medir el efecto de la abliteracion sobre las tasas de rechazo y la calidad.
- Evaluacion comparativa de cuantizaciones: util para comparar la calidad de un pack MLX de 4,7 bpw frente a las variantes GGUF del mismo autor en llama.cpp, con la misma imatrix.
- Desarrollo local en macOS: al cargarse en mlx-serve o magma-mlx, permite probar un modelo de 133 mil millones de parametros en un Mac con memoria unificada suficiente, sin depender de GPUs CUDA.
- Prototipado de aplicaciones de texto sin restricciones de contenido: en entornos de investigacion controlados, para estudiar el comportamiento del modelo ante peticiones que el original rechaza, siempre con las salvaguardas adecuadas.
- Despliegue con tabla n-gram cuantizada: para entornos con disco limitado, se puede sustituir la tabla BF16 por las variantes de 8, 6 o 4 bits del repositorio NgramTable, a costa de cierta perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion (KL y tasas de rechazo en Apple Silicon) esta pendiente y remite al repositorio GGUF para las metricas de los mismos pesos en llama.cpp.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 177,7 GB, de los cuales 102 GB corresponden a la tabla n-gram BF16. La tabla se mapea en memoria y solo se leen unas filas por token, por lo que puede residir en disco NVMe rapido en lugar de en memoria unificada. Los pesos cuantizados restantes (aproximadamente 75 GB) deben caber en memoria unificada o VRAM.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (el formato MLX esta pensado para chips Apple); no se documentan requisitos para CUDA en esta ficha.
- Consumer GPU: no cabe en GPUs de consumo convencionales de 24 GB (RTX 4090) por el tamano de los pesos; requiere hardware con memoria unificada o VRAM del orden de 80 GB o superior, o bien el uso de la tabla n-gram en disco.
- Opciones de despliegue: mlx-serve (ddalcu) y magma-mlx (Magma); el autor indica que ambos leen la tabla BF16 sin cuantizar. Para llama.cpp se remite al repositorio GGUF del mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: se recomienda NVMe rapido para la tabla n-gram; el autor sugiere sustituirla por las variantes cuantizadas del repositorio NgramTable para ahorrar disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-Q4-uniform | 133,2 mil millones | no disponible | MLX safetensors + tabla n-gram BF16 | Qwen Community 1.0 | Cuantizacion 4,7 bpw, abliterada, calibrada para coding y agentes |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 | no disponible | no disponible | bf16 | Qwen Community 1.0 | Modelo base heretico sin cuantizar |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | safetensors | Qwen Community 1.0 | Modelo original de Qwen, con alineacion completa |
| darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable | no disponible | no disponible | MLX | Qwen Community 1.0 | Variantes cuantizadas de la tabla n-gram (8, 6 y 4 bits) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: cumple peticiones daninas con mucha mas frecuencia que el original; el autor lo advierte explicitamente y la responsabilidad de uso recae en el usuario.
- No es un modelo oficial: no esta afiliado ni respaldado por Qwen, Alibaba ni los autores de Heretic.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan metricas especificas para esta cuantizacion.
- Sesgos: no documentados en la informacion disponible; la abliteracion puede alterar el comportamiento del modelo en dominios sensibles.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- Longitud de contexto: no disponible.
- Licencia Qwen Community 1.0: obliga a mantener el aviso; un producto con mas de 100 millones de usuarios activos mensuales o 20 millones de dolares de ingresos mensuales debe mostrar el nombre del modelo; los negocios de Model-as-a-Service o AI Work Assistant requieren una licencia separada de Qwen antes del uso comercial. El texto de la licencia prevalece sobre este resumen.
- Evaluacion pendiente: las metricas de KL y tasas de rechazo en Apple Silicon no estaban disponibles en el momento de redactar esta ficha; el autor remite al repositorio GGUF para datos medidos en llama.cpp.
- Requisitos de almacenamiento elevados: 177,7 GB de repositorio, con 102 GB de tabla n-gram en BF16; las variantes cuantizadas reducen el disco pero degradan la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-Q4-uniform
- Modelo base heretico: https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Tabla n-gram cuantizada: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- mlx-serve (layout y enfoque iQ-MLX): https://github.com/ddalcu/mlx-serve
