# augen6/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB es una cuantizacion extrema del modelo Qwen4-35B-A3B (arquitectura MoE, 35 mil millones de parametros totales y 3 mil millones activos segun la nomenclatura del nombre) desarrollada por el usuario augen6 mediante la tecnica LookAtMyQuant. El resultado es un checkpoint dividido en dos partes: una residente en RAM (3,5 GB de pico) y otra almacenada en flash (10,6 GB) que se transmite bajo demanda mediante `os.pread`. El objetivo es ejecutar un modelo MoE de 35B en un smartphone o portatil con solo 8 GB de memoria, algo inviable con las tecnicas de cuantizacion convencionales.

La innovacion principal es el particionado de expertos en capas densas y expertos enrutados calientes (residentes en RAM) frente a expertos frios (streamados desde disco con una cache LRU de 256 MB), junto con dos modos de enrutador conmutables que intercambian precision por ancho de banda de almacenamiento. Incluye ademas una tabla n-gram/embedding de 100 millones de tokens para recuperacion factual y un borrador especulativo de 4 bits de 51,9 MB para acelerar la decodificacion en Apple Silicon.

El modelo es relevante porque demuestra que es posible servir un MoE de gran tamano en hardware de consumo con presupuesto de memoria muy ajustado, a costa de un trafico de flash considerable por token (141 MB en modo `stock`, 59,3 MB en modo `fast`). La licencia no esta declarada en la informacion disponible, lo que supone una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen4-35B-A3B, con capas densas y expertos enrutados; runtime propietario LookAtMyQuant |
| Parametros totales | 35B (modelo base Qwen/Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible (la model card menciona evaluaciones en rangos 0-16K y 8K-32K, sin especificar el maximo oficial) |
| Tipos de cuantizacion | Destilacion a 2 bits del checkpoint de 11,4 GB; cola de expertos frios a 2-3 bits; borrador especulativo a 4 bits |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (capas empaquetadas) y binarios `.bin` alineados a 4096 bytes para expertos frios; runtime LookAtMyQuant (no GGUF) |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos. La receta LookAtMyQuant no reentrena el modelo desde cero, sino que destila los pesos a 2 bits partiendo del checkpoint intermedio de 11,4 GB y reorganiza el almacenamiento en dos niveles: pesos calientes (proyecciones densas, cabeza de salida, expertos enrutados mas usados y enrutadores) residentes en RAM, y expertos frios almacenados en ficheros `layer_XX_cold.bin` alineados a 4096 bytes y leidos con `os.pread`. La cache LRU de 256 MB gestiona los expertos frios mas recientes.

Entre las innovaciones tecnicas destacan: dos conjuntos de enrutadores conmutables en `steering.safetensors` (modo `stock`, que replica la precision del modelo destilado de 11,4 GB, y modo `fast`, que reduce un 2,4x el trafico de flash por token); una tabla n-gram/embedding de 100 millones de tokens (7,07 GB) con lectura paralela de 16 vias y fijacion opcional de buckets calientes en RAM (`--ple-ram-mb`); una cola de precision de 2-3 bits que recupera +6,4 puntos porcentuales en recall factual sobre PopQA y SimpleQA sin coste adicional de RAM; y un borrador especulativo de 4 bits de 51,9 MB que logra 1,87 tokens por paso de verificacion sin perdida de calidad. El runtime soporta Apple Silicon (MLX) y NVIDIA CUDA.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento matematico y cientifico: la model card reporta resultados en competicion matematica, MATH-500 nivel 5 y ciencia de posgrado.
- Razonamiento multi-hop sobre contextos largos (evaluado en el rango 8K-32K).
- Recuperacion factual mejorada mediante la tabla n-gram/embedding de 100 millones de tokens (PopQA, SimpleQA).
- Modo de razonamiento explicito: la API Python expone `thinking=True` para activar el modo de pensamiento (etiquetas think).
- Decodificacion especulativa opcional con borrador de 4 bits en Apple Silicon.
- Conmutacion instantanea entre modos de enrutador (`stock` y `fast`) sin recargar el modelo.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Inferencia local en smartphone de 8 GB: el checkpoint cabe en un presupuesto de 3,5 GB de RAM pico mas 10,6 GB de almacenamiento flash, permitiendo ejecutar un MoE de 35B en un telefono de gama alta sin conexion.
- Portatiles de 8 GB de RAM: el split permite servir el modelo en equipos con memoria unificada ajustada (por ejemplo, Apple Silicon de gama base) usando el runtime MLX con el borrador especulativo para acelerar la decodificacion.
- Razonamiento matematico asistido sin servidor: el modo `stock` alcanza 71,67% en competicion matematica y 97,01% en MATH-500 L5, adecuado para tutoria o resolucion de problemas paso a paso en local.
- Recuperacion factual en dominios cerrados: la tabla n-gram de 100 millones de tokens y la precision de cola de 2-3 bits mejoran el recall en preguntas factuales (PopQA, SimpleQA), util para asistentes de consulta offline.
- Investigacion en cuantizacion y streaming de expertos: el repositorio sirve como referencia reproducible para estudiar el compromiso entre precision, trafico de flash y latencia en sistemas MoE con offload.
- Despliegue en entornos con GPU NVIDIA limitada: el runtime CUDA permite usar el modo `fast` (59,3 MB de lectura por token) para reducir el ancho de banda de almacenamiento en servidores con NVMe.
- Prototipado de agentes conversacionales en ingles: la API Python con streaming y modo de pensamiento facilita integrar el modelo en pipelines de generacion conversacional.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (263 items combinados):

| Metrica | Modo `stock` | Modo `fast` |
|---|---:|---:|
| Competicion matematica (60) | 71,67% | 55,00% |
| MATH-500 L5 (67) | 97,01% | 95,52% |
| Ciencia de posgrado (64) | 68,75% | 46,88% |
| Multi-hop 8K-32K (72) | 100,00% | 97,22% |
| Precision combinada (263) | 85,17% | 74,90% |
| Divergencia next-token 0-16K (nats/token) | 0,0922 | 0,1284 |
| Lectura de flash por token | 141,0 MB | 59,3 MB |

Velocidad de decodificacion (single-stream, `bs=1`, suma de kernels GPU y lecturas NVMe/PCIe solapadas):

| Modo | H100 (tokens/s) | Apple M5 Max (tokens/s) | Apple M5 Max + borrador 4 bits (tokens/s) |
|---|---:|---:|---:|
| `stock` | 157,0 | 60,4 | 61,5 |
| `fast` | 163,0 | 64,3 | 74,8 |

Comparativa dentro de la propia familia LookAtMyQuant:

| Release | Memoria | Almacenamiento | Precision combinada | Divergencia (nats/token) |
|---|---:|---:|---:|---:|
| 19,1 GB | 19,1 GB | 26,13 GB | 90,11% | 0,0206 |
| 14,7 GB | 14,7 GB | 21,69 GB | 88,59% | 0,0495 |
| 11,4 GB | 11,4 GB | 18,45 GB | 85,17% | 0,0922 |
| 5,3-13,5 GB split | 5,3 GB pico | 17,07 GB frio | 84,41% / 88,59% | 0,0813 / 0,0495 |
| 3,5-10,6 GB (este repo) | 3,5 GB pico | 15,62 GB frio | 85,17% / 74,90% | 0,0922 / 0,1284 |

## Requisitos de hardware

- RAM: 3,5 GB de pico (2,90 GB de pesos calientes mas 0,256 GB de cache LRU de expertos frios, mas aproximadamente 0,45 GB de cache KV y overhead del runtime).
- Almacenamiento: 15,62 GB de flash frio mas 18,56 GB totales en disco.
- GPU recomendadas: NVIDIA H100 para maximo throughput (157-163 tokens/s); Apple Silicon M5 Max para uso local (60,4-74,8 tokens/s con borrador).
- Cabe en consumer: si, en equipos con 8 GB de RAM (smartphone de gama alta o portatil con memoria unificada) siempre que se disponga de 18,56 GB de almacenamiento rapido.
- Opciones de despliegue: runtime LookAtMyQuant (`lamq generate`), que soporta Apple Silicon MLX y NVIDIA CUDA. No compatible con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: ver tabla de decodificacion; el trafico de flash por token (141 MB en `stock`, 59,3 MB en `fast`) es el principal cuello de botella en almacenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (3,5-10,6 GB split) | 35B totales / 3B activos | no disponible | 85,17% (stock) / 74,90% (fast) | no disponible | Hugging Face, runtime LookAtMyQuant |
| LookAtMyQuant 19,1 GB | 35B totales / 3B activos | no disponible | 90,11% | no disponible | Hugging Face, mismo runtime |
| LookAtMyQuant 11,4 GB | 35B totales / 3B activos | no disponible | 85,17% | no disponible | Hugging Face, mismo runtime |
| LookAtMyQuant 5,3-13,5 GB split | 35B totales / 3B activos | no disponible | 84,41% / 88,59% | no disponible | Hugging Face, mismo runtime |

No se dispone de datos de benchmarks comparables con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no es posible confirmar si el uso comercial esta permitido; debe verificarse antes de cualquier despliegue en produccion.
- Solo soporta ingles; no se documentan capacidades multilingues.
- El rendimiento depende criticamente de la velocidad de almacenamiento: el modo `stock` requiere 141 MB de lectura de flash por token, lo que puede degradar la latencia en almacenamiento lento.
- El modo `fast` reduce el trafico un 2,4x pero cae a 74,90% de precision combinada, con perdidas severas en ciencia de posgrado (46,88% frente a 68,75%).
- La cuantizacion a 2 bits y la precision de cola de 2-3 bits introducen divergencia respecto al modelo original (0,0922 nats/token en `stock`), con riesgo de alucinacion y degradacion en tareas fuera de las evaluadas.
- El checkpoint es una destilacion de una destilacion (2 bits sobre el de 11,4 GB), por lo que los errores pueden acumularse.
- No es compatible con runtimes estandar (vLLM, llama.cpp, Ollama); requiere el runtime LookAtMyQuant, lo que limita la portabilidad y el soporte.
- Los benchmarks reportados son del autor, sobre conjuntos pequenos (60-72 items por tarea) y sin validacion independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/augen6/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint destilado de 11,4 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
- Checkpoint de 19,1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-19.1GB
- Checkpoint de 14,7 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Split de 5,3-13,5 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB
- Borrador especulativo de 4 bits: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
