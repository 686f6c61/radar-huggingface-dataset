# Jundot/Qwen4-35B-A3B-oQ2.5h-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ2.5h-ngram-mtp es una cuantizacion mixta de precision del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Esta version la publica el usuario Jundot dentro del ecosistema oMLX, empleando el formato de cuantizacion oQh trellis (v2) y anadiendo una tabla de embeddings n-gram de 20.480 millones de parametros junto con una cabeza de prediccion multi-token (MTP) de 859 millones de parametros. El checkpoint completo almacena 56.823 millones de parametros logicos en 56,0 GB de repositorio.

El modelo base combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuerta (Gated Residual streams), lo que lo situa en la familia de arquitecturas hibridas de atencion eficiente. La cuantizacion oQh sustituye los niveles uniformes por codigos trellis, lo que segun el autor mejora la divergencia KL respecto al modelo BF16 entre un 23 % y un 64 % a igual tamano de archivo en comparacion con el formato oQe. El nivel oQ2.5 mantiene el modelo de lenguaje en 13,679 GB, lo que permite ejecutarlo en equipos con memoria unificada moderada si se descarga la tabla n-gram a SSD.

Su relevancia practica es doble: por un lado demuestra que es posible comprimir un MoE vision-lenguaje de 35B/3B activos a una media efectiva de 3,320 bits por peso (excluyendo la tabla n-gram) con perdida de calidad controlada; por otro, introduce un mecanismo de offload de la tabla n-gram a SSD que evita cargar 41 GB en memoria. Requiere oMLX 0.8.6rc2 o superior y Trust Remote Code activado, lo que limita su uso a ese runtime concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) vision-lenguaje con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual streams; incluye encoder de vision, tabla n-gram y cabeza MTP |
| Parametros totales | 56.823 millones logicos en el checkpoint (26.218 millones reportados en safetensors); el modelo base tiene 35B totales y 3B activos |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh trellis v2 en 2,5, 3 y 6 bits; affine 4 bits grupo 64 y 8 bits grupos 64/128; BF16 para la tabla n-gram y parte de los pesos. Media efectiva 3,320 bits/peso sin n-gram, 7,890 bits/peso con todo el checkpoint |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (libreria mlx), formato oQh trellis v2 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE vision-lenguaje con 35B parametros totales y 3B activos por token. La arquitectura combina Gated DeltaNet (una variante de atencion lineal con estado recurrente) con Qwen Sparse Attention, y anade flujos residuales con compuerta. Esta mezcla busca reducir el coste de atencion en contextos largos manteniendo la calidad de un transformer denso. El checkpoint incluye cuatro componentes: el modelo de lenguaje (35,038B logicos), la tabla de embeddings n-gram (20,480B), el encoder de vision (0,447B) y la cabeza MTP (0,859B).

La cuantizacion oQh trellis v2 codifica la mayoria de los pesos como codigos trellis en lugar de niveles uniformes, lo que segun el autor conserva mas calidad por bit. El planificador oQ asigna bits por tensor: 17,717B a 2,5 bits trellis, 14,496B a 3 bits trellis, 1,439B a 6 bits trellis, 1,413B a 8 bits affine grupo 64 y 0,805B a 4 bits affine grupo 64. La tabla n-gram se mantiene en BF16 (20,950B) para preservar su calidad. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La cabeza MTP habilita decodificacion especulativa multi-token, y la tabla n-gram actua como memoria asociativa de recuperacion de tokens.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline image-text-to-text indica entrada de imagen y texto con salida de texto.
- Procesamiento de vision: encoder de vision de 0,447B parametros integrado en el checkpoint.
- Decodificacion especulativa multi-token mediante la cabeza MTP (859M parametros), que acelera la generacion al proponer varios tokens por paso.
- Recuperacion asistida por tabla n-gram de 20,480B parametros, que puede mantenerse en SSD y consultarse por filas.
- Capacidades de mezcla de expertos con 3B parametros activos, lo que reduce el coste computacional por token frente a un modelo denso de 35B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon con memoria unificada: el modelo de lenguaje ocupa 13,679 GB y la tabla n-gram puede quedar en SSD, por lo que un equipo con 16-24 GB de memoria unificada puede cargar los pesos del LM y dejar el resto en disco. Adecuado para prototipado y pruebas de concepto en portatiles y Mac Studio.
- Descripcion de imagenes y respuesta visual a preguntas: el encoder de vision y el pipeline image-text-to-text permiten construir asistentes que reciben capturas, diagramas o fotografias y generan texto explicativo. Util para documentacion tecnica automatizada.
- Evaluacion de tecnicas de cuantizacion: investigadores que comparan oQh trellis frente a oQe affine pueden usar este checkpoint como referencia reproducible, ya que el autor publica divergencias KL por nivel y por dominio (Aya y codigo Python).
- Despliegue con decodificacion especulativa: la cabeza MTP permite experimentar con generacion multi-token en oMLX para medir ganancias de throughput frente a decodificacion autoregresiva clasica.
- Investigacion sobre recuperacion n-gram: la tabla de 20,480B parametros con offload a SSD sirve para estudiar memorias asociativas de tokens en modelos MoE sin cargar 41 GB en RAM.
- Servicio de chat multimodal de baja concurrencia: con 3B parametros activos, el coste por token es bajo, lo que permite atender conversaciones con imagen en entornos de un solo usuario o pocos usuarios concurrentes.
- Fine-tuning o experimentacion sobre el modelo base: al estar bajo Apache 2.0 y derivar de Qwen4-35B-A3B, se puede adaptar para dominios verticales, aunque la cuantizacion limita el entrenamiento directo sobre estos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta divergencias KL respecto al modelo BF16 en oMLX:

| Nivel | Tamano oQe / oQh | Aya KL (oQe -> oQh) | Codigo KL (oQe -> oQh) |
|---|---|---|---|
| oQ2 | 13,09 GB / 13,18 GB | 0,525 -> 0,206 (-61 %) | 0,0455 -> 0,0205 (-55 %) |
| oQ2.5 | 13,62 GB / 13,68 GB | 0,469 -> 0,186 (-60 %) | 0,0438 -> 0,0159 (-64 %) |
| oQ3 | 16,68 GB / 16,77 GB | 0,182 -> 0,106 (-42 %) | 0,0179 -> 0,00912 (-49 %) |
| oQ4 | 21,01 GB / 21,00 GB | 0,0869 -> 0,0672 (-23 %) | 0,00963 -> 0,00673 (-30 %) |
| oQ6 | 29,19 GB / 29,02 GB | 0,0448 -> 0,0435 (-3 %) | 0,0049 -> 0,0044 (-10 %) |

El conjunto Aya son 304 documentos en 7 idiomas y el de codigo son 64 documentos Python, con thinking desactivado. Este build concreto (tabla n-gram en BF16) mide Aya KL 0,184 y codigo KL 0,0164, frente a 0,186 y 0,0159 del build oQ2.5h-mtp con tabla n-gram de 4 bits.

## Requisitos de hardware

- VRAM/memoria para inferencia: 15,1 GB (14,0 GiB) de pesos en memoria con SSD N-gram Offload activado. El cache KV y los buffers de runtime se suman a esa cifra.
- Sin offload, el checkpoint completo ocupa 56,043 GB (52,194 GiB), de los cuales 40,961 GB corresponden a la tabla n-gram.
- GPU recomendadas: Apple Silicon con memoria unificada (el runtime es MLX, no CUDA). No se documentan GPUs NVIDIA en la informacion disponible.
- Cabe en consumer GPU: no aplica directamente; en Apple Silicon, un equipo con 16-24 GB de memoria unificada puede ejecutar el LM con offload del n-gram a SSD.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o superior. No es compatible con llama.cpp, vLLM, Ollama ni TGI, ya que el formato oQh trellis v2 y el offload n-gram son especificos de oMLX.
- Latencia y throughput: no disponibles. El autor indica que la decodificacion en oQh es "unos pocos por ciento mas lenta" que en oQe a igual nivel, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX y otros | Pesos BF16 originales, referencia de calidad |
| Qwen4-35B-A3B-oQ2.5h-ngram-mtp (este) | 56,823B logicos (35B LM + 20,48B n-gram + 0,859B MTP + 0,447B vision) | no disponible | Apache 2.0 | Solo oMLX 0.8.6rc2+ | Cuantizado oQh trellis 2,5 bits, KL 0,184 en Aya |
| Qwen4-35B-A3B oQe nivel 2.5 (referencia del autor) | 35B LM | no disponible | Apache 2.0 | Cualquier motor MLX compatible | Formato affine estandar, KL 0,469 en Aya, 13,62 GB |

No se dispone de datos de benchmarks de modelos de terceros en la informacion proporcionada, por lo que no se comparan resultados de tareas estandar.

## Limitaciones y advertencias

- Requiere oMLX 0.8.6rc2 o superior; versiones anteriores no pueden cargar el formato oQh trellis v2.
- Necesita Trust Remote Code activado, ya que el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio. Esto implica un riesgo de seguridad si no se confia en el origen.
- El checkpoint esta cuantizado a una media de 3,320 bits/peso (sin n-gram), lo que introduce perdida de calidad medible: KL 0,184 en Aya y 0,0164 en codigo frente al BF16.
- La tabla n-gram de 41 GB solo es practica con SSD N-gram Offload; sin esa opcion el requisito de memoria crece hasta 52,194 GiB.
- No se documentan idiomas soportados, longitud de contexto, sesgos conocidos ni tasas de alucinacion.
- El uso comercial esta permitido por la licencia Apache 2.0, pero la dependencia de oMLX y de Trust Remote Code condiciona el despliegue en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion comunitaria independiente.
- Al ser una cuantizacion, no es adecuado para fine-tuning directo sobre estos pesos; habria que partir del modelo base Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ2.5h-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
