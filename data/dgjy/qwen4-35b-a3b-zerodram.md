# dgjy/Qwen4-35B-A3B-ZeroDRAM

## Resumen
Qwen4-35B-A3B-ZeroDRAM es una cuantizacion y recompresion del modelo MoE Qwen4-35B-A3B de Qwen (Alibaba), publicada por el usuario dgjy y empaquetada en un unico fichero de 17,8 GB frente a los 114 GB de los pesos originales. El objetivo del proyecto ZeroDRAM es ejecutar un modelo de 35B parametros (A3B, unos 3B activos) en equipos sin GPU dedicada y con tan solo 4-8 GB de memoria RAM, apoyandose en un SSD interno rapido para mantener fuera de memoria los expertos no necesarios en cada token.

La relevancia de esta ficha radica en que demuestra que un MoE de gran tamano puede seguir siendo usable en portatiles de gama media: con 8 GB de limite de memoria el modelo genera entre 25 y 27 tokens por segundo en un MacBook Air M4, y con 4 GB baja a 13 tokens por segundo. A cambio, la divergencia respecto al original sube a 0,213 y la calidad en MMLU solo cae de 77,7% a 76,9%, un intercambio muy favorable si el objetivo es el despliegue local, aunque el fichero depende del runtime propietario ZeroDRAM 3.0 o superior.

El modelo trabaja solo con texto (se han eliminado los modulos de vision) y soporta seis idiomas: ingles, chino, italiano, frances, aleman y espanol. La licencia es Apache-2.0, igual que la del original.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con mezcla de capas con memoria de tamano fijo (aproximadamente tres de cada cuatro capas) y capas con atencion; base Qwen4-35B-A3B |
| Parametros totales | 35B |
| Parametros activos | aproximadamente 3B (A3B); 8 de 256 expertos por capa en cada una de las 40 capas |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizacion propia (compresion ZeroDRAM), sin formatos estandar tipo Q4_K_M, AWQ o GPTQ |
| Idiomas soportados | ingles, chino, italiano, frances, aleman, espanol |
| Licencia | Apache-2.0 |
| Formato de pesos | fichero .zdram propio de ZeroDRAM 3.0+ (no compatible con safetensors, GGUF ni Transformers) |

## Arquitectura y entrenamiento
El modelo base es Qwen4-35B-A3B, un Mixture of Experts de 35B parametros con unos 3B activos: en cada uno de los 40 bloques se seleccionan 8 expertos de un total de 256 para cada token. A esa arquitectura se suma un componente hibrido en el que aproximadamente tres de cada cuatro capas mantienen un estado de memoria de tamano fijo en lugar de atencion, de modo que la longitud del texto de entrada no incrementa linealmente el coste. El fichero ZeroDRAM conserva esta estructura, pero los pesos han sido redondeados y reajustados por el compresor del proyecto para caber en 17,8 GB con paginacion a SSD.

El proceso de compresion degrada ligeramente las probabilidades predichas (divergencia 0,213 frente a 0) y la perdida (2,083 frente a 2,063) respecto al original. Esta divergencia se concentra en textos enciclopedicos y en idiomas distintos del ingles (entre 0,33 y 0,40), mientras que el rendimiento en el examen de 489 preguntas de MMLU se mantiene casi intacto. No se dispone de informacion sobre el regimen de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en el material proporcionado.

## Capacidades
- Generacion de texto y razonamiento: el modelo admite un modo con etiquetas think activable mediante `--think` o un boton en la interfaz web; por defecto responde de forma directa.
- Razonamiento de varios pasos y resolucion de problemas, evaluado en MMLU (77,7% en el original, 76,9% en esta version).
- Chat conversacional con interfaz compatible con la API de estilo OpenAI (`serve`).
- Capacidad multilingue en seis idiomas (ingles, chino, italiano, frances, aleman y espanol), con mayor divergencia respecto al original en idiomas no ingleses.
- Procesado de contextos largos sin penalizacion lineal considerable gracias a las capas de memoria de tamano fijo.
- No incluye vision ni generacion especulativa multi-token: la model card indica explicitamente que esas partes se han eliminado.
- Limitaciones de memoria controladas mediante `--memory` (en MB), que afecta a la velocidad y nunca a la respuesta; `--prefer 1` si modifica ligeramente las salidas al priorizar expertos ya en memoria.

## Casos de uso
- Despliegue local en portatil de gama media sin GPU: con un limite de 4 GB de memoria y un SSD rapido, el modelo genera texto a 13 tokens/s en un MacBook Air M4, lo que permite tener un asistente de chat de 35B funcionando en un equipo de 16 GB de RAM compartida.
- Asistente de chat en el navegador: el subcomando `serve qwen4-35b --open` expone una interfaz web y una API compatible con OpenAI, util para conectar el modelo a clientes existentes en una estacion de trabajo local sin servidor dedicado.
- Prototipado de aplicaciones con contexto largo: las capas de memoria de tamano fijo hacen que textos extensos apenas incrementen la latencia, lo que resulta adecuado para analisis de documentos largos en equipos con poca memoria.
- Uso multilingue en entornos europeos: al soportar espanol, italiano, frances y aleman junto con ingles y chino, puede emplearse para traduccion, resumen o redaccion en empresas con equipos multilingues que no quieren depender de APIs en la nube.
- Razonamiento con modo think: activando `--think` se obtienen respuestas razonadas en tareas de analisis o matematicas, con menor velocidad pero sin salir del portatil.
- Educacion e investigacion: su licencia Apache-2.0 y su bajo requisito de VRAM lo hacen adecuado para entornos academicos con presupuesto reducido en los que se necesita experimentar con un MoE de 35B.

## Benchmarks y rendimiento
| Metrica | Original (114 GB) | Esta version (17,8 GB) |
|---|---|---|
| Divergencia respecto al original (0 = identico) | 0 | 0,213 |
| Perdida (loss) | 2,063 | 2,083 |
| MMLU (489 preguntas, sin think) | 77,7% | 76,9% |

Rendimiento medido en un MacBook Air M4 (16 GB, sin ventilador) con un servidor abierto:

| Limite de memoria | Tokens por segundo | Primer token |
|---|---|---|
| 8 GB | 25-27 | 0,6 s |
| 6 GB | 21 | 1,1 s |
| 4 GB | 13 | 1,4 s |
| 4 GB con `--prefer 1` | 23 | 1,4 s |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- Memoria: desde 4 GB de RAM en adelante; el limite se fija con `--memory` en MB (por ejemplo `--memory 8000`). Es minima comparada con los 114 GB del original o con una ejecucion convencional de un modelo de 35B.
- Almacenamiento: el fichero `.zdram` ocupa 17,8 GB y debe situarse en un SSD interno rapido; el disco es parte critica del rendimiento.
- GPU: no requiere tarjeta grafica; las pruebas reportadas se hicieron en Apple Silicon (MacBook Air M4). No se indican GPU compatibles (A100, H100, RTX 4090, etc.) porque el runtime no utiliza CUDA.
- Sistemas operativos: aplicacion de escritorio para macOS (paquete ZeroDRAM-mac.zip) y linea de comandos para macOS y Linux (`./build.sh`).
- Despliegue: exclusivamente con el runtime ZeroDRAM 3.0 o superior; no funciona con llama.cpp, Ollama, TGI, vLLM ni Transformers.
- Latencia y throughput: primer token de 0,6 a 1,4 s y entre 13 y 27 tokens/s segun el limite de memoria, en el hardware citado.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B/A3B | no disponible | MMLU 77,7% | Apache-2.0 | Hugging Face, 114 GB |
| Qwen4-35B-A3B-ZeroDRAM (este) | 35B/A3B | no disponible | MMLU 76,9%; divergencia 0,213 | Apache-2.0 | Hugging Face, 17,8 GB |
| Qwen3-30B-A3B-Instruct-2507-ZeroDRAM (dgjy) | ~30B/A3B | no disponible | divergencia 0,054 respecto a su original | Apache-2.0 | Hugging Face |

Frente al original, esta version reduce el almacenamiento en un 84% (de 114 GB a 17,8 GB) y pierde 0,8 puntos en MMLU, con una divergencia notablemente mayor que la de la version ZeroDRAM de Qwen3 30B (0,054 frente a 0,213).

## Limitaciones y advertencias
- No son los pesos originales: han sido redondeados y reajustados por el compresor de ZeroDRAM, por lo que las respuestas difieren de las del modelo base.
- La divergencia respecto al original es alta en textos enciclopedicos y en idiomas distintos del ingles (0,33-0,40), con mayor riesgo de imprecision en esas areas.
- Dependencia de runtime: el fichero solo funciona con ZeroDRAM 3.0 o superior; no hay soporte para llama.cpp, Ollama, Transformers, vLLM ni otros ecosistemas.
- Requiere un SSD interno rapido; la paginacion a discos lentos deterioraria severamente la latencia.
- Esta version no incluye vision ni generacion especulativa; solo procesa texto.
- No ha sido fabricado ni verificado por Alibaba ni por el equipo de Qwen.
- Riesgo de alucinacion inherente a los modelos de lenguaje y acentuado por la recompresion; no se han publicado tasas de alucinacion.
- La opcion `--prefer 1` modifica ligeramente las respuestas (es la unica configuracion que lo hace) y debe usarse con cautela en aplicaciones sensibles.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar los terminos del runtime ZeroDRAM y del modelo base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dgjy/Qwen4-35B-A3B-ZeroDRAM
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM
- Compresor de ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/tree/main/large
- Resultados detallados: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/blob/main/docs/results.md#qwen4-35b
- Aplicacion para macOS: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/releases/latest/download/ZeroDRAM-mac.zip
- Qwen3 30B ZeroDRAM (alternativa con menor divergencia): https://huggingface.co/dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
