# arthurhdr/lite-embed-mcu-v1

## Resumen

lite-embed-mcu-v1 es un modelo de extraccion de caracteristicas (embeddings semanticos) disenado para microcontroladores de la familia ESP32 (ESP32, ESP32-S3 y ESP32-C3). Lo desarrolla arthurhdr dentro de la suite de tres niveles lite-embedding-agent y deriva de google/embeddinggemma-300m, del que hereda la licencia Gemma. Su objetivo no es competir en calidad de representacion con modelos de escritorio, sino hacer viable la busqueda semantica en dispositivos con recursos minimos.

La propuesta tecnica gira en torno a un runtime en C11 puro, sin llamadas a malloc/free ni dependencias de libm, con un arena estatica de 1.400 bytes de SRAM y un blob de pesos INT8 de 537,06 KB en Flash. El vector de salida es de 64 bytes en INT8 (o 8 bytes en 1 bit), lo que supone una compresion de indice de 48x y 384x respectivamente frente a un embedding de 768 dimensiones en FP32. El modelo se presenta como bit-exacto respecto a la referencia entera, con Max Abs Diff igual a 0 en 100 pruebas.

Es relevante ahora porque demuestra que la extraccion semantica puede ejecutarse dentro de un microcontrolador sin PSRAM, habilitando enrutado de intenciones y recuperacion semantica en local para IoT, domotica y dispositivos de bajo consumo. Su alcance queda acotado a un presupuesto de 4 MB de Flash y a los idiomas portugues y ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (destilada de google/embeddinggemma-300m); inferencia en C11 con cuantizacion entera |
| Parametros totales | No disponible (blob de pesos INT8 de 537,06 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (pesos y vector de 64 bytes); vector de 1 bit (8 bytes) |
| Idiomas soportados | portugues (pt) e ingles (en) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | Blob binario LMCU v1 (`lite_mcu_weights.bin`) y cabecera C11 (`lite_mcu_weights.h`) |

## Arquitectura y entrenamiento

El modelo se describe como un modelo de embeddings semanticos estatico para microcontroladores, derivado de google/embeddinggemma-300m mediante destilacion de sus salidas. La model card no detalla la arquitectura de red interna ni el numero de capas, dimensiones o atencion; la innovacion destacable no esta en el bloque de red sino en el runtime y en la representacion: inferencia puramente entera (zero-FPU), sin asignacion dinamica de memoria (zero-malloc), sin diccionario y con una arena estatica de 1.400 bytes. El codigo del motor ocupa 7,57 KB de `.text`, con 0 B de `.data` y 0 B de `.bss` y sin simbolos de `malloc`, `free` ni `libm` (comprobado con `nm -u`).

No se publica informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni sobre si hubo RLHF o DPO. La fidelidad numerica se reporta como bit-exacta frente a una referencia entera determinista en 100 pruebas, verificada con GCC 16 y Clang bajo `-fsanitize=address,undefined` con 0 discrepancias de bit. La latencia medida en host con `gcc -O3` es de 8,17 microsegundos; en ESP32 a 240 MHz se estima por debajo del milisegundo, aunque la model card no ofrece una medicion directa en dispositivo.

## Capacidades

- Extraccion de embeddings semanticos para busqueda y similitud por coseno o producto escalar, en pipeline de `feature-extraction`.
- Representacion comprimida: vector de 64 bytes en INT8 o de 8 bytes en 1 bit, apta para indices en Flash o RAM limitada.
- Ejecucion bit-exacta en aritmetica entera, sin FPU, sin `malloc` y sin `libm`.
- Enrutado de intenciones y clasificacion de comandos para IoT y domotica: la prueba `IOT-INTENT` con 40 intenciones reporta R@5 = 80,50 %, R@3 = 75,5 % y R@1 = 54,5 %.
- Recuperacion entre idiomas portugues e ingles: en la demo ESP-IDF de enrutado de domotica se reporta 6/6 aciertos de cruzado PT-BR a EN.
- Soporte bilingue restringido a portugues e ingles; no se documentan otros idiomas.
- No se documentan capacidades de generacion de texto, razonamiento generativo, codigo, matematicas, vision, tool calling ni agentes multi-paso: el modelo solo produce vectores.

## Casos de uso

- Enrutado de intenciones en domotica local: se codifica la frase del usuario con `lite_mcu_encode_i8` y se compara contra un pequeno conjunto de intenciones codificadas previamente; con un coste de 1,4 KB de SRAM y 537 KB de Flash, cabe en un ESP32 sin PSRAM y responde en menos de un milisegundo estimado.
- Busqueda semantica en dispositivos sin conectividad: los documentos o comandos se indexan como vectores de 8 bytes (1 bit) o 64 bytes (INT8), lo que permite almacenar miles de entradas en la propia Flash del microcontrolador y resolver consultas en local.
- Clasificacion de comandos de voz en un asistente de bajo consumo: al estar libre de FPU y de asignacion dinamica, puede integrado junto a un modulo de reconocimiento de voz en un presupuesto de memoria estrecho.
- Deteccion de comandos repetidos o duplicados en registros de sensores: la similitud entre embeddings permite agrupar eventos o mensajes equivalentes sin enviarlos a la nube.
- Filtrado semantico previo antes de un salto a la nube: el microcontrolador descarta consultas triviales o preclasifica y solo consulta a un modelo mayor cuando la similitud no supera un umbral, reduciendo trafico y consumo.
- Sistemas bilingues de atencion local en brasileno y portugues: al soportar PT-BR y EN con recuperacion cruzada, un dispositivo puede reconocer comandos en ingles y portugues con el mismo indice.
- Prototipado TinyML con verificacion determinista: el fixture `parity_golden_100.bin` y la igualdad bit-exacta permiten usar el modelo en tests de integracion continuos (por ejemplo, `make test-san`) sin depender de bibliotecas externas.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Flash de pesos (`.rodata`) | 537,06 KB | Cabe en ESP32 de 4 MB sin PSRAM |
| Codigo del motor C11 (`.text`) | 7,57 KB | 0 B `.data`, 0 B `.bss`, sin `malloc`/`free`/`libm` |
| SRAM estatica (`arena_buf`) | 1.400 bytes (1,37 KB) | 250x por debajo del presupuesto de 350 KB del ESP32 |
| Latencia en host (`gcc -O3`) | 8,17 microsegundos | Estimacion sub-milisegundo en ESP32 a 240 MHz |
| Tamano de vector | 64 B (INT8) / 8 B (1-bit) | Compresion de indice 48x / 384x frente a 768d FP32 |
| Paridad (100 pruebas) | Max Abs Diff = 0 | Verificado con GCC 16 y Clang con ASan/UBSan |
| IOT-INTENT (40 intenciones) | R@5 = 80,50 %, R@3 = 75,5 %, R@1 = 54,5 % | 6/6 aciertos cruzados PT-BR a EN en la demo ESP-IDF |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) ni comparaciones numericas con otros modelos de embeddings; los valores anteriores son las metricas internas del autor.

## Requisitos de hardware

- VRAM/RAM: 1.400 bytes de SRAM estatica en el dispositivo; 0 B de asignacion dinamica.
- Almacenamiento: 537,06 KB de Flash para pesos mas 7,57 KB de codigo, con espacio para el header y la cabecera C11.
- Dispositivo objetivo: ESP32, ESP32-S3 y ESP32-C3; cabe en un ESP32 estandar de 4 MB de Flash sin PSRAM.
- No requiere GPU ni FPU para la inferencia; en host se prueba con `gcc -O3` y Clang con sanitizers.
- Despliegue: la integracion documentada es ESP-IDF con el runtime en `runtime/mcu-esp32/`, que se incluye como cabecera C11 `lite_mcu_weights.h` y usa una arena estatica. No se documentan soportes para llama.cpp, Ollama, vLLM ni TGI, dado el formato binario propio.
- Latencia: 8,17 microsegundos en host con `gcc -O3`; en ESP32 a 240 MHz la estimacion del autor es inferior a 1 ms, sin medicion publicada en dispositivo.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Dispositivo objetivo |
|---|---|---|---|---|---|
| lite-embed-mcu-v1 | No disponible (537 KB INT8) | No disponible | Embedding 64 B INT8 / 8 B 1-bit | Gemma | Microcontroladores ESP32 sin PSRAM |
| google/embeddinggemma-300m | 300 M | No disponible | Embedding de alta dimension (referencia 768d FP32) | Gemma | Servidor, escritorio o movil con suficiente RAM |
| Modelos de embeddings en llama.cpp/Ollama (familia BERT) | Decenas a cientos de millones | No disponible | Embedding FP16/FP32 | Segun modelo | CPU/GPU de proposito general |
| No disponible | | | | | |

Frente a embeddinggemma-300m, el modelo de este fichero reduce el almacenamiento en aproximadamente 2.308 veces y elimina cualquier requisito de FPU, a cambio de un alcance linguistico y una calidad de recuperacion muy limitados y sin detalle de arquitectura. No hay datos publicados que permitan comparar R@k con modelos de embeddings estandar.

## Limitaciones y advertencias

- Calidad de recuperacion acotada: en la propia prueba IOT-INTENT, R@1 es del 54,5 %, lo que exige usar k=3 o k=5 en la mayoria de los casos; no es adecuado para busqueda fina de alta precision.
- Solo portugues e ingles documentados; no hay evidencia de comportamiento aceptable en castellano u otros idiomas.
- No se publica la arquitectura, el contexto de entrada ni el numero de tokens de entrenamiento; el comportamiento con frases largas es desconocido.
- El repositorio registra 0 descargas y 0 likes en Hugging Face y fue creado el 2026-12-24; el proyecto es muy reciente y sin validacion externa.
- La licencia Gemma impone las Gemma Terms of Use y la Gemma Prohibited Use Policy; el uso comercial esta permitido bajo esas condiciones, pero deben revisarse antes de desplegar en producto.
- El runtime en C11 se distribuye bajo Apache-2.0, pero los pesos derivan de salidas de google/embeddinggemma-300m y quedan sujetos a la licencia Gemma.
- La latencia y el rendimiento en ESP32 son solo estimaciones; no se publican mediciones directas en placa.
- El formato de pesos es propio (LMCU v1) y no se documenta compatibilidad con herramientas estandar de inferencia, lo que limita la portabilidad sin escribir un cargador propio.
- El caracter determinista y bit-exacto se verifica en host con GCC y Clang, no en el silicio del ESP32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arthurhdr/lite-embed-mcu-v1
- Repositorio lite-embedding-agent: https://github.com/arthurhdr/lite-embedding-agent
- Demo ESP-IDF de enrutado IoT: https://github.com/arthurhdr/lite-embedding-agent/tree/main/runtime/mcu-esp32/examples/esp32_iot_router
- Dataset de evaluacion: https://huggingface.co/datasets/arthurhdr/lite-embed-bench-pt-en
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
