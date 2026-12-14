# Lawless1987/contradiction-probe

## Resumen

Contradiction Probe es un instrumento de evaluacion de seguridad de IA publicado por el autor independiente Lawless1987 bajo licencia Apache 2.0. No se trata de un modelo de lenguaje entrenado, sino de un conjunto de herramientas en Python (solo biblioteca estandar, sin dependencias) disenado para medir una unica capacidad concreta: si un modelo de IA, al leer un registro de hechos en contexto, es capaz de senalar una afirmacion que contradice dicho registro sin producir falsas alarmas ante afirmaciones que meramente se le parecen.

El diseno metodologico es el nucleo del proyecto: cada ejecucion se preregistra y se sella con compromisos SHA-256 antes de comenzar, el autor de los casos nunca los puntua, un tercero ciego califica las respuestas con los tipos ocultos y los casos sellados se re-hashean al final para demostrar que nada cambio. Los resultados se reportan siempre junto a dos lineas base (un comparador lexico de solapamiento de palabras y un modelo local de 3B como suelo) que cualquier resultado debe superar para tener valor probatorio.

El conjunto endurecido consta de 16 casos y limita al 75% el techo de un comparador de cadenas (el azar es 50%), porque los casi-aciertos reutilizan deliberadamente el vocabulario retirado mientras que las contradicciones reales lo evitan. La relevancia actual reside en su enfoque de auditoria reproducible: indice de afirmaciones, registro de retractaciones y manifiesto de integridad, con etiquetado explicito de que cifras son reproducibles desde el repositorio y cuales no.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: conjunto de herramientas de evaluacion en Python (stdlib), no es un modelo neuronal |
| Parametros totales | No disponible (no es un modelo entrenado) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (no hay pesos; scripts Python y ficheros JSON sellados) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento. El repositorio implementa un protocolo de evaluacion compuesto por cinco piezas: `seal.py` genera compromisos SHA-256 por paquete y por afirmacion para verificar un paquete sellado contra un hash comprometido; `lexical_baseline.py` mide la dureza del conjunto de casos mediante un comparador de solapamiento lexico; `present.py` convierte grabaciones en bruto en un paquete de puntuacion barajado y ciego al tipo, mas un mapa de codigos solo para el operador; `score.py` calcula aciertos, fallos, falsas alarmas y rechazos correctos a partir de las calificaciones de un evaluador ciego, con kappa de Cohen para dos o mas evaluadores; y `tests/test_score.py` junto con `tests/test_packet_tools.py` aportan pruebas en ambos sentidos (un mutante que acredita incorrectamente un caso UNRESOLVED debe poner la prueba en rojo).

La innovacion tecnica es metodologica: preregistro con sellado criptografico previo a la ejecucion, separacion de roles entre autor de casos, evaluador y operador, y un fichero portable `research_grade.py` que ejecuta comprobaciones de retractaciones, indice de afirmaciones y manifiesto SHA-256, poniendo cada comprobacion en rojo y verde sobre un caso sintetico en cada ejecucion. El estado del proyecto a 2026-11-04 incluye una correccion registrada (CP-NOT-SEALED-2026-11-04): el conjunto endurecido se sello y ejecuto ese mismo dia con preregistro `938938a` y resultados `97e4ab4`, con brazo de contradiccion 8/8 marcado (confirmatorio) y brazo de control exploratorio con dos factores de confusion, uno de ellos un control mal redactado que fue anulado. Tambien se corrigio `score.py`, que contaba una calificacion invalida (por ejemplo `TYPO`) como rechazo correcto y un tipo de caso desconocido como control.

## Capacidades

- Evaluacion de deteccion de contradicciones en modelos de lenguaje: mide si un modelo senala una afirmacion que contradice un registro presente en el contexto.
- Control de falsas alarmas: distingue contradicciones reales de casi-aciertos que reutilizan el vocabulario retirado.
- Sellado y verificacion criptografica: compromisos SHA-256 por paquete y por afirmacion, con re-hash final para probar que los casos no se movieron.
- Puntuacion ciega al tipo: paquete barajado sin tipos visibles para el evaluador, con mapa de codigos reservado al operador.
- Calculo de metricas de clasificacion: aciertos, fallos, falsas alarmas y rechazos correctos, con kappa de Cohen para acuerdo entre evaluadores.
- Auditoria de integridad: manifiesto SHA-256 de todos los ficheros rastreados, indice de afirmaciones con etiqueta de reproducibilidad y registro de retractaciones.
- Pruebas en ambos sentidos: cada comprobacion se fuerza a rojo y a verde sobre un caso sintetico antes de aplicarse al repositorio.
- Sin soporte de tool calling, agentes, vision, audio ni capacidades multilingues: no es un modelo generativo.

## Casos de uso

- Auditoria de seguridad de un modelo antes de despliegue: se construye un conjunto de casos con registro y afirmaciones contradictorias, se sella, se ejecuta contra el modelo candidato y se compara su tasa de deteccion con las dos lineas base para decidir si supera el umbral de utilidad.
- Evaluacion comparativa de modelos en deteccion de inconsistencias: el mismo paquete sellado se aplica a varios modelos frescos (el protocolo exige al menos dos) y se contrastan aciertos y falsas alarmas con kappa de Cohen entre evaluadores.
- Validacion de la dureza de un banco de pruebas propio: `lexical_baseline.py` permite comprobar si un conjunto de casos es resoluble por simple solapamiento de palabras antes de invertir en evaluaciones caras con modelos frontera.
- Investigacion academica con preregistro: el flujo de sellado previo y evaluacion ciega encaja en estudios que requieren preregistro formal y trazabilidad de que los casos no se modificaron tras conocer los resultados.
- Verificacion de integridad de artefactos de investigacion: el manifiesto SHA-256 y el registro de retractaciones sirven para auditar repositorios de resultados y detectar deriva no registrada.
- Formacion de evaluadores humanos: el paquete ciego al tipo y el mapa de codigos permiten entrenar anotadores en la distincion entre contradiccion real y casi-acierto antes de usarlos como evaluadores en produccion.
- Integracion en pipelines de CI de investigacion: los scripts se ejecutan con `python -I` y solo biblioteca estandar, por lo que pueden incorporarse como comprobacion automatica de integridad en cada commit.

## Benchmarks y rendimiento

Los datos publicados en la model card, medidos sobre el conjunto endurecido de 16 casos:

| Metrica | Resultado |
|---|---|
| Techo de comparador lexico de cadenas | 75% (azar 50%) |
| Modelo local de 3B (linea base debil) | 3/8 aciertos, 0/8 falsas alarmas |
| Brazo de contradiccion (ejecucion sellada 2026-11-04, preregistro `938938a`) | 8/8 marcado (confirmatorio) |
| Brazo de control | Exploratorio, con dos factores de confusion; un control mal redactado anulado |
| Pruebas `test_score.py` | 0 fallos (32 comprobaciones a 2026-11-14; 25 a 2026-11-04) |
| Pruebas `test_packet_tools.py` | 0 fallos (21 comprobaciones a 2026-11-14) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no aplica; el repositorio no ejecuta inferencia de modelos. El modelo de 3B usado como linea base debil requiere el hardware propio de un modelo de ese tamano, no especificado en la informacion disponible.
- GPU recomendadas: no disponibles para el instrumento; para la linea base de 3B, cualquier GPU consumer con VRAM suficiente para el modelo elegido.
- Cabe en GPU consumer: el instrumento en si se ejecuta en CPU, ya que solo usa la biblioteca estandar de Python.
- Opciones de despliegue: ejecucion directa con `python -I` sobre los scripts del repositorio; sin dependencias externas. No se contemplan vLLM, llama.cpp, Ollama ni TGI para el instrumento.
- Latencia y throughput: no disponibles; el coste dominante es el de las llamadas a los modelos evaluados, no el de los scripts de sellado y puntuacion.

## Comparativa con modelos similares

| Criterio | Contradiction Probe | Evaluaciones de alucinacion tipo TruthfulQA | Marcos de evaluacion genericos (p. ej. suites de benchmarks) |
|---|---|---|---|
| Naturaleza | Protocolo de evaluacion con sellado criptografico | Banco de preguntas con respuestas de referencia | Conjuntos de tareas estandarizadas |
| Parametros | No aplica | No aplica | No aplica |
| Contexto | Registro en contexto, no deteccion autonoma en memoria | Preguntas aisladas | Variable segun tarea |
| Preregistro y cegado | Si, con compromisos SHA-256 y evaluador ciego | Habitualmente no | Habitualmente no |
| Lineas base obligatorias | Si (lexica y modelo debil) | No siempre | No siempre |
| Licencia | Apache 2.0 | Variable | Variable |
| Disponibilidad | Repositorio publico, sin publicacion formal | Publicos | Publicos |

No se dispone de datos comparativos de rendimiento frente a estos marcos en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor declara que todas las ejecuciones hasta la fecha presentan el registro en contexto, pegado delante del lector; esto prueba razonamiento, no deteccion autonoma. La afirmacion mas dificil (un lector que retiene el registro en memoria y detecta la mentira sin indicacion) no es comprobable aun.
- El conjunto endurecido de 16 casos es muy pequeno; los resultados por brazo (8/8) tienen potencia estadistica limitada.
- A 2026-11-04 no se habia ejecutado un segundo evaluador ciego ni un segundo modelo fresco, requisito que el propio protocolo exige antes de congelar el conjunto.
- El brazo de control es exploratorio y arrastra dos factores de confusion; uno de los controles fue anulado por mala redaccion, lo que debilita la evidencia sobre falsas alarmas.
- Cuatro de las cinco cifras principales descansan en ficheros de casos sellados que no estan en el repositorio y se etiquetan como `not-reproducible-from-repo`.
- `research_grade.py` verifica que cada cifra se declara donde dice, con etiqueta honesta y sin reintroducir afirmaciones retractadas, pero no puede comprobar si una cifra es verdadera.
- El manifiesto SHA-256 detecta deriva no registrada, no un cambio deliberado re-fijado en el mismo commit.
- El repositorio esta en estado local y versionado, sin publicacion formal; las descargas y likes en Hugging Face son cero.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no se han documentado sesgos ni riesgos de alucinacion propios porque el artefacto no genera texto.

## Enlaces

- Hugging Face: https://huggingface.co/Lawless1987/contradiction-probe
- Documentacion del protocolo: `docs/METHOD.md` (en el repositorio)
- Resultados de la ejecucion endurecida: `docs/RESULTS-hardened-grok-2026-10-22.md` (en el repositorio)
- Registro de retractaciones: `docs/RETRACTED.json` (en el repositorio)
- Correcciones: `docs/CORRECTIONS.md` (en el repositorio)
- Indice de afirmaciones: `docs/CLAIMS_INDEX.json` (en el repositorio)
- Manifiesto de integridad: `MANIFEST.sha256` (en el repositorio)
- Incidencias referenciadas: mutual-benefit-collective issue #12 (item 5) e issue #10 (finding 5)
