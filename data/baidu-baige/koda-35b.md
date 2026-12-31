# Baidu-Baige/KODA-35B

## Resumen

KODA-35B (Kernel Optimization via Domain Adaptation) es un modelo de generacion y optimizacion de kernels CUDA desarrollado por Baidu-Baige, afinado a partir de Qwen3.6-35B-A3B. Con 35.107 millones de parametros totales y aproximadamente 3B activos en inferencia, su funcion es, dada una implementacion de referencia, proponer un kernel CUDA y ref inarlo en sucesivas rondas a partir de diagnosticos del compilador, tests de correccion, mediciones de tiempo de ejecucion y feedback de profiler proporcionado por el agente KODA.

El modelo es relevante porque aborda una de las tareas mas especializadas del stack de IA: la generacion de codigo de bajo nivel para GPU que sea a la vez correcto y mas rapido que la referencia. En los benchmarks publicados por el autor, KODA-35B alcanza un 95,6 % de correccion en KernelBench (270 problemas) y un 95,5 % en SOL-ExecBench (202 problemas), frente al 60,4 % y 64,4 % de su modelo base, con una mejora de 35,2 y 31,1 puntos porcentuales respectivamente. El modelo se publica bajo licencia Apache 2.0 en formato safetensors para la libreria transformers.

KODA-35B no es un modelo de proposito general: es una pieza de un pipeline agentico que requiere orquestacion externa (compilacion, ejecucion en sandboxes y evaluacion) para explotarse. Su encaje natural es la optimizacion de kernels en proyectos de entrenamiento e inferencia de IA, no la conversacion abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de tipo transformer (clase `qwen3_5_moe` de transformers) |
| Parametros totales | 35.107.181.936 (~35,1B) |
| Parametros activos | ~3B (segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan formatos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 70,2 GB) |
| Modelo base | Qwen/Qwen3.6-35B-A3B |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

KODA-35B hereda la arquitectura MoE de Qwen3.6-35B-A3B: un modelo de mezcla de expertos con 35,1B de parametros totales y aproximadamente 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B manteniendo la capacidad de representacion de uno de 35B. Los metadatos del Hub lo etiquetan con la arquitectura `qwen3_5_moe` y el pipeline `image-text-to-text`, lo que indica que la base soporta entrada multimodal de imagen y texto.

El entrenamiento de KODA combina el modelo base con un proceso de afinado orientado a la generacion de kernels y un bucle de adaptacion iterativa descrito por el autor: el agente compila y evalua los candidatos en sandboxes gestionados y realimenta al modelo con diagnosticos del compilador, resultados de tests de correccion, tiempos de ejecucion y datos de profiler. El autor menciona el framework de RL [LoongSage](https://github.com/baidu-baige/LoongSage) como parte del proceso. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon RLHF o DPO, ni el presupuesto de contexto efectivo.

## Capacidades

- Generacion de codigo CUDA y optimizacion iterativa de kernels a partir de una implementacion de referencia.
- Refinamiento en rondas multiples integrando diagnosticos del compilador, errores de correccion, mediciones de tiempo y feedback de profiler.
- Razonamiento multi-paso dentro de un agente externo (KODA) que cierra el bucle de compilacion y evaluacion.
- Capacidad multimodal de entrada texto-imagen heredada del pipeline `image-text-to-text` del modelo base.
- Soporte de conversacion multi-turno en el sentido de que el modelo recibe y produce turnos sucesivos de revision del kernel.
- Etiquetas think heredadas del backbone Qwen (no verificadas en la model card).
- No se documenta soporte explicito de tool calling/function calling en el sentido de APIs estructuradas: la interaccion con herramientas la orquesta el agente KODA, no el modelo por si mismo.

## Casos de uso

- Optimizacion de kernels CUDA en investigacion e ingenieria de sistemas: partiendo de una implementacion de referencia en PyTorch o CUDA naive, el modelo propone versiones optimizadas (fusion de operaciones, uso de memoria compartida, tiling, vectorizacion) y las itera con las metricas del agente. Es el caso de uso para el que se diseno el modelo.
- Aceleracion de operadores custom en pipelines de entrenamiento distribuido: para operadores fuera de las librerias estandar (atencion con mascaras exoticas, capas de normalizacion especificas), KODA-35B puede producir kernels con speedup medible frente a la referencia, con correccion verificada por tests.
- Integracion en CI de un compilador de kernels: el modelo se sirve con vLLM o SGLang y se conecta al agente KODA para ejecutar sobre un banco de problemas de regresion; los resultados de correccion (95,6 % en KernelBench) y speedup (3,15x mediano) sirven como criterios de merge.
- Preparacion de kernels para cuantizacion o kernels fusionados en inferencia de LLMs: el modelo genera candidatos que el agente evalua con benchmarks tipo SOL-ExecBench, un escenario mas cercano a produccion que KernelBench.
- Porting de operadores entre backends o generaciones de GPU: el bucle de feedback con profiler permite ajustar el kernel a la arquitectura objetivo y comprobar el consumo de recursos y el throughput.
- Educacion y auditoria de codigo GPU: el modelo genera una version alternativa de un kernel que se puede comparar con la original para detectar cuellos de botella o entender optimizaciones aplicadas, siempre con evaluacion externa.

## Benchmarks y rendimiento

Resultados publicados por el autor en KernelBench (270 problemas):

| Modelo | Correctness | Fast@1 | Fast@2 | Median speedup |
|---|---:|---:|---:|---:|
| **KODA-35B** | **95,6 %** | 88,9 % | 61,9 % | 3,15x |
| Qwen3.6-35B-A3B | 60,4 % | 24,1 % | 10,7 % | 0,94x |
| Qwen3.8-Flash-Next | 94,8 % | 82,2 % | 51,9 % | 2,27x |
| DeepSeek-V4.1-Flash-1017 | 92,6 % | **90,0 %** | **70,4 %** | **4,31x** |
| DeepSeek-V4-Flash-0731 | **95,6 %** | 77,4 % | 52,6 % | 2,26x |
| GLM-5.3 | 94,1 % | 84,4 % | 62,6 % | 2,97x |
| GLM-5.3-Flash | **95,6 %** | 80,0 % | 48,1 % | 2,02x |
| Kimi-K3 | 93,7 % | 84,8 % | 64,1 % | 2,99x |
| MiMo-v2.6-Flash-MOPD | 89,6 % | 71,1 % | 39,6 % | 1,72x |
| Recursive-Flint-40B | 68,9 % | 18,1 % | 9,3 % | 0,48x |
| MusaCoder-27B | 73,0 % | 26,7 % | 14,1 % | 0,95x |
| Kevin-32B | 5,2 % | 1,1 % | 0,7 % | 0,64x |
| IndustrialCoder-32B-Thinking | 23,7 % | 3,0 % | 1,1 % | 0,27x |

Resultados publicados por el autor en SOL-ExecBench (202 problemas con muestreo de carga de trabajo fijo):

| Modelo | Correctness | Fast@1 | Fast@2 | Median speedup |
|---|---:|---:|---:|---:|
| **KODA-35B** | 95,5 % | 78,7 % | 48,0 % | 2,10x |
| Qwen3.6-35B-A3B | 64,4 % | 17,8 % | 8,9 % | 0,73x |
| Qwen3.8-Flash-Next | 95,5 % | 74,8 % | 44,1 % | 1,70x |
| DeepSeek-V4.1-Flash-1017 | 91,6 % | **81,7 %** | **54,5 %** | **3,15x** |
| DeepSeek-V4-Flash-0731 | **98,0 %** | 67,3 % | 41,1 % | 1,37x |
| GLM-5.3 | 93,6 % | 78,7 % | 50,0 % | 2,28x |
| GLM-5.3-Flash | 96,0 % | 72,8 % | 43,6 % | 1,57x |
| Kimi-K3 | 94,6 % | 78,2 % | 44,6 % | 1,81x |
| MiMo-v2.6-Flash-MOPD | 82,2 % | 57,4 % | 32,7 % | 1,43x |
| Recursive-Flint-40B | 65,8 % | 13,4 % | 8,4 % | 0,30x |
| MusaCoder-27B | 71,3 % | 26,7 % | 14,9 % | 0,87x |
| Kevin-32B | 2,5 % | 0,0 % | 0,0 % | 0,74x |
| IndustrialCoder-32B-Thinking | 25,7 % | 3,5 % | 2,0 % | 0,59x |

Nota del autor: en KernelBench, KODA-35B iguala la mejor correccion (junto a DeepSeek-V4-Flash-0731 y GLM-5.3-Flash) y obtiene el segundo mejor speedup mediano; en SOL-ExecBench queda por detras de DeepSeek-V4.1-Flash-1017 y GLM-5.3 en speedup. Las cifras las publica el autor del modelo y no estan verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada: los pesos completos ocupan 70,2 GB en el repositorio (bf16/fp16). Con cuantizacion a 8 bits el modelo rondaria 35 GB y a 4 bits unos 18-20 GB, pero no se han publicado cuantizaciones oficiales ni se documenta su calidad.
- Con los 35,1B totales, el modelo no cabe en GPUs de consumo en precision completa ni en bf16. En 4 bits y con KV cache reducida podria encajar en una RTX 4090 (24 GB) con margen limitado; no es un escenario documentado.
- GPU recomendadas para servicio en precision completa: A100/H100/H200 de 80 GB o configuraciones multi-GPU, dado el tamano de pesos y el contexto de generacion de codigo.
- Despliegue: el autor recomienda motores compatibles con el formato transformers, como vLLM o SGLang. No se menciona soporte de llama.cpp ni Ollama; con 35B totales y sin GGUF publicado, no es una ruta directa.
- Nota operativa del autor: el servicio del modelo y la evaluacion de kernels usan recursos GPU separados. El agente KODA compila y ejecuta los candidatos en sandboxes gestionados, que requieren GPUs adicionales con CUDA.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Correctness KernelBench | Median speedup | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KODA-35B | 35,1B (~3B activos) | 95,6 % | 3,15x | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B (base) | 35,1B (~3B activos) | 60,4 % | 0,94x | no disponible en la informacion | Hugging Face |
| DeepSeek-V4.1-Flash-1017 | no disponible | 92,6 % | 4,31x | no disponible en la informacion | no disponible |
| GLM-5.3 | no disponible | 94,1 % | 2,97x | no disponible en la informacion | no disponible |
| Kimi-K3 | no disponible | 93,7 % | 2,99x | no disponible en la informacion | no disponible |

Comparado con su propio modelo base, KODA-35B gana 35,2 puntos de correccion y pasa de un speedup mediano inferior a 1x (es decir, mas lento que la referencia) a 3,15x. Frente a los modelos frontier comparados, la correccion de KODA-35B empata con los mejores y su speedup queda por detras de DeepSeek-V4.1-Flash-1017 (4,31x) y cerca de Kimi-K3 (2,99x) y GLM-5.3 (2,97x). Las entradas "no disponible" reflejan que la model card solo aporta los datos de benchmark y no los detalles tecnicos de los modelos comparados.

## Limitaciones y advertencias

- El modelo esta especializado en generacion y optimizacion de kernels CUDA; fuera de ese dominio su calidad como asistente general no esta evaluada y no se recomienda su uso.
- Requiere orquestacion externa (KODA agent, compilacion y ejecucion en sandboxes) y GPUs dedicas para esa evaluacion. Sin el bucle de feedback, el modelo pierde una parte esencial de su ventaja frente al modelo base.
- Los benchmarks publicados son del autor y no se han replicado de forma independiente. En SOL-ExecBench, DeepSeek-V4.1-Flash-1017 obtiene un speedup mediano claramente superior (3,15x frente a 2,10x) con 91,6 % de correccion.
- Riesgo de alucinacion en APIs CUDA, nombres de intrínsecos o funciones del SDK: los kernels generados pueden no compilar o compilar mal; por eso el agente exige tests de correccion y ejecucion real.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto en la informacion disponible; no se puede evaluar el comportamiento multilingue ni el tratamiento de entradas largas.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios. Hay que revisar los avisos de la licencia del modelo base (Qwen3.6-35B-A3B) incluidos en `LICENSE` del repositorio, y tener en cuenta que el codigo del agente y los datasets de benchmark tienen sus propias licencias.
- El numero de descargas es bajo (119) y el modelo es reciente (creado en noviembre de 2026), asi que la comunidad y el soporte de terceros (cuantizaciones, integraciones) son limitados.
- El tamano de 70,2 GB en safetensors dificulta el despliegue en infraestructura modesta y no hay cuantizaciones oficiales publicadas.

## Enlaces

- [Hugging Face: Baidu-Baige/KODA-35B](https://huggingface.co/Baidu-Baige/KODA-35B)
- [Modelo base: Qwen/Qwen3.6-35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B)
- [Repositorio del agente KODA](https://github.com/baidu-baige/KODA)
- [Repositorio del framework de RL LoongSage](https://github.com/baidu-baige/LoongSage)
