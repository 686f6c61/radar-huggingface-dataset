# dgjy/SmolLM2-ZeroDRAM

## Resumen

SmolLM2-ZeroDRAM es un paquete de pesos compactados derivados de HuggingFaceTB/SmolLM2-135M-Instruct y HuggingFaceTB/SmolLM2-360M-Instruct, publicados por el usuario dgjy para el runtime ZeroDRAM. No se trata de los pesos originales: las matrices del modelo base se han redondeado y reajustado mediante el compresor propio de ZeroDRAM, por lo que las respuestas difieren de las de los modelos originales.

El objetivo es ejecutar dos modelos de chat muy pequenos (135 y 360 millones de pesos) con un consumo de memoria de entre 6,6 y 10 MB, o bien con cientos de tokens por segundo cuando el fichero reside en la cache del sistema operativo. Los ficheros tienen formatos propietarios `.zdram` y solo funcionan con ZeroDRAM 1.0 o superior, no con llama.cpp, Transformers ni otros motores.

Su relevancia es acotada y experimental: sirve para probar el runtime ZeroDRAM en un minuto, para dispositivos con memoria minima y como banco de pruebas de compresion de pesos, no como modelo de produccion. El repositorio ocupa 0,6 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de SmolLM2 (transformer decoder-only) con pesos recompresos; detalles de capas y dimensiones no disponibles |
| Parametros totales | Dos variantes: 135M y 360M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Compresion propietaria ZeroDRAM (ficheros `compact-*.zdram` y `compact-*-fast.zdram`), no cuantizacion estandar GGUF/AWQ/GPTQ |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.zdram` (formatos `compact-*.zdram` y `compact-*-fast.zdram`), compatible solo con ZeroDRAM 1.0+ |

Tamanos de ficheros y requisitos declarados por el autor:

| Fichero | Tamano | Uso previsto | Memoria | Tokens por segundo |
|---|---|---|---|---|
| `compact-360m-fast.zdram` | 235 MB | Velocidad | 10 MB + fichero en cache del sistema | 351 |
| `compact-360m.zdram` | 191 MB | Minima memoria (`--memory 10`) | 7,9 MB en total | 22 |
| `compact-135m-fast.zdram` | 83 MB | Velocidad | 7 MB + fichero en cache del sistema | 770 |
| `compact-135m.zdram` | 67 MB | Minima memoria (`--memory 10`) | 6,6 MB en total | 54 |

Las cifras se midieron en un MacBook Air con Apple M4 respondiendo a ocho preguntas completas. Cada modelo dispone de dos ficheros con los mismos pesos en formas distintas y, segun el autor, producen las mismas respuestas.

## Arquitectura y entrenamiento

Los modelos subyacentes son SmolLM2-135M-Instruct y SmolLM2-360M-Instruct, dos modelos de lenguaje decoder-only de tipo transformer entrenados por Hugging Face. Este repositorio no reentrena ni ajusta los modelos: aplica el compresor de ZeroDRAM, que redondea y reajusta por complete los pesos originales para obtener los ficheros `.zdram`. La model card no detalla configuracion de capas, dimensiones ocultas, cabezas de atencion ni longitud de contexto.

No se proporciona informacion sobre el corpus de entrenamiento, el numero de tokens, el procedimiento de instruccion o la existencia de RLHF/DPO; estos detalles corresponderian a las fichas de los modelos base, no a esta. Tampoco se documenta ninguna innovacion de decodificacion (especulativa, atencion lineal, etc.). La particularidad tecnica es el propio formato de compresion: el parametro `--memory` fija un limite de memoria total del programa en MB y afecta a la velocidad, no a la respuesta.

## Capacidades

- Generacion de texto y conversacion de chat en ingles sencillo, con respuestas cortas orientadas a preguntas generales.
- Modo de memoria restringida: ejecucion con un limite de memoria total del programa (`--memory`), a costa de reducir la velocidad.
- Modo de velocidad: carga del fichero en la cache del sistema operativo para alcanzar cientos de tokens por segundo en hardware Apple M4.
- Interfaz compatible con la API de OpenAI mediante el subcomando `serve smollm2-360m` de ZeroDRAM.
- Descarga e integracion en aplicacion de escritorio para Mac y Windows, y linea de comandos para Linux x86-64 y arm64.
- No se documentan capacidades de codigo avanzado, matematicas, vision, audio, tool calling, function calling ni razonamiento multi-paso de agentes.

## Casos de uso

- Prueba inicial del runtime ZeroDRAM: el usuario descarga la aplicacion, selecciona "SmolLM2 360M" desde la interfaz y obtiene respuestas en menos de un minuto, con memoria de 7,9-10 MB; es el escenario para el que el autor lo publica explicitamente.
- Dispositivos con memoria minima: serian una de las pocas opciones reales de generacion de texto local con 6,6-10 MB de memoria total en el programa. Adecuado únicamente para respuestas cortas y no criticas.
- Servicio local compatible con OpenAI: el subcomando `serve smollm2-360m` expone una interfaz al estilo de OpenAI para integrarla en prototipos y pruebas de tuberias existentes sin cambiar el código cliente.
- Validacion de compresion de pesos: comparar las respuestas de los ficheros `.zdram` con las de la version original (el autor remite a `docs/results.md`, donde se comparan con ficheros para llama.cpp) para medir la perdida de calidad introducida por el compresor.
- Banco de pruebas de throughput en hardware Apple: con 770 tokens por segundo en la variante `compact-135m-fast.zdram`, sirve para medir y comparar la ejecucion de un runtime de memoria reducida en portatiles M-series.
- Prototipos de interfaz conversacional: una pantalla de chat con respuestas rapidas en ingles para demostrar una UX antes de sustituir el modelo por uno mayor; la latencia baja en modo fast favorece la percepcion de fluidez.
- Pruebas de integracion continua del propio ZeroDRAM: un par de ficheros pequenos con checksums SHA-256 publicados permite verificar la carga y la inferencia en cada compilacion del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas del propio runtime (memoria y tokens por segundo) y remite a `docs/results.md` del repositorio de ZeroDRAM para la comparativa de fidelidad frente a los modelos originales.

| Metrica medida por el autor | `compact-135m` | `compact-135m-fast` | `compact-360m` | `compact-360m-fast` |
|---|---|---|---|---|
| Memoria (MB) | 6,6 en total | 7 + fichero en cache | 7,9 en total | 10 + fichero en cache |
| Tokens por segundo | 54 | 770 | 22 | 351 |
| Tamano del fichero (MB) | 67 | 83 | 191 | 235 |

Medicion realizada en un MacBook Air con Apple M4, con respuestas completas a ocho preguntas.

## Requisitos de hardware

- VRAM y memoria: entre 6,6 y 10 MB de memoria total del programa, mas el fichero `.zdram` (67-235 MB) en disco; en los modos `-fast` el fichero se mantiene en la cache del sistema operativo.
- GPU recomendadas: no disponible; el runtime dispone de binarios para macOS, Windows 10/11 y Linux (x86-64 y arm64) y las mediciones publicadas corresponden a un Apple M4.
- Cuando cabe en GPU de consumo: no disponible como dato numerico; por consumo de memoria el requisito es inferior al de cualquier GPU de consumo, pero no se documenta aceleracion por GPU ni compatibilidad con CUDA.
- Opciones de despliegue: exclusivamente ZeroDRAM 1.0 o superior (aplicacion de escritorio, CLI `zerodram get`, `zerodram chat` y `zerodram serve`). No es compatible con vLLM, llama.cpp, Ollama, TGI, Transformers ni otros motores.
- Latencia y throughput: 770 tokens/s (135M fast), 351 tokens/s (360M fast), 54 tokens/s (135M), 22 tokens/s (360M), medidos en Apple M4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-ZeroDRAM | 135M / 360M (recomprimidos) | No disponible | 22-770 tok/s; 6,6-10 MB | Apache-2.0 | Solo ZeroDRAM 1.0+ |
| SmolLM2-135M-Instruct | 135M | No disponible en esta informacion | No disponible | Apache-2.0 | Hugging Face; GGUF para llama.cpp y otros motores |
| SmolLM2-360M-Instruct | 360M | No disponible en esta informacion | No disponible | Apache-2.0 | Hugging Face; GGUF para llama.cpp y otros motores |
| Ficheros GGUF de SmolLM2 para llama.cpp | 135M / 360M | No disponible | No disponible en esta informacion | Apache-2.0 | llama.cpp y ecosistema compatible, incluidos Ollama y vLLM |

La comparativa de calidad frente a los ficheros de llama.cpp se publica en `docs/results.md` del repositorio ZeroDRAM; no se dispone de sus cifras en la informacion proporcionada.

## Limitaciones y advertencias

- No son los pesos originales: al redondear y reajustar las matrices, las respuestas difieren de las de SmolLM2-135M-Instruct y SmolLM2-360M-Instruct.
- El autor advierte de que los modelos hablan ingles sencillo y de que "a menudo se equivocan"; el riesgo de alucinacion es alto por su tamano.
- Solo funcionan con ZeroDRAM 1.0 o superior; no cargan en llama.cpp, Transformers ni otros motores, lo que liga el despliegue al proyecto propietario.
- Idioma: solo ingles (`en`); no se declara soporte multilingue.
- No se documenta longitud de contexto, por lo que no se pueden planificar conversaciones largas ni extraccion de documentos extensos.
- No se documenta capacidad de tool calling, function calling ni razonamiento en varios pasos, lo que excluye su uso en flujos de agentes.
- El paquete no esta realizado ni comprobado por Hugging Face.
- Licencia Apache-2.0, igual que los originales, por lo que en principio se permiten usos comerciales siempre que se cumplan las condiciones de la licencia y las de los modelos base; no se emite asesoria juridica adicional.
- Los checksums SHA-256 de los cuatro ficheros estan publicados en la model card y conviene verificarlos antes de ejecutar los binarios.
- Con 0 descargas y 0 likes y creado el 24 de diciembre de 2026, no existe evidencia comunitaria de calidad ni de estabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dgjy/SmolLM2-ZeroDRAM
- Modelo base SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Modelo base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Repositorio ZeroDRAM: https://github.com/zerodram/zerodram
- Documentacion de compresion: https://github.com/zerodram/zerodram/blob/main/docs/compression.md
- Resultados de calidad frente a llama.cpp: https://github.com/zerodram/zerodram/blob/main/docs/results.md
- Instrucciones de ejecucion desde fuente: https://github.com/zerodram/zerodram#start
- Aplicacion para macOS: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-mac.zip
- Programa para Windows: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-windows.zip
- Binario para Linux x86-64: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-x86_64.tar.gz
- Binario para Linux arm64: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-aarch64.tar.gz
