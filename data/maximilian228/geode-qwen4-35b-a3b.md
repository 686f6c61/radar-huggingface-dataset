# Maximilian228/Geode-Qwen4-35B-A3B

## Resumen

Geode-Qwen4-35B-A3B es un paquete de cuantizacion en formato propio del autor Maximilian228, pensado para ejecutar en el telefono el modelo base Qwen/Qwen4-35B-A3B. El modelo base es un mixto de expertos (MoE) de 35 000 millones de parametros totales con 3000 millones activos por token, desarrollado por el equipo Qwen, con 40 capas, 256 expertos (8 activos mas uno compartido) y una tabla de embeddings n-gram de 20 000 millones de parametros.

El paquete se distribuye como conjunto de ficheros binarios propios de la aplicacion Geode (Android), con variantes de 4 bits, 2 bits y versiones para la NPU Hexagon de Snapdragon. No emplea GGUF ni safetensors, y no se carga en runtimes distintos de Geode. La relevancia actual radica en que permite inferencia local de un modelo de 35 B con ventana de entrenamiento de 1 048 576 tokens en telefonos de 12 GB de RAM o mas, con un 0,0800 de divergencia KL frente al modelo BF16 en la variante de 4 bits.

El repositorio ocupa 134,6 GB, la licencia es Apache 2.0 y la arquitectura hibrida combina 30 capas Gated DeltaNet con 10 capas de atencion dispersa provistas de indexador. El autor declara que el modelo base rinde algo por debajo de Qwen3.8-Flash-Next con un tercio del tamano de ese paquete y que entiende imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 30 capas Gated DeltaNet + 10 capas de atencion dispersa con indexador; MoE con 256 expertos (8 activos por token + 1 compartido), 4 flujos de residuos con compuerta (*gated-residual*), 40 capas, mas tabla de embeddings n-gram de 20 B |
| Parametros totales | Nombre del modelo: 35 B; el autor indica 35 000 millones en el MoE mas una tabla n-gram de 20 000 millones |
| Parametros activos | 3 B por token |
| Longitud de contexto | Entrenamiento: 1 048 576 tokens; la aplicacion Geode ofrece hasta 131 072 (cache de 11,4 KB/token mas 1,4 KB/token del indexador) |
| Tipos de cuantizacion | GPTQ 4 bits (q4i: enteros 4 bits, escala FP8 cada 16, escala por matriz), GPTQ 2 bits (q2i: 2 bits con escala y punto cero por grupo), embeddings q8, tabla n-gram en FP8 o q4i, matrices densas y bf16/f32 en tensores pequenos |
| Idiomas soportados | No disponible (la evaluacion de cuantizacion cubre ingles, ucraniano, aleman, polaco, codigo y llamadas a herramientas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio de Geode (`geode.v3.json` / `geode.v2.json` + ficheros `.bin`); no es GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es el primer modelo abierto de la serie Qwen4 del equipo Qwen. Emplea una arquitectura hibrida en la que 30 de sus 40 capas son Gated DeltaNet (un operador de estado con compuerta de tipo linear attention) y 10 son capas de atencion dispersa con un indexador encargado de seleccionar las entradas relevantes. La capa MoE incluye 256 expertos, de los que 8 responden a cada token junto con un experto compartido, y usa cuatro flujos de residuos con compuerta. Anade una tabla de embeddings n-gram de 20 000 millones de parametros y dispone de una capa MTP (*multi-token prediction*) que el autor usa como borrador para decodificacion especulativa.

Los detalles del entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada. En cuanto a la innovacion del paquete Geode: la cuantizacion se realizo con GPTQ directamente desde el checkpoint BF16 de Qwen, y los expertos enrutados de la capa MTP se cuantizaron sobre los estados ocultos generados por el propio modelo, con concordancia del 97,9 % en las posiciones de validacion frente a la capa MTP BF16. La variante de 4 bits alcanza una KL de 0,0800 (93,5 % de coincidencia en el token superior); la de 2 bits sube a KL 0,41 (85,1 %). Los borradores especulativos siempre se verifican contra el modelo, por lo que afectan solo a la velocidad y no a la salida.

## Capacidades

- Generacion de texto, razonamiento y codigo; el autor reporta uso en evaluaciones con modo de razonamiento activado y desactivado.
- Llamadas a herramientas (*tool calling*): presente en el conjunto de evaluacion de cuantizacion y citada como escenario del paquete NPU de 4 bits ("el agente").
- Capacidades de agente y razonamiento en varios pasos: la variante NPU4 se recomienda para "el agente".
- Comprension de imagenes: incluye un codificador de vision como complemento (`vision.bin`, q8 GPTQ, 486 MB).
- Capacidades multilingues: el autor evaluo ingles, ucraniano, aleman y polaco, ademas de codigo; no se publica lista formal de idiomas.
- Ventana larga: entrenado a 1 048 576 tokens, con hasta 131 072 en la aplicacion.
- Decodificacion especulativa mediante la capa MTP integrada.
- Variantes de velocidad: el paquete Q2 (expertos a 2 bits) lee prompts de 1,4 a 1,8 veces mas rapido que el Q4 en el Snapdragon 8 Elite, con respuestas entre la misma velocidad y 1,4 veces mas rapidas.
- Ejecucion en la NPU Hexagon de Snapdragon 8 Gen 2 o superior (paquetes NPU y NPU4).
- Modo *thinking* (razonamiento) mediante etiquetas think en el formato del modelo base; la model card del paquete no detalla el comportamento concreto.

## Casos de uso

- Asistente conversacional completamente local en el telefono: el paquete corre desde almacenamiento flash leyendo solo unas filas de la tabla n-gram y ocho expertos por capa, con hasta 131 072 tokens de contexto, lo que permite conversaciones largas sin salida a la nube ni cuenta de usuario.
- Escritura de codigo sin conexion en movilidad: la variante NPU4 o Q4 conserva mejor la exactitud en codigo y tool calling, y el modelo base dispone de ventana de millones de tokens para incluir un repositorio en el prompt.
- Agente personal en el dispositivo: la capa MTP y los paquetes 2 bits priorizan velocidad de lectura de prompts, adecuados para ciclos cortos de razonamiento-accion con llamadas a herramientas.
- Resumen y transcripcion asistida de documentos e imagenes: el codificador de vision de 486 MB permite procesar capturas o fotos junto con texto largo.
- Traduccion y asistencia multilingue offline: la cuantizacion se validó sobre ingles, ucraniano, aleman y polaco; util en viajes o entornos sin cobertura.
- Evaluacion de investigacion sobre cuantizacion extrema: las metricas de KL y coincidencia del token superior de las variantes q4i y q2i sirven como referencia reproducible de degradacion de un MoE grande a 4 y 2 bits.
- Prototipado en entornos con privacidad estricta: al no requerir red ni cuenta, los datos no salen del telefono, apto para sanidad o sectores regulados en movilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita comparaciones cualitativas ("un poco por debajo de Qwen3.8-Flash-Next, con un tercio del tamano de ese paquete") y metricas de cuantizacion frente al modelo BF16:

| Metrica | Q4 (tabla FP8) | Q4 (tabla q4) | Q2 |
|---|---|---|---|
| KL frente a BF16 (4472 tokens) | 0,0800 | 0,0802 | 0,41 |
| Coincidencia del token superior | 93,5 % | 93,4 % | 85,1 % |
| Concordancia de borradores MTP | 97,9 % (posiciones de validacion) | — | — |

## Requisitos de hardware

- Telefonos Android de 64 bits con 12 GB de RAM o mas (16 GB recomendable) y almacenamiento libre suficiente: 41,7 GB o 32,7 GB para Q4, 33,5 GB o 24,5 GB para Q2, 31,4 GB o 21,2 GB para NPU (2 bits) y 41,5 GB o 31,3 GB para NPU4.
- Procesadores: NPU y NPU4 requieren Snapdragon 8 Gen 2 o superior; Q2 requiere Geode 0.10.35 o superior y NPU requiere Geode 0.10.37 o superior.
- No cabe en GPU consumer ni en formato GGUF; el paquete solo se carga en la aplicacion Geode y no funciona en vLLM, llama.cpp, Ollama ni TGI.
- La ejecucion lee los expertos desde flash y mantiene en RAM solo una parte, por lo que el limite practico es la memoria disponible para el modelo (el autor midio con 10 GB asignados al modelo en un Snapdragon 8 Elite de 16 GB, con la pantalla apagada).
- Latencia y throughput medidos por el autor en un Snapdragon 8 Elite: la variante Q2 lee prompts entre 1,4 y 1,8 veces mas rapido que Q4 y genera respuestas entre la misma velocidad y 1,4 veces mas rapidas. No se publican tokens por segundo absolutos.

## Comparativa con modelos similares

| Aspecto | Geode-Qwen4-35B-A3B | Qwen/Qwen4-35B-A3B (base, BF16) | Qwen3.8-Flash-Next (citado por el autor) |
|---|---|---|---|
| Parametros | 35 B totales / 3 B activos + tabla n-gram de 20 B | 35 B totales / 3 B activos + tabla n-gram de 20 B | No disponible |
| Contexto | 1 048 576 en entrenamiento; 131 072 en la app | No disponible en la ficha | No disponible |
| Cuantizacion | GPTQ 4 bits / 2 bits en formato propio de Geode | BF16 original | No disponible |
| Rendimiento | KL 0,08 (4 bits) / 0,41 (2 bits) frente a BF16 | Referencia BF16 | El autor lo compara cualitativamente como algo superior |
| Licencia | Apache 2.0 | Apache 2.0 | No disponible |
| Disponibilidad | Solo en la aplicacion Geode (Android) | Hugging Face | No disponible |

Otras alternativas de mismo tamano o tarea (p. ej. modelos MoE de 30-35 B en GGUF) no aparecen en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- Formato cerrado: los pesos no son GGUF ni safetensors y no cargan en vLLM, llama.cpp, Ollama, TGI ni LM Studio; solo funcionan con Geode.
- Enrutado y lectura: solo se leen unas pocas filas de la tabla n-gram y ocho expertos por capa, de modo que el rendimiento depende criticamente de la velocidad del almacenamiento flash del telefono.
- Degradacion de calidad: la variante de 2 bits tiene una KL de 0,41 frente a 0,08 en la de 4 bits y un 85,1 % de coincidencia del token superior; no es exacta para tareas sensibles a la precision.
- Vision: el codificador de vision es un complemento de 486 MB y no esta incluido en todas las variantes; conviene verificar su inclusion.
- Contexto: aunque el entrenamiento cubre 1 048 576 tokens, la aplicacion limita a 131 072 por memoria del cache (11,4 KB/token mas 1,4 KB del indexador); ventanas mayores no estan soportadas en el dispositivo.
- Versionado de la aplicacion: los paquetes requieren versiones concretas de Geode (0.10.31 para el formato `v3/`, 0.10.35 para 2 bits, 0.10.37 para NPU); una version anterior no los lista.
- Idiomas: no hay lista oficial publicada; las pruebas multilingues se limitan a cuatro idiomas y codigo.
- Licencia: Apache 2.0 en el paquete, pero la redistribucion y el uso comercial del modelo base dependen de los terminos de Qwen/Qwen4-35B-A3B.
- La model card menciona un complemento "*Fewer refusals*" (`Q2/refusal/`) que reduce negativas; puede aumentar el riesgo de respuestas no deseadas y debe revisarse antes de desplegar.
- No hay datos de fecha de corte, sesgos demograficos ni evaluaciones de seguridad del modelo base en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Maximilian228/Geode-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Aplicacion Geode: https://geode.tifu.xyz
- Licencia: https://huggingface.co/Maximilian228/Geode-Qwen4-35B-A3B/blob/main/LICENSE
