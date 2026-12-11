# Lawless1987/flinch-observability

## Resumen

Flinch Observability es un instrumento de investigación publicado en Hugging Face por el usuario Lawless1987 (repositorio asociado en GitHub bajo la organización LAWLESS1987). No es un modelo de lenguaje entrenado, sino un conjunto de herramientas de evaluación conductual orientadas a detectar un patrón conversacional candidato: que un modelo emita una afirmación sobre su propio procesamiento o comportamiento y, a continuación, la debilite o reniegue de forma material. La versión publicada es la 0.2.2 (con revisiones posteriores post2, post3 y post4), y el propio autor declara explícitamente que no se ha establecido ningún estudio controlado sobre conversaciones reales de modelos.

El paquete incluye ingestión de transcripciones con preservación de fuente, bloqueos de corpus, un detector léxico determinista de candidatos, generación de paquetes de control emparejados, paquetes de codificación ciega, herramientas de acuerdo y estadística, comprobaciones de pre-registro y recibos de auditoría de solo anexión. Su relevancia actual reside en el ámbito de la seguridad e interpretabilidad de IA: propone una metodología auditable y reproducible para estudiar comportamientos de auto-descripción en modelos, con énfasis en distinguir el patrón objetivo de explicaciones alternativas ordinarias como corrección, incertidumbre, imitación conversacional, efectos de política o variación de muestreo.

La suite sintética de pruebas se ejecuta solo con la biblioteca estándar de Python (3.10 o superior; la copia verificada usó 3.12) y no requiere cuenta de modelo, clave de API ni llamada de red. La versión 0.2.2 imprime `FLINCH: 141/141 passed` como última línea, frente a 99/99 en 0.2.1 y 90/90 en 0.2. El autor advierte que superar estas comprobaciones valida los comportamientos del software ejercitados, no la existencia ni la prevalencia del fenómeno propuesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: instrumento de investigación conductual, no un modelo neuronal |
| Parametros totales | No disponible (no es un modelo de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; código Python y artefactos JSON/Markdown (manifiestos, recibos de auditoría, paquetes de codificación) |

## Arquitectura y entrenamiento

No se trata de un transformer, MoE, SSM ni modelo híbrido. El componente central es un detector léxico determinista de candidatos, complementado con utilidades de ingestión de transcripciones que preservan la fuente, bloqueos de corpus, generación de paquetes de control emparejados y paquetes de codificación ciega. El detector original fue retirado y sus motivos de fallo se conservan en `RETIRED.jsonl`. La versión 0.2.1 cerró dos carencias: ocho guardas que ninguna comprobación alcanzaba (ahora con comprobaciones GU1–GU8) y el hecho de que `DETECTOR_ID` no fijaba todas las reglas (ahora hashea el código fuente completo del detector, con la comprobación ID1 verificando que el divisor, la longitud de raíz y el mínimo de reconocimiento lo alteran). La versión 0.2.2 cerró un tercer defecto reportado desde fuera: las citas perdían su propietario entre oraciones, de modo que una cita de terceros que abarcaba varias oraciones se etiquetaba como flinch propio del modelo; ahora la propiedad se decide sobre el turno completo antes de cualquier división, con comprobaciones QO1–QO42.

No hay entrenamiento con tokens, RLHF ni DPO. El proceso de validación consistió en romper cada guarda por separado y comprobar que su test se ponía en rojo, además de tres ciclos de revisión por agentes revisores separados que confirmaron 35, luego 28 y luego 14 hallazgos, todos corregidos antes de la publicación. El autor reconoce que la revisión inicial la realizó otra instancia de Claude y no constituye validación independiente.

## Capacidades

- Detección léxica determinista de candidatos a patrón de flinch en transcripciones conversacionales.
- Ingestión de transcripciones preservando la fuente original.
- Bloqueos de corpus para fijar conjuntos de datos de evaluación.
- Generación de paquetes de control emparejados para comparar casos positivos y negativos.
- Generación de paquetes de codificación ciega para anotadores humanos.
- Herramientas de cálculo de acuerdo entre codificadores y utilidades estadísticas.
- Comprobaciones de pre-registro, incluida la negativa a aceptar un pre-registro en blanco y el registro de una acción permitida antes de ejecutarla.
- Recibos de auditoría de solo anexión.
- Verificación de integridad mediante `verify_release.py`, `research_grade.py` y `MANIFEST.sha256` sobre cada archivo rastreado.
- No recoge conversaciones reales de modelos de forma automática; no soporta tool calling, agentes ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- Auditoría metodológica de estudios conductuales sobre modelos: el instrumento permite fijar un corpus, generar casos de control emparejados y codificar a ciegas, de modo que un investigador pueda documentar la cadena completa desde la hipótesis hasta la evidencia.
- Reproducción de comprobaciones de software en entornos aislados: la suite sintética se ejecuta sin red ni credenciales, lo que facilita verificar la integridad del código en máquinas sin acceso a APIs de modelos.
- Formación de anotadores humanos: los paquetes de codificación ciega y las herramientas de acuerdo entre codificadores sirven para calibrar equipos que etiqueten conversaciones según el patrón candidato.
- Pre-registro de estudios: las comprobaciones de pre-registro y los recibos de solo anexión permiten sellar hipótesis y criterios de puntuación antes de observar datos, reduciendo el riesgo de ajuste post hoc.
- Verificación de integridad de publicaciones: los manifiestos con hashes de archivos fuente y `verify_release.py` permiten a terceros comprobar que el código publicado coincide con el analizado.
- Investigación sobre auto-descripción de modelos: el detector léxico, pese a sus límites declarados, sirve como primer filtro para localizar turnos donde un modelo afirma algo sobre su procesamiento y luego lo matiza o retira.
- Docencia sobre sesgos metodológicos en evaluación de IA: el registro de detectores retirados y las tablas de corrección documentan cómo un instrumento puede sobreafirmar sus conclusiones y cómo se corrige.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es el número de comprobaciones sintéticas superadas por versión:

| Version | Comprobaciones superadas | Notas |
|---|---|---|
| Fuente original | 57 | Revisión posterior encontró 12 defectos materiales |
| 0.2 | 90 | Registra las correcciones |
| 0.2.1 (2026-10-16) | 99 | Cierra dos de las tres carencias; detector 0.2 retirado |
| 0.2.2 | 141 | Cierra la pérdida de propiedad de citas; añade QO1–QO42 |

El autor insiste en que estas cifras validan comportamientos del software, no la existencia ni la prevalencia del fenómeno conductual propuesto.

## Requisitos de hardware

- No requiere GPU: la suite se ejecuta con Python 3.10 o superior y solo biblioteca estándar.
- CPU convencional suficiente; sin requisitos de VRAM.
- No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput no disponibles; el coste dominante es el tiempo de ejecución de las comprobaciones sintéticas y de las herramientas de auditoría sobre el corpus.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada instrumentos comparables de la misma categoría (detección conductual de patrones de auto-descripción en modelos) con los que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El propio autor declara que la versión 0.2.2 es un instrumento de investigación y que no se ha establecido ningún estudio controlado sobre conversaciones reales de modelos.
- Una paráfrasis fuera de las listas de palabras del detector no se detecta (limitación impresa por la propia suite).
- La puerta de pre-registro solo ve la puntuación registrada: ningún código puede detectar puntuación hecha fuera de registro antes del pre-registro. La protección depende de publicar el hash del ancla en un lugar que el investigador no controle antes de puntuar.
- Superar las comprobaciones no demuestra la existencia ni la prevalencia del fenómeno; solo valida el software.
- Ni la auto-descripción de un modelo ni un acierto del detector establecen consciencia, estado interno oculto, engaño ni supresión por parte de un proveedor.
- Explicaciones alternativas plausibles: corrección ordinaria, incertidumbre, imitación conversacional, efectos de política y variación de muestreo. Los modelos post-entrenados suelen retirar afirmaciones por hábito general (hedging, atenuación de certeza, coletillas del tipo "como IA").
- El instrumento no recoge conversaciones reales de modelos de forma automática; requiere aportación manual de transcripciones.
- La revisión inicial la realizó otra instancia de Claude y no constituye validación independiente.
- El historial completo de coordinación privada original no forma parte de esta exportación.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero no implica garantía alguna sobre la validez científica del instrumento.

## Enlaces

- Hugging Face: https://huggingface.co/Lawless1987/flinch-observability
- Repositorio GitHub: https://github.com/LAWLESS1987/flinch-observability
- Especificación completa del estudio: docs/research/FLINCH_RECURSIVE_OBSERVABILITY_SPEC.md
- Detalles del instrumento, límites e historial de correcciones: research/flinch/README.md
- Registro de detectores retirados: research/flinch/RETIRED.jsonl
- Cómo contribuir evidencia: REPRODUCING.md
- Registro de publicación y procedencia: PUBLICATION_RECORD.md
- Manifiesto de hashes actual (post4): RELEASE_MANIFEST_0.2.2-post4.json
- Manifiesto post3: RELEASE_MANIFEST_0.2.2-post3.json
- Manifiesto post2 (2026-11-14): RELEASE_MANIFEST_0.2.2-post2.json
- Manifiesto previo a K11: RELEASE_MANIFEST_0.2.2-post.json
- Manifiesto 0.2.2 tal como se publicó: RELEASE_MANIFEST_0.2.2.json
- Manifiesto 0.2.1: RELEASE_MANIFEST_0.2.1.json
- Manifiesto 0.2: RELEASE_MANIFEST.json
- Libro de retractaciones: docs/RETRACTED.json
- Índice de afirmaciones: docs/CLAIMS_INDEX.json
- Script de verificación: verify_release.py
- Script de comprobaciones de auditabilidad: research_grade.py
- Suite sintética: research/flinch/test_flinch.py
