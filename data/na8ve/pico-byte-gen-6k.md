# na8ve/pico-byte-gen-6k

## Resumen

pico-byte-gen-6k es un modelo generativo de texto a nivel de byte desarrollado por na8ve Lab, con apenas 5.120 pesos matriciales (5.440 parámetros contando sesgos) y un fichero de pesos de 6.464 bytes en formato `.mgru`. Esta arquitectura minGRU de dos capas y anchura 16 genera cada byte de la respuesta de forma secuencial, uno a uno, manteniendo un estado recurrente de 64 bytes y sin buffer de logits (0 bytes), ya que el runtime evalúa los 256 bytes candidatos de uno en uno y conserva solo el mejor.

Su relevancia radica en el extremo de eficiencia: cabe y se ejecuta íntegro en microcontroladores como el TI MSPM0C1104 (Cortex-M0+ a 24 MHz, el chip que TI promociona como el MCU más pequeño del mundo) y el ESP32-S3. No depende de `transformers` ni de ninguna librería Python: se ejecuta con un runtime abierto en C99, con 124 bytes de RAM de runtime en un MCU de 32 bits. Es un caso de estudio sobre el coste mínimo en memoria y tiempo de la generación de texto, no un asistente conversacional.

El modelo está entrenado sobre un corpus de seis frases en inglés relacionadas con un microcontrolador de TI, con prompts del tipo `Q:<tema>>` para los temas hello, ram, flash, clock, temp y led. Se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | minGRU, 2 capas, anchura 16, embeddings de entrada y salida compartidos |
| Parametros totales | 5.440 (5.120 pesos matriciales + sesgos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 con cuantizacion consciente (quantization-aware); artefacto `.mgru` ABI v1 con CRC-16 |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mgru` (ABI v1, runtime C99 propio; no compatible con `transformers` ni GGUF) |

Datos adicionales: vocabulario de 256 bytes; estado recurrente de 64 bytes; buffer de logits de 0 bytes; RAM de runtime de 124 bytes en MCU de 32 bits; fichero de peso de 6.464 bytes.

## Arquitectura y entrenamiento

minGRU es una variante de GRU linealizable, adecuada para inferencia secuencial con estado mínimo: dos capas con anchura 16 y embeddings atados que procesan bytes individuales (vocabulario de 256 símbolos). El runtime no materializa la distribución probabilística completa: puntúa los 256 bytes candidatos uno por uno y se queda con el mejor, de modo que el buffer de logits ocupa 0 bytes. La decodificación es voraz (greedy) por defecto.

El entrenamiento se realizó primero en coma flotante y después con cuantización consciente, sobre un corpus de seis frases del directorio `training/demos/pico-byte-gen-6k/` del repositorio picoGRU. Las métricas finales reportadas son 0.0621 de pérdida en flotante y 0.0623 en cuantizado, y el modelo entero reproduce exactamente las seis frases tanto en PC como en las placas. Se indica que un modelo de este tamaño entrena en segundos en un portátil. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO (no disponibles / no aplicables a este tamaño).

## Capacidades

- Generación de texto a nivel de byte, en inglés, composición secuencial byte a byte.
- Reproducción exacta de las seis frases del corpus de entrenamiento (temas: hello, ram, flash, clock, temp, led) mediante prompts `Q:<tema>>`.
- Ejecución en microcontroladores de 32 bits (MSPM0C1104, ESP32-S3) con el runtime abierto en C99 del proyecto picoGRU.
- Decodificación voraz determinista: la misma entrada produce la misma salida.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio (no disponibles por tamaño y diseño).
- Capacidad multilingüe limitada al inglés del corpus de entrenamiento.
- Herramienta asociada: guía y na8ve Studio para reentrenar el modelo con frases propias.

## Casos de uso

- Demostración de generación de texto en MCU: verificar el coste mínimo de memoria y tiempo de una generación real (6.464 bytes de flash, 64 bytes de estado, 0 bytes de logits) en placas como TI LP-MSPM0C1104 o Seeed XIAO ESP32-S3, con latencias medidas de 100,4 bytes/s en la primera y 4.270 bytes/s en la segunda.
- Benchmark de referencia para TinyML generativo: usar el modelo como línea base reproducible con CRC-16 y salida idéntica bit a bit entre PC y placa para comparar runtimes, compiladores (`-O2` frente a `-Og`) y frecuencias de reloj.
- Retargeting a otras frases: reentrenar segundos en un portátil sobre un conjunto propio (documentación, avisos, mensajes de estado de un firmware) y desplegar el `.mgru` resultante en un microcontrolador.
- Validación de toolchains C99 embebidos: probar compiladores y configuraciones de cadena de herramientas (Make, ESP-IDF, SDK de TI) usando un modelo con salida determinista y verificable byte a byte.
- Educación en arquitecturas recurrentes: analizar con 5.120 pesos cómo un minGRU de dos capas representa bytes y estados sin buffer de logits.
- Prueba de integración de runtime: como primer binario de prueba de un port nuevo del runtime picoGRU (CORTEX-M0+, Xtensa) antes de portar modelos de la familia mayores.
- No es adecuado para atención al cliente, asistentes conversacionales ni generación de código: el modelo ha memorizado seis frases y no generaliza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta mediciones en silicio:

| Placa | Frases exactas | Velocidad de escritura |
|---|---:|---:|
| TI LP-MSPM0C1104, Cortex-M0+, 24 MHz | 6 de 6 | 100,4 bytes/s (239.019 ciclos por byte) |
| Seeed XIAO ESP32-S3, 240 MHz, `-O2` | 6 de 6 | 4.270 bytes/s |
| Seeed XIAO ESP32-S3, ESP-IDF por defecto (160 MHz, `-Og`) | 6 de 6 | 1.510 bytes/s |

En la LaunchPad, el firmware completo ocupa 10.200 bytes de flash y 512 bytes de RAM, y un turno completo tarda entre 202,62 y 293,12 ms. La salida coincide byte a byte con la del PC en ambas placas. Métricas de entrenamiento: pérdida final de 0,0621 en flotante y 0,0623 en cuantizado.

## Requisitos de hardware

- VRAM de inferencia: no aplica GPU; el modelo ocupa 6.464 bytes de flash, 64 bytes de estado recurrente, 0 bytes de buffer de logits y 124 bytes de RAM de runtime en un MCU de 32 bits (512 bytes de RAM en el firmware completo de la LaunchPad).
- GPUs recomendadas: no aplica. GPUs como A100, H100 o RTX 4090 son innecesarias e irrelevantes para este tamaño.
- Consumer GPU / Placa de desarrollo: cabe en cualquier microcontrolador de 32 bits con al menos 10,2 KB de flash y 512 bytes de RAM; las placas verificadas son TI LP-MSPM0C1104 (Cortex-M0+ a 24 MHz) y Seeed XIAO ESP32-S3 (hasta 240 MHz).
- Opciones de despliegue: runtime abierto en C99 del repositorio picoGRU (ejemplos `examples/host_quickstart/`, `examples/mspm0c1104/` y `examples/esp32s3/`). No es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 100,4 bytes/s en el MSPM0C1104 (239.019 ciclos por byte); 4.270 bytes/s en ESP32-S3 a 240 MHz con `-O2`; 1.510 bytes/s en ESP32-S3 a 160 MHz con `-Og`. Un turno completo en la LaunchPad tarda entre 202,62 y 293,12 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / runtime | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pico-byte-gen-6k | 5.440 (5.120 pesos) | `.mgru`, C99 | Generativo a nivel de byte (minGRU, 2 capas) | Apache-2.0 | Hugging Face (na8ve) |
| pico-intent-9k | no disponible en la informacion proporcionada | no disponible | Determinista, exige una de 43 respuestas fijadas en el firmware | no disponible | Hugging Face (na8ve) |
| Otros modelos TinyML generativos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia clave entre ambos modelos de na8ve Lab es que pico-byte-gen-6k compone cada byte desde sus pesos (puramente generativo), mientras que pico-intent-9k selecciona entre 43 respuestas deterministas fijadas en el firmware.

## Limitaciones y advertencias

- El modelo ha memorizado seis frases sobre un microcontrolador de TI; no generaliza a otros temas ni mantiene una conversación. Ante un prompt no visto produce bytes, no una respuesta.
- No es evidencia de que 5.120 pesos puedan sostener un diálogo; su utilidad es práctica para medir costes en memoria y tiempo.
- La decodificación voraz repite exactamente la salida, pero nada acota la salida en prompts no aprendidos.
- Idioma limitado al inglés del corpus (seis frases).
- Sin capacidades de tool calling, agentes, visión ni audio; sin soporte en `transformers` ni en runtimes habituales de GPU.
- Licencia del artefacto publicado: Apache-2.0. Advertencia sobre los modelos entrenados con na8ve Studio en su nivel gratuito: son para uso personal y de investigación no comercial según `LICENSE-SDK.txt` del repositorio; este modelo, tal y como se publica aquí, es Apache-2.0.
- Para producción, el uso previsto es solo embebido de demostración o de prueba de toolchain; no debe exponerse a usuarios finales con prompts abiertos.

## Enlaces

- Hugging Face: https://huggingface.co/na8ve/pico-byte-gen-6k
- Repositorio picoGRU (rama v1.0.4): https://github.com/na8ve/picoGRU/tree/v1.0.4
- Artículo de investigación: https://na8ve.ai/research/picogru-the-worlds-smallest-generative-language-model
- Modelo relacionado pico-intent-9k: https://huggingface.co/na8ve/pico-intent-9k
