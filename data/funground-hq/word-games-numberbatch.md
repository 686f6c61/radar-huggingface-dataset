# funground-hq/word-games-numberbatch

## Resumen

`funground-hq/word-games-numberbatch` no es un modelo de lenguaje, sino un paquete de datos de vectores de palabras (word embeddings) empaquetados en formato binario para su uso directo en videojuegos de palabras. Lo publica el proyecto funground-hq y contiene cuatro ficheros: la lista de 2.039 palabras de juego, sus vectores de 300 dimensiones cuantizados a 8 bits, una lista de 20.000 palabras adicionales que el jugador puede teclear como pista y sus vectores correspondientes. La cercania semantica entre dos palabras se calcula como el producto escalar de sus vectores, de modo que no se ejecuta ningun modelo durante la partida.

Los vectores derivan de ConceptNet Numberbatch 19.08 (ingles), reescalados para que su mayor valor absoluto sea 127 y redondeados a enteros de -127 a 127, un byte por dimension. Segun la model card, la cercania que miden los juegos cambia como maximo 0,003 respecto a los vectores originales en coma flotante. El paquete esta pensado para los cuatro juegos de la galeria de funground (One clue, Odd one out, Meaning dials y Meaning steps) y no ofrece inferencia, generacion ni ninguna capacidad propia de un transformer.

Es relevante ahora como ejemplo de empaquetado ligero y determinista de embeddings para produccion: ficheros de menos de 7 MB en total, sin GPU, sin framework de inferencia y con licencia CC BY-SA 4.0 heredada de Numberbatch. No debe confundirse con un modelo generativo ni evaluarse con benchmarks de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (conjunto de word embeddings estaticos; no es una red neuronal ejecutable) |
| Parametros totales | no disponible (no es un modelo parametrizado; 2.039 vectores de 300 bytes + 20.000 vectores de 300 bytes) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | int8 (enteros de -127 a 127, un byte por dimension) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | binario propietario (`.bin` con bytes con signo, sin cabecera) + listas `.txt` |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal en este repositorio. El contenido son vectores estaticos de palabras extraidos de ConceptNet Numberbatch 19.08 (ingles), un conjunto de embeddings construido por Luminoso Technologies a partir de ConceptNet y otros recursos de conocimiento y corpus. funground-hq no entrena ningun modelo: toma los vectores de Numberbatch, los reescala para que el mayor valor absoluto sea 127 y redondea cada componente a un entero de -127 a 127. El resultado se serializa en orden de aparicion de las palabras en `words.txt` y `clue_words.txt`, sin cabecera ni metadatos dentro del `.bin`.

La innovacion tecnica es el empaquetado: cuantizacion a 8 bits con un error maximo declarado de 0,003 en la similitud por producto escalar, ficheros de 611.700 bytes (juego) y 6.000.000 bytes (pistas), y ausencia total de dependencias de inferencia en tiempo de ejecucion. La seleccion de palabras de juego la hizo funground a partir de temas cotidianos; las palabras de pista son las palabras en minusculas mas frecuentes de la lista `en_50k` de FrequencyWords que tambien aparecen en Numberbatch y que no son palabras de juego. No consta RLHF, DPO ni ajuste fino alguno.

## Capacidades

- Similitud semantica entre palabras mediante producto escalar de vectores de 300 dimensiones.
- Soporte de dos vocabularios: 2.039 palabras de juego y 20.000 palabras adicionales tecleables como pista en el juego One clue.
- Funcionamiento sin modelo en tiempo de ejecucion: el juego solo lee bytes y calcula productos escalares.
- Determinismo total: mismos ficheros, mismos resultados, sin muestreo ni temperatura.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- Multilingue: no, unicamente ingles.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Juegos de asociacion de palabras: calcular la cercania entre la pista tecleada por el jugador y la palabra secreta como producto escalar de sus vectores, con latencia practicamente nula y sin GPU.
- Juego "Odd one out": agrupar palabras por similitud vectorial para identificar la que menos encaja en un conjunto, usando los 2.039 vectores de juego precargados en memoria.
- Juego "Meaning dials": ordenar o graduar palabras segun su distancia semantica a una palabra de referencia, aprovechando la escala fija int8 y el error acotado de 0,003.
- Juego "Meaning steps": construir cadenas de palabras donde cada paso sea semanticamente proximo al anterior, validando cada salto con el producto escalar.
- Validacion de pistas en "One clue": comprobar que la palabra tecleada por el jugador existe en `clue_words.txt` y obtener su vector de `clue_vectors_numberbatch.bin` en una busqueda por indice, sin coste de red.
- Aplicaciones educativas de vocabulario: ejercicios de sinonimia y campos semanticos en ingles para estudiantes, con un paquete de menos de 7 MB que cabe en cualquier dispositivo.
- Prototipado rapido de funciones de similitud en entornos sin acceso a frameworks de ML: util como referencia de bajo coste antes de migrar a embeddings contextuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara una cota de error: la cercania medida por los juegos cambia como maximo 0,003 respecto a los vectores originales de Numberbatch en coma flotante tras la cuantizacion a 8 bits.

## Requisitos de hardware

- VRAM: 0 GB; no requiere GPU en ningun escenario.
- GPU recomendadas: ninguna; el calculo es un producto escalar de 300 componentes por par de palabras.
- Cabe en cualquier GPU consumer y en cualquier CPU, microcontrolador o navegador con soporte de arrays de bytes.
- Memoria RAM estimada: aproximadamente 7 MB para cargar los cuatro ficheros completos; menos de 1 MB si solo se cargan los de juego.
- Opciones de despliegue: lectura directa de los `.bin` desde el codigo del juego (Python, JavaScript, Rust, etc.); no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma medida; por construccion, el producto escalar de 300 enteros es una operacion de decenas de nanosegundos en CPU moderna.

## Comparativa con modelos similares

| Paquete | Tipo | Vocabulario | Dimension | Cuantizacion | Licencia |
|---|---|---|---|---|---|
| funground-hq/word-games-numberbatch | Vectores estaticos empaquetados | 2.039 + 20.000 | 300 | int8 | CC BY-SA 4.0 |
| ConceptNet Numberbatch 19.08 (original) | Vectores estaticos | Cientos de miles | 300 | float | CC BY-SA 4.0 |
| GloVe 6B | Vectores estaticos | 400.000 | 50/100/200/300 | float | Dominio publico |
| fastText (vecinos en ingles) | Vectores estaticos con subpalabras | 2 millones | 300 | float | MIT (codigo) / CC BY-SA (vectores) |

No se dispone de datos de rendimiento comparativo publicados para este paquete. La comparativa se limita a naturaleza, tamano y licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde a prompts. Cualquier evaluacion como LLM carece de sentido.
- Solo ingles; no cubre castellano ni otros idiomas.
- Vocabulario cerrado: fuera de las 2.039 palabras de juego y las 20.000 de pista, no hay vector disponible.
- Los vectores de Numberbatch heredan sesgos de los corpus y recursos de conocimiento de los que se construyeron; pueden reflejar asociaciones estereotipadas.
- La cuantizacion a 8 bits introduce un error acotado de hasta 0,003 en la similitud, aceptable para juegos pero no para aplicaciones que requieran alta precision.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede condicionar su integracion en productos propietarios.
- Los `.bin` no tienen cabecera ni metadatos: el consumidor debe conocer el orden de las palabras y el tamano de 300 bytes por vector, o los resultados seran incorrectos.
- La fecha de creacion indicada (2026-12-12) es futura respecto a la redaccion habitual de fichas; conviene verificar la integridad con los SHA-256 publicados antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/funground-hq/word-games-numberbatch
- Repositorio de funground: https://github.com/funground-hq/funground
- ConceptNet Numberbatch 19.08: https://github.com/commonsense/conceptnet-numberbatch
- FrequencyWords de Hermit Dave: https://github.com/hermitdave/FrequencyWords
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
