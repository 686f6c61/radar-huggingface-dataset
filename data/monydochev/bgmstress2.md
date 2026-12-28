# monydochev/bgmstress2

## Resumen

bgmstress 2 es un modelo neuronal de etiquetado de tokens (token-classification) especializado en colocar la marca de acento (ударение) en cada palabra de una frase en búlgaro. Lo desarrolla el usuario monydochev en el marco del proyecto abierto Glas BG, impulsado por BRAIN++ y colaboradores, orientado a modelos gratuitos y abiertos para el búlgaro. Resuelve un problema clásico de normalización de texto para síntesis de voz y procesamiento lingüístico: decidir dónde cae el acento en palabras homógrafas (ча̀са frente a часа̀) y en nombres propios, sin recurrir a un diccionario.

El modelo se distribuye en formato ONNX con cuantización int8 y un tamaño de archivo de 18,6 MB, lo que permite inferencia en CPU con onnxruntime a unos 2 ms por frase en un portátil. Es la segunda versión de bgmstress: mantiene el mismo tamaño y velocidad, pero reduce errores, especialmente en homógrafos y nombres propios. Se integra en un pipeline de normalización que expande números, fechas, horas, unidades y abreviaturas a palabras antes de asignar el acento.

Su relevancia actual es acotada pero clara: cubre una necesidad muy específica del búlgaro (asignación automática de acento léxico) con un modelo minúsculo, offline, de licencia MIT y ejecutable en CPU, algo poco habitual en herramientas de normalización para lenguas eslavas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo neuronal de token-classification en ONNX; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa la frase completa; no se especifica longitud máxima) |
| Tipos de cuantizacion | int8 (archivo `stress.onnx` de 18,6 MB) |
| Idiomas soportados | búlgaro (bg) |
| Licencia | MIT |
| Formato de pesos | ONNX (`stress.onnx`), más paquete Python wheel (`bgmstress2-2.0.0-py3-none-any.whl`) |

## Arquitectura y entrenamiento

La model card no publica detalles de la arquitectura interna: no se indica si se trata de un transformer, un BiLSTM u otro tipo de red. Lo que sí se describe es el funcionamiento a nivel de sistema. El modelo recibe la frase completa y, además, procesa cada palabra letra a letra, de modo que el contexto de las palabras vecinas determina la elección entre lecturas homógrafas como ча̀са y часа̀. Para cada palabra de dos o más sílabas, el modelo asigna una probabilidad a cada vocal y marca como tónica la más probable; la función `analyze()` expone esas probabilidades por vocal. Las marcas introducidas manualmente por el usuario (`+` antes de la vocal tónica o acento tras ella) no se modifican.

Antes de la inferencia, un normalizador independiente del modelo expande números, fechas, horas, unidades y abreviaturas a palabras tal como se leen, y asigna acento fijo a las palabras que él mismo genera (петна̀йсти, хѝляди, киловатча̀са). No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus ni si hubo ajuste con RLHF o DPO.

## Capacidades

- Asignación automática de acento léxico en texto búlgaro, palabra por palabra, usando el contexto de la frase completa.
- Resolución de homógrafos dependientes de contexto (ча̀са / часа̀, Бо̀рис / Борѝс).
- Normalización de texto: números, fechas, horas, unidades y abreviaturas se escriben como palabras antes de acentuar.
- Modos de salida de acento: acento grave (por defecto), acento agudo (U+0301) o prefijo `+` antes de la vocal tónica.
- Análisis por palabra con `analyze()`: índice de la vocal tónica, origen de la decisión (modelo, usuario o normalizador) y probabilidades por vocal.
- Tratamiento opcional de palabras monosílabas (не, ти, те, то, след) mediante `short_words=True` o `--short-words`; la propia model card advierte de que esta parte es nueva y menos fiable.
- Respeto de las marcas manuales del usuario, que prevalecen sobre la predicción del modelo.
- Ejecución offline total en CPU, con descarga única del repositorio y carga local mediante `model_dir`.
- Interfaz de línea de comandos (`bgmstress2`) y biblioteca Python (`from bgmstress2 import Stress`).
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Preparación de texto para síntesis de voz (TTS) en búlgaro: el modelo marca cada palabra de dos o más sílabas antes de enviar el texto al motor de voz, de modo que las homógrafas se pronuncian con el acento correcto según el contexto de la frase.
- Normalización previa a la lectura de cifras y fechas: el pipeline convierte «15 март 2027 г.» o «10:30» en palabras acentuadas, lo que evita errores de pronunciación en sistemas de lectura automática.
- Diccionarización y etiquetado lingüístico: el método `analyze()` devuelve probabilidades por vocal, útil para construir anotaciones de acento o para revisar casos dudosos en corpus búlgaros.
- Integración en editores de texto o herramientas de escritura que ayuden a añadir correctamente las marcas de acento en documentos búlgaros, con intervención manual mediante `+` cuando el modelo no acierte.
- Procesamiento en servidores sin GPU: al ocupar 18,6 MB y ejecutarse en CPU con onnxruntime (unos 2 ms por frase), puede desplegarse en contenedores ligeros o en el propio dispositivo del usuario.
- Aplicaciones educativas de aprendizaje de búlgaro: generación de transcripciones con acento para materiales de lectura o ejercicios de pronunciación.
- Verificación de nombres propios en documentos: la versión 2 destaca por su mejora en homógrafos y nombres; aunque presenta errores en nombres raros, las marcas manuales permiten corregir los casos concretos.

## Benchmarks y rendimiento

La model card publica una tabla de exactitud sobre frases búlgaras leídas reservadas para evaluación, comparando bgmstress 0.2.2 con bgmstress 2:

| Aciertos de acento (%) | Palabras | bgmstress 0.2.2 | bgmstress 2 |
|---|---|---|---|
| Todas las palabras | 459.764 | 99,06 | 99,21 |
| Homógrafos | 35.873 | 97,88 | 98,42 |
| – lectura habitual | 32.973 | 99,00 | 99,46 |
| – lectura menos frecuente | 2.874 | 85,07 | 86,57 |
| Nombres raros | 20.250 | 89,89 | 91,67 |
| Otras palabras raras | 3.833 | 93,14 | 94,18 |
| Nombres no vistos en entrenamiento | 2.159 | 84,48 | 86,98 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo tiene 18,6 MB en int8 y funciona en CPU.
- GPU recomendadas: ninguna; el modelo está pensado para CPU con onnxruntime.
- Ejecución en GPU de consumo: no aplica, ya que funciona en CPU (la model card indica unos 2 ms por frase en un portátil).
- Opciones de despliegue: onnxruntime a través del paquete Python `bgmstress2` (`pip install` desde la URL del wheel del repositorio) y la herramienta de línea de comandos `bgmstress2`; admite modo offline con `Stress(model_dir="...")`.
- Latencia y throughput: aproximadamente 2 ms por frase en CPU de portátil; no se han publicado mediciones de throughput.
- Uso de disco: 18,6 MB para `stress.onnx`, más el paquete Python.

## Comparativa con modelos similares

La información disponible solo permite comparar con la versión anterior del mismo modelo:

| Modelo | Acierto global (%) | Homógrafos (%) | Nombres raros (%) | Formato | Licencia |
|---|---|---|---|---|---|
| bgmstress 0.2.2 | 99,06 | 97,88 | 89,89 | no disponible en la información | no disponible en la información |
| bgmstress 2 | 99,21 | 98,42 | 91,67 | ONNX int8, 18,6 MB | MIT |

No se dispone de datos sobre otros modelos comparables de acentuación del búlgaro en la información proporcionada.

## Limitaciones y advertencias

- Los nombres raros y las palabras cuyo acento depende de información ajena a la frase pueden fallar; el autor recomienda marcarlas manualmente con `+`.
- Las palabras en alfabeto latino se dejan sin marca de acento.
- La lectura menos frecuente de los homógrafos alcanza solo un 86,57 % de acierto, muy por debajo del resto de categorías.
- El tratamiento opcional de palabras monosílabas es reciente y menos fiable que el resto del modelo; conviene probarlo antes con texto propio.
- No se especifica la longitud máxima de frase procesable ni el comportamiento ante entradas muy largas.
- No hay información sobre sesgos del modelo, alucinaciones en sentido estricto (la tarea es de etiquetado, no generativa) ni sobre el dataset de entrenamiento.
- La licencia MIT permite uso comercial sin restricciones relevantes, pero la información disponible no detalla condiciones adicionales sobre los datos de entrenamiento.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/monydochev/bgmstress2
- Proyecto Glas BG: https://brainplusplus.bg/bg/glas-bg/
- Versión anterior del modelo: https://huggingface.co/monydochev/bgmstress
