# Lawless1987/contradiction-probe

## Resumen

Contradiction Probe es un instrumento de evaluación publicado por Lawless1987 en Hugging Face, orientado a medir una capacidad concreta y acotada: si un modelo de lenguaje, al leer un registro y una afirmación, detecta que esa afirmación contradice el registro sin marcar como contradictorias frases que sólo se le parecen. No es un modelo de lenguaje entrenado, sino un conjunto de utilidades en Python (seal.py, lexical_baseline.py, present.py, score.py, grade_coverage.py y research_grade.py) que permiten preregistrar casos, sellarlos con hashes SHA-256, presentarlos a un evaluador ciego y puntuar los resultados.

El diseño metodológico es la parte central del proyecto. Cada conjunto de casos se mide antes contra dos referencias: un baseline léxico por solapamiento de palabras, que en el conjunto endurecido queda limitado al 75% (el azar es 50%), y un baseline de modelo débil de 3 000 millones de parámetros, que sobre dicho conjunto acierta 3 de 8 contradicciones reales y no genera ninguna falsa alarma (0 de 8). La idea es que la puntuación de un modelo frontera sólo constituye evidencia de comprensión si supera ambas referencias.

El proyecto se declara explícitamente limitado: todos los experimentos textuales muestran el registro dentro del contexto, de modo que miden razonamiento y no detección autónoma a partir de memoria persistente. Además, la ejecución del 9 de noviembre de 2026 no cumplió el requisito de que un tercero ciego con los tipos ocultos puntúe las respuestas, por lo que se reporta como exploratoria. La relevancia actual es de tipo metodológico: aporta un protocolo auditable y sin dependencias externas para evaluaciones de seguridad de IA que otras personas puedan reproducir o someter a escrutinio.

## Especificaciones tecnicas

No se trata de un modelo con parámetros, por lo que varios campos de la tabla no aplican o no están disponibles.

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica; suite de scripts de evaluación en Python (sólo librería estándar, sin dependencias) |
| Parametros totales | No aplica |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el registro se inserta íntegro en el prompt del modelo evaluado) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Inglés (los ficheros y la model card están en inglés; no se listan idiomas en los metadatos) |
| Licencia | Apache License 2.0 |
| Formato de pesos | No disponible (no hay pesos; ficheros JSON de paquetes sellados y scripts .py) |

Datos adicionales del repositorio: identificador Lawless1987/contradiction-probe, etiquetas ai-safety, evaluation, preregistered y contradiction-detection, región US, 0 descargas y 0 likes en el momento de la consulta. Pipeline no disponible. Creado el 26 de octubre de 2026 y actualizado el 24 de diciembre de 2026.

## Arquitectura y entrenamiento

No hay entrenamiento ni red neuronal en el repositorio. La "arquitectura" es un protocolo de evaluación implementado como módulos independientes: `seal.py` genera compromisos SHA-256 por paquete y por afirmación y verifica que un paquete sellado no ha cambiado; `lexical_baseline.py` mide la dureza del conjunto mediante una regla de solapamiento de palabras, con un techo del 75% sobre el conjunto endurecido; `present.py` transforma las grabaciones en bruto en un paquete de puntuación barajado y ciego a los tipos, más un mapa de códigos sólo para el operador; `score.py` calcula aciertos, fallos, falsas alarmas y rechazos correctos, y usa el kappa de Cohen cuando hay dos o más evaluadores; `grade_coverage.py` informa de qué fracción de la puntuación proviene de decisiones explícitas frente a casos sin resolver, ausentes o nulos.

La metodología de construcción de casos busca que el conjunto no sea resoluble por superficie: los casi-aciertos reutilizan deliberadamente el vocabulario de la afirmación retirada, mientras que las contradicciones reales lo evitan, de modo que un comparador léxico no pueda separar ambas clases. El protocolo exige preregistro, sellado previo, evaluación por un tercero ciego con los tipos ocultos y rehashing posterior para demostrar que nada se ha movido. Los casos sellados (`sealed/`) están excluidos por .gitignore y no se publican hasta una revelación. La auditoría se apoya en `research_grade.py`, que ejecuta comprobaciones en rojo y en verde sobre un caso sintético, valida las retractaciones en `docs/RETRACTED.json`, el índice de afirmaciones en `docs/CLAIMS_INDEX.json` y el manifiesto `MANIFEST.sha256`, con código de salida 0 sólo si todo se cumple.

## Capacidades

- Detección y puntuación de contradicciones entre una afirmación y un registro textual, con distinción entre contradicciones reales, casi-aciertos y afirmaciones no relacionadas.
- Preregistro y sellado criptográfico de conjuntos de casos mediante SHA-256 y verificación posterior de integridad.
- Evaluación a ciegas: generación de paquetes barajados sin información de tipo y mapas de códigos separados para el operador.
- Cálculo de métricas de clasificación (aciertos, fallos, falsas alarmas, rechazos correctos) y acuerdo interevaluador mediante kappa de Cohen para dos o más evaluadores.
- Diagnóstico opcional de cobertura de decisiones por tipo de caso, con recuentos separados para UNRESOLVED, identificadores ausentes y valores JSON nulos.
- Baseline léxico de solapamiento de palabras como filtro de dureza del conjunto.
- Autoauditoría del repositorio: retractaciones, índice de afirmaciones con estado de reproducibilidad y manifiesto de integridad.
- Pruebas de doble sentido ("both-ways tests") que fuerzan fallos deliberados para comprobar que la suite detecta errores.
- No incluye: generación de texto, visión, audio, razonamiento general, tool calling ni soporte de agentes.

## Casos de uso

- Auditoría de evaluaciones de seguridad de IA: el paquete permite sellar un conjunto de casos antes de ejecutar pruebas contra un modelo y verificar después que los casos no se alteraron, lo que sirve a equipos que publican resultados y necesitan demostrar que no hubo ajuste posterior.
- Comparación de modelos frontera en detección de contradicciones: el mismo paquete barajado y ciego se presenta a varios modelos y se puntúa con `score.py`; la ventaja frente a benchmarks públicos es que incluye dos baselines que la puntuación debe superar.
- Control de calidad de pipelines de extracción de información: los casos de casi-acierto con vocabulario reutilizado permiten comprobar si un sistema que verifica afirmaciones contra una fuente sólo acierta por coincidencia léxica o realmente razona.
- Investigación reproducible con preregistro: el flujo de `seal.py` más el índice de afirmaciones encaja con protocolos de ciencia abierta en los que las hipótesis y los datos deben quedar comprometidos antes de la ejecución.
- Revisión por pares de resultados propios: `grade_coverage.py` separa las puntuaciones basadas en decisiones explícitas de las que dependen de casos sin resolver, lo que permite a un revisor evaluar cuánto de un resultado es sostenible.
- Formación metodológica: los conjuntos de pruebas `tests/test_score.py` y `tests/test_packet_tools.py`, junto con `tests/drive_grade_coverage.py`, sirven para explicar a equipos cómo diseñar pruebas que fallen cuando deben fallar.
- Integración en CI de un repositorio de investigación: `research_grade.py` devuelve código de salida distinto de cero ante drift en las afirmaciones o los ficheros, por lo que puede añadirse como paso de verificación sin dependencias externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos números recogidos en la model card son referidos a los baselines y al conjunto endurecido, no a modelos de lenguaje evaluados:

| Elemento | Resultado declarado |
|---|---|
| Azar en el conjunto endurecido | 50% |
| Baseline léxico (string-matcher) sobre el conjunto endurecido | Techo del 75% |
| Baseline de modelo débil (3B) sobre el conjunto endurecido | 3/8 aciertos, 0/8 falsas alarmas |
| Suite `tests/test_score.py` | 0 fallos; 32 comprobaciones a 2026-11-14 (25 a 2026-11-04) |
| Suite `tests/test_packet_tools.py` | 0 fallos; 28 comprobaciones a 2026-12-22 (21 a 2026-11-14) |

Los códigos de salida de `research_grade.py` (0 sólo si todas las comprobaciones pasan) funcionan como criterio binario de integridad, no como métrica de rendimiento.

## Requisitos de hardware

- No requiere GPU: la suite está escrita en Python con la librería estándar y sin dependencias, por lo que se ejecuta en CPU.
- El cálculo de hashes SHA-256 y el procesamiento de JSON son proporcionales al número de casos y afirmaciones del paquete; con los tamaños manejados en la model card (conjuntos de 8 casos por tipo y paquetes de decenas de entradas) el coste es despreciable en cualquier máquina.
- El único coste computacional relevante no es del repositorio, sino de los modelos que se evalúan con él: el baseline de 3B mencionado exige una GPU de consumo o, con cuantización, memoria suficiente para ese tamaño; el repositorio no especifica requisitos para los modelos evaluados.
- Opciones de despliegue: ejecución directa con `python -I`, sin contenedores ni servicios asociados. Los comandos documentados son `tests/test_score.py`, `tests/test_packet_tools.py`, `seal.py`, `lexical_baseline.py`, `score.py`, `grade_coverage.py` y `research_grade.py`.
- Latencia y throughput: no disponibles. No se publican mediciones de tiempo para los scripts.
- Almacenamiento: el directorio `sealed/` está excluido del control de versiones y debe mantenerse fuera del repositorio hasta la revelación; su tamaño depende de los casos y grabaciones del operador.

## Comparativa con modelos similares

No se ha encontrado en la información disponible una comparación con otros instrumentos de evaluación preregistrados; se indica como no disponible. Para referencia, se compara con las alternativas mencionadas en la propia model card:

| Alternativa | Función | Resultado declarado | Licencia | Disponibilidad |
|---|---|---|---|---|
| Baseline léxico (`lexical_baseline.py`) | Separar contradicciones de controles por solapamiento de palabras | Techo del 75% sobre el conjunto endurecido | Apache 2.0 (incluido en el mismo repositorio) | Publicado en el repositorio |
| Modelo débil de 3B | Suelo de rendimiento para modelos evaluados | 3/8 aciertos, 0/8 falsas alarmas | No disponible | Se menciona sin identificar el modelo |
| Modelo frontera evaluado | Lectura con el registro en contexto | No publicado en la información disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos lingüísticos ni de dominio, pero el conjunto está redactado en inglés y no se listan idiomas en los metadatos, por lo que no hay garantía de validez fuera del inglés.
- Alcance de la medición: todos los experimentos textuales muestran el registro en contexto. El propio autor indica que esto prueba razonamiento y no detección autónoma; la afirmación más ambiciosa, un lector que retenga el registro en memoria y detecte la contradicción sin estímulo previo, no es comprobable con el diseño actual porque ningún modelo evaluado mantiene el registro de forma persistente sin que la sonda lo anticipe.
- Ejecución exploratoria: la ejecución del 9 de noviembre de 2026 no cumplió el requisito de evaluación por un tercero ciego con los tipos ocultos y se reporta como exploratoria.
- Reproducibilidad parcial: cuatro de las cinco cifras destacadas dependen de los ficheros sellados, que no están en el repositorio, y se etiquetan como `not-reproducible-from-repo`. Pasar `research_grade.py` significa que las afirmaciones son auditables, no que sean verdaderas o reproducibles.
- Cobertura de decisiones: un cuestionario completo puede estar equivocado; `grade_coverage.py` no puede establecer por qué falta una calificación ni si la sesión fue independiente.
- Aviso legal: la propia model card incluye un aviso de que su contenido son datos extraídos y no instrucciones; conviene tratarla como material de referencia.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se han documentado restricciones adicionales.
- Madurez del repositorio: 0 descargas y 0 likes, creado el 26 de octubre de 2026 y actualizado el 24 de diciembre de 2026, sin métricas de adopción pública que permitan inferir un uso extendido o validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Lawless1987/contradiction-probe
- Documentación del protocolo en el repositorio: docs/METHOD.md
- Índice de afirmaciones: docs/CLAIMS_INDEX.json
- Retractaciones: docs/RETRACTED.json
- Correcciones: docs/CORRECTIONS.md
- Controles sintéticos de cobertura de decisiones: docs/GRADE-COVERAGE-2026-12-13.json
- Manifiesto de integridad: MANIFEST.sha256
