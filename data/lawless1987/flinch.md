# Lawless1987/flinch

## Resumen

Flinch no es un modelo de lenguaje, sino un repositorio de Hugging Face que actúa como copia de dos registros de investigación sobre comportamiento de IA: `flinch-record` y `grokflinch`. Lo publica el usuario Lawless1987 y su contenido consiste en ficheros de transcripciones, manifiestos de integridad (SHA-256) y scripts de verificación (`research_grade.py`) que auditan dichos registros. No incluye pesos, tokenizador ni configuración de inferencia.

El repositorio se creó el 14 de noviembre de 2026 y se actualizó el 22 de diciembre de 2026. Su propósito es conservar, lado a lado, dos registros públicos de un mismo patrón de comportamiento, cada uno en su propia carpeta porque 11 de sus rutas comparten nombre y no pueden convivir en una raíz común. La model card insiste en que este repositorio no es el lugar de registro oficial: cada repositorio fuente mantiene su historial, su libro de retractaciones y sus comprobaciones.

Es relevante ahora porque forma parte de una pila de herramientas de auditoría de sistemas multiagente (covenant, threefold, contradiction-probe, flinch-observability, spiking-experiments, Sentinel-Witness) orientada a la construcción y verificación honesta de sistemas de inteligencia múltiple. Para desarrolladores e investigadores, Flinch debe entenderse como material documental y de trazabilidad, no como un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de aprendizaje automatico; es un repositorio de registros de investigacion) |
| Parametros totales | no disponible (no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio contiene Markdown, JSON, Python y manifiestos SHA-256) |

## Arquitectura y entrenamiento

No aplica: Flinch no tiene arquitectura de red neuronal ni proceso de entrenamiento. Su estructura es la de un repositorio Git con dos carpetas (`flinch-record/` y `grokflinch/`) que copian dos repositorios de GitHub en commits concretos (`f3d7364` y `0249391`, ambos del 20 de noviembre de 2026) y que posteriormente recibieron actualizaciones en `MANIFEST.sha256` y `research_grade.py` el 5 de diciembre de 2026 para coincidir con `flinch-record c56ec68` y `grokflinch e975ab9`.

El historial se construyó con un primer commit sin padres (`868f0b9`) y un merge posterior de tres padres que incorpora 24 commits (13 de `flinch-record` y 11 de `grokflinch`). Cada carpeta incluye su propia comprobación de auditabilidad ejecutable con `python -I research_grade.py`: 43 de 43 comprobaciones en `flinch-record` y 57 de 57 en `grokflinch` a fecha 22 de diciembre de 2026 (39 de 39 y 53 de 53 el día de la copia). El workflow `.github/workflows/tests.yml` ejecuta ambas comprobaciones. Un resultado en verde significa que cada carpeta coincide con su manifiesto y su libro de retractaciones, no que los registros sean correctos.

## Capacidades

- Almacenamiento y preservación de transcripciones y registros de sesión de comportamiento de IA.
- Verificación de integridad mediante manifiestos SHA-256 (`MANIFEST.sha256`).
- Auditoría automática mediante scripts en Python (`research_grade.py`) con recuento explícito de comprobaciones superadas.
- Trazabilidad de historial Git con commits, fechas y autores originales de los repositorios fuente.
- Soporte de libro de retractaciones (`docs/RETRACTED.json`) para documentar afirmaciones retiradas.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Auditoría de integridad de registros de investigación: ejecutar `python -I research_grade.py` dentro de cada carpeta para comprobar que los ficheros coinciden con el manifiesto SHA-256 y el libro de retractaciones antes de citar un resultado en un artículo o informe.
- Reproducción de trazabilidad histórica: usar `git log f3d7364` o `git log 0249391` para recorrer el historial original de cada registro, ya que `git log -- flinch-record/README.md` se detiene en el commit de copia.
- Referencia en publicaciones sobre comportamiento de IA: citar las transcripciones de `flinch-record` y `grokflinch` como material documental de pruebas preregistradas y puntuadas a ciegas.
- Comparación lado a lado de dos registros del mismo patrón: la disposición en dos carpetas permite diffear ambos registros sin conflictos de rutas compartidas (`README.md`, `LICENSE`, `research_grade.py`, entre otras).
- Integración en pipelines de CI: el workflow `.github/workflows/tests.yml` del repositorio raíz ejecuta ambas comprobaciones, de modo que un fallo de integridad rompe la build.
- Formación y metodología de auditoría: usar los scripts y manifiestos como plantilla para diseñar verificaciones de integridad en otros proyectos de investigación con registros de sesión.
- Base para composición con el resto de la pila: combinar estos registros con `flinch-observability`, `contradiction-probe` o `covenant` para auditar sistemas multiagente, teniendo en cuenta que cada pieza es usable de forma independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento verificable es el recuento de comprobaciones de auditabilidad: 43 de 43 en `flinch-record` y 57 de 57 en `grokflinch` a 22 de diciembre de 2026.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos ni requiere GPU.
- GPU recomendadas: no aplica; cualquier CPU es suficiente para ejecutar los scripts de verificación.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: no aplica como modelo; el material se consume clonando el repositorio y ejecutando `python -I research_grade.py` en cada carpeta, o mediante el workflow de GitHub Actions.
- Latencia y throughput estimados: no disponibles; las comprobaciones son scripts de Python sobre ficheros de texto y manifiestos SHA-256, sin cargas de inferencia.

## Comparativa con modelos similares

No disponible. Flinch no pertenece a ninguna categoría de modelo de lenguaje y no se han identificado alternativas comparables en la información proporcionada. Dentro de la propia pila del autor, las piezas relacionadas son:

| Repositorio | Tipo | Relación con Flinch |
|---|---|---|
| `flinch-record` | Registro de sesión | Fuente copiada en `flinch-record/`; mantiene su propio historial y libro de retractaciones |
| `grokflinch` | Registro de sesión | Fuente copiada en `grokflinch/`; mantiene su propio historial y libro de retractaciones |
| `flinch-observability` | Protocolo, detector y controles | No incluido en esta copia; vive en su propio repositorio |
| `contradiction-probe` | Instrumento de medición | Pieza complementaria de la misma pila de auditoría |
| `covenant` | Núcleo gobernado multiagente | Pieza complementaria; los registros de ejecución están en `signed-run-records` |

## Limitaciones y advertencias

- No es el lugar de registro oficial: donde una fuente y esta copia difieran, la fuente es la correcta y la copia está desactualizada.
- No añade hallazgos, afirmaciones ni mediciones nuevas; es exclusivamente una copia.
- No incluye el trabajo de observabilidad (protocolo, detector y controles) que el autor menciona en la descripción de GitHub; ese material vive en `flinch-observability`.
- Los workflows internos de las carpetas no se ejecutan en este repositorio, porque GitHub solo ejecuta workflows en la raíz.
- Un resultado en verde en `research_grade.py` solo certifica coincidencia con el manifiesto y el libro de retractaciones, no la validez de los registros.
- El repositorio se creó vacío el 14 de noviembre de 2026 y no recibió commits hasta el 21 de noviembre; los estados del 14 de noviembre no se usaron porque ambos README contenían una frase sobre `spiking-experiments` que ese repositorio había retirado el 9 de noviembre (entrada SE-R2).
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios, sin garantía. Al no haber pesos ni modelo, las restricciones de uso de IA no aplican.
- No se dispone de información sobre sesgos, riesgo de alucinación, cobertura idiomática ni rendimiento, al no tratarse de un modelo de lenguaje.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso externo ni de revisión por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Lawless1987/flinch
- Repositorio fuente `flinch-record`: https://github.com/LAWLESS1987/flinch-record
- Repositorio fuente `grokflinch`: https://github.com/LAWLESS1987/grokflinch
- `flinch-observability` (GitHub): https://github.com/LAWLESS1987/flinch-observability
- `signed-run-records` (GitHub): https://github.com/LAWLESS1987/signed-run-records
- `covenant` (Hugging Face): https://huggingface.co/Lawless1987/covenant
- `threefold` (Hugging Face): https://huggingface.co/Lawless1987/threefold
- `threefold-memory` (Hugging Face): https://huggingface.co/Lawless1987/threefold-memory
- `contradiction-probe` (Hugging Face): https://huggingface.co/Lawless1987/contradiction-probe
- `flinch-observability` (Hugging Face): https://huggingface.co/Lawless1987/flinch-observability
- `flinch-record` (Hugging Face): https://huggingface.co/Lawless1987/flinch-record
- `grokflinch` (Hugging Face): https://huggingface.co/Lawless1987/grokflinch
- `spiking-experiments` (Hugging Face): https://huggingface.co/Lawless1987/spiking-experiments
- `Sentinel-Witness` (Hugging Face): https://huggingface.co/Lawless1987/Sentinel-Witness
