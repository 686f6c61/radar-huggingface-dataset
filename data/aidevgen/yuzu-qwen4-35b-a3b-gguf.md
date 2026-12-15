# aidevgen/Yuzu-Qwen4-35B-A3B-GGUF

## Resumen

Yuzu es una variante de cuantizacion GGUF en dos shards del modelo Qwen4-35B-A3B, desarrollada por aidevgen sobre la cuantizacion UD-Q4_K_M de Unsloth. El modelo base es un MoE de Qwen con 35B de parametros totales y 3B activos por token, y Yuzu re-cuantiza de forma uniforme a Q4_K los seis grupos de tensores densos que se leen siempre (in-projection de DeltaNet, ssm_out, mixers de hyper-connection, atencion, experto compartido y cabeza de salida), dejando los expertos enrutados sin cambios respecto al release original de Unsloth.

La relevancia de esta ficha es que se trata de un resultado negativo documentado: el propio autor declara que la variante fallo su puerta de calidad pre-registrada y no la recomienda para produccion. El KLD medio frente al archivo original es 0.1060 (por encima del presupuesto de ~0.10) y el limite inferior del intervalo de confianza al 95% de la delta de precision es -2.67, por debajo del umbral de -2 exigido. Se mantiene publica por transparencia de investigacion.

Arquitectura `qwen4exp` (MoE con DeltaNet y hyper-connections), licencia Apache 2.0 heredada del modelo base, idioma declarado ingles, y pensada para ejecucion en CPU con llama.cpp o ik_llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE `qwen4exp` (DeltaNet, hyper-connections, experto compartido, cabeza MTP) |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub; el nombre comercial indica 35B-A3B) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de lanzamiento usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K en los seis grupos densos re-cuantizados; IQ4_NL en la tabla de embeddings n-gram (`per_layer_token_embd.weight`); expertos enrutados sin cambios respecto a UD-Q4_K_M de Unsloth |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en 2 shards (parte 1 y parte 2 de 11.52 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con mecanismos DeltaNet, hyper-connections (mixers `hc`), un experto compartido (`shexp`) y una cabeza MTP (multi-token prediction). Yuzu no reentrena nada: parte de la cuantizacion `UD-Q4_K_M` de Unsloth y re-cuantiza a Q4_K los seis grupos de tensores densos de lectura obligatoria en cada token. El resto de tensores (embeddings, router, cabeza MTP, expertos enrutados y el componente `hc`, que en Mango se mantenia en Q5_K) se copian sin modificar del archivo de Unsloth. La parte 2 es identica bit a bit al segundo shard de Unsloth `UD-Q4_K_M`.

No se dispone de datos de entrenamiento propios de esta variante (es una cuantizacion, no un modelo entrenado) ni de detalles sobre el dataset, RLHF o DPO del modelo base en la informacion proporcionada. La innovacion tecnica de esta variante es precisamente el experimento de cuantizacion uniforme: cuantizar los seis grupos densos a Q4_K en lugar de proteger uno de ellos, con el objetivo de ganar velocidad en CPU, a costa de cruzar el umbral de calidad fijado por el autor.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y resolucion de problemas de varios pasos, con soporte de cabeza MTP para decodificacion especulativa (el autor mide con "MTP 1 ahead").
- Generacion de codigo y matematicas, como capacidades tipicas del modelo base (no hay benchmarks especificos de esta variante).
- Capacidad multilingue limitada: la model card declara unicamente ingles (`en`).
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion proporcionada.
- No se documenta vision, audio ni otras modalidades.
- Ejecucion local en CPU y GPU mediante llama.cpp (b12969 o superior), ik_llama.cpp y el motor de aidevgen.

## Casos de uso

- Investigacion de cuantizacion: comparar el efecto de cuantizar uniformemente todos los grupos densos a Q4_K frente a proteger un grupo (como hace Mango). Yuzu sirve como referencia negativa reproducible para estudios de KLD y delta de precision.
- Evaluacion de pipelines de calidad en cuantizacion: usar los datos de KLD (0.1060), same-top-token (87.45%) y PPL ratio (1.0065) como caso de prueba para disenar puertas de integracion estadisticas con intervalos de confianza.
- Pruebas de rendimiento en CPU: medir throughput en Ryzen 9 5900X con ik_llama.cpp y MTP 1 ahead (20.85 tok/s) como referencia de linea base para comparar otras variantes.
- Validacion de compatibilidad de formatos GGUF: verificar que archivos con arquitectura `qwen4exp` y metadatos `general.quantized_by = Unsloth` cargan correctamente en llama.cpp b12969+ y ik_llama.cpp.
- Reproduccion de resultados de investigacion: regenerar las metricas del repositorio aidevgen-findings con los archivos publicos y comprobar la conclusion negativa.
- Despliegue experimental en entornos aislados: solo para pruebas internas de investigacion, nunca en produccion, dado que la variante fallo la puerta de calidad del autor.

## Benchmarks y rendimiento

| Metrica | Valor Yuzu | Referencia Mango | Umbral / nota |
|---|---|---|---|
| KLD medio vs. archivo original | 0.1060 | 0.099 | Presupuesto de trabajo ~0.10; Yuzu lo supera |
| Same-top-token | 87.45% | No disponible | - |
| PPL ratio | 1.0065 | No disponible | - |
| Velocidad CPU (Ryzen 9 5900X, ik_llama.cpp, MTP 1 ahead) | 20.85 tok/s | 19.51-19.97 tok/s | Ventaja de +6.9% frente a Mango |
| Limite inferior CI 95% de delta de precision | -2.67 | - | Puerta de integracion exige >= -2; Yuzu falla |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores son metricas internas de calidad de cuantizacion y rendimiento medidas por el autor.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 34.1 GB en total; la parte 2 son 11.52 GB (tabla de embeddings n-gram). La ejecucion completa requiere al menos ~21-35 GB de memoria segun el shard y el offload.
- GPU recomendadas: no especificadas por el autor para esta variante; el lanzamiento de ejemplo usa `-ngl 0` (todo en CPU) y `-ot per_layer_token_embd.weight=CPU`, lo que indica un diseno orientado a CPU con la tabla de embeddings en RAM del sistema.
- Cabe en GPU consumer: no hay datos especificos; por tamano (34.1 GB) requeriria GPUs de 24 GB o mas con offload parcial o cuantizacion adicional.
- Opciones de despliegue: llama.cpp b12969 o superior (`llama-server -hf aidevgen/Yuzu-Qwen4-35B-A3B-GGUF`), ik_llama.cpp y el motor de aidevgen. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: 20.85 tok/s en CPU (Ryzen 9 5900X, ik_llama.cpp, MTP 1 ahead). No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD) | Velocidad CPU | Licencia | Estado |
|---|---|---|---|---|---|---|
| Yuzu (esta ficha) | 56.376.690.560 totales / 3B activos | No disponible | 0.1060 (falla presupuesto ~0.10) | 20.85 tok/s | Apache 2.0 | Fallo puerta de calidad; no recomendado |
| Mango | Mismo base | No disponible | 0.099 | 19.51-19.97 tok/s | Apache 2.0 | Finalista CPU recomendado |
| Cherry | Mismo base | No disponible | No disponible | No disponible (GPU max-speed) | Apache 2.0 | Finalista GPU |
| Kiwi (1-bit) | Mismo base | No disponible | ~3x perdida de Mango | No disponible | Apache 2.0 | Variante mas pequena (~21 GB) para poca RAM |

## Limitaciones y advertencias

- La variante fallo la puerta de integracion pre-registrada del autor: limite inferior del CI 95% de delta de precision de -2.67 frente al umbral de -2, y KLD 0.1060 por encima del presupuesto de ~0.10. No se recomienda para produccion.
- El autor corrigio una lectura inicial sobre-optimista de los resultados; la comparacion correcta es contra Mango (19.51-19.97 tok/s), no contra una referencia obsoleta de 15.25 tok/s.
- La ventaja de velocidad real frente a Mango es de solo +6.9%, insuficiente para compensar la perdida de calidad.
- Riesgo de alucinacion y sesgos: no documentados especificamente para esta variante; heredados del modelo base Qwen4-35B-A3B.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado ni medido.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja explicitamente su uso en produccion por motivos de calidad.
- Los metadatos GGUF conservan `general.quantized_by = Unsloth`, lo que puede confundir en auditorias de procedencia.
- La parte 2 es identica al shard 2 de Unsloth; si ya se dispone de el, debe copiarse o enlazarse con el nombre de parte 2 de este repo para evitar descargas redundantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidevgen/Yuzu-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Mango (finalista CPU recomendado): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Cherry (finalista GPU): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Durian (uncensored): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Kiwi (1-bit): https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Lemon: https://huggingface.co/aidevgen/Lemon-Qwen4-35B-A3B-GGUF
- Lime: https://huggingface.co/aidevgen/Lime-Qwen4-35B-A3B-GGUF
- Pomelo: https://huggingface.co/aidevgen/Pomelo-Qwen4-35B-A3B-GGUF
- Citron: https://huggingface.co/aidevgen/Citron-Qwen4-35B-A3B-GGUF
- Repositorio de resultados: https://github.com/aiddevgen-dev/aidevgen-findings
- Motor de aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine
- Web del autor: https://aidevgen.org
