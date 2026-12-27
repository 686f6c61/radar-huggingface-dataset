# midagedev/Hy4.1-flash-GGUF

## Resumen

Hy4.1-flash es un modelo multimodal (texto e imagen) de tipo Mixture-of-Experts desarrollado por Tencent, con 218.938.353.741 parámetros totales segun los metadatos del Hub. Esta ficha cubre la cuantizacion GGUF no oficial publicada por el usuario midagedev, creada a partir de los pesos en 16 bits del checkpoint original con el cuantizador de la herramienta bloomery. El pipeline declarado es image-text-to-text y los idiomas soportados son ingles, coreano y chino.

El modelo resulta relevante ahora porque la cuantizacion esta optimizada de forma explicita para ejecutarse en un unico DGX Spark (122 GiB de memoria unificada). En lugar de mantener en 8 bits las partes que cada token lee (atencion y experto compartido), como hacen la mayoria de los ficheros publicados, esta version las almacena a 4 o 5 bits (variante FAST) o mayoritariamente a 6 bits (variante STRICT), elegido componente a componente segun la perdida medida. El resultado es una lectura de 7,5 GB o 8,8 GB por token frente a 10,4 GB de un Q4_K_M convencional.

La publicacion incluye dos variantes diferenciadas, mediciones de calidad por divergencia KL frente a una referencia casi original, y datos de velocidad comparados con la build de llama.cpp de Tencent para Hy4 en un DGX Spark. La descarga declarada en el Hub es de 2.472 descargas y el tamano del repositorio es de 247,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion y experto compartido, segun la model card; detalles de capas no disponibles |
| Parametros totales | 218.938.353.741 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (valor por defecto indicado en la model card para la variante abierta con proyector y borrador cargados) |
| Tipos de cuantizacion | GGUF con asignacion por componente: variante FAST a 4-5 bits en atencion y experto compartido; variante STRICT mayoritariamente a 6 bits; tabla n-gram F8_E4M3 en ambas; incluye tabla de calibracion imatrix |
| Idiomas soportados | ingles (en), coreano (ko), chino (zh) |
| Licencia | tencent-hy-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (un fichero principal de ~152 GB en FAST y ~157 GB en STRICT, mas el borrador de 1,7 GB no incluido en el repo) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura Mixture-of-Experts, tal como indican las etiquetas del repositorio (moe, hy_v4_flash). La model card no detalla el numero de capas, el numero de expertos, el ratio de activacion por token ni la composicion del dataset de entrenamiento del checkpoint original; esos datos figuran en la ficha de tencent/Hy4.1-flash y no estan disponibles en la informacion proporcionada. Tampoco consta si el entrenamiento incluyo RLHF, DPO u otras fases de post-entrenamiento.

La innovacion tecnica de esta publicacion esta en el proceso de cuantizacion, no en el entrenamiento. El cuantizador de bloomery asigna bits por componente segun la perdida medida experimentalmente, con dos presets: FAST, que minimiza bytes por token para maximizar velocidad en un DGX Spark, y STRICT, que se aproxima mas al modelo original. Ambas variantes usan decodificacion especulativa mediante un borrador de 1,7 GB procedente del checkpoint de Tencent, que debe descargarse aparte, y un proyector de imagen cargado por defecto. La cuantizacion se construyo desde los pesos en 16 bits del commit e08355106a4203e212bc512c809912a28d2509ff y se calibro con imatrix.

## Capacidades

- Generacion de texto en ingles, coreano y chino, con calidad medida por divergencia KL en los tres idiomas y en codigo.
- Procesamiento de imagenes: pipeline image-text-to-text; las pruebas de imagen se verificaron unicamente en bloomery, con 14 aciertos de 16 preguntas en RTX 5090 y DGX Spark en la variante STRICT.
- Generacion de codigo y soporte de tool calling: las pruebas del autor incluyen una llamada a herramienta y ocho prompts de codigo.
- Modo de razonamiento con etiquetas think activado o desactivado, con velocidades distintas segun el modo.
- Manejo de prompts largos: se probaron prompts de 3.035, 4.096, 9.000 y 12.235 tokens, y la ventana declarada es de 262.144 tokens.
- Conversacion multi-turno en formato chat.
- Razonamiento matematico: la comparativa de velocidad incluye una pregunta de matematicas.
- Decodificacion especulativa con borrador externo para acelerar la generacion.

## Casos de uso

- Asistente de codigo en local para un solo puesto de trabajo: con la variante FAST en un DGX Spark, el modelo genera codigo a 44,1 tokens por segundo con borrador activo, lo que permite usar un asistente de autocompletado y refactorizacion alojado en la propia maquina sin enviar codigo a terceros.
- Atencion al cliente automatizada en coreano, ingles y chino: la ventana de contexto declarada de 262.144 tokens permite mantener historiales de conversacion largos y documentos de producto en el mismo contexto, con una tasa de 26,6 tokens por segundo en coreano en DGX Spark.
- Analisis de documentos con imagen: el soporte image-text-to-text permite extraer informacion de capturas, diagramas o formularios combinados con texto, con 14 de 16 aciertos en las pruebas de imagen del autor.
- Procesamiento por lotes de prompts largos: la lectura de un prompt de 12.235 tokens se realiza a 1.152 tokens por segundo en DGX Spark, lo que hace viable el preprocesado de documentos largos en pipelines offline.
- Agentes con tool calling en entornos con requisitos de soberania de datos: al ejecutarse en hardware propio, el modelo puede invocar herramientas en flujos multi-paso sin salida a servicios externos, siempre que se disponga de un runtime con soporte de function calling.
- Despliegue en estaciones de trabajo con RTX 5090: con la mayoria de expertos en memoria del sistema, FAST alcanza 69,0 tokens por segundo con borrador, adecuado para prototipado y evaluacion de calidad local antes de pasar a produccion.
- Evaluacion comparativa de cuantizaciones: las tablas de KL y de coincidencia de primera eleccion permiten usar ambas variantes como referencia para decidir el compromiso entre velocidad y fidelidad en un hardware concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo aporta metricas de divergencia frente a una referencia casi original y de velocidad.

Calidad, divergencia KL media (menor es mejor), 12 textos de 512 tokens en formato chat:

| Texto | FAST | STRICT | Q4_K_M de la comunidad |
|---|---:|---:|---:|
| Todos | 0,0336 ± 0,0020 | 0,0194 ± 0,0012 | 0,0189 ± 0,0012 |
| Ingles | 0,051 | 0,028 | 0,027 |
| Coreano | 0,030 | 0,018 | 0,019 |
| Codigo | 0,020 | 0,012 | 0,010 |

Coincidencia de primera eleccion (mayor es mejor):

| Texto | FAST | STRICT | Q4_K_M de la comunidad |
|---|---:|---:|---:|
| Todos | 94,8 % | 96,2 % | 96,3 % |
| Ingles | 93,4 % | 95,4 % | 94,5 % |
| Coreano | 96,1 % | 97,2 % | 97,3 % |
| Codigo | 95,0 % | 96,2 % | 97,1 % |

En textos mas largos (tres ventanas de 4.096 tokens, FAST), la KL media sube a 0,041 ± 0,002 y la coincidencia de primera eleccion baja a 94,1 %.

Velocidad en un DGX Spark (tokens por segundo, peticiones de una en una, decodificacion codiciosa):

| Tarea | bloomery, FAST | llama.cpp, SPARK-4Bit |
|---|---:|---:|
| Escritura de codigo, sin razonamiento | 44,1 | 32,7 |
| Escritura de prosa, sin razonamiento | 27,9 | 22,8 |
| Conversacion | 28,1 | 22,2 |
| Pregunta de codigo | 31,4 | 23,6 |
| Pregunta de matematicas | 41,1 | 24,9 |
| Coreano | 26,6 | 25,5 |
| Sin borrador | 24,4 | 19,3 |
| Prompt de 3.035 tokens | 1.266 | 811 |
| Prompt de 12.235 tokens | 1.152 | 806 |

En una RTX 5090 con la mayoria de expertos en memoria del sistema, FAST alcanza 58,8 tokens por segundo sin borrador y 69,0 con borrador, y lee un prompt de 4.096 tokens a 627 tokens por segundo.

## Requisitos de hardware

- Memoria: FAST ocupa 89 GB en memoria y 152 GB en disco; STRICT ocupa 94 GB en memoria y 157 GB en disco. En un DGX Spark (122 GiB), STRICT abierto con contexto de 262.144 tokens, borrador y proyector de imagen deja unos 16 GiB libres.
- Lectura por token: 7,5 GB segun los encabezados del fichero en FAST y 8,8 GB en STRICT, frente a 10,4 GB de un Q4_K_M convencional. El rendimiento esta limitado por el ancho de banda de memoria.
- GPU recomendadas: un unico DGX Spark o una tarjeta NVIDIA con suficiente memoria de host; el autor cita pruebas en RTX 5090 con la mayoria de expertos en memoria del sistema.
- Cabe en GPU de consumidor de 32 GB solo de forma partial (expertos en RAM del sistema); no cabe en tarjetas de 24 GB de forma completa.
- Opciones de despliegue: bloomery 0.4.15 o superior en DGX Spark o NVIDIA con memoria de host suficiente; build de Tencent de llama.cpp en el commit 2cbca38 con el parche hy4-flash-spark.patch para el DGX Spark (solo texto); versiones anteriores de bloomery rechazan el fichero; llama.cpp mainline no se probo.
- Borrador: el fichero de decodificacion especulativa (1,7 GB) no esta en el repositorio y debe obtenerse del checkpoint de Tencent; sin el, la velocidad cae a 24 tokens por segundo en codigo sobre DGX Spark.
- Latencia y throughput estimados: los de la tabla de velocidad; el autor indica que FAST es entre un 18 % y un 42 % superior a STRICT en velocidad segun la metrica.

## Comparativa con modelos similares

Comparativa dentro de la propia familia Hy4.1-flash y frente a la cuantizacion de la comunidad:

| Modelo | Parametros | Contexto | Calidad (KL, menor mejor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash GGUF FAST (este) | 218,9 mil millones totales | 262.144 | 0,0336 | tencent-hy-1.0 | Hugging Face, 152 GB en disco |
| Hy4.1-flash GGUF STRICT | 218,9 mil millones totales | 262.144 | 0,0194 | tencent-hy-1.0 | Hugging Face, 157 GB en disco |
| Q4_K_M de Xylolabs | 218,9 mil millones totales | no disponible | 0,0189 | tencent-hy-1.0 | Hugging Face, 133 a 168 GB en disco |
| SPARK-4Bit de Tencent | no disponible | no disponible | no disponible | tencent-hy-1.0 | citado en la model card, solo texto en llama.cpp |

No se dispone de datos comparativos frente a modelos de otras familias con parametria y tarea equivalentes.

## Limitaciones y advertencias

- La cuantizacion es no oficial: el autor no es Tencent y no se ofrecen garantias de soporte del fabricante.
- La variante FAST sacrifica fidelidad: su KL es aproximadamente 1,8 veces la del Q4_K_M de la comunidad a cambio de un 28 % menos de bytes por token. En ingles la KL sube a 0,051 frente a 0,027 del Q4_K_M.
- En textos largos la degradacion es mayor: KL de 0,041 y coincidencia de primera eleccion de 94,1 % en ventanas de 4.096 tokens con FAST.
- Las pruebas de imagen solo se verificaron en bloomery; la build de llama.cpp de Tencent para el DGX Spark es solo texto.
- Mainline llama.cpp no fue probado, y las versiones anteriores a bloomery 0.4.15 rechazan el fichero.
- La interfaz de imagen presenta 2 fallos de 16 en las pruebas del autor tanto en FAST como en STRICT.
- La tabla n-gram F8_E4M3 de Tencent se usa en ambas variantes; la perdida asociada a ese tipo no se incluye en las cifras de KL de FAST y STRICT, mientras que el fichero de la comunidad usa su propia tabla IQ4_NL.
- Los textos de evaluacion fueron generados por el Q4_K_M de la comunidad, lo que puede favorecer ligeramente a ese fichero.
- La referencia de calidad no es el modelo en 16 bits completo: mantiene pesos densos y cabeza en 16 bits y expertos en Q5_K y Q8_0 por limitaciones de memoria de la maquina.
- Riesgo de alucinacion propio de los modelos de lenguaje: no disponible cuantificacion especifica en la informacion proporcionada.
- Sesgos: no disponible informacion sobre sesgos conocidos.
- Idiomas: solo ingles, coreano y chino; no se declara soporte de castellano.
- Licencia tencent-hy-1.0: es "other", no una licencia estandar de codigo abierto; deben revisarse los terminos del fichero LICENSE antes de cualquier uso comercial o de redistribucion.
- Requiere descargar el borrador de 1,7 GB por separado para obtener las velocidades anunciadas.
- El repositorio ocupa 247,5 GB; planificar espacio en disco y ancho de banda de descarga.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/midagedev/Hy4.1-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Herramienta bloomery: https://github.com/midagedev/bloomery
- Release de bloomery 0.4.15: https://github.com/midagedev/bloomery/releases/tag/v0.4.15
- Instrucciones de la build SPARK-4Bit de Tencent: https://huggingface.co/AngelSlim/Hy4-flash-GGUF/blob/main/README_SPARK-4Bit.md
- Cuantizacion Q4_K_M de la comunidad: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- Detalle de calidad de la cuantizacion: quality.md, dentro del repositorio midagedev/Hy4.1-flash-GGUF
- Licencia: LICENSE, dentro del repositorio midagedev/Hy4.1-flash-GGUF
