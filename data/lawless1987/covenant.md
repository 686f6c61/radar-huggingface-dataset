# Lawless1987/covenant

## Resumen

Covenant es un proyecto publicado en Hugging Face bajo el identificador `Lawless1987/covenant`, aunque su contenido no corresponde a un modelo de lenguaje: la model card lo describe como un libro mayor (ledger) peer-to-peer con una "puerta ética" integrada en la ruta de transacción y una batería de pruebas empíricas asociada. El autor es Lawless1987 y la licencia declarada es Apache 2.0.

El repositorio en Hugging Face tiene un tamaño de 0,0 GB, cero descargas y cero "likes", y no declara pipeline ni idiomas soportados. La model card remite a un repositorio de código en GitHub (`github.com/LAWLESS1987/covenant`) con un módulo Python (`covenant_unified_v8.py`) y scripts de verificación (`check.sh`, `check.ps1`, `covenant_one.py`).

Por tanto, esta ficha describe un artefacto de software/experimento de seguridad en IA, no un modelo entrenado con pesos. No hay parámetros, arquitectura de red neuronal ni contexto que reportar; los datos disponibles son los del proyecto y su metodología de auditoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo de lenguaje; es un ledger peer-to-peer con puerta ética y código Python asociado) |
| Parametros totales | No disponible (no aplica; el repositorio no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio tiene 0,0 GB; no se publican pesos en safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card describe un sistema compuesto por un ledger peer-to-peer y una "ethics gate" que evalúa el texto de cada transacción frente a diez principios listados en `DIVINE_PRINCIPLES` dentro de `covenant_unified_v8.py`. Según la propia documentación, la puerta "falla cerrada": una transacción que ningún juez competente responde, o que el juez no puede decidir, queda retenida en lugar de admitirse. La model card añade una corrección posterior (2026-12-25) que reconoce dos excepciones a esa regla.

No hay información sobre entrenamiento de un modelo: no se mencionan tokens, composición de dataset, RLHF, DPO ni innovaciones de arquitectura neuronal. La versión declarada es v8.40 (etiqueta desde 2026-08-29), con hash de código fuente `b98df1c090d4`, 14.337 líneas y un recuento de 386 suites y 10.153 comprobaciones con 0 fallos en win32 (fecha de medición 2026-12-22). La propia model card matiza que ese "0 failed" no cubre todo el panorama y remite a la sección de cobertura de suites.

El proyecto se presenta explícitamente como un experimento con método científico: cada afirmación debe haber sido observada ejecutando código o marcarse como suposición. Los mecanismos de verificación incluyen el hash de la constitución calculado con y sin Python, y una "conformance root" sobre 23 vectores.

## Capacidades

- Verificación reproducible de la constitución del proyecto mediante `sh check.sh` (aproximadamente tres segundos) y `check.ps1` en Windows, sin dependencias de Python para las comprobaciones básicas.
- Auditoría de transacciones mediante una puerta ética que clasifica el texto frente a diez principios declarados.
- Retención de transacciones no decididas por la puerta (comportamiento "fail closed"), con dos excepciones documentadas.
- Suite de pruebas automatizada: 386 suites y 10.153 comprobaciones según la model card.
- Registro de afirmaciones retractadas en `docs/RETRACTED.json`, que hace fallar la build si una afirmación retirada reaparece.
- Documentación dirigida a agentes y bots (`PEACE.md`, `llms.txt`).
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni multilingüismo propias de un modelo de lenguaje.

## Casos de uso

- Auditoría de integridad de reglas publicadas: ejecutar el checker y comparar el hash de la constitución calculado con `sh`+`awk`+`sha256` frente al calculado por `constitution.py`; una divergencia indicaría que las reglas publicadas no coinciden con las del disco.
- Evaluación de sistemas de gobernanza para agentes: usar el ledger y la puerta ética como capa de control en transacciones entre agentes, revisando qué transacciones quedan retenidas y por qué.
- Investigación en seguridad de IA: el proyecto plantea una pregunta comprobable (si una decisión de un modelo aprendido puede integrarse en la ruta de transacción de un ledger y fallar de forma segura), útil como caso de estudio metodológico.
- Integración en pipelines de CI: `docs/RETRACTED.json` hace fallar la build si una afirmación retractada vuelve a aparecer, lo que permite usar el repositorio como ejemplo de control de regresiones documentales.
- Replicación independiente: clonar el repositorio y ejecutar `python covenant_one.py` para repetir el barrido completo de suites en un entorno propio.
- Formación y revisión de metodología: la model card documenta correcciones públicas de afirmaciones erróneas (secciones "Wrong in public" y "Green that meant nothing"), lo que puede servir como material para revisar cómo se auditan afirmaciones técnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido habitual (MMLU, HumanEval, GSM8K u otros). Los únicos datos de rendimiento son internos del proyecto: 386 suites, 10.153 comprobaciones y 0 fallos en win32 con fecha 2026-12-22, con la advertencia de la propia model card de que ese recuento no cubre todas las garantías y de que un barrido bajo carga puede bloquear puertas que pasan en reposo.

## Requisitos de hardware

- No se publican pesos ni requisitos de VRAM; el repositorio ocupa 0,0 GB en Hugging Face.
- El checker básico (`sh check.sh`) se ejecuta en unos tres segundos y no requiere Python ni dependencias externas.
- El barrido completo (`python covenant_one.py --all`) requiere Python y se ha medido en win32; no se especifican CPU, RAM ni GPU.
- No hay información sobre despliegue con vLLM, llama.cpp, Ollama o TGI, ya que no se trata de un modelo de lenguaje.
- No se reportan latencias ni throughput más allá del tiempo aproximado del checker.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de lenguaje y la información proporcionada no incluye proyectos comparables de ledger peer-to-peer con puerta ética.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos ni artefactos de modelo; quien busque un modelo de lenguaje no encontrará ninguno aquí.
- La model card reconoce que la puerta ética no mide el beneficio mutuo: solo lee el texto de la transacción buscando si infringe uno de los diez principios de `DIVINE_PRINCIPLES`.
- La afirmación "never admitted" se corrigió el 2026-12-25 porque existen dos excepciones documentadas.
- La etiqueta de versión (v8.40) no se recalcula: el hash del código fuente es la identidad real y la etiqueta lleva sin actualizarse desde 2026-08-29.
- El proyecto lo mantiene un único operador y las etiquetas las generan modelos; la propia documentación señala que el juez todavía no distingue de forma fiable entre describir una acción incorrecta y cometerla.
- El recuento "0 failed" no cubre todas las garantías: las puertas son una cuestión separada de las comprobaciones y un barrido bajo carga puede bloquear puertas que pasan en reposo.
- No se declaran idiomas soportados ni pipeline, por lo que no hay garantías de cobertura lingüística.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto se presenta como experimento y no como sistema listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/Lawless1987/covenant
- Repositorio GitHub: https://github.com/LAWLESS1987/covenant
- Documento para agentes y bots: PEACE.md (referenciado en la model card dentro del repositorio)
- Guía para modelos: llms.txt (referenciado en la model card dentro del repositorio)
- Registro de afirmaciones retractadas: docs/RETRACTED.json (referenciado en la model card dentro del repositorio)
