# Jundot/Qwen4-35B-A3B-oQ6h-mtp

## Resumen

Qwen4-35B-A3B-oQ6h-mtp es un checkpoint cuantizado en formato oQh trellis (oQh v2) del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por el usuario Jundot. El modelo base es un MoE de vision-lenguaje con 35.000 millones de parametros totales y 3.000 millones activos, que combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuerta (Gated Residual). El checkpoint incorpora el modelo de lenguaje, un embedding n-gram de 20.480 millones de parametros, el codificador de vision y una cabeza de prediccion multi-token (MTP) de 0,859.000 millones.

La relevancia de esta ficha est una cuantizacion mixta de precision que almacena la mayor parte de los pesos como codigos trellis en lugar de niveles uniformemente espaciados, con un promedio efectivo de 6,741 bits por peso en el modelo de lenguaje (6,834 bits/peso en el checkpoint completo). El resultado ocupa 27,026 GiB para el modelo de lenguaje, frente a los 29,19 GB de la variante oQe equivalente, y reduce la divergencia KL respecto al modelo BF16 entre un 3 % y un 10 % en el nivel oQ6 segun la comparativa publicada por el autor.

El checkpoint es especifico de MLX y depende del motor oMLX (version 0.8.6rc2 o posterior). Incluye ademas MTP, que permite decodificacion especulativa sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE vision-lenguaje con Gated DeltaNet, Qwen Sparse Attention (QSA), Gated Residual y cabeza MTP; cuantizacion oQh trellis (oQh v2) |
| Parametros totales | 56,823 B en el checkpoint completo (35,038 B de modelo de lenguaje, 20,480 B de embedding n-gram, 0,447 B de vision, 0,859 B de cabeza MTP); modelo base: 35 B |
| Parametros activos | 3 B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: trellis 6-bit row scale (46,951 % de los pesos logicos, 6,03 bits/peso), afin 6-bit grupo 64 (1,417 %, 6,50 bits/peso), afin 8-bit grupo 128 y grupo 64 (14,763 %, 8,25-8,50 bits/peso), BF16 (0,827 %, 16 bits/peso), embedding n-gram afin 6-bit grupo 32 (36,042 %, 7,00 bits/peso); media efectiva 6,741 bits/peso sin n-gram / 6,834 bits/peso completa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato oQh trellis (oQh v2), libreria MLX; 48,544 GB / 45,210 GiB en total |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal de 35 B de parametros con 3 B activos por token, resultado de sustituir parte del mecanismo de atencion por Gated DeltaNet (una atencion lineal con estado recurrente) combinado con Qwen Sparse Attention y flujos residuales con compuerta. A esta columna vertebral se le suman un codificador de vision de 0,447 B, un embedding n-gram de 20,480 B y una cabeza MTP de 0,859 B que soporta prediccion multi-token, es decir, decodificacion especulativa.

El checkpoint no es un entrenamiento nuevo sino una cuantizacion realizada con la herramienta oQ de oMLX en precision mixta, donde un planificador asigna bits por tensor y oQh codifica la mayoria de los pesos como codigos trellis con escala por fila. El autor no publica detalles del dataset de entrenamiento del modelo base ni de si hubo RLHF o DPO; ese patron queda fuera del alcance de esta ficha. La comparativa de calidad publicada por el autor se limita a divergencia KL frente al modelo BF16 sobre un conjunto Aya de 304 documentos en 7 idiomas y un conjunto de codigo de 64 documentos Python con el modo de razonamiento desactivado.

## Capacidades

- Generacion de texto y razonamiento multimodal de entrada (imagen y texto) segun el pipeline declarado `image-text-to-text`.
- Codificacion y generacion de codigo: la comparativa de cuantizacion usa un conjunto de 64 documentos Python como referencia de calidad.
- Comprension multilingue: la evaluacion de calidad KL del autor emplea 304 documentos en 7 idiomas.
- Prediccion multi-token (MTP) para decodificacion especulativa, con cabeza dedicada de 0,859 B.
- Memoria asociativa mediante embedding n-gram de 20,480 B parametros, con opcion de offload a SSD.
- Modo de razonamiento conmutable (el autor indica que la comparativa de calidad se hizo "con thinking off", es decir, con etiquetas think desactivadas).
- Capacidad MoE de activar solo 3 B de los 35 B por token, adecuada para despliegues con presupuesto de computo limitado por token.

## Casos de uso

- Asistencia sobre documentos e imagenes en local en un Mac Apple Silicon: el checkpoint se carga con oMLX y la variante con SSD N-gram Offload mantiene 30,6 GB / 28,5 GiB en memoria, lo que encaja en equipos con 32 GiB o mas de memoria unificada.
- Decodificacion especulativa acelerada: la cabeza MTP permite predecir varios tokens por paso, reduciendo la latencia de generacion frente a la version sin MTP del mismo modelo.
- Ingestion de corpus largos con recuperacion sobre n-gramas: los 20.480 B de embedding n-gram pueden permanecer en SSD y leerse solo por filas durante la inferencia, util para entornos con RAM limitada frente al peso total.
- Generacion de codigo asistida con razonamiento conmutable: el modelo ofrece un modo de razonamiento activo y otro desactivado, de modo que los pipelines pueden activar las etiquetas think solo en tareas que las requieran.
- Analisis de imagenes tecnicas con descripcion textual: el codificador de vision permite tareas de image-text-to-text como descripcion de capturas o extraccion de informacion de documentos escaneados.
- Evaluacion comparativa de cuantizaciones: dado que el autor publica KL frente a BF16 en 5 niveles de cuantizacion, sirve como referencia para elegir el nivel que cumpla con un error maximo de divergencia dado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor unicamente reporta divergencia KL frente al modelo BF16:

| Nivel | Tamaño oQe / oQh | Aya KL, oQe -> oQh | Codigo KL, oQe -> oQh |
|---|---|---|---|
| oQ2 | 13,09 GB / 13,18 GB | 0,525 -> 0,206 (-61 %) | 0,0455 -> 0,0205 (-55 %) |
| oQ2.5 | 13,62 GB / 13,68 GB | 0,469 -> 0,186 (-60 %) | 0,0438 -> 0,0159 (-64 %) |
| oQ3 | 16,68 GB / 16,77 GB | 0,182 -> 0,106 (-42 %) | 0,0179 -> 0,00912 (-49 %) |
| oQ4 | 21,01 GB / 21,00 GB | 0,0869 -> 0,0672 (-23 %) | 0,00963 -> 0,00673 (-30 %) |
| oQ6 (este checkpoint) | 29,19 GB / 29,02 GB | 0,0448 -> 0,0435 (-3 %) | 0,0049 -> 0,0044 (-10 %) |

El conjunto Aya son 304 documentos en 7 idiomas y el de codigo son 64 documentos Python, evaluados con el modo de razonamiento desactivado. Los tamaños no incluyen el embedding n-gram ni la cabeza MTP.

## Requisitos de hardware

- Memoria para cargar el modelo con SSD N-gram Offload activado: 30,6 GB / 28,5 GiB en memoria; la tabla n-gram de 17,9 GB permanece en SSD.
- Almacenamiento del checkpoint completo: 48,544 GB / 45,210 GiB en disco.
- Requiere plataforma Apple Silicon y motor oMLX 0.8.6rc2 o posterior; las versiones anteriores no pueden cargar el formato oQh.
- En oMLX 0.8.6rc2 es obligatorio activar Trust Remote Code, ya que el tokenizer y la plantilla de chat se ejecutan como codigo Python incluido en el repositorio; desde oMLX 0.8.6 la carga no requiere ese ajuste.
- Cabe en Mac con 32 GiB de memoria unificada o superior; no hay informacion sobre ejecucion en GPU NVIDIA ni sobre soporte en vLLM, llama.cpp, Ollama o TGI, ya que el formato es exclusivo de MLX/oMLX.
- Latencia y throughput: no disponible numericamente; el autor solo indica que la decodificacion de oQh es "unos puntos porcentuales mas lenta" que la de oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs BF16) | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6h-mtp (este) | 35 B MoE (+20,48 B n-gram, +0,86 B MTP) | no disponible | 0,0435 (Aya), 0,0044 (codigo) | Apache 2.0 | oMLX 0.8.6rc2+ |
| Qwen4-35B-A3B-oQ6e | 35 B MoE | no disponible | 0,0448 (Aya), 0,0049 (codigo) | Apache 2.0 | Cualquier motor MLX |
| Qwen4-35B-A3B-oQ4h | 35 B MoE | no disponible | 0,0672 (Aya), 0,00673 (codigo) | Apache 2.0 | oMLX 0.8.6rc2+ |
| Qwen/Qwen4-35B-A3B (BF16) | 35 B MoE / 3 B activos | no disponible | Referencia | Apache 2.0 | Varios |

## Limitaciones y advertencias

- Dependencia de motor: solo es cargable por oMLX 0.8.6rc2 o superior; cualquier otro runtime MLX u otro formato (GGUF, vLLM, llama.cpp) no lo soporta.
- Ejecucion de codigo remoto: en oMLX 0.8.6rc2 hay que habilitar Trust Remote Code porque el tokenizer y el renderizado de chat incluyen Python del repositorio. Es un riesgo de seguridad en entornos compartidos o multiarrendatario.
- La decodificacion con oQh es algunos puntos porcentuales mas lenta que con oQe a igual tamaño, y solo se gana un 3 % de KL en Aya y un 10 % en codigo respecto a oQe en nivel 6.
- La cuantizacion introduce divergencia respecto al BF16 (KL 0,0435 en Aya y 0,0044 en codigo para oQ6), con mayor deriva en idiomas y dominios no cubiertos por los conjuntos de evaluacion publicados.
- No se publican resultados en benchmarks estandar ni datos de contexto maximo, por lo que no se puede verificar rendimiento en tareas de razonamiento o recuperacion larga.
- La tabla n-gram de 17,9 GB solo puede mantenerse fuera de memoria con SSD N-gram Offload; sin esa opcion el pico de memoria crece por encima de los 28,5 GiB.
- Los sesgos conocidos del modelo base no estan documentados en la informacion disponible.
- La licencia Apache 2.0 heredada del modelo base permite uso comercial, pero requiere incluir el aviso de licencia y el aviso de cambios de la cuantizacion.

## Enlaces

- Checkpoint: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ6h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
