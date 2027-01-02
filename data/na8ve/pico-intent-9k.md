# na8ve/pico-intent-9k

## Resumen

pico-intent-9k es un pequeño modelo de clasificación de intenciones en inglés desarrollado por na8ve Lab, diseñado para ejecutarse en un microcontrolador TI MSPM0C1104 (Arm Cortex-M0+, 24 MHz, 16 KB de flash y 1 KB de RAM, sin FPU). Recibe una pregunta en inglés a nivel de bytes y elige entre 43 respuestas predefinidas sobre el propio chip: 28 datos técnicos, 4 lecturas de sensores, 5 acciones propuestas y 6 respuestas conversacionales. Con 8.415 parámetros y un archivo de 9.308 bytes, es un ejemplo de TinyML extremo aplicado a modelos recurrentes.

Forma parte del proyecto picoGRU (versión v1.0.4), que investiga modelos generativos mínimos en microcontroladores. La relevancia del modelo radica en su carácter determinista y auditable: todas las salidas posibles están fijadas en el firmware, lo que permite revisar el conjunto completo de respuestas antes de desplegar y garantiza respuestas idénticas ante la misma pregunta. No se carga con `transformers` ni librerías de Python; requiere el runtime abierto en C99 incluido en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | minGRU, 2 capas, anchura oculta 44, anchura de embedding 16 |
| Parámetros totales | 8.415 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (procesamiento byte a byte de la pregunta completa) |
| Tipos de cuantización | INT8 en pesos, estado de 16 bits, tabla sigmoide de 64 entradas; quantization-aware training |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mgru` (ABI v1 con CRC-16), 9.308 bytes |

## Arquitectura y entrenamiento

El modelo es un minGRU (Minimum GRU) de dos capas con anchura oculta 44 y embedding de 16 dimensiones. La entrada se procesa a nivel de byte mediante un alfabeto de 64 símbolos en minúsculas. En lugar de generar texto, el modelo produce un identificador de respuesta (`cid`) entre las 43 respuestas almacenadas en el firmware. Durante la lectura mantiene el máximo acumulado de cada valor de la segunda capa (44 bytes sin parámetros), lo que evita que palabras tardías borren información de palabras tempranas. El estado de ejecución ocupa 336 bytes de RAM en un MCU de 32 bits (176 B de estado, 44 B de máximo acumulado, 88 B de scratch, 28 B de estructura de runtime).

El entrenamiento parte de pesos aleatorios y se ejecuta en dos hilos de un PC en 291,9 segundos. Los datos son 34.207 turnos de pregunta y respuesta extraídos de 16.384 conversaciones generadas sobre la placa (836 formulaciones distintas), mezclados al 50 % con 868 formulaciones nuevas verificadas contra los conjuntos de test. Se emplea AdamW con weight decay 0,05, batch 64 y semilla 1. La etapa 1 realiza 2.500 pasos en coma flotante con learning rate 0,002 y schedule coseno; la etapa 2 ejecuta 500 pasos de quantization-aware training que redondean cada peso a 8 bits, la sigmoide a su tabla y el estado a su rejilla de 16 bits con gradientes de paso directo.

## Capacidades

- Clasificación de intenciones en inglés a nivel de bytes sobre un conjunto cerrado de 43 respuestas: 28 datos del chip, 4 lecturas de sensores, 5 acciones y 6 respuestas conversacionales.
- Respuestas deterministas: la misma pregunta produce siempre la misma salida, con toda la superficie de salida auditable antes del despliegue.
- Integración de valores en vivo: las respuestas de lectura de sensores incluyen valores que el firmware rellena.
- Propuesta de acciones que el firmware decide y ejecuta (el modelo nunca actúa directamente sobre hardware).
- Procesamiento de entrada mediante framing `you: <pregunta>\nbot: `, minúsculas y mapeo al alfabeto de 64 símbolos, con pooling en todos los bytes excepto los 5 primeros y los 5 últimos.
- Ejecución en microcontrolador sin FPU, sin `malloc` y sin librería matemática mediante un único header en C99.
- No genera texto libre ni compone frases: el firmware contiene las respuestas.

## Casos de uso

- Asistente integrado en firmware de una placa MSPM0C1104: el modelo responde consultas sobre memoria, pines y periféricos del chip usando las 28 respuestas técnicas, sin conexión ni recursos externos.
- Interfaz de lectura de sensores en tiempo real: las 4 respuestas de sensor se enlazan a valores que el firmware rellena, permitiendo consultar el estado de la placa mediante preguntas en inglés.
- Propuesta y validación de acciones: las 5 respuestas de acción sirven como sugerencia al firmware, que decide si ejecuta el cambio, manteniendo el control de seguridad en la capa de software.
- Diálogo básico de estado en un dispositivo: las 6 respuestas conversacionales permiten confirmar preguntas o mantener una interacción breve con un humano.
- Evaluación y benchmarking de TinyML en microcontroladores: el modelo sirve como referencia reproducible con métricas medidas en el propio chip (391 preguntas test, 254,47 ms de media).
- Investigación educativa en quantization-aware training: el proyecto incluye el flujo completo de entrenamiento en `training/demos/pico-intent-9k/` y la guía módulo 03 con na8ve Studio.
- Validación de pipelines de despliegue embebido: el runtime en C99 sin dependencias facilita pruebas de integración y verificación de CRC frente al modelo descargado.

## Benchmarks y rendimiento

Evaluación en el chip MSPM0C1104 (391 preguntas test, todas con respuestas idénticas bit a bit a la referencia en PC):

| Conjunto | Preguntas | Aciertos |
|---|---:|---:|
| Formulaciones de entrenamiento | 137 | 137 (100,0 %) |
| Formulaciones nuevas de las mismas preguntas | 125 | 64 (51,2 %) |
| Conjunto ciego escrito tras el entrenamiento | 129 | 62 (48,1 %) |
| Conjunto ciego con formulación similar al entrenamiento | 86 | 57 (66,3 %) |
| Conjunto ciego con formulación muy distinta | 43 | 5 (11,6 %) |
| Preguntas que nombran un sensor entre varios | 37 | 32, ninguno respondió con el sensor equivocado |

Rendimiento medido en la placa a 24 MHz:

| Métrica | Valor |
|---|---:|
| Pregunta y respuesta completas (media de 391) | 254,47 ms |
| RAM estática / pila máxima / RAM libre | 368 B / 112 B / 544 B |
| Flash libre con código y tablas de respuestas | 1.998 de 16.384 B |

La cifra de 254,47 ms emplea un kernel de multiplicación más rápido (tabla de cuartos de cuadrado, 1,64 veces más rápido que la instrucción de multiplicación del chip) no incluido en el runtime abierto. El runtime abierto produce las mismas respuestas con mayor latencia.

## Requisitos de hardware

- MCU objetivo: TI MSPM0C1104 (Arm Cortex-M0+, 24 MHz, 16 KB de flash, 1 KB de RAM, sin FPU); requiere 336 bytes de RAM en tiempo de ejecución y deja 544 B libres.
- Uso en host: se ejecuta con el runtime C99 abierto (sin `malloc` ni librería matemática) mediante `examples/host_quickstart`.
- VRAM en GPU: no disponible (no es un modelo para GPU).
- Capacidad de ejecución en microcontrolador: verificada en la placa, con 1.998 de 16.384 bytes libres en flash tras código y tablas.
- Opciones de despliegue: runtime C99 de picoGRU (Linux/macOS/Windows vía `make`) y firmware `examples/mspm0c1104/` para la LaunchPad; no es compatible con `transformers`, vLLM, llama.cpp ni Ollama.
- Latencia: 254,47 ms de media por pregunta y respuesta completa en el MSPM0C1104 a 24 MHz (kernel no incluido en el runtime abierto).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Tarea | Licencia |
|---|---:|---|---|---|
| pico-intent-9k (na8ve) | 8.415 | minGRU, 2 capas | Clasificación de intenciones en 43 clases | Apache-2.0 |
| pico-byte-gen-6k (na8ve) | no disponible | byte-level generativa | Generación de texto puro | no disponible |
| Modelos de clasificación de intenciones de propósito general | millones a cientos de millones | Transformer | Clasificación de texto en dominios abiertos | variable |

No se han publicado resultados de benchmarks comparativos con otros modelos de la misma categoría en la información disponible. La comparativa con pico-byte-gen-6k es cualitativa: ese modelo es generativo, mientras que pico-intent-9k es un clasificador determinista con salidas fijas en firmware.

## Limitaciones y advertencias

- Conoce una única placa: sus 43 respuestas describen la TI LP-MSPM0C1104 LaunchPad; ante preguntas sobre otros dispositivos seguirá seleccionando una de esas 43 respuestas.
- Rendimiento limitado en generalización: 51,2 % en nuevas formulaciones de las mismas preguntas y 11,6 % en formulaciones muy distintas de los datos de entrenamiento.
- Es un clasificador sobre respuestas conocidas leído como un modelo de lenguaje; no compone frases ni genera texto nuevo.
- No controla hardware: en el firmware del autor el modelo propone una acción y el firmware decide; la imagen de pruebas de la placa no escribe ningún pin tras el arranque.
- Todas las métricas proceden de una única ejecución de entrenamiento y de conjuntos de test escritos por el propio autor.
- El modelo solo soporta inglés y exige el framing exacto (`you: <pregunta>\nbot: `), minúsculas y el alfabeto de 64 símbolos; un preprocesado incorrecto degrada la salida.
- Los modelos entrenados en el nivel gratuito de na8ve Studio están restringidos a uso personal y de investigación no comercial según `LICENSE-SDK.txt`; este modelo concreto se publica bajo Apache-2.0, pero conviene verificar la licencia antes de reutilizar el flujo de entrenamiento.
- Verificar el SHA-256 del archivo `.mgru` descargado antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/na8ve/pico-intent-9k
- Repositorio picoGRU (etiqueta v1.0.4): https://github.com/na8ve/picoGRU/tree/v1.0.4
- Artículo de investigación: https://na8ve.ai/research/picogru-the-worlds-smallest-generative-language-model
- Modelo relacionado pico-byte-gen-6k: https://huggingface.co/na8ve/pico-byte-gen-6k
