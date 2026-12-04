# aikexue170/rewrite3-27b-q4km

## Resumen

rewrite3-27b-q4km es la version cuantizada en GGUF Q4_K_M de rewrite3-27B, un modelo especializado en la reescritura de novelas web chinas. Lo desarrolla el usuario aikexue170 y parte de Qwen/Qwen3.8-27B como modelo base. Su proposito es concreto: tomar texto degradado por generacion automatica (lo que el autor llama "AIGC" o prosa de relleno) y reescribirlo para que resulte fluido, conserve un estilo de autor reconocible y no copie literalmente el original. Es relevante porque aborda un problema muy especifico del sector editorial chino de novelas web, donde la produccion asistida por IA ha inundado los canales de publicacion con texto de baja calidad.

El modelo incorpora un mecanismo de razonamiento especializado en la tarea de reescritura, un discriminador externo (jevnovel3 0.8B) que puntua la probabilidad de que una frase sea "mala" y cabeceras MTP (multi-token prediction) para decodificacion especulativa. Con 27.320.697.856 parametros totales, el repositorio ocupa 34 GB, aunque el archivo de pesos GGUF Q4_K_M declarado pesa 17,0 GB. La licencia es Apache 2.0 y el unico idioma declarado es el chino (zh).

Esta version Q4_K_M se presenta en la propia model card como una opcion secundaria: el autor recomienda IQ4_XS para GPUs de 16 GB, ya que Q4_K_M no cabe en esa cantidad de VRAM. La ficha resulta util para quien necesite desplegar el modelo en local con llama.cpp y quiera entender los compromisos de calidad y velocidad entre las distintas cuantizaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), con cabeceras MTP para decodificacion especulativa; no se detalla si es densa o MoE |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 16384` |
| Tipos de cuantizacion | Q4_K_M (este repositorio); tambien publicados BF16, Q8_0, FP8 W8A8, NVFP4 W4A4, IQ4_XS, Q3_K_M e IQ3_XS |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos de 17,0 GB); el repositorio incluye tambien configuracion de transformers y compressed-tensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y se afina para una tarea de reescritura con cadena de pensamiento especifica. La model card describe la construccion del dataset de la generacion anterior (rewrite2) y los tres problemas detectados: tendencia a acortar el texto, ausencia de CoT que degradaba la atencion y la generalizacion, y una identificacion deficiente de las formulas vacias propias de la IA. Para corregirlos, el autor introdujo jevnovel3 0.8B como clasificador de frases "malas", anotando al final de cada oracion la probabilidad de que sea de baja calidad.

El pipeline de datos descrito combina varias etapas: una primera expansion con Claude Opus 5.5 sobre el original humano, puntuacion con jevnovel3, correccion puntual con Spark X 2.6, nueva puntuacion y una ultima ronda de revision con Kimi K3. Despues se construyo el CoT con Gemini 4 Argon a partir de una biblioteca de patrones de prosa vacia, el texto degradado, sus puntuaciones y el texto enriquecido final. La model card tambien menciona que las cabeceras MTP fueron afinadas para mejorar los tokens por segundo (TPS) y que el modelo incorpora etiquetas think para el razonamiento. No se especifican el numero de tokens de entrenamiento ni la composicion exacta del dataset final.

## Capacidades

- Reescritura de prosa en chino: transforma texto degradado por IA en texto fluido con estilo de autor, con la restriccion declarada de no copiar mas de 15 caracteres consecutivos del original.
- Razonamiento especializado en reescritura: genera una cadena de pensamiento que identifica el tipo de prosa vacia y justifica las decisiones de reescritura, lo que segun el autor mejora la generalizacion.
- Deteccion de formulas vacias: apoyado en el discriminador jevnovel3, distingue entre frases artificiales y escritura humana.
- Decodificacion especulativa MTP: las cabeceras multi-token prediction permiten acelerar la generacion en llama.cpp con `--spec-type draft-mtp`.
- Generacion de texto conversacional: la etiqueta `conversational` y el pipeline `text-generation` indican uso en dialogos.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles mas alla del CoT de reescritura.
- Capacidades multilingues: limitadas al chino segun la model card.
- Vision y audio: no disponibles.

## Casos de uso

- Limpieza de manuscritos en plataformas de novela web: el modelo recibe capitulos generados o asistidos por IA y los reescribe para eliminar la prosa de relleno antes de la publicacion, manteniendo el estilo del autor y sin copiar el original.
- Control de calidad editorial automatizado: integrado en un pipeline previo a la revision humana, reduce el volumen de texto que los editores deben corregir manualmente, con la restriccion de 15 caracteres de copia consecutiva como criterio de aceptacion.
- Preservacion de estilo en traduccion o adaptacion: al estar afinado sobre originales humanos con caracteristicas estilisticas concretas, puede emplearse para reescribir textos manteniendo un registro literario definido.
- Generacion de variantes de un mismo pasaje: util para autores que quieren explorar distintas redacciones de una escena sin perder coherencia argumental, gracias al CoT que razona sobre la intencion del texto.
- Despliegue local en estaciones de trabajo con GPU de 24 GB o mas: la version Q4_K_M (17 GB) permite ejecutar el modelo con llama.cpp y decodificacion especulativa MTP en hardware de gama alta consumer o profesional.
- Filtrado de datasets: el modelo puede emplearse para detectar y reescribir pasajes con alta probabilidad de ser generados por IA dentro de corpus editoriales, apoyandose en la puntuacion de calidad descrita en la model card.
- Prototipado de herramientas de escritura asistida: desarrolladores que construyan asistentes de redaccion en chino pueden usar el modelo como motor de reescritura con contexto de 16k tokens en el ejemplo de despliegue.

## Benchmarks y rendimiento

La model card incluye una evaluacion propia con seis prompts y el discriminador jevnovel3, donde menor puntuacion JEV indica mejor calidad (0,08 o menos se considera limpio; 0,08-0,12, rango normal; 0,2 o mas, prosa de IA evidente). Los datos comparan formatos de cuantizacion, no modelos distintos:

| Formato | JEV medio (menor es mejor) | Desvinculacion del original (mayor es mejor) | Copia maxima (caracteres) | Copia total | Longitud del texto | Muestras demasiado largas | Tiempo medio |
|---|---:|---:|---:|---:|---:|---:|---:|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 3/6 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 0/6 | 41 s |
| NVFP4 (W4A4) | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 0/6 | 43 s |

El autor indica que FP8 es la opcion de mayor calidad, IQ4_XS casi duplica la velocidad con una penalizacion pequena de JEV y NVFP4 destaca en VRAM en Blackwell. BF16 no se evaluo en esta tanda y Q3_K_M, Q4_K_M e IQ3_XS quedaron pendientes de prueba. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M pesa 17,0 GB, por lo que la inferencia completa requiere algo mas de 17 GB solo para pesos; con cache KV en bf16 y contexto de 16k hay que sumar varios GB adicionales. El autor advierte que esta cuantizacion no cabe en una GPU de 16 GB y recomienda IQ4_XS (14,4 GB) para ese caso.
- GPU recomendadas: para Q4_K_M, GPUs de 24 GB o mas (RTX 4090, RTX 3090, A10G, L4 con offload parcial, A100 40 GB, H100). Para despliegue completo en una sola GPU consumer, IQ4_XS es la opcion indicada por el autor.
- Cabe en GPU consumer: si, en modelos de 24 GB o superiores; no en GPUs de 16 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp (nightly b12374 o superior) mediante `llama-server` con `--spec-type draft-mtp --spec-draft-n-max 3`; vLLM para las variantes BF16, FP8 y NVFP4.
- Latencia y throughput: la model card reporta 41 s de media para IQ4_XS, 43 s para NVFP4 y 71 s para FP8 en la misma maquina y con KV cache en bf16, contabilizando pensamiento y texto generado. No hay cifras de tokens por segundo para Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-27b-q4km | 27,3 B | no disponible (ejemplo a 16k) | Reescritura de novela web china con CoT y MTP | Apache 2.0 | GGUF en Hugging Face y ModelScope |
| rewrite3-27b-iq4xs | 27,3 B (misma base) | no disponible | Igual, cuantizacion IQ4_XS de 14,4 GB | Apache 2.0 | GGUF en Hugging Face y ModelScope |
| rewrite3-27b-fp8 | 27,3 B (misma base) | no disponible | Igual, W8A8 de 35,9 GB, maxima calidad segun el autor | Apache 2.0 | Safetensors en Hugging Face y ModelScope |
| Qwen/Qwen3.8-27B | 27,3 B | no disponible | Modelo base generalista | no disponible | Hugging Face |

La comparacion mas directa es con las otras cuantizaciones del mismo modelo, ya que no se han publicado resultados frente a modelos de reescritura alternativos. El modelo base Qwen3.8-27B carece de la especializacion en reescritura y del CoT entrenado para esta tarea.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de chino; su rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera deficiente.
- Dominio restringido: esta afinado para reescritura de novela web; no es un modelo generalista y puede degradarse en tareas ajenas a ese dominio.
- Riesgo de alucinacion: el autor reconoce que el modelo puede "anadir material" para ajustar la longitud, con 3 de 6 muestras demasiado largas en FP8; recomienda fijar los requisitos de longitud en el prompt.
- Copia literal: aunque la restriccion del proyecto prohibe copiar mas de 15 caracteres consecutivos, la evaluacion muestra copias maximas de 25-31 caracteres en las cuantizaciones medidas, por lo que la restriccion no se cumple de forma estricta.
- Dependencia de un discriminador externo: la puntuacion JEV procede de jevnovel3 0.8B, un modelo del mismo autor; su fiabilidad como metrica no esta validada de forma independiente.
- Datos de entrenamiento generados por modelos propietarios: el pipeline descrito usa Claude Opus 5.5, Spark X 2.6, Kimi K3 y Gemini 4 Argon, lo que puede condicionar los terminos de uso comercial derivados de esos proveedores.
- Cuantizacion: Q4_K_M no cabe en GPUs de 16 GB y el autor no ha publicado su evaluacion JEV, por lo que se desconoce la perdida de calidad frente a FP8 o IQ4_XS.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y de los datos sinteticos empleados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aikexue170/rewrite3-27b-q4km
- Version BF16: https://huggingface.co/aikexue170/rewrite3-27b-bf16
- Version Q8_0: https://huggingface.co/aikexue170/rewrite3-27b-q8_0
- Version FP8: https://huggingface.co/aikexue170/rewrite3-27b-fp8
- Version NVFP4: https://huggingface.co/aikexue170/rewrite3-27b-nvfp4
- Version IQ4_XS: https://huggingface.co/aikexue170/rewrite3-27b-iq4xs
- Version Q3_K_M: https://huggingface.co/aikexue170/rewrite3-27b-q3km
- Version IQ3_XS: https://huggingface.co/aikexue170/rewrite3-27b-iq3xs
- ModelScope (Q4_K_M): https://modelscope.cn/models/alkaid55555/rewrite3-27b-q4km
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
