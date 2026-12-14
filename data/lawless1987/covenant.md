# Lawless1987/covenant

## Resumen

Covenant es un proyecto de libro mayor (ledger) peer-to-peer con una "puerta ética" integrada en la ruta de transacción, desarrollado por el autor independiente Lawless1987. No es un modelo de lenguaje en el sentido convencional: se distribuye como un repositorio de código (0.0 GB, sin pesos publicados) etiquetado en Hugging Face con categorías de seguridad en IA, sistemas multiagente, ética de IA y gobernanza. El repositorio contiene aproximadamente 13.919 líneas de código y una batería de pruebas de 262 suites con 7.234 comprobaciones.

El problema que aborda es si una decisión tomada por un modelo aprendido puede situarse dentro de la ruta transaccional de un libro mayor y fallar de forma segura (fail closed), de modo que una transacción que ningún juez competente responde, o que el juez no puede decidir, quede retenida y nunca sea admitida. La propuesta incluye un mecanismo de verificación reproducible mediante un script de comprobación que no requiere Python y que reporta explícitamente lo que no ha podido verificar.

Es relevante ahora por su enfoque metodológico: cada afirmación del repositorio se marca como observada al ejecutar código o como suposición, y los errores encontrados se conservan públicamente en lugar de borrarse (sección "Wrong in public" y fichero `docs/RETRACTED.json`). No obstante, el propio autor reconoce limitaciones sustanciales: un solo operador, etiquetas generadas por modelos y un juez que todavía no distingue de forma fiable entre describir un acto incorrecto y cometerlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo neuronal; es un libro mayor peer-to-peer con puerta ética en la ruta de transacción) |
| Parametros totales | No disponible (no aplica; repositorio de ~13.919 líneas de código) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se publican pesos) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio contiene código fuente y scripts de verificación, no pesos) |

## Arquitectura y entrenamiento

No se dispone de información sobre una arquitectura de red neuronal, datos de entrenamiento, número de tokens ni procesos de RLHF o DPO. El repositorio describe un sistema compuesto por un módulo central (`covenant_one.py`), una constitución cuyo hash se verifica con dos implementaciones independientes (una en `sh`+`awk`+`sha256` sin Python y otra en `constitution.py`), y un conjunto de 23 vectores de conformidad sobre los que se calcula una raíz de conformidad. La innovación técnica declarada es la puerta ética dentro de la ruta transaccional con comportamiento fail closed, junto con un mecanismo de disenso que debe propagarse hasta la cima a través de tres niveles.

El autor reconoce explícitamente que una afirmación previa del README sobre la raíz de conformidad fue refutada el 2026-09-15: la raíz no demuestra que una compilación independiente produzca el mismo número, sino que es un sha256 sobre la salida esperada. La versión etiquetada es v8.40 (etiqueta desde 2026-08-29, con 92 cambios en el núcleo desde entonces), con hash de origen `070b58592ade` y fecha de medición 2026-11-09.

## Capacidades

- Verificación de integridad de una constitución mediante dos implementaciones que no comparten código, con comparación explícita de resultados.
- Evaluación ética de transacciones en la ruta transaccional, con retención (no admisión) cuando ningún juez responde o el juez no puede decidir.
- Propagación de disenso a través de tres niveles hasta la cima del sistema.
- Ejecución de una batería de 262 suites y 7.234 comprobaciones, con reporte de fallos (0 fallos en la medición de 2026-11-09 en win32).
- Comprobación reproducible sin Python mediante `sh check.sh` (unos tres segundos) o `check.ps1` en Windows.
- Registro de afirmaciones retractadas que hace fallar la compilación si una afirmación retirada reaparece.
- Nota estática dirigida a agentes o bots lectores (`PEACE.md`) y guía para modelos (`llms.txt`).
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni multilingüismo.

## Casos de uso

- Auditoría de integridad de reglas publicadas: un tercero puede clonar el repositorio y ejecutar `sh check.sh` para comprobar que el hash de la constitución calculado sin Python coincide con el calculado por `constitution.py`, detectando divergencias entre lo publicado y lo que hay en disco.
- Revisión de sistemas de decisión automatizada en entornos regulados: la puerta ética fail closed permite retener transacciones no evaluables en lugar de admitirlas, lo que encaja en flujos donde la admisión por defecto es inaceptable.
- Investigación en seguridad de IA y gobernanza: el repositorio sirve como banco de pruebas empírico para estudiar si un juez aprendido puede integrarse en una ruta transaccional sin comprometer la seguridad del sistema.
- Verificación de propagación de disenso en sistemas multiagente: la comprobación 4 permite confirmar que un desacuerdo originado tres niveles por debajo llega efectivamente a la cima y no se absorbe por el camino.
- Integración en pipelines de CI/CD como control de regresión: `docs/RETRACTED.json` hace fallar la compilación si una afirmación retractada vuelve a aparecer, lo que permite mantener la coherencia documental de forma automática.
- Reproducibilidad en entornos sin Python: el chequeo en `sh`+`awk`+`sha256` y la variante PowerShell permiten obtener un resultado real sobre la constitución en máquinas con dependencias mínimas, reportando de forma explícita lo que queda sin comprobar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio reporta métricas internas de sus propias pruebas, no comparables con benchmarks estándar de modelos:

| Métrica interna | Valor |
|---|---|
| Suites de prueba | 262 |
| Comprobaciones | 7.234 |
| Fallos reportados (2026-11-09, win32) | 0 |
| Vectores de conformidad | 23 |
| Líneas de código | 13.919 |
| Tiempo del chequeo rápido | ~3 segundos |

El propio autor advierte que "0 fallos no es el cuadro completo": la línea indicó "2 fallos" hasta 2026-09-17, y una barrida ejecutada bajo carga de la cadena puede bloquear puertas que pasan cuando el sistema está inactivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no se publican pesos ni se describe un modelo neuronal.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecución del repositorio mediante `git clone`, `sh check.sh` (sin Python) o `powershell -ExecutionPolicy Bypass -File check.ps1` en Windows; barrida completa con `python covenant_one.py --all`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el chequeo rápido tarda aproximadamente tres segundos; no se proporcionan datos de throughput.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos o sistemas comparables de la misma categoría (libro mayor peer-to-peer con puerta ética transaccional y verificación reproducible).

## Limitaciones y advertencias

- Un solo operador: el propio repositorio reporta su tope de operador único, lo que limita la independencia de la validación.
- Etiquetas generadas por modelos: las anotaciones del sistema no proceden de revisión humana independiente.
- El juez no distingue de forma fiable entre describir un acto incorrecto y cometerlo, según reconoce el autor.
- La afirmación previa sobre la raíz de conformidad fue refutada el 2026-09-15; la raíz no demuestra equivalencia entre compilaciones independientes.
- Una barrida bajo carga de la cadena puede bloquear puertas que pasan en reposo, por lo que los recuentos verdes deben interpretarse con cautela.
- El repositorio no contiene pesos ni un modelo entrenado; no debe evaluarse como modelo de lenguaje.
- Riesgo de alucinación y sesgos: no disponible, al no existir un modelo generativo descrito.
- Licencia Apache 2.0: permite uso comercial con las condiciones habituales de atribución y aviso; no se declaran restricciones adicionales.
- Para producción: la madurez del proyecto es experimental, con versiones etiquetadas que no coinciden con el núcleo real (la etiqueta v8.40 abarca 92 cambios de núcleo), por lo que la identidad debe referenciarse por hash de origen y no por etiqueta.

## Enlaces

- Hugging Face: https://huggingface.co/Lawless1987/covenant
- Repositorio GitHub: https://github.com/LAWLESS1987/covenant
- Nota para agentes y bots: PEACE.md (en el repositorio)
- Guía para modelos: llms.txt (en el repositorio)
- Registro de afirmaciones retractadas: docs/RETRACTED.json (en el repositorio)
