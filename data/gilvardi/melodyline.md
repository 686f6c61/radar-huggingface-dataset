# GilVardi/MelodyLine

## Resumen

MelodyLine es una herramienta de extracción de melodía sobre archivos MIDI simbólicos desarrollada por GilVardi, publicada en Hugging Face bajo el identificador GilVardi/MelodyLine y con licencia MIT. No es una red neuronal entrenada de extremo a extremo, sino un sistema basado en árboles de decisión con boosting que juzga cada nota individualmente y luego ensambla la línea más probable como melodía de la pieza.

El problema que resuelve es concreto: un archivo MIDI indica qué notas toca cada instrumento, pero no cuál de ellas constituye la melodía percibida. La melodía puede cambiar de instrumento a mitad de compás y no coincide necesariamente con la nota más aguda del acorde. MelodyLine aborda esa ambigüedad combinando características locales de cada nota, contexto de frase, identificación del instrumento portador por compás (según el método de Jiang y Dannenberg) y una búsqueda final de la línea con mayor puntuación.

Es relevante ahora por su enfoque ligero y reproducible: requiere únicamente NumPy y mido, se ejecuta en un ordenador convencional sin GPU y obtiene entre el 86,51 % y el 95,62 % de F1 medio según el número de interpretaciones activas, frente al 56,68 %–91,04 % del método trivial de tomar la nota más aguda. El repositorio de Hugging Face aparece vacío (0,0 GB) y sin descargas ni likes registrados en la fecha de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de árboles de decisión con boosting (varias etapas: características por nota, contexto de frase, comparación entre partes y árboles adicionales para orquestas y duplicaciones) |
| Parametros totales | No disponible en términos de pesos neuronales; el sistema se compone de múltiples modelos de árboles cuyo recuento de parámetros no se publica |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica: procesa el archivo MIDI completo; las ventanas de análisis abarcan los compases circundantes a cada nota y los fragmentos de entrenamiento son piezas de partida |
| Tipos de cuantizacion | No aplica (no se distribuyen pesos en coma flotante cuantizables; modelos de árboles) |
| Idiomas soportados | No aplica en sentido lingüístico; el formato de entrada es MIDI, independiente del idioma |
| Licencia | MIT |
| Formato de pesos | No disponible en Hugging Face; el paquete se instala desde el repositorio de GitHub (`pip install git+https://github.com/gilrvrv-design/melodyline`) |

## Arquitectura y entrenamiento

El sistema funciona en cuatro fases documentadas en la model card. En la primera, cada nota recibe unos 400 indicadores o características: relación con la nota anterior, notas que suenan por encima y por debajo, comportamiento del mismo instrumento en los compases cercanos, entre otras. Árboles de decisión con boosting transforman esas características en una probabilidad de que la nota pertenezca a la melodía. En la segunda fase, otros árboles releen esas probabilidades en el contexto de las frases: una nota es más probable si sus vecinas también lo son. Con exactamente dos instrumentos activos, árboles adicionales comparan ambas partes alrededor de cada nota y ponderan las estimaciones según el ritmo, los acordes y la semejanza con los intercambios breves vistos en el entrenamiento.

En la tercera fase, con tres o más instrumentos, se asigna un portador de la melodía por compás siguiendo a Jiang y Dannenberg, de modo que el instrumento responsable cambia de manos con poca frecuencia; sus notas ganan probabilidad y las del resto la pierden. Con doce o más partes activas se activan árboles que detectan duplicaciones entre instrumentos, incluso en octavas distintas. La cuarta fase es una búsqueda de la línea con mayor puntuación, en la que las notas probables suman y los saltos grandes restan. Cuando un instrumento toca una sola línea sin acompañamiento durante un compás o más, se considera melodía toda su intervención.

Los datos de entrenamiento concretos (número de archivos, tokens o horas, composición exhaustiva del conjunto) no están publicados en la información disponible. Los autores indican que algunas colecciones de prueba se reutilizaron de versiones anteriores y que dos conjuntos de piezas de melodía conocida incluyen 157 versiones de 51 obras. Los árboles orquestales se añadieron incrementalmente entre versiones (la 1.3.0 frente a la 1.2.1 y la 1.2.2), y las anotaciones humanas de melodía se usaron para validar los fragmentos orquestales.

## Capacidades

- Extracción de la melodía nota a nota de un archivo MIDI, con salida como lista de notas (inicio, fin, altura, velocidad, pista y canal) y como nuevo archivo MIDI de una sola línea.
- Soporte de polifonía: distingue melodía y acompañamiento en archivos con una, dos, tres o cuatro, cinco o más partes activas y en partituras orquestales.
- Gestión de cambios de instrumento portador por compás mediante el método de Jiang y Dannenberg.
- Detección de duplicaciones entre instrumentos, incluidas octavas, en arreglos con doce o más partes activas.
- Función `find_melody(players, time_signature)` para trabajar con notas que no provienen de un MIDI, expresadas en tiempos (start, duration, pitch, velocity).
- Ejecución sin GPU con dependencias mínimas (NumPy y mido).
- No dispone de generación de texto, razonamiento semántico, visión, audio en bruto, tool calling ni agentes; su ámbito es el análisis simbólico MIDI.

## Casos de uso

- **Interpretación con instrumentos sencillos o robóticos:** el modelo genera un archivo con la línea melódica aislada que puede ejecutarse en una caja de música, en un xilófono de botellas o en una versión para principiante. Fue el caso de uso original del proyecto: el robot Duet, en el que una persona toca la melodía al piano y un robot responde.
- **Elaboración de hojas de melodía:** al aislar la melodía se puede armonizar con una nueva progresión de acordes para crear un lead sheet o una versión fácil de piano, sin arrastrar el밴 acompañamiento original.
- **Búsqueda por tarareo y detección de versiones:** la comparación entre canciones por su melodía, en lugar del archivo completo, permite saber si dos archivos son la misma pieza en arreglos distintos; encaja en sistemas de recuperación de música simbólica.
- **Etiquetado de conjuntos para aprendizaje automático:** programas que aprenden a componer o a acompañar música necesitan melodías anotadas y pocos archivos las incluyen; el modelo actúa como anotador automático a escala.
- **Análisis de corpus MIDI históricos:** procesar colecciones grandes de partituras simbólicas para extraer la línea principal y estudiarla por época, instrumento o forma.
- **Asistencia en transcripción y reducción de partituras:** a partir de una partitura orquestal, obtener una línea vocal o solista aproximada para revisión humana posterior en tareas de copistería o edición musical.
- **Preprocesado en herramientas de arreglo:** integrar el resultado como paso intermedio en editores o plugins que ofrezcan funciones de "solo melodía", transposición o exportación de partes.

## Benchmarks y rendimiento

Los datos proceden de la model card y se expresan como F1 medio entre archivos, contando notas omitidas y añadidas. La comparación es con el método "nota más aguda" y con versiones anteriores del propio modelo.

Piezas conocidas en todas las versiones encontradas (157 versiones de 51 piezas, dos conjuntos separados):

| Interpretaciones activas | Versiones | MelodyLine | Nota más aguda |
|---|---|---|---|
| 1 | 29 | 92,71 % | 91,04 % |
| 2 | 18 | 95,62 % | 87,73 % |
| 3 o 4 | 23 | 93,33 % | 67,69 % |
| 5 o más | 87 | 86,51 % | 56,68 % |

| Escenario | Archivos | MelodyLine | Nota más aguda |
|---|---|---|---|
| Canciones con banda y voz | 121 | 94,01 % | 52,53 % |
| Arreglos de Duet (Hub) | 11 | 95,48 % (1.3.0); 94,79 % (1.2.1); 95,32 % (modelo incluido en Duet) | No disponible |
| Arreglos de partituras vocales, pesos congelados | 70 | 91,56 % (1.3.0); 90,36 % (1.2.1); 90,43 % (Duet) | No disponible |
| Piezas cortas simples (una o dos partes, no vistas en entrenamiento) | 225 | 91,8 % (1.3.0); 91,5 % (Duet); 91,4 % (1.2.2) | 91,1 % |

| Fragmentos orquestales | MelodyLine | Nota más aguda |
|---|---|---|
| Compases 1–40, F1 medio con árboles adicionales | 79,78 % (frente a 76,70 % sin ellos) | No disponible |
| Compases 41–80, F1 medio con árboles adicionales | 71,47 % (frente a 64,30 % sin ellos) | No disponible |
| Diez movimientos sinfónicos de otra colección, nunca usados | 79,62 % (1.2.1) frente a 78,79 % (1.2.0) | No disponible |

En las piezas cortas simples, cuando la melodía se sitúa por debajo de la otra parte (11 piezas), todos los modelos bajan al 68–77 %. En las pruebas iniciales, transponer una pieza, barajar sus intérpretes o igualar la velocidad de las notas cambió entre el 1 % y el 8 % de las respuestas del modelo original.

## Requisitos de hardware

- **VRAM:** no requiere GPU. Funciona con CPU y las dependencias NumPy y mido.
- **GPU recomendadas:** ninguna; el sistema es independiente de la GPU.
- **Ordenador de consumo:** funciona en cualquier equipo de consumo, incluso modesto, dado que son conjuntos de árboles y no se cargan redes neuronales pesadas.
- **Opciones de despliegue:** paquete Python instalable desde GitHub con `pip install git+https://github.com/gilrvrv-design/melodyline`; CLI `melodyline song.mid`; funciones `melody_of_midi`, `midi_of_melody` y `find_melody`. No hay servidores de inferencia publicados en Hugging Face ni pesos en safetensors o GGUF.
- **Latencia y throughput:** no disponibles de forma numérica en la información proporcionada; el carácter ligero del sistema sugiere tiempos de segundos por archivo típico, pero no se publica medición.

## Comparativa con modelos similares

| Sistema | Enfoque | Longitud de contexto | Rendimiento F1 en piezas con 5+ partes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MelodyLine (1.3.0) | Árboles con boosting y heurísticas de portador | Archivo MIDI completo | 86,51 % | MIT | GitHub y Hugging Face (repo vacío) |
| Modelo incluido en Duet | No detallado | No disponible | 95,32 % en 11 arreglos de Duet | No disponible en la información | Proyecto Duet |
| MelodyLine 1.2.1 | Versión anterior sin árboles orquestales | Archivo MIDI completo | No disponible separado | MIT | GitHub |
| Método "nota más aguda" | Heurístico trivial | No aplica | 56,68 % | No aplica | Implementación directa |

No se dispone de una comparación con otros extractores de melodía de la literatura (por ejemplo, modelos neuronales) en la información proporcionada.

## Limitaciones y advertencias

- **Piezas de pocos compases:** la documentación advierte de que pueden fallar cuando el bajo tiene notas de duración desigual; el texto de la model card se interrumpe en las advertencias, por lo que el listado puede ser incompleto.
- **Melodía por debajo del acompañamiento:** en las piezas cortas simples en las que la melodía no está en la voz superior, todos los modelos, incluido MelodyLine, bajan al 68–77 % de F1.
- **Orquestación:** en los fragmentos orquestales el F1 se sitúa entre el 71 % y el 79 %, muy por debajo de los casos de banda y voz; siete de los 42 fragmentos empeoraron con los árboles adicionales.
- **Sensibilidad al preprocesado:** transponer una pieza, barajar sus intérpretes o igualar las velocidades de las notas cambia entre el 1 % y el 8 % de las respuestas, según pruebas sobre una versión anterior del modelo.
- **Conjuntos de prueba:** varios archivos proceden de versiones anteriores y la evaluación en arreglos de Duet tiene un margen incierto frente al modelo incluido en Duet; los autores no afirman que la diferencia sea significativa.
- **Licencia MIT:** permite uso comercial, pero no incluye garantías; el sistema es heurístico-estadístico y su salida debe revisarse en contextos editoriales o de producción musical.
- **Estado del repositorio en Hugging Face:** sin pesos ni archivos visibles (0,0 GB), sin descargas ni likes; la instalación real es a través del repositorio de GitHub.
- **Idiomas:** no aplica, pero el modelo trabaja solo con formatos MIDI simbólicos; no procesa audio en bruto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GilVardi/MelodyLine
- Repositorio del paquete: https://github.com/gilrvrv-design/melodyline
- Proyecto Duet: https://github.com/gilrvrv-design/duet
- Documento de benchmarks (referenciado en la model card): BENCHMARK.md dentro del repositorio de GitHub
- Puntuaciones orquestales por movimiento: benchmark/orchestra.csv dentro del repositorio de GitHub
- Referencia citada: Jiang y Dannenberg (paper sobre detección del portador de la melodía por compás; URL no disponible en la información proporcionada)
