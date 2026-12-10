# medalion-tech/pl-med-icd9-router

## Resumen

pl-med-icd9-router es un modelo especializado en el mapeo de líneas de texto en polaco (procedimientos, pruebas de laboratorio, partidas de tarifarios) a códigos ICD-9 PL del diccionario de la NFZ (Narodowy Fundusz Zdrowia) versión 5.91, que contiene 7.993 códigos hoja. Lo desarrolla medalion-tech y se distribuye como paquete ONNX con pesos int8 que funciona únicamente en CPU, sin necesidad de PyTorch. El modelo no genera texto libre: para cada línea de entrada devuelve un estado de decisión explícito (matched, needs_review, category_only, multi_procedure, no_procedure), una lista de candidatos con puntuaciones y la categoría superior asociada.

La arquitectura combina un bi-encoder basado en OPI-PIB/pl-ModernBERT-large (dotrenado) para la recuperación de candidatos mediante similitud semántica y n-gramas de caracteres, con un cross-encoder basado en jhu-clsp/mmBERT-base (dotrenado) que reordena los diez mejores candidatos. Sobre esa base se aplican reglas que leen restricciones cuantitativas de los nombres de los códigos (duración de anestesia, número de stents, vasos, catéteres, espirales, radiografías, lesiones, longitud de herida) y las comparan con los valores extraídos del texto.

Su relevancia actual reside en que aborda un problema real de facturación sanitaria en Polonia con un enfoque híbrido (recuperación neuronal más reglas deterministas) que ofrece trazabilidad: cada decisión viene acompañada de candidatos, motivos de revisión y atributos faltantes, lo que permite integrarlo en flujos de codificación clínica con supervisión humana. El paquete completo ocupa 0,8 GB y requiere aproximadamente 2 GB de RAM en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bi-encoder (ModernBERT-large) + cross-encoder (mmBERT-base) + reglas deterministas; exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos ONNX) |
| Idiomas soportados | polaco (pl) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (pesos int8); indice de codigos en NPZ generado a partir del XLSX oficial de la NFZ |

## Arquitectura y entrenamiento

El sistema es un pipeline de dos etapas. La primera etapa es un bi-encoder derivado de OPI-PIB/pl-ModernBERT-large, dotrenado, que combina similitud semántica con similitud de n-gramas de caracteres (normalizados sin diacríticos polacos) para seleccionar candidatos entre todos los códigos hoja. Se incorporan expansiones para decenas de abreviaturas inequívocas (TIVA, DES, Krea, PSN, etc.) y, si una línea llega completamente sin diacríticos, se restaura la ortografía según un diccionario de palabras recogido de los nombres de códigos y de las frases de entrenamiento. La segunda etapa es un cross-encoder derivado de jhu-clsp/mmBERT-base, dotrenado, que evalúa la frase frente a la descripción completa de los diez mejores candidatos; se omite únicamente cuando la puntuación de la primera etapa es a la vez clara y alta.

Sobre la salida de los dos encoders actúan reglas que extraen de los nombres de los códigos restricciones cuantitativas (tiempo de anestesia, número de stents, vasos, catéteres, espirales, radiografías, lesiones, longitud de herida) y las contrastan con las cantidades leídas del texto ("150 min", "2,5 godz.", "dwa stenty", "DES x2"); un código incompatible con el valor declarado desciende en la lista. El estado final se deriva de la diferencia entre los dos primeros candidatos, de la puntuación absoluta mínima de ambos modelos, de reglas de ausencia de procedimiento y de la segmentación en componentes. Todos los umbrales se calibraron sobre conjuntos de validación con códigos distintos de los del conjunto de evaluación. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición exacta del dataset.

## Capacidades

- Mapeo de líneas de texto en polaco a códigos ICD-9 PL (7.993 códigos hoja del diccionario NFZ 5.91).
- Asignación de estado de decisión por línea: matched, needs_review, category_only, multi_procedure, no_procedure.
- Devolución de lista de candidatos con código, nombre, puntuación, categoría, subcapítulo, capítulo y notas del tipo "codificar también".
- Detección de líneas que describen dos o más procedimientos, con segmentación en componentes (span de caracteres, texto, candidatos y estado por componente).
- Extracción de cantidades del texto: duración en minutos, números, tiempos en horas y minutos ("2 h 30 min", "2,5 godz.").
- Detección de atributos faltantes que impiden asignar un código concreto: duración de la anestesia, número de stents, número de vasos, número de catéteres, entre otros.
- Reconocimiento de líneas sin procedimiento: cancelaciones, pacientes que no acuden, tareas administrativas (duplicados, CD, traducción, parking).
- Expansión de abreviaturas clínicas polacas y restauración de diacríticos en texto escrito sin ellos.
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto libre.

## Casos de uso

- Codificación de tarifarios y cenniks de centros sanitarios: el modelo recibe cada partida del tarifario y devuelve el código ICD-9 PL con estado y candidatos, lo que permite automatizar la mayor parte de la codificación y limitar la revisión manual a las líneas con estado needs_review.
- Facturación de procedimientos a la NFZ: a partir de las líneas de una orden médica o de un informe, el router asigna códigos y marca explícitamente las líneas no facturables (no_procedure) y las que requieren datos adicionales (category_only con missing_attributes), reduciendo rechazos por codificación incorrecta.
- Normalización de pruebas de laboratorio: abreviaturas como TSH o Krea se expanden y se mapean al código correspondiente, lo que permite homogeneizar catálogos de laboratorio heterogéneos antes de integrarlos en un sistema de información.
- Precodificación asistida para codificadores humanos: el estado needs_review y la lista ordenada de candidatos con puntuaciones convierten al modelo en una herramienta de sugerencia que el codificador confirma o corrige, manteniendo la responsabilidad final en la persona.
- Desambiguación de procedimientos múltiples en una sola línea: entradas como "gastroskopia z biopsją oraz kolonoskopia" se dividen en componentes con candidatos independientes, lo que evita perder uno de los dos códigos facturables.
- Control de coherencia en auditorías de facturación: las reglas cuantitativas detectan códigos incompatibles con la duración de anestesia o el número de stents declarados, lo que sirve para señalar posibles errores antes de la presentación.
- Despliegue en entornos con hardware limitado: al ejecutarse solo en CPU con ONNX int8 y unos 2 GB de RAM, puede integrarse en servidores de un centro sanitario sin GPU ni dependencias de PyTorch.

## Benchmarks y rendimiento

El conjunto de evaluación tiene 959 líneas en cuatro partes: 660 líneas inequívocas (3 formulaciones por código, incluidas parejas de códigos que difieren en una sola característica y códigos dependientes de tiempo y cantidad), 100 nombres de categoría, 100 líneas con dos procedimientos y 99 líneas sin procedimiento. Los códigos del conjunto de evaluación no se usaron para calibrar los umbrales. Los intervalos son del 95% de Wilson; para errores es relevante la cota superior.

| Criterio | Resultado | k / n | Intervalo 95% | TF-IDF n-gramas | BM25 |
|---|---|---|---|---|---|
| Líneas inequívocas: código correcto en 1.ª posición | 95,8% | 632 / 660 | 93,9% – 97,0% | 67,3% | 48,9% |
| Líneas inequívocas: código correcto en el top 5 | 99,4% | 656 / 660 | 98,5% – 99,8% | 87,9% | 67,7% |
| Líneas inequívocas: proporción con estado matched | 75,6% | 499 / 660 | 72,2% – 78,7% | – | – |
| Código erróneo entre los matched | 1,0% | 5 / 499 | 0,4% – 2,3% | – | – |
| Códigos cuyas 3 formulaciones tienen el código correcto en 1.ª posición | 91,4% | 201 / 220 | 86,9% – 94,4% | 43,6% | 23,6% |
| Nombres de categoría: categoría correcta en el campo category | no disponible (truncado en la información) | – | – | – | – |

No se han publicado en la información disponible resultados para las partes de dos procedimientos ni de líneas sin procedimiento, ni cifras de latencia o throughput.

## Requisitos de hardware

- Inferencia exclusivamente en CPU mediante ONNX Runtime; no requiere GPU ni PyTorch.
- RAM estimada: aproximadamente 2 GB para los pesos int8 y el índice de códigos.
- GPU: no aplicable; el paquete no está pensado para aceleración por GPU.
- Cabe en cualquier equipo de consumo con al menos 2 GB de RAM libre; el parámetro threads de ICD9Router permite ajustar el paralelismo.
- Despliegue: paquete Python con onnxruntime, tokenizers, numpy, scikit-learn, openpyxl y huggingface_hub; se descarga con snapshot_download y se importa el módulo router.
- Paso previo obligatorio: construir el índice de códigos una vez con build_index.py a partir del XLSX oficial ICD-9 PL 5.91 de la NFZ (unos minutos en CPU), ya que el paquete no incluye los textos del diccionario.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Códigos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pl-med-icd9-router | Bi-encoder + cross-encoder + reglas, ONNX int8 CPU | ICD-9 PL (7.993 códigos hoja) | no disponible | apache-2.0 | Hugging Face |
| TF-IDF n-gramas (línea base del propio benchmark) | Recuperación léxica | ICD-9 PL | no aplica | no aplica | reproducible desde el paquete |
| BM25 (línea base del propio benchmark) | Recuperación léxica | ICD-9 PL | no aplica | no aplica | reproducible desde el paquete |

No se dispone en la información proporcionada de otros modelos públicos comparables especializados en codificación ICD-9 PL; las dos alternativas incluidas son las líneas base léxicas evaluadas por el propio autor, sobre las que el router mejora de forma clara (95,8% frente a 67,3% y 48,9% en precisión en primera posición).

## Limitaciones y advertencias

- Modelo monolingüe: solo procesa texto en polaco; no se ha evaluado su comportamiento en otros idiomas.
- No incluye los textos del diccionario: es imprescindible construir el índice con el XLSX oficial de la NFZ 5.91, lo que introduce una dependencia de la disponibilidad y versión de ese fichero.
- El 24,4% de las líneas inequívocas no recibe estado matched y requiere revisión humana; el sistema está diseñado como asistencia, no como sustitución del codificador.
- Aunque el error entre las líneas matched es bajo (1,0%), existe y conviene mantener un muestreo de control sobre las decisiones automáticas.
- La evaluación cubierta en la información disponible se limita a las líneas inequívocas; no hay cifras publicadas para procedimientos múltiples ni para líneas sin procedimiento.
- Riesgo de alucinación no aplicable en el sentido generativo (no produce texto libre), pero sí de asignación incorrecta de códigos en entradas ambiguas o mal formadas.
- La calibración de umbrales se hizo sobre conjuntos de validación con códigos distintos del conjunto de evaluación; el rendimiento puede degradarse con vocabulario o jerga institucional no representados.
- Licencia apache-2.0, que permite uso comercial; no obstante, el uso en facturación sanitaria está sujeto a la normativa aplicable y a la validación por parte del proveedor.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de adopción en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medalion-tech/pl-med-icd9-router
- Modelo base del bi-encoder: https://huggingface.co/OPI-PIB/pl-ModernBERT-large
- Modelo base del cross-encoder: https://huggingface.co/jhu-clsp/mmBERT-base
- Diccionario ICD-9 PL de la NFZ (ficheros oficiales): https://nfz.gov.pl/dla-swiadczeniodawcy/slowniki/pliki-icd-9-pl/
