# jesdga/Qwen4-35B-A3B-Basalt

## Resumen

Qwen4-35B-A3B-Basalt es un artefacto de despliegue publicado por el usuario jesdga (autor del motor de inferencia Basalt) que empaqueta el modelo Qwen/Qwen4-35B-A3B en un unico fichero optimizado para GPUs NVIDIA Blackwell (sm_120). No se trata de un reentrenamiento ni de un fine-tune de pesos: es el checkpoint oficial BF16 de Qwen convertido a un formato propio del motor Basalt, con cuantizacion calibrada NVFP4 para los expertos enrutados e int8 para las proyecciones densas, junto con el tokenizer, el protocolo de chat, la torre de vision y dos drafters especulativos (el MTP propio del modelo y DFlash 2 de RadixArk).

El modelo subyacente es un transformer de mezcla de expertos (MoE) de 35B parametros totales con 3B activos, e incluye capacidades multimodales (imagenes y video) y una ventana de contexto que el motor declara configurable hasta 1.048.576 tokens. La innovacion mas llamativa de la arquitectura Qwen4 es su tabla n-gram por capa, un embedding indexado por los ultimos tres tokens que ocupa 20,5B de los parametros del modelo y que Basalt almacena en IQ4_NL fuera de la VRAM.

Su relevancia practica es que demuestra que un MoE de 35B con vision, contexto de un millon de tokens y decodificacion especulativa puede ejecutarse en una sola tarjeta Blackwell de 32 GB, e incluso en una de 16 GB manteniendo en RAM los expertos que no caben. La licencia Apache-2.0 y la compatibilidad con APIs de OpenAI y Anthropic lo hacen directamente integrable en stacks existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion, GDN, QSA, hyper-connections (4 streams, rank 256) y tabla n-gram por capa; torre de vision incluida |
| Parametros totales | 35B (denominacion del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (denominacion del modelo base); 256 expertos enrutados por capa, top 8 |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | Expertos NVFP4 calibrado (4,5 bits/peso); matrices de atencion, GDN, QSA y shared-expert int8 (8,0 bits); tabla n-gram IQ4_NL (4,5 bits); cabeza de salida int8 (8,0 bits); embedding Q8_0 (8,5 bits); hyper-connections FP8 E4M3; router y GDN alpha/beta en BF16; media de 4,7 bits/peso en el modelo de lenguaje |
| Idiomas soportados | No disponible (la model card no enumera idiomas; el conjunto de calibracion incluye filas no inglesas de aya_dataset) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero unico de 34,4 GB / 32,0 GiB), exclusivo del motor Basalt 0.7.0 o superior |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 256 expertos enrutados por capa y activacion top-8, complementado con modulos de atencion, GDN (probablemente una variante de atencion lineal con compuertas), QSA y matrices shared-expert. Qwen4 incorpora ademas una tabla n-gram por capa: un embedding consultado por los ultimos tres tokens, con cada n-grama hasheado en 16 cabezas de unos 10 millones de filas cada una, cuyas filas se suman a la entrada de esa capa. Es una operacion de lookup, no una multiplicacion de matrices, por lo que aporta 20,5B parametros con un coste de computo minimo por token. El modelo incluye torre de vision y un drafter MTP propio.

El trabajo de jesdga no reentrena el modelo: convierte el checkpoint BF16 oficial de Qwen a un formato cuantizado. Los expertos se redondean a NVFP4 con escalas UE4M3 de minimo error cuadratico ponderado por la media cuadratica de las entradas de cada columna, y las columnas se redondean en orden propagando el error (GPTQ). Las estadisticas de calibracion provienen de conversaciones de smoltalk, filas no inglesas de aya_dataset y self-oss-instruct-sc2, excluidas del conjunto de evaluacion de calidad. Las activaciones de los expertos se mantienen en 16 bits durante la decodificacion porque, segun el autor, usar activaciones de 4 bits costaria 0,107 de KLD y 1,5 puntos de top-1.

La decodificacion especulativa se apoya en dos drafters verificados: el MTP propio del modelo y DFlash 2 de RadixArk, que propone bloques de 7 tokens por pasada y se almacena con proyecciones Q8_0. Los tokens redactados se verifican, de modo que la salida greedy es identica bit a bit con o sin drafting. El motor admite hasta 64 peticiones concurrentes y una API compatible con OpenAI y Anthropic.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Generacion de codigo: la suite de calidad reporta 97,62% de top-1 en conversaciones de codigo respecto al BF16 de referencia.
- Razonamiento: 97,79% de top-1 en la categoria de razonamiento de la suite de calidad.
- Vision: procesamiento de imagenes de hasta 16.384 tokens fusionados.
- Video: procesamiento de video con 12.288 tokens por defecto y hasta 262.144 mediante `--video-max-tokens`.
- Tool calling / function calling: categoria especifica en la suite de calidad (96,45% de top-1), lo que confirma soporte del protocolo de herramientas.
- Capacidades multilingues: la suite incluye conversaciones multilingues (91,19% de top-1), aunque el autor las senala como el punto debil de la cuantizacion.
- Decodificacion especulativa con verificacion (MTP y DFlash 2) sin alterar la salida greedy.
- Servidor compatible con las APIs de OpenAI y Anthropic, con hasta 64 peticiones concurrentes.

## Casos de uso

- Asistente de codigo en produccion: el modelo mantiene un 97,62% de coincidencia top-1 con el BF16 de referencia en codigo, por lo que puede integrarse en pipelines de CI/CD o en un IDE mediante la API compatible con OpenAI, con la ventaja de correr en una sola GPU local.
- Analisis de repositorios completos: con hasta 1.048.576 tokens de contexto puede ingerir un arbol de codigo extenso o una base documental entera y responder preguntas transversales sin trocear el material.
- Agentes con tool calling: la categoria de herramientas alcanza 96,45% de top-1 y el motor expone API compatible con Anthropic, lo que permite conectarlo a frameworks de agentes existentes sin adaptadores.
- Atencion al cliente automatizada: las conversaciones multi-turno largas caben en la ventana de contexto y el soporte de 64 peticiones concurrentes permite atender varias sesiones por tarjeta; conviene vigilar la categoria chat, que es la mas afectada por la cuantizacion (91,36% top-1).
- Procesamiento de documentos con imagenes y video: la torre de vision en BF16 y el soporte de video hasta 262.144 tokens permiten transcribir, resumir o extraer datos de grabaciones y capturas en local, sin enviar contenido a la nube.
- Inferencia en hardware de gama media: en una tarjeta Blackwell de 16 GB los expertos que no caben se quedan en RAM del sistema, lo que habilita prototipos y entornos de desarrollo con un solo equipo de escritorio.
- Despliegue aislado o con requisitos de soberania de datos: al ser un fichero unico Apache-2.0 ejecutado por un motor local, encaja en entornos sin conectividad o con restricciones de residencia de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card publica una evaluacion de fidelidad de la cuantizacion frente al mismo modelo en vLLM a BF16, con teacher forcing sobre 417 conversaciones (205.459 tokens de asistente puntuados), `--kv int8` y `--ple-io ram`:

| Categoria | Tokens | KLD medio | Top-1 | Ratio PPL |
|---|---:|---:|---:|---:|
| Chat | 92.124 | 0,0962 | 91,36% | 1,066 |
| Multilingue | 33.823 | 0,1236 | 91,19% | 1,080 |
| Codigo | 59.558 | 0,0144 | 97,62% | 1,009 |
| Razonamiento | 10.732 | 0,0187 | 97,79% | 1,011 |
| Herramientas | 5.211 | 0,0549 | 96,45% | 1,029 |
| Contexto largo | 4.011 | 0,0558 | 94,32% | 1,042 |
| **Total** | **205.459** | **0,0711** | **93,67%** | **1,047** |

Ademas, la model card compara el redondeo de expertos empleado con la regla de Model Optimizer sobre conversaciones de chat, multilingue y 20 de codigo (139.711 tokens): la regla de Model Optimizer obtiene KLD medio 0,1191 y top-1 90,8%, frente a los valores globales de la tabla anterior. No se aportan datos de throughput ni de latencia.

## Requisitos de hardware

- VRAM: el fichero completo ocupa 34,4 GB (32,0 GiB); en una tarjeta de 32 GB caben todos los expertos. En una tarjeta de 16 GB los expertos que no caben permanecen en RAM del sistema.
- La tabla n-gram (unos 11 GiB en este fichero) puede residir en RAM con `--ple-io ram` o leerse directamente del SSD (comportamiento por defecto); el autor indica que RAM es mas rapido si hay memoria suficiente.
- GPU: exclusivamente NVIDIA Blackwell (sm_120); no hay soporte declarado para arquitecturas anteriores.
- No cabe en GPUs de consumo convencionales de 8-12 GB sin depender de RAM del sistema; en una Blackwell de 16 GB funciona con el modo de expertos en RAM.
- Despliegue: motor Basalt 0.7.0 o superior, con API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este fichero; el formato `.basalt` es propietario.
- Concurrencia: hasta 64 peticiones simultaneas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Basalt | 35B totales, 3B activos | Hasta 1.048.576 tokens | Apache-2.0 | `.basalt`, motor Basalt en Blackwell | Cuantizado NVFP4/int8 con drafters verificados; vision y video |
| Qwen/Qwen4-35B-A3B (original) | 35B totales, 3B activos | No disponible | Apache-2.0 | BF16 (safetensors) | Referencia de calidad de la que parte este fichero; sin cuantizar |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | Apache-2.0 | BF16 (0,8 GB) | Drafter especulativo de bloques de 7 tokens, incluido en el fichero Basalt |

No se dispone de informacion sobre otros modelos de la misma categoria con la que completar una comparativa de rendimiento; los datos de benchmarks estandar no estan publicados.

## Limitaciones y advertencias

- La cuantizacion degrada especialmente chat y multilingue (91,36% y 91,19% de top-1, con KLD de 0,0962 y 0,1236), por lo que tareas conversacionales o en idiomas distintos del ingles pueden desviarse mas del modelo original.
- El fichero solo funciona con el motor Basalt 0.7.0 o superior y solo en GPUs NVIDIA Blackwell (sm_120); no es portable a vLLM, llama.cpp u otros runtimes.
- En tarjetas de 16 GB, parte de los expertos reside en RAM del sistema, lo que previsiblemente reduce el throughput; no se publican cifras de latencia.
- La tabla n-gram de 20,5B parametros se lee del SSD por defecto; sin `--ple-io ram` y RAM suficiente, las consultas pueden ser mas lentas.
- Riesgo de alucinacion: no cuantificado en la model card; los datos de KLD y top-1 miden fidelidad frente al BF16, no veracidad.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Idiomas soportados: no enumerados; el conjunto de calibracion incluye material no ingles, pero no se especifica cobertura.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el artefacto cuantizado; conviene validar la calidad en el dominio propio antes de produccion.
- El modelo base Qwen4-35B-A3B y el drafter DFlash 2 son de terceros; sus condiciones se heredan del proyecto original.

## Enlaces

- Hugging Face: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Web del proyecto Basalt: https://basalt.jgulfo.com
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
