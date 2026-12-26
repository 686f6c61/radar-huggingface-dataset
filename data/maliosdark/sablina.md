# MaliosDark/Sablina

## Resumen

Sablina es un modelo de lenguaje de tamano reducido (micro-LM) entrenado desde cero por MaliosDark para actuar como cerebro de un dispositivo ESP32-S3 con forma de tamagotchi y funciones de auditoria Wi-Fi. El modelo no parte de un modelo base existente: se ha entrenado especificamente sobre un corpus propio centrado en estados de animo del tamagotchi, saludos y frases, preguntas y respuestas de terminal/CLI y conocimiento de herramientas de auditoria Wi-Fi (ofensivas y defensivas).

La version actual es Sablina 5.6M, con 5.639.424 parametros, arquitectura transformer de 6 capas, dimension 256, hidden 768, 8 cabezas de atencion, vocabulario de 2048 tokens y contexto de 256 tokens. Se distribuye cuantizada en Q8 (~6 MB en flash) y puede ejecutarse completamente offline sobre un ESP32-S3 con 8 MB de PSRAM, o en un PC. Se mantiene ademas una version anterior de ~3M de parametros (3.081.984) como referencia, con 3 capas y ~3,1 MB en flash.

Su relevancia no esta en el rendimiento bruto (la validacion se situa en loss 3,260) sino en demostrar inferencia de un modelo de lenguaje impreso desde cero en un microcontrolador con restricciones severas de memoria y flash, y en un uso concreto de nicho: la personalidad y respuestas de un dispositivo empotrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (dim 256, hidden 768, 6 capas, 8 heads; version 3M con 3 capas) |
| Parametros totales | 5.639.424 (5.6M); version anterior 3.081.984 (3M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | Q8 (pesos en Q8 en el corpus y ~6 MB en flash para 5.6M; ~3,1 MB para 3M) |
| Idiomas soportados | no disponible |
| Licencia | GPL-2.0 |
| Formato de pesos | binario propietario (`sablina.bin` / `sablina3M.bin`), tokenizer en `tok2048.bin` |

## Arquitectura y entrenamiento

Sablina 5.6M es un transformer de 5,6 millones de parametros con dimension de modelo 256, dimension oculta 768, 6 capas y 8 cabezas de atencion; el vocabulario es de 2048 tokens y la longitud de contexto de 256 tokens. La version 3M comparte dimension 256, hidden 768 y 8 cabezas, pero reduce la profundidad a 3 capas. El lavado de datos se realiza con un tokenizer BPE (SentencePiece) de 2048 tokens entrenado por el autor sobre el mismo corpus.

El entrenamiento se realizo desde cero sobre un corpus propio compuesto por tres bloques: estados de animo, frases y saludos del tamagotchi; preguntas y respuestas de terminal/CLI; y conocimiento sobre herramientas de auditoria Wi-Fi tanto ofensivas como defensivas. La validacion reportada es de muestra con loss 3,260 sobre un corpus no repetido, lo que segun el autor refleja dificultad real y no memorizacion. No se documentan datos sobre numero total de tokens de entrenamiento, composicion porcentual del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones como decodificacion especulativa o atencion lineal. La version 5.6M usa un tokenizer reentrenado sobre su corpus mas grande, por lo que debe emparejarse con el tokenizer de su propia carpeta.

## Capacidades

- Generacion de texto en el dominio acotado de su corpus: frases de tamagotchi, saludos y respuestas de estado.
- Respuestas de pregunta y respuesta para terminal/CLI, segun el corpus de entrenamiento.
- Conocimiento limitado a herramientas de auditoria Wi-Fi (enfoque ofensivo y defensivo) que aparece en el corpus.
- Ejecucion 100% offline e integra en dispositivo (ESP32-S3 con 8 MB de PSRAM) y en PC.
- Razonamiento multi-paso, codigo general, matematicas, vision y audio: no disponibles en la informacion.
- Tool calling / function calling: no disponible.
- Capacidades de agente: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas en la model card.
- Memoria de contexto limitada a 256 tokens, insuficiente para conversaciones largas.

## Casos de uso

- Personalidad del tamagotchi Sablina en el ESP32-S3: el modelo genera frases, saludos y respuestas de estado de animo coherentes con su personaje, en un espacio de 6 MB que cabe en flash y permite operar sin conexion ni red.
- Conversaciones cortas en dispositivo empotrado: con 256 tokens de contexto, se pueden sostener intercambios breves de pregunta y respuesta en el dispositivo sin depender de la nube.
- Asistente de terminal/CLI offline: el corpus incluye preguntas y respuestas de terminal, lo que permite un asistente minimo de comandos que aporta respuestas inmediatas sin latencia de red.
- Soporte de auditoria Wi-Fi educativa: el conocimiento de herramientas de auditoria ofensivas y defensivas incluido en el corpus permitiria respuestas basicas de consulta en un kit de auditoria portatil, aunque con fuertes limitaciones de cobertura.
- Demostracion de inferencia en microcontroladores: sirve como ejemplo reproducible de despliegue de un transformer de 5,6M en un ESP32-S3 con PSRAM de 8 MB, para investigacion de ML en dispositivos con memoria restringida.
- Prototipo de interacciones empotradas: se puede ejecutar en un PC para validar el comportamiento del modelo antes de flashearlo en el dispositivo, agilizando el ciclo de desarrollo del firmware.
- Exploracion educativa de transformadores pequenos: con 5,6M de parametros y desde cero, es util como material didactico para estudiar arquitectura, tokenizacion BPE y perdida de validacion en un caso controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perdida de validacion de 3,260 sobre el corpus propio no repetido de la version 5.6M.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el dispositivo; en PC, el modelo Q8 ocupa en torno a 6 MB para 5.6M (~3,1 MB para 3M), por lo que la huella en memoria es muy baja.
- GPU recomendadas: no disponibles; el modelo esta disenado para CPU/microcontrolador y no requiere GPU.
- Cabe en GPU de consumo: si, aunque no es necesario acelerador; el cuello de botella no es la memoria.
- Opciones de despliegue: firmware ESP32-S3 (repositorio Sablina-Tamagotchi-ESP32) y ejecucion en PC segun la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sablina 5.6M | 5.639.424 | 256 tokens | Loss de validacion 3,260 en corpus propio | GPL-2.0 | Hugging Face y firmware GitHub |
| Sablina 3M | 3.081.984 | 256 tokens | No disponible | GPL-2.0 | Hugging Face (referencia historica) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada modelos comparables de la misma categoria o tamano. La unica comparacion directa posible es entre las dos versiones de Sablina, con la 5.6M como version actual y la 3M mantenida por referencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: no medido; al ser un modelo de 5,6M con corpus acotado y entrenado desde cero, previsiblemente puede generar respuestas incorrectas o incoherentes fuera de su dominio, aunque no hay datos publicados.
- Limitacion de contexto: 256 tokens, lo que restringe severamente conversaciones multi-turno y documentos largos.
- Idioma: no se declaran idiomas soportados; no puede asumirse cobertura multilingue.
- Restricciones de licencia: GPL-2.0, lo que implica obligaciones copyleft sobre obras derivadas en caso de distribucion; cualquier uso comercial debe evaluar el cumplimiento de dicha licencia, y no se ofrecen condiciones adicionales de uso en la model card.
- Cobertura de conocimiento: el corpus se limita a tamagotchi, terminal/CLI y auditoria Wi-Fi; las respuestas fuera de esos temas no estan garantizadas.
- Emparejamiento de tokenizer: la version 5.6M usa un tokenizer distinto al de la 3M; usar el tokenizer equivocado degrada las salidas.
- Produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, no esta validado por terceros y la perdida de validacion reportada corresponde a un corpus propio, por lo que no hay evaluaciones independientes.
- Contenido ofensivo de auditoria: el corpus incluye conocimiento ofensivo de auditoria Wi-Fi; su uso debe atenerse a marcos legales y autorizacion explicita del propietario de las redes.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/MaliosDark/Sablina
- Repositorio de firmware: https://github.com/MaliosDark/Sablina-Tamagotchi-ESP32
- Otros enlaces de la busqueda web: no disponibles en la informacion proporcionada.
