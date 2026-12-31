# monydochev/bgmstress2

## Resumen
bgmstress2 es un modelo neuronal de etiquetado de secuencias (token classification) que asigna la marca de acento prosódico (ударение) a cada palabra búlgara de una frase completa, sin utilizar diccionario. Lo desarrolla monydochev dentro del proyecto abierto Глас БГ (Glas BG) de BRAIN++ y socios, una iniciativa para dotar al búlgaro de modelos libres de lectura, escucha y habla correctas. El modelo resuelve un problema clásico de la normalización de texto búlgaro: la colocación automática del acento léxico, incluyendo homógrafos que solo el contexto desambigua (ча̀са frente a часа̀) y palabras nunca vistas en entrenamiento.

Es la versión sucesora de bgmstress 0.2.2 y bgmstress 2.0.0, con el mismo tamaño y velocidad pero menos errores, sobre todo en homógrafos y nombres propios. La versión 2.1.0 añade el marcado de doble acento en palabras compuestas (проѐктобю̀джета) sin segmentarlas. El modelo se distribuye en formato ONNX y está pensado para ejecutarse en CPU convencional con onnxruntime, con un coste aproximado de 2 ms por frase en un portátil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo neuronal de token classification distribuido en ONNX; no se detalla la topología interna) |
| Parametros totales | No disponible (el paquete y el fichero del modelo ocupan 18 MB) |
| Parametros activos | No disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible (procesa una frase completa; no se especifica el límite de tokens) |
| Tipos de cuantizacion | No disponible (se distribuye ya en ONNX optimizado para CPU; no se listan variantes cuantizadas) |
| Idiomas soportados | Búlgaro (bg) |
| Licencia | MIT |
| Formato de pesos | ONNX (cargado mediante onnxruntime); instalación adicional vía wheel de Python |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna ni los datos de entrenamiento: no se indica el número de tokens, la composición del corpus, la familia de red empleada ni si hubo etapas de RLHF o DPO. Lo que sí se documenta es el comportamiento funcional: el modelo recibe una frase y decide el acento de cada palabra de forma dependiente del contexto, sin diccionario, incluyendo homógrafos y palabras fuera del vocabulario de entrenamiento.

Como innovación destacable, la versión 2.1.0 marca los dos acentos de las palabras compuestas como una sola unidad léxica. Además, el sistema incorpora un normalizador que escribe números, fechas, horas, unidades y abreviaturas como palabras (tal como se leen) antes de aplicar el marcado, y respeta las marcas manuales del usuario introducidas con el prefijo `+` o con un acento tipográfico. Existe una opción experimental (`short_words`) para decidir el acento de palabras monosílabas como не, ти, те, то o след, que el propio autor advierte como menos fiable que el resto.

La métrica de exactitud reportada por el autor se calcula sobre frases búlgaras leídas en voz alta y reservadas para evaluación, comparando con el acento realmente pronunciado:

| Acierto de acento, % | Palabras | bgmstress 0.2.2 | bgmstress 2.0.0 | bgmstress 2.1.0 |
|---|---|---|---|---|
| Todas las palabras | 459.764 | 99,06 | 99,21 | 99,22 |
| Homógrafos | 35.873 | 97,88 | 98,42 | 98,39 |
| Lectura habitual | 32.973 | 99,00 | 99,46 | 99,44 |
| Lectura menos frecuente | 2.874 | 85,07 | 86,57 | 86,50 |
| Nombres raros | 20.250 | 89,89 | 91,67 | 91,86 |
| Otras palabras raras | 3.833 | 93,14 | 94,18 | 94,05 |
| Palabras nunca vistas en entrenamiento | 2.157 | 84,47 | 86,97 | 86,56 |

El autor indica que las diferencias entre 2.0.0 y 2.1.0 en esa tabla están dentro del margen aleatorio, y que lo que aporta 2.1.0 es el segundo acento en compuestos. Para el caso de todos los acentos correctos (sin acentos extra), la tabla crece solo con la columna de 2.1.0, pero el texto de la model card se corta antes de mostrar los valores numéricos.

## Capacidades
- Marcado automático de acento léxico en texto búlgaro a nivel de frase completa, sin diccionario.
- Desambiguación contextual de homógrafos (por ejemplo, ча̀са frente a часа̀, сѐдем frente a часа̀ / часа̀ en el ejemplo de "Срещата е в 7 часа. Чакахме два часа.").
- Marcado del acento en nombres propios raros y en palabras no vistas durante el entrenamiento.
- Doble marcado de acento en palabras compuestas (проѐктобю̀джета) como una sola unidad, con opción `--one-stress` / `Stress(second_stress=False)` para marcar solo un acento por palabra.
- Normalización de texto: números, fechas, horas, unidades y abreviaturas se expanden a palabras tal como se leen (por ejemplo, "15 март 2027 г." pasa a "петна̀йсти март две хѝляди два̀йсет и сѐдма годѝна").
- Tres estilos de salida: acento grave por defecto (U+0300), acento agudo (`style="acute"`, U+0301) o prefijo `+` antes de la vocal tónica (`style="plus"`).
- Respeto de las marcas manuales del usuario (prefijo `+` o acento tipográfico), conservándose ambas cuando una palabra lleva dos marcas.
- Modo experimental para palabras monosílabas (`--short-words` / `Stress(short_words=True)`), que decide si не, ти, те, то o след llevan acento en la frase.
- Salida JSON por palabra mediante `analyze()`, con índice de la vocal tónica, índice del segundo acento en compuestos, origen de la decisión (`model`, `yours` o `fixed`) y probabilidades por vocal.
- Ejecución totalmente offline si se descarga el repositorio y se pasa `Stress(model_dir="ruta/al/directorio")`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes: es un modelo discriminativo de etiquetado.

## Casos de uso
- **Síntesis de voz (TTS) en búlgaro**: el modelo inserta la marca de acento antes de pasar el texto a un motor TTS, lo que permite pronunciar correctamente palabras fuera de diccionario y homógrafos como часа̀/ча̀са en una misma locución. La salida de doble acento en compuestos evita leerlos como una secuencia de dos palabras sueltas.
- **Preprocesamiento de corpus para investigación lingüística**: `analyze()` devuelve las probabilidades por vocal de cada palabra, lo que sirve para construir datasets etiquetados de acento o para detectar palabras de acento dudoso en grandes corpus escaneados.
- **Normalización de texto de entrada para reconocimiento de voz y lectura asistida**: la expansión de números, fechas, horas, unidades y abreviaturas a palabras permite pasar un documento administrativo (por ejemplo, una convocatoria con "15 март 2027 г.", "10:30", "зала 204", "1250 ученици") directamente a un lector de pantalla o a un sistema de voz.
- **Edición y corrección ortográfica en herramientas de escritorio**: como el paquete ocupa 18 MB y tarda unos 2 ms por frase en CPU, se puede incrustar en complementos de editores de texto para marcar el acento en textos no acentuados de origen (por ejemplo, textos legales o administrativos que nunca llevaron marcas).
- **Desambiguación de nombres propios en documentos oficiales**: el modelo distingue lecturas como Бо̀рис y Борѝс en una misma frase, útil en plantillas de notificaciones, actas o generación de audio donde el orden de las palabras no basta para decidir la pronunciación.
- **Validación de transcripciones y sentencias judiciales antes de la locución**: con `--one-stress` o respetando las marcas manuales del usuario se puede revisar una transcripción acentuada a mano y complementar solo las palabras que no llevan marca, manteniendo las decisiones humanas que el modelo no debe cambiar.
- **Procesamiento por lotes en servidores sin GPU**: al ser un modelo ONNX pensado para onnxruntime en CPU, se puede ejecutar en contenedores sin aceleración para preprocesar millones de frases de archivo (por ejemplo, todo el corpus de actas municipales de un ayuntamiento).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí publica una métrica propia de exactitud de acento sobre frases búlgaras leídas y reservadas para evaluación, reproducida en la sección de arquitectura y entrenamiento. La única referencia de rendimiento comparativo es interna (bgmstress 0.2.2 y bgmstress 2.0.0) y no se aportan datos frente a modelos de terceros.

## Requisitos de hardware
- **VRAM estimada**: ninguna, el modelo está diseñado para inferencia en CPU. Como referencia, la model card indica que el modelo ocupa 18 MB y que el paquete Python se instala con `pip`.
- **GPU recomendadas**: no se recomienda ninguna en particular; no se documenta soporte específico para GPU en la información disponible, sino ejecución con onnxruntime.
- **Encaje en GPU de consumo**: irrelevante, el modelo cabe en cualquier perfil de memoria por su tamaño de 18 MB; el cuello de botella es el procesado del texto, no la memoria.
- **Opciones de despliegue**: paquete Python `bgmstress2` instalado desde el wheel publicado en el repositorio de Hugging Face, con API `Stress()` y línea de comandos `bgmstress2`. Onnxruntime como motor de ejecución. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- **Latencia y throughput**: aproximadamente 2 ms por frase en un portátil con CPU convencional, según la model card. No se reporta throughput por lotes ni número de núcleos empleados.
- **Funcionamiento offline**: se puede descargar el repositorio una vez y cargarlo con `Stress(model_dir="ruta/al/directorio")`, sin conexión posterior.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables de terceros para la tarea de marcado de acento en búlgaro; la model card solo compara con las versiones anteriores del propio autor.

| Modelo | Parámetros | Contexto | Acierto de acento (todas las palabras) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bgmstress2 (2.1.0) | No disponible (fichero de 18 MB) | No disponible | 99,22 % (459.764 palabras) | MIT | Hugging Face (monydochev/bgmstress2) |
| bgmstress (0.2.2) | No disponible (mismo tamaño y velocidad según el autor) | No disponible | 99,06 % (459.764 palabras) | No disponible en esta ficha | Hugging Face (monydochev/bgmstress) |
| bgmstress 2.0.0 | No disponible (mismo tamaño y velocidad según el autor) | No disponible | 99,21 % (459.764 palabras) | No disponible en esta ficha | Versión previa del mismo autor |

## Limitaciones y advertencias
- **Rendimiento desigual por categoría**: aunque el acierto global es del 99,22 %, en la lectura menos frecuente de homógrafos baja al 86,50 %, en nombres raros al 91,86 % y en palabras nunca vistas en entrenamiento al 86,56 %. Estas categorías son precisamente las que el modelo dice resolver mejor que sus predecesoras, pero siguen siendo su punto débil.
- **Modo de palabras monosílabas experimental**: el autor advierte explícitamente que `--short-words` / `Stress(short_words=True)` es una función nueva y menos segura que el resto, y recomienda probarla en texto propio antes de usarla en producción.
- **Alcance de idioma**: el modelo solo está entrenado y documentado para búlgaro (bg). No hay garantía de comportamiento en otros idiomas ni en texto mezclado con alfabetos o idiomas distintos.
- **Tarea estrictamente discriminativa**: no genera texto, no responde preguntas, no ejecuta código ni herramientas; cualquier uso fuera del etiquetado de acento y la normalización de números, fechas y unidades está fuera de su alcance.
- **Tamaño de entrada**: la model card no especifica el límite de tokens de la frase de entrada, por lo que conviene trocear documentos largos en frases o párrafos.
- **Datos de entrenamiento no transparentes**: no se publica la composición del corpus de entrenamiento, ni su licencia, ni la evaluación de sesgos. No se puede verificar la cobertura de variantes dialectales ni de terminología especializada.
- **Licencia MIT**: permite uso comercial y modificación con la única obligación de mantener el aviso de copyright y permiso. No obstante, la model card no documenta licencias de los datos de entrenamiento, que podrían ser independientes de la licencia del código y los pesos.
- **Umbral de resultados en compuestos**: la propia comparación de la versión 2.1.0 muestra que las diferencias frente a 2.0.0 en acierto global están dentro del margen aleatorio; la mejora real se concentra en el segundo acento de las palabras compuestas.
- **Fiabilidad de la expansión de formato**: la conversión de números, fechas y horas a palabras es una regla determinista del normalizador (`source: "fixed"`), no una decisión del modelo, por lo que puede fallar con formatos no contemplados.

## Enlaces
- [Modelo en Hugging Face: monydochev/bgmstress2](https://huggingface.co/monydochev/bgmstress2)
- [Modelo predecesor: monydochev/bgmstress](https://huggingface.co/monydochev/bgmstress)
- [Proyecto Глас БГ (Glas BG) de BRAIN++](https://brainplusplus.bg/bg/glas-bg/)
- [Iniciativa BRAIN++](https://brainplusplus.bg/bg/glas-bg/)
- Instalación del paquete: `pip install "bgmstress2 @ https://huggingface.co/monydochev/bgmstress2/resolve/main/bgmstress2-2.1.0-py3-none-any.whl"`
- Paper, blog técnico, repositorio de código fuente y demo: no disponibles en la información proporcionada.
