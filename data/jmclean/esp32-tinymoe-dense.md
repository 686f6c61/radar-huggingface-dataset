# jmclean/esp32-tinymoe-dense

## Resumen

ESP32 TinyMoE Dense es una familia de dos modelos de lenguaje densos, derivados por destilación del modelo mixto de expertos TinyMoE-100m-2x8-retrained de FlameF0X. El objetivo es permitir la generación de texto en inglés directamente sobre un microcontrolador ESP32-S3 (concretamente una placa M5Stack CoreS3), un entorno con unos pocos megabytes de flash y PSRAM. Para lograrlo, el autor sustituye cada capa MoE de 8 expertos y router por un único bloque feed-forward denso, eliminando así la necesidad de leer la mayoría de los pesos desde la tarjeta SD en cada token.

Se publican dos variantes. La primera, `two-experts`, concatena los dos expertos más usados de cada capa de TinyMoE en un bloque de 1.536 unidades ocultas y conserva 46,7 millones de parámetros. La segunda, `one-expert`, utiliza solo el experto más usado, con 768 unidades y 37,9 millones de parámetros. Ambas mantienen la arquitectura decoder-only de TinyMoE (10 capas) en formato Mixtral con `num_local_experts` igual a 1, de modo que son compatibles con `transformers`.

La relevancia del proyecto es fundamentalmente demostrativa y de investigación: muestra hasta dónde se puede comprimir y destilar un modelo de lenguaje para que quepa y funcione en un microcontrolador, con velocidades de 0,61 a 0,87 segundos por token en la placa. No está pensado para aplicaciones de producción ni para tareas que requieran conocimiento factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, en formato Mixtral con un único experto por capa (`num_local_experts` = 1); 10 capas |
| Parametros totales | 46,7M (`two-experts`) / 37,9M (`one-expert`) |
| Parametros activos | No aplica (modelos densos; el MoE original activaba 2 de 8 expertos por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos de feed-forward a 3 bits, resto a 4 bits y caché de atención a 8 bits en los ficheros de placa; pesos completos en safetensors para uso en ordenador |
| Idiomas soportados | Inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos completos), `core.bin` y `embed.bin`/`experts.bin` (ficheros redondeados para la placa) |

## Arquitectura y entrenamiento

TinyMoE original tiene 10 capas, cada una con 8 expertos de 768 unidades ocultas y un router que selecciona 2 expertos por token. En estas versiones densas cada capa contiene un único bloque feed-forward que se ejecuta para todos los tokens, sin router. En `two-experts` el bloque es la concatenación de los dos expertos más utilizados de cada capa (1.536 de ancho), de modo que cada token realiza la misma aritmética que en TinyMoE; en `one-expert` se usa solo el experto más usado (768 de ancho), con la mitad del trabajo feed-forward. Cada bloque se inicializa con los propios expertos de TinyMoE, escalados por su peso medio de enrutamiento.

El entrenamiento consistió en destilación desde TinyMoE durante 10.000 pasos: el modelo denso aprende a igualar las predicciones del TinyMoE en precisión completa para cada token siguiente, sobre texto generado por el propio TinyMoE. El entrenamiento se ejecutó atravesando el redondeo de la placa (3 bits en feed-forward, 4 bits en el resto, caché de atención a 8 bits), por lo que los pesos resultantes son los que funcionan tras el redondeo. Atención, normas, embedding y cabeza de salida parten de una copia de TinyMoE ajustada para ese mismo redondeo. La cabeza de salida de los ficheros de placa incorpora una primera pasada de rango 64 que selecciona 512 tokens para que la cabeza completa los puntúe, abaratando el coste.

## Capacidades

- Generación de texto corto en inglés, especialmente relatos breves, que es la tarea en la que mejor rinden modelos de este tamaño.
- Modelado de lenguaje autorregresivo con muestreo top-40 y temperatura 0,7, la configuración que usa la placa.
- Ejecución íntegra en un microcontrolador ESP32-S3 (M5Stack CoreS3 o CoreS3 SE), con los bloques feed-forward cargados en PSRAM y el resto en flash.
- Compatibilidad con `transformers` en ordenador mediante los pesos safetensors en precisión completa.
- Carga de ambos modelos simultáneamente en la misma tarjeta SD, cada uno en su carpeta (`/tinymoe-densew1` o `/tinymoe-dense10`).
- Entrada de prompt por pantalla táctil o por puerto serie a 115200 baudios.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Demostración educativa de IA en el borde: el modelo permite mostrar en una placa de bajo coste cómo un transformer completo genera texto, con 0,61 a 0,87 segundos por token, útil en aulas y charlas técnicas.
- Generación de microrelatos en inglés: dado un prompt inicial como "Once upon a time, there was a little", produce continuaciones breves y coherentes, que es el dominio para el que fue destilado.
- Prototipado de interfaces conversacionales embebidas: sirve para validar la experiencia de usuario de un dispositivo con pantalla táctil y entrada serie antes de invertir en hardware con más memoria.
- Investigación en compresión y destilación: las dos variantes permiten comparar el coste (46,7M frente a 37,9M de parámetros) con la pérdida de calidad (1,232 frente a 1,248 bits por byte en TinyStories), como referencia para estudios de poda y cuantización.
- Pruebas de cuantización agresiva: los ficheros de placa con 3 y 4 bits permiten evaluar el impacto del redondeo en un modelo real desplegado, con métricas de bits por byte publicadas.
- Arte generativo y juguetes conectados: integración en dispositivos autónomos sin conexión a internet que produzcan texto corto de forma local y determinista en su comportamiento.
- Validación de pipelines de despliegue embebido: el flujo `pio run -t upload_model` y `sd_upload.py` sirve como plantilla para llevar otros modelos pequeños a microcontroladores.

## Benchmarks y rendimiento

Los datos publicados son de calidad de modelado (bits por byte, menor es mejor) y de velocidad en la placa, medidos con el redondeo de la placa sobre unos 40 KB de TinyStories y WikiText no vistos en entrenamiento.

| Modelo | Parametros | Segundos por token en CoreS3 | TinyStories (bits/byte) | WikiText (bits/byte) |
|---|---|---|---|---|
| TinyMoE (original) | 99,8M | 2,03 a 2,09 | 1,206 | 1,663 |
| `two-experts` | 46,7M | 0,87 | 1,232 | 1,695 |
| `one-expert` | 37,9M | 0,61 | 1,248 | 1,711 |

Según la model card, `two-experts` es aproximadamente un 2 % peor que TinyMoE en predicción de texto y `one-expert` alrededor de un 3 % peor. En una comparación ciega de 384 pares de muestras evaluadas por tres modelos Claude, ninguno de los dos modelos densos produjo texto notablemente mejor que el otro. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Placa objetivo: M5Stack CoreS3 o CoreS3 SE con tarjeta microSD formateada en FAT; los bloques feed-forward se cargan en PSRAM una vez, durante el procesamiento del prompt.
- Almacenamiento: el repositorio ocupa 0,4 GB; los ficheros de placa se reparten entre flash (`core.bin`) y tarjeta SD (`embed.bin` y `experts.bin`).
- Inferencia en ordenador: los pesos safetensors en precisión completa caben holgadamente en cualquier GPU de consumo; no se especifican requisitos mínimos de VRAM.
- Despliegue en placa: firmware propio del repositorio `firmware/esp32_tinymoe`, compilado con el entorno `wide` de PlatformIO (`pio run -e wide -t upload`).
- Despliegue en ordenador: `transformers` (probado con la versión 5.27) o el cargador `research/tinymoe/mixtral.py` del repositorio, que produce las mismas puntuaciones.
- Latencia medida: 0,87 segundos por token (`two-experts`) y 0,61 segundos por token (`one-expert`) en la CoreS3; el original tarda 2,03 a 2,09 segundos por token.
- No se dispone de datos de throughput para vLLM, llama.cpp, Ollama o TGI; el proyecto está orientado al firmware específico de la placa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (TinyStories bits/byte) | Velocidad en CoreS3 | Licencia |
|---|---|---|---|---|---|
| TinyMoE-100m-2x8-retrained | 99,8M (MoE, 2 de 8 expertos) | No disponible | 1,206 | 2,03 a 2,09 s/token | MIT |
| `two-experts` (este repo) | 46,7M denso | No disponible | 1,232 | 0,87 s/token | MIT |
| `one-expert` (este repo) | 37,9M denso | No disponible | 1,248 | 0,61 s/token | MIT |

La comparación natural es con el modelo docente, TinyMoE, del que estas variantes son destilaciones densas: reducen el tamaño entre un 53 % y un 62 % y el tiempo por token entre un 57 % y un 70 %, a costa de un deterioro de calidad de aproximadamente el 2 % y el 3 %. No se dispone de información sobre otros modelos comparables de tamaño similar desplegables en microcontroladores.

## Limitaciones y advertencias

- Solo genera inglés; no hay soporte multilingüe.
- No es fiable para nada que requiera hechos: ante preguntas de historia o procedimientos, ambos modelos escriben texto fluido con datos incorrectos, según advierte la propia model card.
- Hereda los sesgos de TinyMoE, entrenado sobre smollm-corpus (cosmopedia-v2 y fineweb-edu-dedup).
- La calidad es inferior a la del modelo docente: aproximadamente un 2 % peor en `two-experts` y un 3 % peor en `one-expert` en predicción de texto.
- Los ficheros de placa requieren el firmware de este repositorio compilado con el ajuste `wide`; no son portables a otros firmwares sin adaptación.
- No se especifica la longitud de contexto soportada, lo que limita su uso en conversaciones multi-turno largas.
- El uso comercial está permitido por la licencia MIT, pero el modelo no es adecuado para producción por su escasa fiabilidad factual y su latencia en placa.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jmclean/esp32-tinymoe-dense
- Modelo base: https://huggingface.co/FlameF0X/TinyMoE-100m-2x8-retrained
- Repositorio GitHub: https://github.com/justinmclean/esp32-ai
- Artículo técnico: https://dev.to/justinmclean/making-tinymoe-smaller-and-faster-on-an-esp32-36eh
- Dataset de entrenamiento del modelo base: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
