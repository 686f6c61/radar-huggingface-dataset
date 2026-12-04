# jmclean/esp32-bard-lite

## Resumen

ESP32 Bard Lite es un transformer decoder-only de 2,9 millones de parametros (1,1 millones en su nucleo) entrenado desde cero por Justin McLean sobre las obras completas de William Shakespeare. Su proposito no es competir en calidad linguistica, sino demostrar que un modelo generativo funcional puede ejecutarse integramente en un microcontrolador ESP32-S3 (concretamente una placa M5Stack CoreS3 con 8 MB de PSRAM), sin conexion a la nube y con pesos cuantizados a 4 bits que ocupan 1,5 MB.

El modelo escribe escenas teatrales inventadas con el formato caracteristico del teatro isabelino: nombre del personaje seguido de dos puntos, dialogos, linea en blanco y siguiente interlocutor. Alcanza aproximadamente 7,5 tokens por segundo en el dispositivo y genera escenas de hasta 256 tokens. La placa CoreS3 actua ademas como teclado USB, de modo que va tecleando la escena en un ordenador a medida que la produce.

Es relevante como prueba de concepto de inferencia en el borde (edge inference) extrema: un modelo entrenado con 1,5 millones de tokens, cuantizacion consciente del entrenamiento (QAT) en los ultimos 300 pasos y un tokenizador BPE a nivel de byte de 2.048 tokens, todo empaquetado en 1,5 MB de flash. No es una herramienta de produccion, sino una demostracion educativa y de investigacion sobre los limites del despliegue en microcontroladores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con embeddings por capa |
| Parametros totales | 2,9 millones (1,1 millones en el nucleo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | 4 bits (pesos del dispositivo); safetensors en precision completa para fine-tuning |
| Idiomas soportados | Ingles (ingles moderno temprano, circa 1600) |
| Licencia | MIT |
| Formato de pesos | `model.bin` (4 bits, 1,5 MB), `bard-lite.safetensors` (precision completa, 11 MB), `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo consta de 6 capas transformer con anchura 96, 4 cabezas de atencion, feed-forward SwiGLU, posiciones RoPE y embeddings por capa de anchura 128. La cabeza de salida esta atada al embedding de tokens y el vocabulario es de 2.048 tokens aprendidos con un tokenizador BPE a nivel de byte sobre las propias obras. El objetivo de entrenamiento es entropia cruzada de prediccion del siguiente token.

Los datos provienen de las obras completas de Shakespeare de Project Gutenberg (ebook 100, dominio publico). El pipeline de conversion conserva 29.711 parlamentos de 928 personajes (4,4 MB), descartando portadas, listas de reparto, acotaciones, sonetos y poemas, y normalizando comillas tipograficas, guiones y letras acentuadas a ASCII. El corpus se fragmenta en piezas de varios parlamentos completos (hasta unos 600 caracteres) terminadas en el token de fin de texto, totalizando 1,5 millones de tokens; el ultimo 5 % (The Winter's Tale y parte de The Two Noble Kinsmen) se reserva para validacion.

El entrenamiento parte de pesos aleatorios durante 1.600 pasos (lote de 16 x 256 tokens, unas 4 pasadas sobre los datos) con AdamW, tasa de aprendizaje 1e-3, 100 pasos de calentamiento y decaimiento coseno, en una Apple M3 con PyTorch sobre MPS (unos 4 minutos). Una ejecucion exploratoria de 5.000 pasos mostro que la perdida de validacion era minima hacia el paso 1.500 y luego repuntaba por memorizacion, de ahi el corte en 1.600. Los ultimos 300 pasos aplican cuantizacion consciente del entrenamiento: el forward y el backward usan los pesos redondeados a 4 bits tal como los tendra el dispositivo, mientras las actualizaciones se aplican a los pesos en precision completa.

## Capacidades

- Generacion de texto autoregresiva en formato de escena teatral shakesperiana (interlocutor, dialogos, separacion entre parlamentos).
- Escritura de escenas de hasta 256 tokens partiendo del token de fin de texto.
- Salida como teclado USB HID en la placa M5Stack CoreS3, tecleando el texto en un ordenador anfitrion.
- Inferencia completamente local en el microcontrolador, sin red ni servicios externos.
- Soporte de fine-tuning a partir de los pesos en precision completa (`bard-lite.safetensors`) mediante el script `training/weights.py` del repositorio.
- No dispone de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue practicamente nula: solo ingles moderno temprano.

## Casos de uso

- Demostracion educativa de inferencia en el borde: permite mostrar en clase o en una charla como un transformer completo cabe en 1,5 MB de flash y se ejecuta en un ESP32-S3, ilustrando cuantizacion, tokenizacion y decodificacion autoregresiva en hardware minimo.
- Arte generativo e instalaciones: la placa puede exhibirse como objeto autonomo que va tecleando escenas inventadas en una pantalla o documento, sin dependencia de red, lo que simplifica el montaje en museos y exposiciones.
- Prototipado de interfaces HID: sirve como base para experimentar con dispositivos que se presentan como teclado USB y generan contenido en tiempo real, un patron reutilizable en juguetes conectados y perifericos creativos.
- Docencia sobre entrenamiento desde cero: el repositorio incluye el pipeline completo de conversion de datos, entrenamiento y exportacion, lo que permite reproducir el ciclo entero en un portatil en minutos y estudiar el efecto de la QAT y del sobreajuste.
- Pruebas de cuantizacion en hardware restringido: util para medir empiricamente el impacto de los pesos a 4 bits en la perplejidad y la tasa de palabras fuera de vocabulario sobre un modelo diminuto y controlado.
- Generacion de texto de ambiente sin conectividad: en entornos aislados o con requisitos de privacidad estrictos, el dispositivo produce texto localmente sin enviar datos a ningun servidor.
- Base para fine-tuning creativo: al disponer de pesos en precision completa y de un corpus pequeno y bien delimitado, es un banco de pruebas asequible para experimentar con estilos literarios concretos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perdida en validacion (held-out) | 3,99 |
| Perplejidad en validacion | 54 |
| Palabras fuera de las obras completas | 3,6 % (12 escenas, 1.523 palabras) |
| Copia literal | 0 de 1.516 secuencias de 8 palabras presentes en las obras |
| Velocidad en dispositivo | ~7,5 tokens/s en ESP32-S3 |
| Tamano en dispositivo | 1,5 MB a 4 bits |
| Tiempo de entrenamiento | ~4 minutos en Apple M3 |

Como referencia interna del autor, una primera version entrenada con tiny Shakespeare (una cuarta parte del texto) presentaba un 10 % de palabras fuera de las obras, frente al 3,6 % de esta version. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en dispositivo: ESP32-S3 con 8 MB de PSRAM (placa M5Stack CoreS3), 1,5 MB de flash para los pesos a 4 bits, flasheados en la direccion 0xC00000.
- No requiere GPU para inferencia; el modelo no esta pensado para ejecutarse en PC como servicio de generacion.
- Para fine-tuning: los pesos en precision completa (11 MB) caben en cualquier GPU consumer o incluso en CPU; el entrenamiento original se completo en una Apple M3 con PyTorch y MPS en unos 4 minutos.
- Despliegue en dispositivo mediante PlatformIO: `pio run -t upload_model` y despues `pio run -t upload` desde la carpeta `firmware/` del repositorio, con la placa en modo descarga.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el runtime es el especifico del proyecto `slvDev/esp32-ai`.
- Rendimiento estimado: unos 7,5 tokens por segundo en el ESP32-S3, suficiente para escenas de hasta 256 tokens en aproximadamente 34 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entorno de ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESP32 Bard Lite | 2,9 M | 256 tokens | ESP32-S3 (microcontrolador) | MIT | Hugging Face y GitHub |
| TinyStories-style modelos de juguete | 1-10 M | 128-512 tokens | CPU / GPU | variable | variable |
| GPT-2 small | 124 M | 1.024 tokens | CPU / GPU | MIT | Hugging Face |
| Modelos LLM de borde (p. ej. variantes de menos de 1.000 M) | cientos de millones | 2.048-8.192 tokens | movil, SBC, GPU consumer | variable | Hugging Face |

La comparacion directa con modelos de mayor tamano no es significativa en calidad linguistica: ESP32 Bard Lite se distingue por su huella (1,5 MB), su consumo y su capacidad de ejecutarse sin sistema operativo generalista. Frente a GPT-2 small es dos ordenes de magnitud menor y no compite en coherencia; frente a otros modelos de borde, su ventaja es el despliegue en un microcontrolador de bajo coste con un runtime especifico. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Las escenas pierden sentido rapidamente: las lineas suenan plausibles, pero el significado se desvia en una o dos frases.
- Alrededor de una palabra de cada 30 (3,6 %) no existe en las obras de Shakespeare y los nombres propios se mezclan entre si.
- Personajes de distintas obras aparecen juntos en la misma escena, lo que produce incoherencias narrativas.
- El modelo refleja el lenguaje y las actitudes de las obras de alrededor de 1600, incluyendo posibles contenidos sesgados o inapropiados para contextos actuales.
- No es apto para citas, apuntes de estudio ni para presentar el texto como si fuera de Shakespeare; el autor lo declara explicitamente fuera de alcance.
- Contexto muy limitado (256 tokens), lo que restringe la coherencia a nivel de escena corta.
- Solo entiende y genera ingles moderno temprano; no hay soporte multilingue.
- La licencia MIT permite uso comercial del modelo y del codigo, pero el texto generado no debe atribuirse a Shakespeare; las obras de origen son de dominio publico.
- El modelo no esta integrado en runtimes estandar (vLLM, llama.cpp, Ollama); su uso en produccion requeriria adaptar el codigo de inferencia del proyecto.
- No dispone de mecanismos de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para tareas de automatizacion complejas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmclean/esp32-bard-lite
- Repositorio del autor: https://github.com/justinmclean/esp32-bard-lite
- Codigo de inferencia (esp32-ai): https://github.com/slvDev/esp32-ai
- Obras completas de Shakespeare en Project Gutenberg: https://www.gutenberg.org/ebooks/100
