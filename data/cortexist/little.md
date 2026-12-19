# cortexist/little

## Resumen

Little v0.14 es un modelo de lenguaje de tipo transformer decoder-only, entrenado a nivel de carácter (un carácter por token), desarrollado por el usuario cortexist. Con 16.186.368 pesos, 9 capas, anchura 384 y 6 cabezas de atención, está diseñado específicamente para ejecutarse en hardware retro: un Pentium MMX a 233 MHz con Linux 2.4 y gcc 3.4.6, consumiendo aproximadamente 11 MB de RAM y generando entre 8,5 y 13,6 letras por segundo.

Su relevancia radica en demostrar que un modelo de lenguaje funcional puede caber y ejecutarse en un PC de 1998, con cuantización de 4 bits en los pesos y un formato de fichero de solo 8.372.720 bytes mapeado en memoria. Está orientado a preguntas sencillas sobre hechos cotidianos, ciudades, comandos de Linux de su época, vi/vim, el programa "Hello, World!" en C y cuentos infantiles cortos. No es un modelo de propósito general: es una demostración técnica y un punto de partida para entrenar modelos diminutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, nivel de carácter (1 carácter por token) |
| Parametros totales | 16.186.368 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 caracteres |
| Tipos de cuantizacion | 4 bits en tablas de capas (una escala float por fila); tablas de letras y posiciones a 8 bits |
| Idiomas soportados | Inglés (en); alfabeto de 149 signos con soporte parcial de otros alfabetos |
| Licencia | MIT (código, hechos escritos a mano y pesos) |
| Formato de pesos | little.bin (8.372.720 bytes, mapeado en memoria); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

Little es un transformer decoder-only con 9 capas, anchura 384, 6 cabezas de atención, una capa feed-forward ReLU de 1.536 unidades, normalización RMS, posiciones aprendidas y la tabla de letras compartida con la salida. El vocabulario consta de 149 signos: ASCII imprimible, 41 letras y signos acentuados presentes tanto en code page 437 como en Latin-1 (é, ü, ñ, ß, °, ½, etc.), un signo para cada uno de diez alfabetos adicionales (chino, kana, hangul, cirílico, griego, árabe, hebreo, tailandés, devanagari, etc.) y un salto de línea dentro de una respuesta para código.

El entrenamiento se realizó con quantización-aware training, generando los datos al vuelo mediante `training/mix.py`. La composición del dataset es aproximadamente 68% hechos escritos a mano (unas 3.700 entradas en `training/facts/`) y tablas de Wikidata y Natural Earth, y el resto proviene de unos 1.300 libros infantiles y juveniles de Project Gutenberg, además de conversaciones cotidianas (HuggingFaceTB/everyday-conversations-llama3.1-2k) y TinyStories (roneneldan/TinyStories). No se especifica el número total de tokens de entrenamiento ni si hubo RLHF o DPO. El modelo fue entrenado por Opus 5.5 sobre código escrito por Fable 5.2 y Opus 5.5, y está inspirado en TINY 2.1, una red de preguntas y respuestas para DOS.

## Capacidades

- Generación de texto a nivel de carácter en inglés, con salida letra a letra.
- Respuesta a preguntas sencillas sobre hechos cotidianos, personajes famosos, lugares, fecha y hora (mediante slots rellenados por el programa: `{time}`, `{date}`, `{day}`, `{age}`, `{yourname}`).
- Conocimiento de aproximadamente 2.000 ciudades y pueblos, comandos de Linux de su época, vi y vim, y el programa "Hello, World!" en C.
- Generación de cuentos infantiles cortos (350-400 letras, ~40 segundos en Pentium MMX).
- Saludos y conversación trivial.
- Control de creatividad mediante temperatura (0 a 9, por defecto 5), que actúa sobre las letras cuya probabilidad es al menos el 15% de la mejor.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Multilingüismo muy limitado: el alfabeto incluye signos de otros alfabetos, pero el modelo está entrenado únicamente en inglés.

## Casos de uso

- Demostración educativa de modelos de lenguaje en hardware retro: ejecutar Little en un Pentium MMX a 233 MHz con Linux 2.4 permite ilustrar conceptos de inferencia, cuantización y arquitectura transformer en un entorno de recursos extremadamente limitados.
- Punto de partida para entrenar modelos diminutos propios: el repositorio incluye `training/` con el código de entrenamiento y `training/mix.py` para generar datos, lo que permite reproducir y modificar el pipeline.
- Asistente de consulta de hechos cotidianos en entornos sin recursos: responde preguntas sobre ciudades, personajes, fechas y horas usando slots rellenados por el reloj del sistema, adecuado para terminales o sistemas embebidos.
- Referencia rápida de comandos de Linux y vi/vim: el modelo indica qué teclear para salir de vim o qué comandos de la época usar, sin ejecutar nada, lo que lo hace seguro en entornos de solo consulta.
- Generación de cuentos infantiles cortos: produce historias de 350-400 letras en menos de un minuto, útil para demos de generación de texto en tiempo real en hardware antiguo.
- Ejemplo de programa "Hello, World!" en C: genera el código completo con `#include <stdio.h>` y `printf`, útil como ejemplo didáctico de generación de código en un modelo de 16 millones de pesos.
- Chat de consola con control de creatividad: el programa `./little` ofrece una pantalla de chat donde Enter envía y Esc detiene la respuesta, con modo batch (`./little -b`) para una respuesta por línea en texto plano.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| BLiMP (nyu-mll/blimp) | accuracy (media de 67 fenómenos) | 63,0 | No |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 11 MB de RAM en el programa C; el fichero de pesos `little.bin` ocupa 8.372.720 bytes y se mapea en memoria, no se copia.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. En 32-bit x86 usa MMX cuando la CPU lo soporta; en otras CPUs ejecuta C plano con las mismas respuestas.
- Cabe en cualquier consumer GPU y en cualquier PC con compilador de C y libc; el objetivo declarado es un Pentium MMX a 233 MHz con Intel 430TX, Linux 2.4.33 y gcc 3.4.6.
- Opciones de despliegue: programa C propio (`./little`, `./little 0`, `./little -b < questions`); no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput en Pentium MMX 233 MHz: escritura de letras 0 a 24 a 13,6 letras/s; escritura de letras 480 a 504 a 8,5 letras/s; lectura de letras 0 a 64 a 18,3 letras/s; lectura de letras 400 a 464 a 10,6 letras/s. Un cuento de 350 a 400 letras tarda unos 40 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Little v0.14 | 16,2 M | 512 caracteres | BLiMP 63,0 (media de 67 fenómenos) | MIT | Hugging Face + GitHub |
| TINY 2.1 | No disponible | No disponible | No disponible | No disponible | GitHub (WollyMonjac/Tiny-2.1) |
| TinyStories (modelos de referencia) | No disponible | No disponible | No disponible | No disponible | Hugging Face (roneneldan/TinyStories) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; TINY 2.1 es la inspiración declarada y TinyStories es la fuente de datos, pero no se han publicado métricas comparables en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento con hechos escritos a mano y datos de Wikidata/Natural Earth puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: el autor advierte explícitamente de que Little "inventa cosas con confianza", no sabe nada posterior a sus datos de entrenamiento y lo admite menos de lo que debería.
- Limitaciones de contexto e idioma: contexto de solo 512 caracteres (suficiente para las últimas tres preguntas y respuestas); entrenado únicamente en inglés, con soporte limitado de otros alfabetos a nivel de signos.
- Restricciones de licencia: MIT para código, hechos escritos a mano y pesos; las licencias de los datos de entrenamiento se detallan en `DATA_LICENSES.md` del repositorio.
- Caveats para producción: fuera de alcance cualquier uso donde una respuesta incorrecta importe; no ejecuta comandos, no navega y no recuerda nada entre sesiones. No hay soporte de tool calling, agentes ni razonamiento multi-paso. El despliegue requiere compilar el programa C con el código fuente correspondiente a la versión de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/cortexist/little
- GitHub: https://github.com/cortexist/little
- Licencias de datos: https://github.com/cortexist/little/blob/v0.14/DATA_LICENSES.md
- Formato de pesos: https://github.com/cortexist/little/blob/v0.14/training/weights.py
- TINY 2.1 (inspiración): https://github.com/WollyMonjac/Tiny-2.1
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset everyday-conversations-llama3.1-2k: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
- Benchmark BLiMP: https://huggingface.co/datasets/nyu-mll/blimp
- Wikidata: https://www.wikidata.org
- Natural Earth: https://www.naturalearthdata.com
- Paper arXiv: https://arxiv.org/abs/2305.07759
