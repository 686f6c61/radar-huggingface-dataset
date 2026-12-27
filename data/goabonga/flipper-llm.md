# goabonga/flipper-llm

## Resumen

flipper-llm es una colección de modelos de lenguaje de escala extrema (78.000 parámetros cada uno) diseñada para ejecutarse directamente sobre un Flipper Zero, un microcontrolador con núcleo ARM Cortex-M4 a 64 MHz y 256 KB de RAM. El proyecto, publicado por el usuario goabonga bajo licencia MIT, se apoya en el formato de arquitectura de llama2.c y en técnicas de TinyML para comprimir un transformer completo en archivos de 86 KB con pesos cuantizados a 8 bits.

Cada archivo `.tlm` está especializado en un único dominio del Flipper: Sub-GHz, GPIO, BadUSB, RFID, NFC, Infrared, Wi-Fi Board, ajustes del dispositivo, iButton, U2F y Bluetooth. El modelo no es un asistente generalista, sino un responder de preguntas de un solo dominio, entrenado sobre el dataset `goabonga/flipper-llm`, que responde en inglés y devuelve la respuesta más probable token a token.

Su relevancia radica en demostrar que un transformer tipo Llama puede caber y ejecutarse en un dispositivo de bolsillo sin conexión ni hardware adicional, con implicaciones para documentación offline embebida, asistentes de campo y experimentos de TinyML en microcontroladores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (layout de llama2.c) |
| Parametros totales | 78.000 por modelo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 96 tokens (pregunta y respuesta combinadas) |
| Tipos de cuantizacion | Pesos int8 con escala f32 por fila; vocabulario y normas en f32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `.tlm` (formato propio little-endian, cabecera `TLM1`); no compatible con `transformers` |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema de llama2.c: 3 capas, dimensión de modelo 48, dimensión de feed-forward 96, 4 cabezas de atención y 2 cabezas clave/valor (GQA con ratio 2:1). El vocabulario tiene 320 byte pairs (BPE a nivel de bytes), y la matriz de embeddings se reutiliza como matriz de salida (weight tying). Cada matriz se almacena como filas de un `f32` de escala más un `i8` por columna, con las columnas agrupadas de cuatro en cuatro en el orden 0 2 1 3 para que el Cortex-M4 las desempaquete por pares, optimizando el acceso a memoria del microcontrolador.

El entrenamiento se realizó sobre el dataset propio `goabonga/flipper-llm`, con un modelo distinto por dominio y una evaluación publicada en `scores/` sobre el split `test`: la proporción de respuestas correctas a preguntas formuladas de una manera no vista durante el entrenamiento, medida sobre el archivo final con sus pesos redondeados. No se documentan detalles adicionales sobre número de tokens de entrenamiento, composición exacta del corpus ni uso de RLHF o DPO; esta información figura como no disponible.

## Capacidades

- Generación de texto en inglés respondiendo preguntas de un único dominio por modelo (Sub-GHz, GPIO, BadUSB, RFID, NFC, Infrared, Wi-Fi Board, ajustes, iButton, U2F, Bluetooth).
- Respuesta extractiva: reproduce respuestas aprendidas palabra por palabra y, cuando reconoce que no sabe, lo indica.
- Generación token a token con estrategia greedy (se toma siempre el token más probable).
- Ejecución local en un microcontrolador Cortex-M4 a 64 MHz con 256 KB de RAM, leyendo los pesos desde tarjeta SD.
- Formato de archivo `.tlm` pensado para streaming desde almacenamiento externo.
- No dispone de tool calling, function calling, modo de razonamiento, visión, audio ni capacidades de agente o multi-step reasoning.

## Casos de uso

- Documentación offline en campo: un técnico con un Flipper Zero puede consultar protocolos Sub-GHz, bandas y frecuencias sin conexión a internet, utilizando el modelo `Sub-GHz.tlm` directamente desde la SD.
- Asistencia durante experimentos de hardware: el modelo `GPIO.tlm` responde sobre funciones de los pines y el uso de la app GPIO, útil al cablear o depurar conexiones.
- Automatización de scripts de teclado: `BadUSB.tlm` resuelve dudas sobre comandos, teclas y distribuciones de teclado al preparar scripts de inyección HID.
- Identificación de tarjetas y etiquetas: `RFID.tlm` y `NFC.tlm` permiten consultar qué tipos de tarjeta de 125 kHz o NFC se pueden leer, escribir o emular.
- Emulación de mandos: `Infrared.tlm` ayuda a elegir protocolos y configurar mandos de infrarrojos en el dispositivo.
- Configuración del propio Flipper: `Flipper.tlm` actúa como guía rápida sobre ajustes, botones, actualizaciones y diagnóstico cuando el dispositivo se queda bloqueado.
- Seguridad y autenticación: `U2F.tlm` y `Bluetooth.tlm` orientan sobre registro, inicio de sesión, empaquetado de claves y modos de emparejamiento en la app Remote.
- Demostración educativa de TinyML: el proyecto sirve como ejemplo reproducible de pipeline completo (dataset, entrenamiento, cuantización int8, formato binario propio) para enseñar inferencia de transformers en microcontroladores.

## Benchmarks y rendimiento

El autor publica únicamente la métrica de "share of right answers" en el split `test` para cada archivo `.tlm`, almacenada en `scores/`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, y no hay números concretos de esos scores en la documentación facilitada.

## Requisitos de hardware

- VRAM/RAM para inferencia: el modelo completo ocupa 86 KB en disco; en ejecución necesita el modelo más los buffers de activación y el vocabulario, cabiendo en los 256 KB de RAM del Cortex-M4 del Flipper Zero.
- GPU recomendadas: no procede; el objetivo es ejecución en microcontrolador sin acelerador.
- Cabe en GPU de consumo: sí, cabe en cualquier GPU consumer e incluso en CPU, pero el diseño está orientado a microcontroladores.
- Opciones de despliegue: ejecución nativa en Flipper Zero leyendo el `.tlm` desde SD; el formato no es compatible con vLLM, llama.cpp, Ollama ni TGI. No se documentan drivers de despliegue en servidor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Objetivo |
|---|---|---|---|---|---|
| flipper-llm | 78 K | 96 tokens | `.tlm` propio | MIT | Microcontrolador Flipper Zero |
| TinyStories (GPT-Neo pequeño) | 1-33 M | 256-1024 tokens | safetensors / GGUF | MIT / Apache | Narrativa infantil en microcontroladores y CPU |
| Llama 3.2 1B | 1.200 M | 128 K | safetensors / GGUF | Llama 3.2 Community | Asistente generalista en borde |
| llama2.c stories15M | 15 M | 256 tokens | `.bin` llama2.c | MIT | Demostración educativa de llama2.c |

La comparativa estricta contra estos modelos se ve limitada porque flipper-llm no publica benchmarks estándar; su interés está en el tamaño (dos órdenes de magnitud menor que TinyStories) y en la integración con un microcontrolador concreto con menos de 256 KB de RAM.

## Limitaciones y advertencias

- Riesgo de alucinación alto: una respuesta errónea se emite con la misma confianza que una correcta, según advierte el propio autor; conviene verificar la información crítica.
- Cobertura de conocimiento muy limitada: cada modelo solo conoce las respuestas de su dominio concreto, palabra por palabra, y solo declara no saber cuando reconoce la pregunta.
- Los prompts deben escribirse en inglés, en minúsculas, con dígitos y espacios, seguidos de salto de línea; la salida es en inglés y termina en token de fin.
- Ventana de contexto muy corta: 96 tokens entre pregunta y respuesta.
- Estrategia de decodificación fija (greedy); no hay muestreo ni control de temperatura documentado.
- Licencia MIT: permite uso comercial y modificación con atribución; no se documentan restricciones adicionales.
- No compatible con `transformers`, vLLM, llama.cpp ni Ollama; requiere el formato `.tlm` y un runtime propio.
- El proyecto se ha publicado recientemente (2026-12-27) con 0 descargas y 0 likes, sin señales de mantenimiento posterior.
- Ausencia de datos de benchmarks estándar, composición exacta del dataset y tokens totales de entrenamiento, lo que dificulta evaluar su calidad de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goabonga/flipper-llm
- Dataset: https://huggingface.co/datasets/goabonga/flipper-llm
- Código de entrenamiento: https://github.com/goabonga/hf-models/tree/main/projects/flipper-llm/jobs
- llama2.c (arquitectura base): https://github.com/karpathy/llama2.c
- Sitio del Flipper Zero: https://flipper.net
