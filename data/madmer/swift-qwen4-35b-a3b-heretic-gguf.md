# Madmer/Swift-Qwen4-35B-A3B-Heretic-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Heretic-GGUF es una cuantizacion GGUF en Q4_K_M del checkpoint exploitnet/Swift-Qwen4-35B-A3B-Heretic, publicado por Madmer. El modelo subyacente es un Qwen4-35B-A3B de arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, afinado por UkisAI (variante Swift, con razonamiento mas corto) y modificado por darrellbest (variante Heretic, que elimina la mayor parte de los rechazos). El paquete GGUF anade ademas una tabla de n-gramas (engram) por capas y un codificador de vision en BF16 para entrada de imagenes.

La relevancia practica de esta ficha esta en el formato de despliegue: la cuantizacion con matriz de importancia (imatrix) reduce el peso del modelo a 21,9 GB y permite ejecutar la ventana completa de 262.144 tokens en una GPU de 8 GB de VRAM apoyandose en 64 GB de RAM mediante el motor Quasar, con decodificacion especulativa MTP. Es un caso poco habitual de modelo MoE de gran contexto orientado a hardware de consumo.

El modelo esta publicado bajo licencia Apache 2.0 y su pipeline declarado es image-text-to-text (entrada de texto e imagenes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer con proyecciones de hiperconexion y atencion dispersa |
| Parametros totales | 35B (metadatos del Hub: 20.480.458.752 parametros en pesos) |
| Parametros activos | 3B |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4_K_M con matriz de importancia (expertos en Q4_K y Q6_K; proyecciones de hiperconexion e indices de atencion dispersa en BF16; normas y router de expertos en F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo principal, tabla de n-gramas engram Q8_0 y codificador de vision mmproj BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que explica que una cuantizacion Q4_K_M de 21,9 GB mantenga una velocidad de generacion alta en hardware modesto. Incluye dos componentes tecnicos destacables: proyecciones de hiperconexion (mantenidas en BF16 por su sensibilidad a la cuantizacion) y proyecciones de indice de atencion dispersa (tambien en BF16). El codificador de vision va en un archivo separado `mmproj` en BF16 de 0,9 GB.

La cuantizacion se genero con llama.cpp b13435 a partir del checkpoint BF16 en la revision `167c67bcea`, usando una matriz de importancia de bartowski/ukisai_Swift-Qwen4-35B-A3B-GGUF (633 entradas, 543 chunks). Los expertos se reparten entre Q4_K (100 tensores) y Q6_K (20 tensores), mientras que las normas y el router de expertos se conservan en F32. El modelo base combina el fine-tune Swift de UkisAI (razonamiento mas corto) con la modificacion Heretic de darrellbest (reduccion de rechazos), integrados por exploitnet. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con un modo de razonamiento mas breve que el modelo sin Swift (etiquetas think).
- Entrada multimodal de texto e imagenes mediante el codificador de vision `mmproj-Swift-Qwen4-35B-A3B-Heretic-BF16.gguf`.
- Generacion de codigo, trazado de ejecucion, ensamblador x86, diseño de memoria en C++ y logica, segun las tareas de evaluacion publicadas por el autor.
- Aritmetica y problemas logicos de dificultad baja y media.
- Contexto largo de hasta 262.144 tokens, con atencion dispersa.
- Decodificacion especulativa mediante la cabeza MTP del modelo base, descargada automaticamente por Quasar en el primer arranque.
- API compatible con OpenAI a traves de Quasar (`/v1`) y servidor `llama-server` con soporte de plantilla Jinja.
- Soporte de tool calling y agentes: no documentado explicitamente en la model card; el autor menciona integracion con Qwen Code Desktop mediante un parche no oficial con compactacion de contexto en segundo plano.

## Casos de uso

- Analisis de repositorios grandes: con 262.144 tokens de contexto, el modelo puede cargar varios ficheros fuente y trazar flujos de ejecucion o detectar errores de memoria en C++ sin trocear el codigo.
- Revision de codigo asistida en local: el modelo corre en una GPU de consumo con 8 GB de VRAM y 64 GB de RAM, por lo que puede integrarse en flujos de desarrollo sin enviar codigo propietario a servicios externos.
- Asistente de programacion de bajo nivel: las tareas de evaluacion del autor cubren ensamblador x86 y diseño de memoria, lo que lo hace util para depuracion de binarios y analisis de estructuras.
- Procesamiento de documentacion tecnica con imagenes: la entrada multimodal permite extraer informacion de diagramas, capturas de pantalla y esquemas junto con el texto que los acompaña.
- Agente de terminal con contexto persistente: mediante Qwen Code Desktop y el parche no oficial, el modelo actua como asistente de linea de comandos con compactacion de contexto en segundo plano y carga/descarga del modelo bajo demanda.
- Prototipado de aplicaciones conversacionales sin filtros: al tener los rechazos reducidos, es adecuado para investigacion de seguridad, red teaming y generacion de contenido que otros modelos rechazan; requiere salvaguardas propias en produccion.
- Evaluacion comparativa de tecnicas de cuantizacion: el paquete incluye imatrix, tabla engram separada y pesos mixtos Q4_K/Q6_K, lo que permite estudiar el impacto de cada decision en perplejidad y velocidad.

## Benchmarks y rendimiento

El autor publica una evaluacion comparativa frente a un Qwen4-35B-A3B sin el fine-tune Swift, ambos en Q4_K_M:

| Metrica | Este modelo | Sin Swift |
|---|---|---|
| Tareas resueltas | 8 / 8 | 8 / 8 |
| Tokens generados | 5.736 (-11 %) | 6.472 |
| Longitud del razonamiento (caracteres) | 6.277 (-15 %) | 7.425 |
| Perplejidad | 6,30 | 6,17 |

Las tareas son ocho problemas cortos de aritmetica, trazado de codigo, ensamblador x86, diseño de memoria en C++ y logica. La perplejidad se mide sobre un texto de 4.995 tokens. La muestra es pequeña y el propio autor la califica de indicativa. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

Rendimiento de generacion declarado:

| Hardware | Motor | Velocidad |
|---|---|---|
| RTX 3070 Laptop 8 GB, Core i7-11800H, 64 GB DDR4-3200 | Quasar | 69-87 tokens/s |

La medicion corresponde a una peticion unica con contexto corto, decodificacion especulativa MTP y ajustes afinados para esa GPU.

## Requisitos de hardware

- VRAM: el archivo principal Q4_K_M ocupa 21,9 GB, la tabla engram 21,8 GB y el codificador de vision 0,9 GB. Con Quasar, el autor indica que el modelo completo con contexto de 256k funciona con 8 GB de VRAM y 64 GB de RAM.
- GPU recomendadas: el autor documenta una RTX 3070 Laptop de 8 GB; no hay datos publicados para A100, H100 u otras GPUs de datacenter.
- Cabe en GPU de consumo: si, con el esquema de descarga parcial a RAM de Quasar (8 GB de VRAM + 64 GB de RAM). En llama.cpp con `-c 32768` se probo con llama.cpp b13435, pero no se especifica el hardware ni la VRAM necesaria.
- Almacenamiento: el primer arranque de Quasar prepara el modelo, lo que ocupa unos 22 GB de disco. La tabla engram puede leerse desde un SSD; todos los archivos deben estar en la misma carpeta.
- Opciones de despliegue: Quasar (motor y servidor con API compatible con OpenAI), llama.cpp / llama-server b13435 con `--shard` para la tabla engram y `--mmproj` para vision, y Qwen Code Desktop con el parche no oficial.
- Latencia y throughput: 69-87 tokens/s en RTX 3070 Laptop 8 GB con MTP y contexto corto; no hay datos para contexto largo ni para concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-GGUF (este) | 35B totales / 3B activos | 262.144 | Apache 2.0 | GGUF Q4_K_M + engram + mmproj |
| exploitnet/Swift-Qwen4-35B-A3B-Heretic | 35B totales / 3B activos | 262.144 | Apache 2.0 | Checkpoint BF16 base de esta cuantizacion |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 262.144 | Apache 2.0 | Modelo original sin fine-tune Swift ni modificacion Heretic |
| Qwen4-35B-A3B sin Swift (comparativa del autor) | 35B totales / 3B activos | no disponible | Apache 2.0 | Q4_K_M, sin fine-tune Swift |

Frente al checkpoint BF16 de exploitnet, esta version solo cambia el formato y la precision (Q4_K_M con imatrix, expertos mixtos Q4_K/Q6_K), manteniendo arquitectura, contexto y licencia. Frente al Qwen4-35B-A3B base, anade el fine-tune Swift (razonamiento mas corto) y la modificacion Heretic (menos rechazos). Frente a la variante sin Swift, el autor reporta un 11 % menos de tokens generados y un 15 % menos de caracteres de razonamiento, con perplejidad ligeramente peor (6,30 frente a 6,17).

## Limitaciones y advertencias

- La modificacion Heretic reduce los rechazos de forma deliberada: el modelo puede generar contenido dañino, ofensivo o incorrecto. El autor declara que la responsabilidad de uso y de añadir salvaguardas recae en quien lo despliega.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones de veracidad ni de seguridad publicadas.
- La evaluacion se basa en 8 tareas y un texto de 4.995 tokens para la perplejidad: los datos son indicativos y no permiten extrapolar a cargas de trabajo reales.
- Idiomas soportados no documentados en la model card; no se puede asumir un rendimiento multilingue concreto.
- La cuantizacion degrada la perplejidad respecto al checkpoint BF16 y la variante sin Swift obtiene mejor perplejidad (6,17 frente a 6,30), aunque con mas tokens de razonamiento.
- La tabla engram es un archivo separado obligatorio: sin ella el modelo no funciona correctamente. Debe pasarse con `--shard` en llama.cpp y mantenerse en la misma carpeta que el resto de archivos.
- El contexto completo de 256k solo esta verificado con el motor Quasar; en llama.cpp el ejemplo publicado usa `-c 32768`.
- La cabeza MTP para decodificacion especulativa se descarga del modelo base en el primer arranque de Quasar, lo que requiere conexion a red.
- El parche de Qwen Code Desktop es no oficial y mantenido por el mismo autor de la cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de filtros de seguridad traslada al integrador el cumplimiento normativo y la moderacion.
- El repositorio tiene 1.898 descargas y 1 like en el momento de la consulta; es una publicacion reciente (creada y actualizada el 18 de diciembre de 2026) sin historial de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Madmer/Swift-Qwen4-35B-A3B-Heretic-GGUF
- Modelo base de la cuantizacion: https://huggingface.co/exploitnet/Swift-Qwen4-35B-A3B-Heretic
- Fine-tune Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modificacion Heretic: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Matriz de importancia: https://huggingface.co/bartowski/ukisai_Swift-Qwen4-35B-A3B-GGUF
- Motor Quasar: https://github.com/MMadmer/Quasar/tree/quasar
- Documentacion de Quasar para RTX 3070 Laptop: https://github.com/MMadmer/Quasar/blob/quasar/docs/RTX3070_LAPTOP.md
- Strata (base de Quasar): https://github.com/Niko1221/Strata
- Qwen Code: https://github.com/QwenLM/qwen-code
- Parche no oficial de Qwen Code: https://github.com/MMadmer/qwen-code-unofficial-patch
