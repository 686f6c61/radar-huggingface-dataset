# Gillio1/MelodyLine

## Resumen

MelodyLine es un modelo de extraccion de melodia en archivos MIDI desarrollado por Gillio1. No es una red neuronal profunda propiamente dicha, sino un clasificador basado en arboles de decision potenciados (boosted decision trees) que evalua cada nota de un archivo MIDI de forma individual y despues encadena las notas mas probables para reconstruir una linea melodica unica. El problema que resuelve es bien concreto: un MIDI indica que notas toca cada instrumento, pero no cual de ellas es la melodia o voz principal, un paso previo imprescindible para arreglos, transcripcion, busqueda por tarareo o entrenamiento de sistemas musicales.

Su relevancia radica en que funciona en un ordenador comun con solo dos dependencias (`numpy` y `mido`), a diferencia de modelos neuronales de extraccion de melodia que suelen requerir GPU. Segun la model card, en piezas con banda y cantante alcanza un F1 medio del 94,01 % sobre 121 archivos, frente al 52,53 % del metodo ingenuo de "tomar la nota mas aguda". El modelo se distribuye con licencia MIT y esta integrado en el proyecto Duet, donde un piano fisico interactua con un xilofono robotico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador ensemble de arboles de decision potenciados (boosting) sobre caracteristicas extraidas por nota, con una segunda etapa sobre contextos de frase y una etapa de asignacion de portador por compas |
| Parametros totales | No aplica en el sentido habitual (bosques de arboles; el numero de arboles no se detalla) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica; opera sobre archivos MIDI completos, sin limite de ventana declarado |
| Tipos de cuantizacion | No aplica; no son pesos neuronales cuantizables |
| Idiomas soportados | No disponible (dominio musical, no linguistico) |
| Licencia | MIT |
| Formato de pesos | No disponible (los arboles entrenados se incluyen en el paquete Python; no se publica un archivo de pesos con formato estandar) |

## Arquitectura y entrenamiento

El pipeline consta de cuatro fases descritas en la model card. En la primera, cada nota se representa con aproximadamente 400 caracteristicas (intervalos respecto a la nota anterior, notas superiores e inferiores presentes, comportamiento del mismo instrumento en compases cercanos, entre otras) y arboles de decision potenciados estiman la probabilidad de que esa nota pertenezca a la melodia. En la segunda, otros arboles reevaluan esas probabilidades con informacion de las frases circundantes, de modo que una nota gana probabilidad si sus vecinas son melodicas; cuando hay exactamente dos instrumentos activos, un conjunto adicional de arboles compara ambas partes y pondera las estimaciones segun ritmo, acordes y parecido con los intercambios de entrenamiento.

La tercera etapa identifica que instrumento "porta" la melodia en cada compas cuando hay tres o mas instrumentos activos, siguiendo el articulo de Jiang y Dannenberg citado en la model card. Con 12 o mas partes activas y abundante doblaje, arboles adicionales detectan instrumentos que tocan una linea juntos, incluso en octavas distintas. Finalmente, una decodificacion del tipo "mejor linea" suma puntos por notas probables y penaliza saltos grandes para escoger la trayectoria global mas verosimil. Ademas, si un instrumento toca una linea unica durante un compas o mas, toda esa linea se considera melodia.

No se detalla el numero de tokens, el volumen de datos de entrenamiento ni el uso de tecnicas como RLHF o DPO, que no aplican a este tipo de modelo. Los benchmarks citados indican que el modelo se ha iterado en varias versiones (1.2.0, 1.2.1, 1.2.2, 1.3.0) con conjuntos de prueba reutilizados y con archivos nuevos usados tras congelar los pesos.

## Capacidades

- Extraccion de melodia nota a nota desde archivos MIDI, indicando inicio, fin, altura, velocidad, pista y canal de cada nota mel o dica.
- Exportacion de la melodia aislada a un nuevo MIDI mediante `midi_of_melody`.
- Funcion `find_melody(players, time_signature)` para notas que no provienen de un MIDI, dadas como tuplas (inicio, duracion, altura, velocidad) en tiempos musicales.
- Manejo de polifonia compleja: intercambios de melodia entre instrumentos a mitad de compas, partes dobladas en octavas y conjuntos con 12 o mas instrumentos simultaneos.
- Deteccion de "portadores" de melodia por compas en agrupaciones de tres o mas instrumentos.
- Tratamiento especial de solos de un solo instrumento, que se marcan integramente como melodia.
- Ejecucion local en CPU con dependencias minimas (`numpy` y `mido`), sin GPU ni servicios externos.

## Casos de uso

- Arreglos y partituras guia: extraer la melodia para generar una lead sheet, una version facil de piano o una parte para otro instrumento, anadiendo acordes y armonia sobre una linea limpia en lugar de sobre la mezcla completa.
- Instrumentos fisicos y roboticos: alimentar un xilofono robotico, una caja de musica o un interprete principiante con una sola linea; es el proposito para el que nace el modelo de forma explicita en el proyecto Duet.
- Busqueda por tarareo o comparacion de canciones: disponer de la melodia aislada permite indexar MIDI por linea melodica y detectar cuando dos archivos contienen la misma cancion aunque su instrumentacion difiera.
- Generacion de datos de entrenamiento: crear anotaciones melodicas masivas para sistemas que aprenden a componer o a acompanar, dado que pocos archivos MIDI incluyen esa etiqueta de forma fiable.
- Preprocesado en music informacion retrieval: alimentar pipelines de analisis armonico, deteccion de tonalidad o alineacion musical con una linea melodica depurada en lugar de con la totalidad de las notas.
- Analisis de partituras orquestales: localizar la melodia en fragmentos sinfonico (el modelo reporta F1 cercano al 80 % en los primeros 40 compases de 21 movimientos), util para catalogacion o estudio musicologico.
- Educacion musical: acompanar a un alumno mostrando que voz corresponde a la melodia en una grabacion simbolica de un ensamble, con ejecucion en un portatil sin GPU.

## Benchmarks y rendimiento

Resultados de la model card en F1 medio sobre archivos MIDI con piezas conocidas (dos conjuntos separados, 157 versiones de 51 piezas):

| Instrumentos activos | Versiones | MelodyLine | Nota mas aguda |
|---|---|---|---|
| 1 | 29 | 92,71 % | 91,04 % |
| 2 | 18 | 95,62 % | 87,73 % |
| 3 o 4 | 23 | 93,33 % | 67,69 % |
| 5 o mas | 87 | 86,51 % | 56,68 % |

Otros resultados declarados:

| Escenario | Archivos | MelodyLine | Referencia |
|---|---|---|---|
| Banda con cantante | 121 | 94,01 % | 52,53 % (nota mas aguda) |
| Arreglos Duet (version 1.3.0) | 11 | 95,48 % | 94,79 % (1.2.1) / 95,32 % (modelo integrado en Duet) |
| Arreglos a partir de partituras vocales tras congelar pesos | 70 | 91,56 % | 90,36 % (1.2.1) / 90,43 % (Duet) |
| Piezas cortas sencillas (1 o 2 instrumentos) | 225 | 91,8 % (1.3.0) | 91,5 % (Duet) / 91,1 % (nota mas aguda); diferencias sin significacion |
| Extractos orquestales, compases 1-40 | 21 movimientos | 79,78 % | 76,70 % (sin arboles adicionales) |
| Extractos orquestales, compases 41-80 | 21 movimientos | 71,47 % | 64,30 % |
| Movimientos sinfonicos de otra coleccion | 10 | 79,62 % (1.2.1) | 78,79 % (1.2.0) |

No se publican resultados de benchmarks estandar de NLP (MMLU, HumanEval, GSM8K) porque no son aplicables a este modelo.

## Requisitos de hardware

- Inferencia en CPU sin GPU: el modelo solo declara dependencias sobre `numpy` y `mido`, y la model card indica que funciona en un ordenador comun.
- VRAM estimada: no aplica; no requiere memoria de GPU.
- GPU recomendadas: innecesarias. Cualquier CPU moderna ejecuta el pipeline; se espera que el cuello de botella sea el numero de notas y compases del archivo MIDI.
- Cabe en cualquier portatil consumer, Raspberry Pi o instalacion sin aceleracion; no se han documentado requisitos minimos de RAM (no disponible).
- Opciones de despliegue: instalacion via pip desde el repositorio de GitHub (`pip install git+https://github.com/gilrvrv-design/melodyline`) y uso por CLI (`melodyline song.mid`) o como biblioteca Python. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no resultan aplicables a un modelo de arboles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MelodyLine | Arboles potenciados con etapas de frase y portador | No aplica | MIDI multitrack | MIT | Repositorio GitHub y paquete Python |
| Modelo integrado en Duet | No especificado en la informacion | No disponible | MIDI multitrack | No disponible | Integrado en el proyecto Duet |
| Version 1.2.1 de MelodyLine | Arboles potenciados sin los arboles orquestales | No aplica | MIDI multitrack | MIT | Version anterior |
| Metodo "nota mas aguda" | Heuristica | No aplica | MIDI multitrack | No aplica | Trivial |

En la comparativa con el modelo de Duet, MelodyLine 1.3.0 obtiene 95,48 % frente al 95,32 % del modelo integrado en 11 arreglos, margen que la propia model card califica de incierto, y 91,56 % frente a 90,43 % en 70 arreglos de partituras vocales. No se dispone de comparativas con sistemas neuronales de extraccion de melodia publicadas por el autor.

## Limitaciones y advertencias

- Piezas cortas o irregulares: la model card advierte de fallos en piezas de pocos compases, en particular cuando el bajo tiene notas de duracion desigual.
- En piezas cortas y sencillas de uno o dos instrumentos, el modelo no supera de forma significativa a la heuristica de la nota mas aguda (91,8 % frente a 91,1 %); cuando la melodia esta por debajo de la otra voz, todos los metodos caen al 68-77 %.
- En extractos orquestales, 7 de los 42 extractos evaluados empeoraron con la version 1.3.0.
- Inestabilidad a transformaciones: transponer una pieza, reordenar sus pistas o igualar las velocidades modifico entre el 1 % y el 8 % de las respuestas (comprobaciones previas a los arboles orquestales).
- Sobreajuste leve a los datos de entrenamiento: se detecto una ventaja de 0,6 puntos en la musica aprendida.
- No se han documentado sesgos linguisticos, culturales o de otro tipo en la informacion disponible.
- Riesgo de alucinacion como tal no aplica (no genera texto); el riesgo equivalente es senalar notas que no pertenecen a la melodia, especialmente en conjuntos muy densos.
- Licencia MIT: permite uso comercial, modificacion y redistribucion siempre que se conserve el aviso de copyright y la licencia; no se declaran restricciones adicionales.
- Al tratarse de un proyecto con 0 descargas y 0 likes en el momento de la consulta, no existe validacion independiente de terceros sobre los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gillio1/MelodyLine
- Repositorio de MelodyLine: https://github.com/gilrvrv-design/melodyline
- Proyecto Duet: https://github.com/gilrvrv-design/duet
