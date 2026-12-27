# arthurhdr/lite-embed-mcu-v1

## Resumen

`lite-embed-mcu-v1` es un modelo de embeddings semánticos destilado de `google/embeddinggemma-300m` y empaquetado para ejecutarse en microcontroladores ESP32, ESP32-S3 y ESP32-C3 dentro de un runtime escrito en C11. Lo publica el usuario `arthurhdr` como parte de la suite de tres niveles `lite-embedding-agent`, y su objetivo es ofrecer búsqueda semántica y enrutamiento de intenciones en dispositivos con presupuesto de memoria extremadamente reducido (flash de 4 MB y sin PSRAM).

El modelo ocupa `537,06 KB` de flash en pesos embebidos en `.rodata`, necesita `1,37 KB` de SRAM estática como arena y produce vectores INT8 de 64 bytes (o de 8 bytes en modo 1-bit), lo que supone una compresión de 48× y 384× respectivamente frente a un embedding FP32 de 768 dimensiones. El runtime no usa `malloc`, ni librería matemática, ni símbolos de punto flotante, y garantiza paridad entera bit-exacta (`Max Abs Diff == 0`) frente a una referencia de 100 pruebas.

Es relevante porque demuestra que un modelo fundacional de embeddings de 300 millones de parámetros puede destilarse hasta un artefacto de medio megabyte ejecutable en microcontroladores de bajo coste, habilitando tareas que normalmente se delegan a la nube, como el enrutamiento de intenciones en domótica o la deduplicación semántica local, con latencia por debajo del milisegundo estimada a 240 MHz. El modelo está entrenado para portugués e inglés y se publica bajo licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer destilado de `google/embeddinggemma-300m`; inferencia entera INT8 con runtime C11 propietario |
| Parametros totales | No disponible (los pesos cuantizados ocupan 537,06 KB en flash) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (vector de 64 B) y 1-bit (vector de 8 B) |
| Idiomas soportados | Portugues (pt) e ingles (en) |
| Licencia | Gemma (Gemma Terms of Use y Gemma Prohibited Use Policy); el codigo del runtime es Apache-2.0 |
| Formato de pesos | `lite_mcu_weights.bin` (formato `LMCU` v1: cabecera inmutable de 64 bytes + blob INT8) y `lite_mcu_weights.h` (array `static const uint8_t` para `.rodata`) |

## Arquitectura y entrenamiento

El modelo es una destilación de `google/embeddinggemma-300m`, que actúa como profesor. A partir de las salidas del modelo base se generan pesos cuantizados a INT8 que se empaquetan en un blob binario con cabecera inmutable de 64 bytes (formato `LMCU` v1). El runtime que los ejecuta está escrito en C11 y se caracteriza por ser libre de alocación dinámica (cero símbolos `malloc`/`free`), libre de punto flotante (cero símbolos `libm`) y libre de diccionario externo; la inferencia se realiza íntegramente con aritmética entera sobre un búfer estático de `arena_buf` de 1.400 bytes.

Los detalles concretos sobre número de tokens de entrenamiento, composición del dataset de destilación, uso de RLHF o DPO y técnicas de atención específicas no se detallan en la información disponible. La innovación técnica destacada es la ingeniería del runtime: cabecera inmutable de 64 bytes con metadatos SHA256, arena de memoria estática, paridad bit-exacta verificada bajo GCC 16 y Clang con `-fsanitize=address,undefined`, y la compresión agresiva del vector de salida (64 B en INT8, 8 B en modo 1-bit) que permite índices de búsqueda vectorial en microcontroladores.

## Capacidades

- Generación de embeddings semánticos (extracción de características) en portugués e inglés.
- Enrutamiento de intenciones para aplicaciones IoT: en la demo `esp32_iot_router` obtiene `R@1 = 54,5%` y `R@5 = 80,50%` sobre 40 intenciones.
- Enrutamiento interlingüe PT-BR → EN: 6 de 6 casos correctos en la demo de ESP-IDF.
- Búsqueda semántica y comparación por similitud de coseno sobre los vectores generados.
- Deduplicación y clusterización de textos cortos mediante vectores de 64 B o 8 B.
- Operación en modo 1-bit (vectores de 8 bytes) para índices de memoria ultracomprimida.
- No es un modelo generativo: no produce texto, no soporta tool calling, ni agentes, ni modo razonamiento, ni visión, ni audio.

## Casos de uso

- Enrutamiento de intenciones en domótica ESP32: el dispositivo recibe una frase corta en portugués o inglés y compara el embedding resultante con un índice de 40 o más intenciones precalculadas para decidir a qué acción despertar, sin salir del microcontrolador.
- Detección de comandos de voz on-device: tras una transcripción ligera, el modelo decide si la frase corresponde a un comando registrado o es ruido, con latencia estimada por debajo del milisegundo a 240 MHz.
- Búsqueda semántica embebida en dispositivos de almacenamiento limitado: indexar cientos de documentos o etiquetas con vectores de 8 bytes (1-bit) para recuperación aproximada local sin conectividad.
- Deduplicación de mensajes y logs en gateways IoT: comparar embeddings de tramas repetidas o muy parecidas para filtrar eventos redundantes antes de enviarlos a la nube.
- Clasificación de texto corto en el borde: asociar reseñas, tickets o mensajes con categorías predefinidas usando las etiquetas como anclas vectoriales.
- Demo educativa de TinyML: mostrar en un ESP32-S3 un pipeline completo de embeddings sin dependencias de Python, útil para talleres de IA embebida y validación de pipelines de destilación.
- Filtrado previo de consultas en asistentes de voz: descartar consultas fuera de dominio antes de invocar a un modelo mayor en la nube, reduciendo coste y consumo.

## Benchmarks y rendimiento

Resultados en el benchmark público MTEB v2 (`Short-7`, media de 7 tareas oficiales): **49,22**.

| Tarea | Puntuación |
|---|---|
| Assin2RTE | 62,46 |
| SICK-BR | 54,88 |
| STSB | 51,52 |
| Assin2STS | 50,74 |
| Banking77 | 45,18 |
| Massive EN | 40,48 |
| Massive PT | 39,29 |
| **Media Short-7** | **49,22** |

Métricas internas del modelo (`IOT-INTENT`, 40 intenciones):

| Métrica | Valor |
|---|---|
| R@1 | 54,5% |
| R@3 | 75,5% |
| R@5 | 80,50% |
| Enrutamiento interlingüe PT-BR → EN | 6/6 |

Métricas de plataforma declaradas:

| Métrica | Valor |
|---|---|
| Flash de pesos (`.rodata`) | 537,06 KB |
| Código del motor C11 (`.text`) | 7,57 KB |
| SRAM estática (`arena_buf`) | 1.400 bytes (1,37 KB) |
| Latencia en host (`gcc -O3`) | 8,17 µs |
| Paridad bit-exacta (100 pruebas) | Max Abs Diff == 0 |
| Tamaño de vector | 64 B (INT8) / 8 B (1-bit) |
| Compresión vs. 768d FP32 | 48× / 384× |

## Requisitos de hardware

- Flash: 537,06 KB de pesos más 7,57 KB de código, muy por debajo de los 4 MB típicos del ESP32 sin PSRAM.
- SRAM estática: 1.400 bytes de arena (`arena_buf`), con 0 B de `.data` y 0 B de `.bss`.
- CPU: cualquier ESP32, ESP32-S3 o ESP32-C3 a 240 MHz; no requiere FPU ni extensiones vectoriales.
- Latencia estimada en ESP32 a 240 MHz: por debajo del milisegundo por inferencia; medida real en host con `gcc -O3`: 8,17 µs.
- Despliegue: runtime C11 propio (`runtime/mcu-esp32/`), con ejemplo ESP-IDF en `runtime/mcu-esp32/examples/esp32_iot_router/`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos no es GGUF ni safetensors.
- No aplica VRAM de GPU: el modelo no está pensado para ejecutarse en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| `arthurhdr/lite-embed-mcu-v1` | No disponible (537 KB en INT8) | pt, en | Gemma | ESP32 / MCU | Objetivo: microcontroladores, vectores de 64 B / 8 B |
| `google/embeddinggemma-300m` | 300 M | Multilingüe (no detallado) | Gemma | GPU / CPU | Modelo profesor original; 2.308× más grande en flash |
| Otros modelos de embeddings TinyML en Hugging Face | No disponible | No disponible | No disponible | MCU / edge | No se han identificado alternativas directamente comparables en la información proporcionada |

## Limitaciones y advertencias

- Es un modelo de extracción de características, no generativo: no produce texto ni soporta chat, tool calling ni razonamiento multi-paso.
- Idiomas limitados a portugués e inglés; no se garantiza calidad en otras lenguas.
- La longitud máxima de contexto no está especificada; el autor declara que el modelo está pensado para textos cortos y frases de intención.
- Las puntuaciones en MTEB Short-7 son moderadas (49,22 de media), inferiores a las de modelos de embeddings de mayor tamaño; no es adecuado para tareas que requieran precisión semántica fina.
- La cuantización agresiva a INT8 y 1-bit introduce pérdida frente al modelo profesor; el modo 1-bit sacrifica aún más calidad a cambio de compresión.
- Sesgos conocidos: no se han reportado sesgos específicos en la información disponible; hereda los sesgos del modelo base Gemma.
- Riesgo de alucinación: no aplica en sentido estricto (no genera texto), pero la similitud entre embeddings puede producir asociaciones espurias en textos ambiguos o muy cortos.
- Licencia Gemma con restricciones de uso comercial y políticas de uso prohibido; el runtime es Apache-2.0, pero los pesos no.
- El soporte está limitado a la familia ESP32; aunque el runtime es C11 strict, no se ha verificado en otras arquitecturas de microcontrolador.
- El proyecto tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia comunitaria de uso en producción.

## Enlaces

- https://huggingface.co/arthurhdr/lite-embed-mcu-v1
- https://github.com/arthurhdr/lite-embedding-agent
- https://github.com/arthurhdr/lite-embedding-agent/tree/main/runtime/mcu-esp32/examples/esp32_iot_router
- https://huggingface.co/datasets/arthurhdr/lite-embed-bench-pt-en
- https://huggingface.co/google/embeddinggemma-300m
- https://ai.google.dev/gemma/terms
- https://ai.google.dev/gemma/prohibited_use_policy
