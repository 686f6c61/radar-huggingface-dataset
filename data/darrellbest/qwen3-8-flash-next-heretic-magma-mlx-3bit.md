# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-3bit

## Resumen

Qwen3.8-Flash-Next-heretic-Magma-MLX-3bit es una cuantizacion comunitaria no oficial en formato MLX de 3 bits del modelo trohrbaugh/Qwen3.8-Flash-Next-heretic-2, que a su vez es una version "abliterated" (decensurada) de Qwen/Qwen3.8-Flash-Next. El autor de esta ficha, darrellbest, no ha modificado los pesos mas alla de la cuantizacion: se limita a empaquetar los tensores del checkpoint heretico en el layout `qwen4_exp` de mlx-serve y a incluir la tabla n-gram (PLE) completa en BF16 para que el paquete funcione de forma autonoma.

El modelo tiene 128.799.735.699 parametros totales (unos 128,8 mil millones) y emplea una arquitectura de mezcla de expertos (MoE) con atencion hibrida: capas de atencion completa y capas de atencion lineal, segun se deduce de las proyecciones `o_proj` y `out_proj` mencionadas en la model card. La cuantizacion es uniforme de 3 bits con grupo afin de 64, aplicada con ponderacion imatrix tanto a expertos como a tensores densos. El paquete incluye una tabla n-gram de 102 GB en BF16 que se mapea en memoria y se lee por filas, por lo que requiere almacenamiento NVMe rapido pero no consume memoria unificada.

La relevancia de esta ficha es doble: por un lado, documenta un caso de cuantizacion agresiva (3 bits) de un modelo MoE de gran tamano para ejecucion en Apple Silicon mediante MLX; por otro, advierte de que se trata de un modelo abliterated, es decir, con las capas de rechazo eliminadas o atenuadas, lo que incrementa de forma significativa la probabilidad de que cumpla peticiones daninas. La evaluacion de calidad (KL y tasas de rechazo) en Apple Silicon esta pendiente segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (capas de atencion completa y capas de atencion lineal); layout `qwen4_exp` de mlx-serve |
| Parametros totales | 128.799.735.699 (128,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits uniforme, grupo afin de 64 (convencion mlx-lm); tabla n-gram en BF16 (16 bits) incluida; tablas alternativas de 8, 6 y 4 bits en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license_name: qwen-community-1.0); tag de Hugging Face: other |
| Formato de pesos | safetensors (MLX), mas `ngram_table.bin` en BF16 |
| Tamano del repositorio | 159,5 GB |
| Libreria | mlx |
| Modelo base | trohrbaugh/Qwen3.8-Flash-Next-heretic-2 (abliterated de Qwen/Qwen3.8-Flash-Next) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-10 |

## Arquitectura y entrenamiento

La model card no detalla el entrenamiento original de Qwen3.8-Flash-Next (numero de tokens, composicion del dataset, fases de RLHF o DPO), por lo que esos datos deben consultarse en la ficha del modelo base de Qwen. Lo que si documenta esta ficha es la intervencion heretica: comparando tensor por tensor contra el original, solo 26 tensores difieren; el resto son byte a byte identicos. Los tensores modificados son las `down_proj` de expertos y expertos compartidos de las capas 31 a 35, y las proyecciones de salida de atencion (`o_proj` y `out_proj` de atencion lineal) de las capas 32 a 47. La tabla n-gram (PLE) de 102 GB y la cabeza MTP son identicas al original en los 128 fragmentos comparados.

La cuantizacion de este paquete es uniforme de 3 bits con grupo afin de 64, aplicada con ponderacion imatrix recalculada sobre el checkpoint heretico en bf16. Los tensores densos y los expertos enrutados provienen de ese checkpoint heretico. El layout `qwen4_exp` es el de mlx-serve (MIT), tensor por tensor, y carga tanto en mlx-serve como en magma-mlx. La tabla n-gram se incluye en BF16 y se mapea en memoria, leyendo unas pocas filas por token; esto implica que su coste es de disco (102 GB) y no de memoria unificada, aunque exige almacenamiento NVMe rapido para evitar cuellos de botella. Existen tablas cuantizadas alternativas (8, 6 y 4 bits) en el repo darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable, a cambio de cierta perdida de calidad.

## Capacidades

- Generacion de texto y razonamiento: al derivar de Qwen3.8-Flash-Next, conserva las capacidades del modelo base, aunque la model card no las enumera explicitamente.
- Generacion de codigo: la cuantizacion esta calibrada, segun el autor, para uso en programacion y agentes.
- Uso como agente: el layout y el ecosistema mlx-serve/magma-mlx estan pensados para cargas de trabajo agenticas.
- Tabla n-gram (PLE) integrada: permite el mecanismo de n-gramas del modelo original, con la tabla completa en BF16.
- Cabeza MTP: identica al original, lo que sugiere soporte de decodificacion especulativa o multi-token prediction, aunque la model card no lo detalla.
- Modelo abliterated: responde a peticiones que el modelo original rechazaria, con mayor frecuencia de cumplimiento de solicitudes daninas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre abliteration: permite estudiar como la eliminacion de direcciones de rechazo afecta al comportamiento del modelo en un entorno controlado, comparando las 26 matrices modificadas frente al original.
- Evaluacion de cuantizacion extrema en MoE: sirve para medir la degradacion de calidad (KL, tasas de rechazo) al pasar un MoE de 128,8 B a 3 bits con grupo 64, un caso poco documentado en la literatura.
- Despliegue local en Apple Silicon: el formato MLX y el mapeo en memoria de la tabla n-gram permiten ejecutar el modelo en equipos con memoria unificada grande y NVMe rapido, sin GPU dedicada.
- Generacion de codigo en pipelines internos: el autor indica que la calibracion imatrix esta orientada a programacion y agentes, lo que lo hace adecuado para tareas de autocompletado y refactorizacion en entornos donde no se requiera moderacion estricta.
- Experimentacion con agentes multi-paso: la integracion con mlx-serve y magma-mlx facilita montar bucles de razonamiento y llamadas a herramientas sobre el modelo cuantizado.
- Analisis de seguridad y red teaming: al ser un modelo abliterated, es util para probar defensas y filtros de salida en sistemas que lo expongan, midiendo la tasa de cumplimiento de peticiones prohibidas.
- Benchmarking de layouts MLX: comparar el rendimiento de mlx-serve frente a magma-mlx con el mismo checkpoint y la misma tabla n-gram, aislando el efecto del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion esta pendiente: los paquetes se construyeron en una maquina Linux/CUDA y los scores de KL y de rechazo en Apple Silicon se anadiran mas adelante. Para los mismos pesos en llama.cpp, el repo GGUF del autor contiene las metricas medidas, pero no se recogen en la informacion proporcionada.

## Requisitos de hardware

- VRAM / memoria unificada: no disponible de forma explicita. Con 128,8 B de parametros en 3 bits, los pesos cuantizados ocuparian del orden de 48 GB, mas el coste de la tabla n-gram, que se mapea en memoria y no consume memoria unificada.
- Almacenamiento: el repo ocupa 159,5 GB; la tabla n-gram en BF16 son 102 GB y debe residir en NVMe rapido por el acceso aleatorio por filas.
- GPU recomendadas: no disponibles en la informacion proporcionada. El formato es MLX, orientado a Apple Silicon (M-series con memoria unificada), no a GPU NVIDIA.
- Cabe en GPU consumer: no disponible; el paquete esta pensado para Mac con memoria unificada suficiente, no para GPUs de consumo con VRAM limitada.
- Opciones de despliegue: mlx-serve (acepta la tabla BF16 sin cuantizar) y magma-mlx de Magma. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete MLX concreto.
- Latencia y throughput: no disponibles; la model card no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (darrellbest, MLX 3-bit) | 128,8 B | no disponible | 3 bits, grupo 64 | Qwen Community 1.0 | Hugging Face, 0 descargas |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 | no disponible | no disponible | bf16 (base) | no disponible | Hugging Face |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | original | Qwen Community 1.0 | Hugging Face |
| darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable | no aplica (solo tablas) | no aplica | 8/6/4 bits | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la model card advierte de que cumple peticiones daninas con mucha mas frecuencia que el original; el usuario es responsable del uso.
- Cuantizacion extrema: 3 bits con grupo 64 puede degradar la calidad respecto al bf16; la evaluacion KL en Apple Silicon esta pendiente.
- Tabla n-gram de 102 GB: requiere NVMe rapido y 159,5 GB de disco; sustituirla por una cuantizada reduce el almacenamiento pero tambien la calidad.
- Licencia Qwen Community 1.0: obliga a mantener el aviso; un producto con mas de 100 M de usuarios activos mensuales o 20 M USD de ingresos mensuales debe mostrar el nombre del modelo; el uso como Model-as-a-Service o asistente de IA requiere licencia separada de Qwen.
- No es un modelo oficial: no esta afiliado ni respaldado por Qwen, Alibaba ni los autores de Heretic.
- Idiomas, contexto y capacidades de tool calling no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la model card; debe asumirse el riesgo habitual de los modelos de gran tamano.
- Sesgos: no documentados; al derivar de un modelo abliterated, los filtros de sesgo del original pueden estar atenuados.
- Sin descargas ni likes: no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-3bit
- Modelo base heretico: https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- mlx-serve: https://github.com/ddalcu/mlx-serve
- Tablas n-gram cuantizadas: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable
- Apple MLX: no disponible en la informacion proporcionada
- Magma (quant tools): enlace no publico segun la model card
