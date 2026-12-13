# Jundot/Qwen4-35B-A3B-oQ6h-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ6h-ngram-mtp es una cuantizacion de precision mixta en formato oQh trellis del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos. Lo publica el usuario Jundot en Hugging Face y esta pensado para ejecutarse con la libreria MLX de Apple, concretamente con el motor oMLX en version 0.8.6rc2 o superior. El checkpoint incorpora, ademas del modelo de lenguaje, el codificador de vision, una tabla de embeddings n-gram de 20.000 millones de parametros y un modulo de prediccion multi-token (MTP) de 859 millones de parametros.

La relevancia de esta ficha radica en que demuestra una tecnica de cuantizacion que preserva mas calidad por bit que el formato afin estandar de MLX (oQe), con reducciones de divergencia KL de hasta el 61 % en el nivel oQ2 y del 3-10 % en el nivel oQ6 empleado aqui. El checkpoint completo ocupa 71,6 GB en disco, pero gracias a la opcion de descarga de la tabla n-gram a SSD (SSD N-gram Offload) solo mantiene en memoria unos 30,6 GB de pesos.

El modelo base combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuerta (Gated Residual streams), lo que lo situa en la categoria de modelos hibridos de atencion eficiente con capacidades multimodales de imagen y texto. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con Gated DeltaNet, Qwen Sparse Attention (QSA), Gated Residual streams, codificador de vision y modulo MTP |
| Parametros totales | 35.173.647.747 en el modelo de lenguaje; 56.823 millones logicos contando n-gram, vision y MTP |
| Parametros activos | 3.000 millones (aproximado, segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh trellis de 6 bits (mayoria), afin 6 bits grupo 64, afin 8 bits grupo 64 y 128, BF16 para la tabla n-gram; media efectiva de 6,741 bits/peso sin n-gram y 10,078 bits/peso en el checkpoint completo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oQh v2, requiere oMLX 0.8.6rc2 o superior) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. Incorpora tres innovaciones arquitectonicas declaradas en la model card: Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente; Qwen Sparse Attention (QSA), que reduce el coste de atencion en secuencias largas; y Gated Residual streams, que modulan el flujo residual entre capas. Ademas incluye un codificador de vision (447 millones de parametros) que habilita la entrada de imagenes, y un modulo de prediccion multi-token (MTP) de 859 millones de parametros que permite decodificacion especulativa y generacion de varios tokens por paso.

La contribucion especifica de esta publicacion no es el entrenamiento sino la cuantizacion. Se aplica cuantizacion de precision mixta oQ con planificador de bits por tensor, almacenando la mayoria de pesos como codigos trellis de 6 bits (26.679 millones de parametros, 46,95 % del total) en lugar de niveles equiespaciados, lo que segun el autor conserva mas calidad por bit. La tabla n-gram de 20.480 millones de parametros se mantiene en BF16 original (39,02 GiB) para no degradar sus embeddings, y el resto se reparte entre afin 6 bits, afin 8 bits y BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento general en modo texto.
- Comprension de imagenes y respuesta en texto (pipeline image-text-to-text) gracias al codificador de vision de 447 millones de parametros.
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor velocidad de generacion.
- Recuperacion aumentada mediante tabla de embeddings n-gram de 20.000 millones de parametros, que puede residir en SSD.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con silicio de Apple: el checkpoint esta disenado para MLX y oMLX, de modo que un Mac Studio o MacBook Pro con memoria unificada suficiente puede ejecutar un modelo MoE de 35.000 millones de parametros manteniendo solo 30,6 GB en memoria gracias a la descarga de la tabla n-gram a SSD.
- Asistentes multimodales de escritorio: la entrada de imagen y texto permite construir aplicaciones que describan capturas, lean diagramas o respondan preguntas sobre documentos escaneados sin salir del equipo local.
- Prototipado de agentes con razonamiento multi-paso: el modulo MTP acelera la generacion y reduce la latencia en bucles de agente donde se encadenan varias llamadas al modelo.
- Generacion de texto con contexto largo: la combinacion de Gated DeltaNet y Qwen Sparse Attention esta orientada a secuencias largas, adecuada para resumir documentos extensos o mantener conversaciones multi-turno.
- Investigacion en cuantizacion: el checkpoint sirve como referencia reproducible para comparar la calidad de oQh trellis frente a oQe afin a igual tamano, con metricas de divergencia KL publicadas por el autor.
- Despliegue con requisitos de privacidad: al ejecutarse en local con MLX, los datos no abandonan el dispositivo, lo que encaja en entornos con restricciones de confidencialidad.
- Evaluacion comparativa de decodificacion especulativa: el modulo MTP incluido permite medir ganancias de throughput frente a decodificacion autoregresiva estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta divergencia KL frente al modelo BF16 en dos conjuntos de evaluacion (Aya, 304 documentos en 7 idiomas, y codigo, 64 documentos Python, con thinking desactivado):

| Nivel | Tamano oQe / oQh | KL Aya (oQe -> oQh) | KL codigo (oQe -> oQh) |
|---|---|---|---|
| oQ2 | 13,09 GB / 13,18 GB | 0,525 -> 0,206 (-61 %) | 0,0455 -> 0,0205 (-55 %) |
| oQ2.5 | 13,62 GB / 13,68 GB | 0,469 -> 0,186 (-60 %) | 0,0438 -> 0,0159 (-64 %) |
| oQ3 | 16,68 GB / 16,77 GB | 0,182 -> 0,106 (-42 %) | 0,0179 -> 0,00912 (-49 %) |
| oQ4 | 21,01 GB / 21,00 GB | 0,0869 -> 0,0672 (-23 %) | 0,00963 -> 0,00673 (-30 %) |
| oQ6 | 29,19 GB / 29,02 GB | 0,0448 -> 0,0435 (-3 %) | 0,0049 -> 0,0044 (-10 %) |

Para esta build concreta (tabla n-gram en BF16 en lugar de 4 bits), el autor reporta KL Aya de 0,043 y KL codigo de 0,00431, frente a 0,0435 y 0,00438 del build oQ6h-mtp con tabla de 4 bits.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 30,6 GB (28,5 GiB) de pesos en memoria con SSD N-gram Offload activado, mas cache KV y buffers de ejecucion. Sin offload, la tabla n-gram anade 41,0 GB adicionales.
- Almacenamiento: 71,6 GB para el repositorio completo.
- GPU recomendadas: hardware Apple Silicon con memoria unificada de al menos 32 GB; el formato oQh solo es compatible con oMLX 0.8.6rc2 o superior, por lo que no funciona en GPUs NVIDIA ni en llama.cpp, vLLM o TGI.
- GPU de consumo: si cabe en equipos Apple con 32 GB o mas de memoria unificada; no aplicable a RTX 4090 u otras GPU discretas por la dependencia de MLX.
- Opciones de despliegue: exclusivamente oMLX (version 0.8.6rc2 o superior), con ajuste SSD N-gram Offload y Trust Remote Code activado obligatoriamente, ya que el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio.
- Latencia y throughput: no disponibles; el autor indica que la decodificacion es unos pocos por ciento mas lenta que el formato oQe equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6h-ngram-mtp | 35B totales, 3B activos (56,8B logicos con n-gram, vision y MTP) | no disponible | oQh trellis 6 bits, solo oMLX | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | BF16, safetensors | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B oQe 6 bits (mismo autor) | 35B totales, 3B activos | no disponible | MLX afin, compatible con cualquier motor MLX | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan codigo Python del repositorio, lo que implica revisar el codigo antes de cargarlo en entornos de produccion.
- Compatibilidad restringida: solo funciona con oMLX 0.8.6rc2 o superior; versiones anteriores no pueden cargarlo y otros motores MLX no soportan el formato oQh trellis.
- Dependencia de hardware Apple: no es desplegable en GPU NVIDIA, AMD ni en infraestructura cloud convencional basada en CUDA.
- La tabla n-gram en BF16 ocupa 41,0 GB en disco; sin SSD N-gram Offload la huella de memoria crece hasta unos 71 GB, lo que excede la mayoria de configuraciones de consumo.
- Sin datos publicados de benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que el rendimiento real en tareas concretas no puede verificarse a partir de la informacion disponible.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- Riesgo de alucinacion y sesgos: no documentados en la model card; deben asumirse los del modelo base Qwen4-35B-A3B.
- Repositorio sin descargas ni valoraciones en el momento de la consulta, lo que reduce la evidencia de uso en produccion.
- La cuantizacion introduce divergencia respecto a BF16 (KL de 0,043 en Aya y 0,00431 en codigo para esta build), aceptable para la mayoria de usos pero no despreciable en tareas de alta precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ6h-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
