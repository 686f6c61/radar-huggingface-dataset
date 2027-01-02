# dgjy/gpt-oss-20b-ZeroDRAM

## Resumen
`dgjy/gpt-oss-20b-ZeroDRAM` es una cuantizacion y empaquetado especifico del modelo abierto `openai/gpt-oss-20b` de OpenAI para el runtime ZeroDRAM. Se publica en dos ficheros: `gpt-oss-20b.zdram` (11,5 GB, con los 768 expertos retenidos bit a bit) y `gpt-oss-20b-fast.zdram` (10,5 GB, con 681 expertos exactos y 87 poco usados comprimidos a 1,6 bits por peso). Su objetivo es ejecutar un modelo MoE de 21 000 millones de parametros en un equipo de 16 GB de RAM sin GPU dedicada, con 8 GB de presupuesto de memoria, descargando expertos desde SSD cuando no caben en memoria.

La relevancia reside en el enfoque de descompresion y paginacion selectiva: como cada token solo activa 4 de los 32 expertos en cada una de las 24 capas, ZeroDRAM precarga los expertos mas frecuentes y lee del SSD los restantes de forma anticipada. El modelo conserva las capacidades del base en razonamiento, matematicas y codigo, con un minimo de 4 GB de memoria y un maximo de 54 tokens por segundo en un MacBook Air M4 (16 GB).

La ficha corresponde a una publicacion de terceros; no es el fichero original de OpenAI. El repositorio aloja 38,9 GB y el autor mantiene dos variantes con distinta fidelidad y velocidad. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 32 expertos por capa y 4 activos por token, 24 capas |
| Parametros totales | ~21 000 millones (21 B) |
| Parametros activos | 4 de 32 expertos por capa (valor exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion en formato `.zdram`: entradas de matrices redondeadas a 8 bits, pesos fuera de expertos a 6-9 bits; 87 expertos poco usados a 1,6 bits/valor en la variante fast; los expertos restantes se conservan bit a bit |
| Idiomas soportados | en, it, de, fr, es |
| Licencia | apache-2.0 |
| Formato de pesos | `.zdram` (puede abrir tambien `gpt-oss-20b-MXFP4.gguf` tal cual) |

## Arquitectura y entrenamiento
El modelo base es un MoE de 21 B parametros con 32 expertos por capa y 4 activos por token en 24 capas. ZeroDRAM no reentrena ni modifica la arquitectura: recodifica los pesos en un formato propio que permite cargar y paginar expertos individuales (13 MB cada uno) desde SSD. Las matrices de entrada se redondean a 8 bits y los pesos no pertenecientes a expertos quedan en 6-9 bits; la variante exacta conserva todos los expertos bit a bit, mientras que `fast` aplica 1,6 bits/valor a 87 expertos poco frecuentes seleccionados mediante estadisticas de uso.

No se dispone de informacion detallada sobre dataset, tokens de entrenamiento, RLHF o DPO del modelo base en la informacion proporcionada. El autor documenta un fallo del primer fichero publicado el 29 de diciembre de 2026 (solo 4 de 16 tareas de programacion correctas) y su reemplazo por la variante de 10 544 218 112 bytes, que en sus pruebas escribio codigo correcto en 118 de 120 programas.

## Capacidades
- Generacion de texto en ingles, italiano, aleman, frances y espanol.
- Razonamiento y matematicas: resuelve calculos y problemas intermedios; el autor reporta 36-38 aciertos de 40 en pruebas de calculo.
- Generacion de codigo en Python, JavaScript y SQL, con verificacion de ejecucion en los tests del autor (90/90 en Python con la variante exacta; 88/90 con la rapida).
- Modo razonamiento opcional activable con `--think` o boton en la interfaz; por defecto responde de inmediato sin thoughts.
- Conversacion multi-turno y chat.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.
- Compatibilidad con interfaz tipo OpenAI mediante el subcomando `serve`.

## Casos de uso
- Asistente de programacion en portatil sin GPU: usar `zerodram chat gpt-oss-20b` con limite de 8 GB para autocompletado y generacion de scripts Python, JavaScript o SQL con latencia de primer token de 0,3-0,8 s.
- Servidor de desarrollo local en MacBook Air M4: благодаря formato MoE con 4 de 32 expertos activos y 54 tokens/s, se puede atender a peticiones de chat concurrentes sin tarjeta grafica.
- Excercicios de razonamiento y matematicas: activar `--think` para problemas de varios pasos con respuesta en idioma local.
- Prototipado de agentes conversacionales multilingues: el modelo cubre cinco idiomas (en, it, de, fr, es) y puede atender conversaciones en castellano con baja divergencia respecto al base.
- Validacion de codigo en pipelines tecnicos: la variante exacta conserva 90/90 tareas de codigo y es util en entornos donde la fidelidad pesa mas que la velocidad.
- Evaluacion de cuantizaciones y del runtime ZeroDRAM: el autor publica tablas de divergencia (0,007-0,055) y porcentajes de coincidencia del token mas probable (94,2-98,2%), utiles para investigacion sobre compresion de MoE.
- Portabilidad a equipos con 6 GB o 4 GB: ejecutable con `--memory 6000` o `--memory 4000`, aceptando 14-20 y 6-7 tokens por segundo respectivamente.

## Benchmarks y rendimiento
Pruebas lideradas por el autor en un MacBook Air (M4, 16 GB, sin ventilador) con ZeroDRAM 4.0:

| Prueba | Resultado |
|---|---|
| Divergencia frente al modelo original (respuestas) | 0,007 |
| Coincidencia de token mas probable (respuestas) | 97,2% |
| Divergencia en contexto previo (marcas, sistema, pregunta) | 0,055 |
| Coincidencia en contexto previo | 88,3% |
| Python (90 tareas, variante exacta) | 90/90 |
| JavaScript (15 tareas, exacta) | 15/15 |
| SQL (15 tareas, exacta) | 15/15 |
| Calculos (40 pruebas, exacta) | 36/40 |
| Python (90 tareas, variante fast) | 88/90 |
| JavaScript (15 tareas, fast) | 15/15 |
| SQL (15 tareas, fast) | 15/15 |
| Calculos (40 pruebas, fast) | 38/40 |
| Divergencia fast vs exacta (3 850 tokens) | 0,013 |
| Coincidencia token mas probable fast vs exacta | 96,1% |
| Throughput variante fast (sin limite) | 54 tokens/s |
| Throughput variante exacta (sin limite) | 48 tokens/s |

El autor no reporta MMLU, HumanEval, GSM8K ni benchmarks estandarizados; solo pruebas propias de codigo, calculo y divergencia respecto al original.

## Requisitos de hardware
- Memoria minima viable: 4 GB (6-7 tokens/s con la variante fast; 6 tokens/s con la exacta).
- Memoria recomendada: 8 GB (45 tokens/s fast, 35 tokens/s exacta).
- Sin limite artificial, el programa ocupa 9,5-9,9 GB de memoria y alcanza 54/48 tokens/s.
- GPU dedicada: no necesaria; el runtime esta disenado para CPU con SSD interno rapido.
- Equipos de referencia: MacBook Air M4 (16 GB, sin ventilador); tambien hay builds para Windows 10/11 y Linux x86-64 y arm64.
- El fichero debe residir en un SSD rapido interno; los expertos pesan 13 MB cada uno y se leen bajo demanda.
- Opciones de despliegue: aplicacion de escritorio ZeroDRAM, CLI `zerodram chat`, servidor compatible con OpenAI via `zerodram serve`, y apertura directa de `gpt-oss-20b-MXFP4.gguf`.
- Latencia primer token: 0,3 s sin limite; 0,6-0,8 s con 8 GB; 1,2-1,5 s con 6 GB; 1,8 s con 4 GB.
- No se documenta despliegue con vLLM, llama.cpp, Ollama o TGI para este formato `.zdram`.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dgjy/gpt-oss-20b-ZeroDRAM | 21 B MoE | no disponible | 48-54 tok/s en M4 16 GB; divergencia 0,007 | apache-2.0 | formato .zdram; ZeroDRAM abre tambien MXFP4 GGUF |
| openai/gpt-oss-20b | 21 B MoE | no disponible | Modelo original sin cuantizar; referencia de fidelidad | apache-2.0 | Hugging Face |
| zerodram/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM | 30 B MoE (3 B activos) | no disponible | Segun el autor, mas rapido con poca memoria | no disponible | formato .zdram |
| zerodram/Qwen4-35B-A3B-ZeroDRAM | 35 B MoE (3 B activos) | no disponible | Segun el autor, mas rapido con poca memoria | no disponible | formato .zdram |

## Limitaciones y advertencias
- No es el fichero original de OpenAI: es una recodificacion de terceros sobre `openai/gpt-oss-20b`; el autor admite no haberlo examinado con benchmarks estandar (su propia frase: "this file was not tested with an exam").
- Sesgos y alucinaciones: al no haberse evaluado con benchmarks independientes, no se conocen sesgos especificos; el riesgo de alucinacion es el del modelo base, no medido en esta publicacion.
- La primera version del fichero fast (8 456 175 616 bytes) producia codigo erroneo en 12 de 16 tareas; es imprescindible usar la version de 10 544 218 112 bytes.
- El fichero fast requiere ZeroDRAM 3.8.1 o superior.
- El rendimiento cae drasticamente con menos de 8 GB: 20 tokens/s a 6 GB y 7 tokens/s a 4 GB en la variante fast.
- Necesita un SSD interno rapido; discos lentos degradan la carga de expertos.
- La longitud de contexto no esta publicada en la ficha ni en la model card; no debe asumirse el contexto de la version original.
- Idiomas soportados limitados a cinco (en, it, de, fr, es); no se documenta espanol con variante regional especifica ni otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe mantener avisos de licencia y no asumir garantias.
- El repositorio tiene 38,9 GB y cero descargas y cero likes en el momento de la consulta: el modelo carece de validacion comunitaria independiente.

## Enlaces
- Hugging Face: https://huggingface.co/dgjy/gpt-oss-20b-ZeroDRAM
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio ZeroDRAM: https://github.com/zerodram/zerodram
- Documentacion sobre el fichero ligero: https://github.com/zerodram/zerodram/blob/main/docs/large.md#a-lighter-file-and-why-its-first-version-could-not-program
- Comparativa con otros programas: https://github.com/zerodram/zerodram/blob/main/docs/results.md#compared-with-other-programs
- Documentacion GGUF: https://github.com/zerodram/zerodram/blob/main/docs/gguf.md
- Resultados completos: https://github.com/zerodram/zerodram/blob/main/docs/results.md#a-lighter-file
- Aplicacion macOS: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-mac.zip
- Programa Windows: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-windows.zip
- Linux x86-64: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-x86_64.tar.gz
- Linux arm64: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-aarch64.tar.gz
- Variante Qwen3-30B ZeroDRAM: https://huggingface.co/zerodram/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
- Variante Qwen4-35B ZeroDRAM: https://huggingface.co/zerodram/Qwen4-35B-A3B-ZeroDRAM
