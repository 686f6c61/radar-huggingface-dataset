# cortexist/little

## Resumen

Little v0.13 es un transformer decoder-only de caracteres (una letra por token) desarrollado por cortexist, disenado para ejecutarse en hardware de 1998: un Pentium MMX a 233 MHz con unos 11 MB de RAM. Con 16.185.984 pesos, 9 capas, anchura 384 y 6 cabezas de atencion, el modelo responde preguntas sencillas, mantiene conversaciones cortas y genera microcuentos infantiles escritos letra a letra sobre la consola de Linux. Su interes no es competir en capacidad, sino demostrar hasta donde llega un modelo de lenguaje diminuto con cuantizacion de 4 bits sobre una maquina retro.

El modelo se distribuye como un binario de pesos de 8.372.328 bytes (`little.bin`) que se mapea en memoria, junto con un programa en C que implementa la inferencia y el codigo de entrenamiento. La ventana de contexto es de 512 letras, suficiente para las ultimas tres preguntas y respuestas, y el alfabeto cubre 148 signos: ASCII imprimible, letras acentuadas compartidas entre code page 437 y Latin-1, y un signo por cada uno de diez alfabetos adicionales (chino, kana, hangul, cirilico, griego, arabe, hebreo, tailandes, devanagari, entre otros).

Es relevante como pieza de arqueologia informatica y como banco de pruebas de tecnicas de cuantizacion consciente del entrenamiento (QAT) a 4 bits en modelos muy pequenos. La licencia MIT cubre codigo, hechos escritos a mano y pesos. Su alcance es deliberadamente limitado: no ejecuta comandos, no navega y no recuerda nada entre sesiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, nivel de caracter (una letra por token) |
| Parametros totales | 16.185.984 pesos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 letras |
| Tipos de cuantizacion | 4 bits en tablas de capas con una escala float por fila; tablas de letras y posiciones a 8 bits (QAT) |
| Idiomas soportados | Ingles (en); alfabeto con signos de otros sistemas de escritura |
| Licencia | MIT (codigo, hechos escritos a mano y pesos) |
| Formato de pesos | `little.bin` (8.372.328 bytes), formato propio descrito en `training/weights.py`; no safetensors ni GGUF |

Detalles adicionales de arquitectura: 9 capas, ancho 384, 6 cabezas de atencion, capa feed-forward ReLU de 1.536 unidades, normalizacion RMS, posiciones aprendidas y tabla de letras compartida con la salida.

## Arquitectura y entrenamiento

Little es un transformer decoder-only estandar con normalizacion RMS, posiciones aprendidas y embeddings de entrada atados a la proyeccion de salida. La particularidad es la tokenizacion a nivel de caracter: cada letra o signo del alfabeto de 148 simbolos es un token, lo que elimina la necesidad de un tokenizador BPE y reduce la tabla de embeddings a algo trivial. Los pesos se almacenan en tablas de 4 bits con una escala float por fila, resultado de un entrenamiento con cuantizacion consciente (QAT); las tablas de letras y posiciones se conservan a 8 bits.

El entrenamiento se genero al vuelo mediante `training/mix.py` a partir de cuatro fuentes: aproximadamente 3.700 hechos escritos a mano (con variantes de formulacion, preguntas si/no, inversas y de lugar) mas tablas de Wikidata y Natural Earth (68% de las muestras); unos 1.300 libros infantiles y juveniles de Project Gutenberg leidos tal cual y como dialogo (9%); 8.525 historias de 150 a 400 letras de TinyStories (3%); y los dialogos de *Everyday Conversations* y *American Teens Talk!* del Departamento de Estado de EE. UU. La model card indica que el modelo fue "entrenado por Opus 5.5, sobre codigo escrito por Fable 5.2 y Opus 5.5", y que se inspira en TINY 2.1, una red de pregunta-respuesta para DOS.

En 32-bit x86 el programa usa instrucciones MMX cuando la CPU las soporta; en cualquier otra CPU ejecuta C plano con respuestas identicas. La "creatividad" (0 a 9, por defecto 5) actua como temperatura sobre las letras cuya probabilidad es al menos el 15% de la mejor; a 0 siempre se elige la letra mas probable. El programa rellena plantillas como `{time}`, `{date}`, `{day}`, `{age}` y `{yourname}` a partir del reloj del sistema y del nombre indicado por el usuario.

## Capacidades

- Generacion de texto letra a letra en ingles, con cuentos infantiles cortos y respuestas a preguntas de cultura general sencilla.
- Respuestas a hechos cotidianos, personas famosas, lugares, fecha y hora (mediante plantillas rellenadas por el programa).
- Conocimiento de comandos de Linux de la epoca (dice que teclear, no ejecuta nada).
- Saludos y conversacion trivial de pocos turnos.
- Generacion de microcuentos de 150 a 400 letras con tema y tono.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles; el alfabeto incluye signos de otros sistemas de escritura pero no hay evidencia de generacion en esos idiomas.
- Capacidades especiales: ninguna (sin vision, audio ni modo de razonamiento).

## Casos de uso

- Demostracion de modelos de lenguaje en hardware retro: ejecutar Little en un Pentium MMX a 233 MHz con Linux 2.4 y comprobar que un transformer de 16 millones de pesos cabe en 11 MB de RAM y responde en segundos.
- Material didactico de cuantizacion: usar el codigo de entrenamiento (`training/`) y el formato de pesos documentado para estudiar QAT a 4 bits en un modelo lo bastante pequeno como para inspeccionarlo entero.
- Generacion de microcuentos infantiles: producir historias de 150 a 400 letras adecuadas para ninos, con la ventaja de que el modelo cabe en cualquier maquina y no requiere GPU.
- Prueba de concepto de asistentes de consola: integrar el binario en un terminal Linux sin dependencias pesadas, usando el modo `-b` para obtener una respuesta por linea en texto plano.
- Juguete educativo de historia de la informatica: mostrar en un aula o museo como se ejecuta inferencia de un modelo de lenguaje en un PC de 1998, con velocidades medidas de 8,5 a 13,6 letras por segundo al escribir y 10,6 a 18,3 al leer.
- Base para experimentos de destilacion o ajuste fino a muy pequena escala: partir de los pesos MIT y del pipeline de datos sinteticos (`mix.py`) para entrenar variantes con otros hechos o idiomas.
- Consulta rapida de comandos de Linux de la epoca: preguntar que teclear para una tarea concreta en un sistema antiguo, sabiendo que el modelo solo informa y no ejecuta.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Benchmark | Metrica | Little v0.13 |
|---|---|---|
| BLiMP (67 fenomenos) | accuracy (media) | 63,3 |

Rendimiento medido en Pentium MMX 233 MHz (Intel 430TX, Linux 2.4.33, gcc 3.4.6):

| Tarea | Letras/s |
|---|---|
| Escritura, letras 0 a 24 | 13,6 |
| Escritura, letras 480 a 504 | 8,5 |
| Lectura, letras 0 a 64 | 18,3 |
| Lectura, letras 400 a 464 | 10,6 |

Una historia de 350 a 400 letras tarda unos 40 segundos en generarse. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM estimada para inferencia: unos 11 MB, segun la model card.
- GPU: no requiere GPU; el modelo esta pensado para CPU.
- CPU de referencia: Pentium MMX a 233 MHz con soporte MMX en 32-bit x86; cualquier otra CPU ejecuta C plano con las mismas respuestas.
- Cabe en cualquier GPU consumer y en practicamente cualquier sistema con un compilador de C y libc.
- Despliegue: binario en C compilado con `make`; no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 8,5 a 13,6 letras/s al escribir y 10,6 a 18,3 al leer en el hardware de referencia; en hardware moderno la latencia seria muy inferior, aunque no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Little v0.13 | 16,2 M | 512 letras | Transformer a nivel de caracter, 4 bits, CPU retro | MIT | Hugging Face y GitHub |
| TINY 2.1 | no disponible | no disponible | Red de pregunta-respuesta para DOS | no disponible | GitHub |
| TinyStories (modelos de referencia) | del orden de 1 a 10 M | no disponible | Transformers pequenos entrenados con TinyStories | varía | Hugging Face |

Little se inspira en TINY 2.1 y comparte con los modelos de TinyStories el enfoque de modelos diminutos para texto infantil, pero se distingue por su objetivo de ejecucion en hardware de 1998 y por la cuantizacion QAT a 4 bits. No se dispone de datos comparativos de rendimiento con esas alternativas en la informacion disponible.

## Limitaciones y advertencias

- Alucinacion alta: la model card advierte que Little "inventa cosas con confianza" y que admite no saberlo menos de lo que deberia.
- Conocimiento congelado: no sabe nada posterior a sus datos de entrenamiento.
- Contexto muy corto (512 letras), insuficiente para conversaciones largas o documentos.
- Solo ingles; el alfabeto incluye otros sistemas de escritura pero no hay evidencia de generacion correcta en esos idiomas.
- No ejecuta comandos, no navega y no recuerda nada entre sesiones.
- Fuera de alcance cualquier uso donde una respuesta incorrecta importe.
- Sesgos: los libros de Gutenberg se filtraron para excluir parrafos con insultos o dialecto caricaturizado, pero no se documentan otras evaluaciones de sesgo.
- Licencia MIT para codigo, hechos y pesos; las licencias de los datos de entrenamiento se detallan en `DATA_LICENSES.md` y deben revisarse antes de un uso comercial de los datos.
- El benchmark BLiMP (63,3) esta declarado por el autor y no verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cortexist/little
- Repositorio en GitHub: https://github.com/cortexist/little
- Licencias de datos: https://github.com/cortexist/little/blob/v0.13/DATA_LICENSES.md
- Formato de pesos: https://github.com/cortexist/little/blob/v0.13/training/weights.py
- TINY 2.1 (inspiracion): https://github.com/WollyMonjac/Tiny-2.1
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset Everyday Conversations: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
- Paper de referencia (arXiv:2305.07759): https://arxiv.org/abs/2305.07759
- Wikidata: https://www.wikidata.org
- Natural Earth: https://www.naturalearthdata.com
- BLiMP: https://github.com/nyu-mll/blimp
