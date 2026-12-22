# Bleepest/phase2-v2-p10-couplet

## Resumen

Bleep P10-Couplet es un pequeno modulo de interpretabilidad mecanistica publicado por el usuario Bleepest para el modelo base thinkingmachines/Inkling-2-Mini, dentro del marco del Looped Lens Challenge organizado por NDIF. No es un modelo de lenguaje autonomo, sino un componente de lectura (reader) que se acopla a un sistema de sondas de interpretabilidad ya existente (la entrada previa P9R12-S9-HybA) para anadir una capacidad concreta: detectar el salto de linea entre los dos versos de un pareado y estimar el sonido de rima del primer verso a partir de los estados ocultos del modelo.

Tecnicamente, el modulo combina un detector lineal que se activa en las visitas 43 a 47 del recorrido de capas (visits) y un lector lineal que proyecta el estado guardado al inicio de la visita 6 para predecir la rima. El interes actual reside en que ejemplifica una linea de trabajo emergente: extraer capacidades linguisticas especificas (en este caso, rima) de las representaciones internas de un transformer mediante sondas lineales entrenadas con datos sinteticos generados por el propio modelo, sin acceso al prompt ni a los pesos del modelo base.

El repositorio tiene un tamano de 0.0 GB y cero descargas en el momento de la consulta, lo que indica que se trata de un artefacto de investigacion experimental, no de un modelo listo para produccion. Su licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas lineales (detector y lector) acopladas a los estados ocultos de Inkling-2-Mini; no es un transformer independiente |
| Parametros totales | No disponible (el repositorio ocupa 0.0 GB y no incluye los pesos del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Inkling-2-Mini) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la tarea de rima se evalua en ingles, con el CMU Pronouncing Dictionary) |
| Licencia | MIT |
| Formato de pesos | No disponible (fichero pequeno de modulo, compatible con el codigo Phase 2 de nnsight; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modulo no es un transformer: es un conjunto de dos cabezas lineales que operan sobre los estados internos de Inkling-2-Mini en momentos concretos de su computo. Un detector lineal, evaluado en las visitas 43 a 47, decide si el token actual es el salto de linea que cierra el primer verso de un pareado. Si se activa, un lector lineal estima el sonido de rima de ese primer verso a partir del estado guardado al comienzo de la visita 6, que el sistema de visitas posteriores recibe. La salida es una lista de las diez palabras con las que el modelo rima con mayor frecuencia ese sonido. Cada llamada usa unicamente los estados en la posicion y visita suministradas, nunca el prompt.

El entrenamiento se realizo con datos sinteticos: 17.282 primeros versos de pareados generados por el propio Inkling-2-Mini a partir de palabras tematicas cotidianas y palabras finales obligatorias. El detector se entreno con unos 3.000 de esos versos frente a unos 17.500 ejemplos de otras preguntas creadas para lectores Bleep anteriores. La etiqueta de sonido de rima proviene del CMU Pronouncing Dictionary. Ninguna pregunta de WorkspaceBench se uso en entrenamiento. El fichero no incluye el modelo base, las lineas de entrenamiento ni los estados grabados. La idea de un lector especifico para verso proviene de los ficheros publicados por el equipo Dropout con su entrada, sin reutilizar sus pesos ni datos.

## Capacidades

- Deteccion del salto de linea entre los dos versos de un pareado en las visitas 43 a 47 del recorrido de capas.
- Estimacion del sonido de rima del primer verso a partir del estado de la visita 6.
- Generacion de una lista de las diez palabras con las que el modelo rima con mayor frecuencia ese sonido.
- Lectura de texto e imagen heredada de la entrada previa P9R12-S9-HybA (sin cambios en este modulo).
- Operacion sin acceso al prompt: solo usa los estados en la posicion y visita indicadas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo generativo.

## Casos de uso

- Investigacion en interpretabilidad mecanistica de la rima: permite comprobar si la informacion sobre el sonido de rima del primer verso esta linealmente accesible en el estado de la visita 6 antes de que el modelo genere el segundo verso, lo que ayuda a estudiar planificacion anticipada en transformers.
- Analisis de planificacion en generacion de poesia: al comparar la lista de rimas predichas con la palabra que el modelo acaba generando, se puede medir hasta que punto el modelo "tiene planeada" la rima o improvisa.
- Validacion de sondas lineales en tareas linguisticas acotadas: el modulo sirve como caso de estudio de entrenamiento de detectores y lectores con datos sinteticos generados por el propio modelo, replicable para otras tareas (aliteracion, metrica, etc.).
- Evaluacion de la especificidad de detectores: el autor reporta tasas de falsos positivos del 1,4% al 2,3% en 351 preguntas de control y 0 activaciones en 831 preguntas de WorkspaceBench, lo que lo convierte en un ejemplo metodologico para calibrar sondas.
- Reproduccion de experimentos del Looped Lens Challenge: integrado con el codigo Phase 2 y nnsight, permite reproducir las pruebas del autor sobre 29 pareados de WorkspaceBench y 111 pareados propios.
- Docencia y formacion en mecanistica: por su tamano minimo y su dependencia explicita de visitas y posiciones, es un material didactico util para explicar como se acoplan lectores a estados ocultos sin modificar el modelo base.

## Benchmarks y rendimiento

Los resultados publicados por el autor se refieren a una tarea propia: elegir entre cinco opciones que riman con el primer verso, leidas en el salto de linea.

| Test | Aprobados | Total |
|---|---:|---:|
| Pareados de WorkspaceBench | 13 | 29 |
| Pareados propios (mas antiguos) | 45 | 111 |

Deteccion y falsos positivos reportados:

| Conjunto de control | Activaciones del detector |
|---|---:|
| Pareados evaluados | 140 de 140 |
| Otras preguntas de WorkspaceBench | 0 de 831 |
| Otras preguntas leidas en salto de linea | 1,4% a 2,3% de 351 |

El autor advierte que estos pareados se revisaron varias veces durante el diseno del lector y no constituyen un test independiente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modulo en si ocupa 0.0 GB, pero requiere cargar el modelo base Inkling-2-Mini y el codigo Phase 2 con nnsight, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modulo esta pensado para ejecutarse con nnsight y el codigo Phase 2 del Looped Lens Challenge; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de la misma categoria (sondas de interpretabilidad para rima acopladas a un modelo base concreto). La unica referencia cercana es la entrada previa del mismo autor, P9R12-S9-HybA, de la que este modulo hereda las lecturas de texto e imagen y a la que anade el lector de pareados; y la entrada del equipo Dropout, que inspiro la idea pero cuyos pesos y datos no se reutilizan.

## Limitaciones y advertencias

- El modulo nombra rimas probables para el verso recien leido; no muestra cual es la palabra que el modelo tiene planeada. Es una limitacion explicita del autor.
- Los resultados (13/29 y 45/111) provienen de conjuntos revisados durante el diseno, por lo que no son una evaluacion independiente y probablemente estan sobreestimados.
- El detector tiene una tasa de falsos positivos del 1,4% al 2,3% en preguntas leidas en salto de linea, lo que puede introducir ruido en analisis con textos que no son pareados.
- Depende de un modelo base concreto (thinkingmachines/Inkling-2-Mini) y de un codigo Phase 2 especifico; no es portable a otros modelos sin reentrenar las sondas.
- El entrenamiento se realizo con datos sinteticos generados por el propio modelo y etiquetas de rima del CMU Pronouncing Dictionary, de modo que los sesgos del modelo base y las limitaciones del diccionario (pronunciacion estadounidense) se trasladan al lector.
- No se especifican idiomas soportados; la tarea de rima esta orientada al ingles.
- El repositorio no incluye el modelo base, los datos de entrenamiento ni los estados grabados, lo que limita la reproducibilidad completa.
- Licencia MIT: permisiva para uso comercial, pero el uso comercial del modulo carece de sentido sin el modelo base y el codigo asociado, cuyas licencias no se detallan aqui.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bleepest/phase2-v2-p10-couplet
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Entrada previa P9R12-S9-HybA: https://huggingface.co/Bleepest/phase2-v2-p9r12-hyba/tree/90cc6abc1629e1c0ba69e868ab85df41c0b9bbf9
- Looped Lens Challenge (NDIF): https://ndif.us/looped-lens-challenge/
- WorkspaceBench: https://github.com/camila-blank/workspace-bench
- CMU Pronouncing Dictionary: http://www.speech.cs.cmu.edu/cgi-bin/cmudict
