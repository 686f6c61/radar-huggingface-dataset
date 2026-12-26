# MouseWurX/Wicked-Qwen4-35B-Alibaba-GGUF

## Resumen

Wicked-Qwen4-35B-Alibaba-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario MouseWurX bajo el metodo propio denominado WickTrim. El modelo base es un transformer de arquitectura Mixture of Experts (MoE) con 56.376.690.560 parametros totales segun los metadatos del Hub, y la cuantizacion emplea precision mixta guiada por matrices de importancia (imatrix) para reducir el error frente al modelo original.

La coleccion cubre ocho variantes de cuantizacion, desde 24,1 GB (IQ2_M) hasta 37,0 GB (Q5_K_M), disenadas para ejecutarse con llama.cpp en GPU de consumo. El autor reporta que, en dos pruebas propias (texto de Wikipedia y codigo), cada archivo se aproxima mas al modelo original que la receta estandar de llama.cpp del mismo tamano, medido como error en la prediccion del siguiente token.

Es relevante porque permite desplegar localmente un modelo MoE de 35B activos con contexto configurado hasta 32.768 tokens en tarjetas graficas de 12 a 25 GB, separando la tabla de embeddings (11,5 GB) a memoria del sistema mediante la opcion `-ot per_layer_token_embd=CPU`. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun tags `qwen4_moe` y `moe` |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre indica A3B, pero la informacion no confirma el dato) |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecucion del autor |
| Tipos de cuantizacion | IQ2_M, Q2_K, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con quantizacion en precision mixta e imatrix) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con bloques de expertos dispersos (MoE). Esta publicacion no entrena el modelo: parte de los pesos del modelo base y aplica un proceso de cuantizacion denominado WickTrim, que combina cuantizacion en precision mixta con matrices de importancia (imatrix) generadas por el autor. El objetivo del metodo es minimizar la divergencia en la distribucion de probabilidad del siguiente token respecto al modelo de referencia para un presupuesto dado de memoria.

No se proporcionan en la informacion disponible datos sobre el corpus de entrenamiento del modelo base, el numero de tokens vistos, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones de inferencia especificas mas alla del ajuste de asignacion de tensores (`-ot per_layer_token_embd=CPU`) para mantener la tabla de embeddings en memoria principal y dejar la GPU libre para los capas de atencion y expertos. El autor indica que las comparativas con las recetas de llama.cpp y de otros cuantizadores se hicieron con el mismo ajuste para garantizar una comparacion justa.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation` y tag `conversational`).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- La arquitectura MoE del modelo base sugiere soporte de razonamiento y codigo, aunque la model card no detalla capacidades especificas.
- Ejecucion nativa en llama.cpp con plantilla de chat Jinja (`--jinja`).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, agentes o modo de razonamiento con etiquetas think.

## Casos de uso

- Despliegue local en GPU de consumo: con los archivos IQ2_M a Q4_K_M, un equipo con RTX 3090/4090 (24 GB) puede cargar el modelo delegando la tabla de embeddings a la CPU (`-ot per_layer_token_embd=CPU`), lo que permite ejecutar un modelo de 35B sin hardware de datacenter.
- Asistentes conversacionales con contexto de hasta 32.768 tokens: el ejemplo de ejecucion de llama-server configura `-c 32768`, suficiente para conversaciones multi-turno largas o analisis de documentos extensos en un unico paso.
- Inferencia por lotes en servidores con una sola GPU: llama-server expone una API compatible con OpenAI que permite integrar el modelo en pipelines internos sin infraestructura distribuida.
- Evaluacion comparativa de tecnicas de cuantizacion: la publicacion incluye graficas de error frente a Unsloth, Xylolabs GSQ-RCO e ISTA DASLab, util para quien investigue metodos de compresion de modelos MoE.
- Prototipado rapido de aplicaciones LLM: al ser un GGUF compatible con Ollama, LM Studio y llama.cpp, se puede integrar en prototipos sin servidor GPU dedicado.
- Educacion e investigacion sobre MoE: permite inspeccionar el comportamiento de un modelo de mezcla de expertos grande en un entorno controlado con presupuestos de memoria ajustables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica unicamente dos metricas propias de fidelidad de cuantizacion (error en la prediccion del siguiente token respecto al modelo original) sobre texto de Wikipedia y codigo:

| Archivo | Descarga | VRAM | Error en texto (WickTrim) | Error en texto (llama.cpp) | Error en codigo (WickTrim) | Error en codigo (llama.cpp) |
|---|---|---|---|---|---|---|
| 24.1GB-IQ2_M | 24 GB | 12 GB | 0.183 | 0.374 | no disponible | no disponible |
| 25.1GB-Q2_K | 25 GB | 13 GB | 0.140 | 0.365 | no disponible | no disponible |
| 26.1GB-IQ3_XXS | 26 GB | 14 GB | 0.110 | 0.235 | no disponible | no disponible |
| 27.2GB-IQ3_S | 27 GB | 15 GB | 0.086 | 0.169 | no disponible | no disponible |
| 29.4GB-Q3_K_M | 29 GB | 17 GB | 0.058 | 0.148 | no disponible | no disponible |
| 31.1GB-IQ4_XS | 31 GB | 19 GB | 0.048 | 0.087 | no disponible | no disponible |
| 33.7GB-Q4_K_M | 34 GB | 21 GB | 0.036 | 0.075 | no disponible | no disponible |
| 37.0GB-Q5_K_M | 37 GB | 25 GB | 0.031 | 0.041 | no disponible | no disponible |

Los errores en la columna de codigo se muestran en los graficos de la model card con valores aproximados (por ejemplo, 0.201 para 12 GB y 0.030 para 25 GB en WickTrim), pero la tabla de texto de la model card no los incluye fila a fila. El autor indica que en codigo, por debajo de 19 GB de VRAM, los archivos de Unsloth tienen menos error que los suyos (entre un 5% y un 26% mas de error), mientras que en texto de Wikipedia, WickTrim obtiene entre un 4% y un 20% menos de error que los archivos de Unsloth de tamano similar.

## Requisitos de hardware

- VRAM estimada: de 12 GB (IQ2_M) a 25 GB (Q5_K_M), segun la propia model card. El archivo descargado es mayor que la VRAM ocupada porque 11,5 GB de cada archivo corresponden a la tabla de embeddings, que puede colocarse en RAM del sistema con `-ot per_layer_token_embd=CPU`.
- GPU recomendadas: segun los rangos de VRAM, RTX 3060 12 GB, RTX 4070 12 GB, RTX 3080/4080 16 GB, RTX 3090/4090 24 GB, y GPUs de datacenter como A100 40 GB o H100 para las cuantizaciones mas grandes sin delegar embeddings.
- Cabe en GPU de consumo: si, desde una RTX 3060 12 GB con IQ2_M hasta una RTX 4090 24 GB con Q4_K_M, en ambos casos con la tabla de embeddings en CPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja -ngl 99 -c 32768 -ot per_layer_token_embd=CPU`), y por compatibilidad GGUF, ecosistemas como Ollama o LM Studio. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: el autor indica que los archivos de 25 GB y 29 GB escriben al 94,7% y 92,3% de la velocidad de los archivos de llama.cpp respectivamente. No se dan valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo / familia | Parametros | Contexto | Error en texto (ej. 17 GB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WickTrim (este repo) | 56,4B totales MoE | 32.768 (ejemplo) | 0.058 | Apache 2.0 | Hugging Face (GGUF) |
| llama.cpp recipe (mismo base) | 56,4B totales MoE | no disponible | 0.148 | Apache 2.0 | GGUF integrado en llama.cpp |
| Unsloth Qwen4-35B-A3B-GGUF | 56,4B totales MoE | no disponible | 0.060 (17 GB, graf. de la card) | Apache 2.0 | Hugging Face |
| Xylolabs GSQ-RCO | 56,4B totales MoE | no disponible | 0.071 (17 GB, graf. de la card) | no disponible | Hugging Face |
| ISTA DASLab | 56,4B totales MoE | no disponible | 0.070 (17 GB, graf. de la card) | no disponible | Hugging Face |

La comparativa se limita a cuantizaciones del mismo modelo base; no hay datos de modelos de otros desarrolladores con el mismo tamano en la informacion disponible.

## Limitaciones y advertencias

- El autor advierte explicitamente de que esta no es una publication oficial de Alibaba y que el equipo de Qwen no respalda esta version.
- La cuantizacion altera las respuestas respecto al modelo original; cuanto menor es el archivo, mayor es la divergencia (error 0.183 en el IQ2_M frente a 0.031 en el Q5_K_M en la metrica del autor).
- En codigo, por debajo de 19 GB de VRAM, los archivos de Unsloth presentan menos error que los de este repo.
- Los benchmarks publicados son de fidelidad de cuantizacion, no de calidad de tarea; no hay datos de MMLU, HumanEval o similares para evaluar el rendimiento real del modelo.
- No se documentan sesgos conocidos ni riesgos de alucinacion en la informacion disponible; al tratarse de una cuantizacion, los sesgos del modelo base se heredan.
- El repositorio ocupa 443,3 GB en total, por lo que descargar todas las variantes no es practico; se recomienda bajar solo el archivo que encaje en la VRAM disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara que no es un lanzamiento oficial; verificar la licencia del modelo base en el repositorio Qwen antes de usarlo en produccion.
- No se indican idiomas soportados ni longitud de contexto oficial del modelo base en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MouseWurX/Wicked-Qwen4-35B-Alibaba-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Paper tecnico de WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Codigo en GitHub: https://github.com/MouseWurX/WickTrim
- Perfil del autor: https://huggingface.co/MouseWurX
- Video explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Cuantizacion alternativa de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
