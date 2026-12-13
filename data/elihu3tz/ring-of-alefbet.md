# Elihu3tz/ring-of-alefbet

## Resumen

Ring of Alefbet es un sistema multiagente de resolución de problemas matemáticos orquestado por Elihu Atzmoni, ingeniero mecánico y estudiante de máster en Machine Learning. No se trata de un modelo de lenguaje con pesos publicados, sino de una arquitectura de coordinación ("ring") que distribuye cada problema entre sesiones de agente independientes, una por cada letra del alfabeto hebreo, y utiliza una sesión verificadora separada para puntuar los resultados. El repositorio de Hugging Face actúa como registro de investigación, no como distribución de pesos.

El sistema declara un 97,3 % de acierto agregado (1344 de 1382 problemas) sobre GSM8K, AIME 2026 y HMMT February 2026. La inferencia subyacente la proporcionan modelos Claude de Anthropic (Opus 5.5, Sonnet 5.5 y Haiku 5.5), según reconoce el propio autor. La relevancia actual reside en su propuesta metodológica: orquestación multiagente con compromiso criptográfico de predicciones (git commit o hash), verificación separada y firma GPG de los resultados.

La licencia CC BY 4.0 cubre únicamente la documentación publicada; el código fuente, la arquitectura interna y los materiales de desarrollo no se liberan. El pipeline declarado es any-to-any y los idiomas etiquetados son hebreo e inglés, aunque no se especifican detalles técnicos de procesamiento lingüístico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema multiagente orquestado (ring de sesiones de agente, una por letra hebrea); no es un modelo con pesos propios |
| Parametros totales | no disponible (no se distribuyen pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he), ingles (en) |
| Licencia | CC BY 4.0 (solo documentacion; codigo y arquitectura no liberados) |
| Formato de pesos | no disponible (no se publican pesos; el repositorio contiene documentacion y resultados firmados) |

## Arquitectura y entrenamiento

La arquitectura es un sistema de orquestación multiagente denominado "ring". Cada problema se asigna a sesiones solucionadoras independientes, una por cada letra del alfabeto hebreo (18 sesiones en GSM8K, 1 en AIME 2026 y 3 en HMMT February 2026), que fijan su predicción mediante un commit local de git o un hash antes de enviarla. Una sesión verificadora separada puntúa únicamente los ficheros cuyo hash coincide y publica recuentos, nunca la clave de respuestas. Algunos solucionadores emplearon Python como calculadora durante el razonamiento intermedio.

No se describe entrenamiento propio: el sistema no entrena pesos, sino que utiliza modelos Claude de Anthropic (Opus 5.5, Sonnet 5.5 y Haiku 5.5) como motor de inferencia subyacente. Las innovaciones destacables son de proceso, no de modelado: compromiso criptográfico de predicciones, verificación por hash, contabilidad explícita de errores (38 respuestas incorrectas clasificadas en 25 errores de lectura o interpretación, 8 casos de clave disputada, 3 errores de unidades y 2 aritméticos) y firma GPG del fichero de resultados con huella `0F64 C91E BAE3 C819 B292 32A6 0C3E 9AC9 631E F2EE`.

## Capacidades

- Resolución de problemas matemáticos de competición (GSM8K, AIME, HMMT) mediante razonamiento multi-paso distribuido entre agentes.
- Orquestación multiagente con protocolos de coordinación y memoria propios del sistema ring.
- Verificación separada de resultados con compromiso por hash y registro de auditoría de disputas y correcciones.
- Uso de Python como calculadora externa durante el razonamiento intermedio.
- Firma digital y verificación criptográfica de resultados (GPG, SHA-256).
- Soporte declarado de hebreo e inglés en las etiquetas del repositorio, sin detalles técnicos publicados.
- No se documentan capacidades de visión, audio, tool calling estándar ni modo de pensamiento explícito más allá de las sesiones de agente.

## Casos de uso

- Investigación en orquestación multiagente: el sistema sirve como banco de pruebas reproducible para estudiar cómo la diversidad de sesiones solucionadoras y la verificación independiente afectan a la precisión en tareas matemáticas.
- Auditoría de evaluaciones de benchmarks: el protocolo de commit y hash permite replicar la integridad de las predicciones y detectar manipulaciones posteriores en estudios propios.
- Diseño de pipelines de verificación cruzada: la separación entre solucionador y verificador es aplicable a sistemas de corrección automática donde se requiere trazabilidad de las puntuaciones.
- Docencia e investigación en matemáticas computacionales: el registro de errores clasificados (lectura, unidades, aritmética) puede usarse para analizar modos de fallo de agentes en problemas de competición.
- Estudio de procedencia criptográfica en publicaciones: el uso de firmas GPG y SHA-256 sobre ficheros de resultados es un patrón trasladable a la publicación de evaluaciones internas en equipos de I+D.
- Análisis de sesgos de evaluación: los ocho casos de clave disputada documentados permiten estudiar desacuerdos entre evaluadores automáticos y criterios matemáticos alternativos.

## Benchmarks y rendimiento

| Benchmark | Correctos | Precision | Intervalo Wilson 95 % |
|---|---|---|---|
| GSM8K (1319) | 1282 / 1319 | 97,2 % | 0,962-0,980 |
| AIME 2026 | 30 / 30 | 100 % | 0,887-1,000 |
| HMMT February 2026 | 32 / 33 | 97,0 % | 0,847-0,995 |
| Total (tres benchmarks) | 1344 / 1382 | 97,3 % | 0,962-0,980 |

Los resultados son autodeclarados y no han sido verificados de forma independiente ni externa. No se puede descartar solapamiento con datos de entrenamiento. El protocolo difiere de las tablas oficiales: un intento por problema, frente a las 4 épocas y pass@1 de la tarea oficial de GSM8K. El autor conserva envíos originales, registros de puntuación, disputas y correcciones para auditoría.

## Requisitos de hardware

- No aplica en el sentido habitual: no se distribuyen pesos del modelo, por lo que no hay VRAM estimada para inferencia local del sistema ring.
- El sistema depende de la inferencia de modelos Claude de Anthropic (Opus 5.5, Sonnet 5.5, Haiku 5.5), cuyo acceso se realiza a través de la API del proveedor.
- No cabe en GPU de consumo porque no existe un artefacto de pesos que cargar; el coste computacional recae en las llamadas a la API de Anthropic.
- Opciones de despliegue: no disponibles para el sistema ring; el repositorio solo contiene documentación, resultados firmados y claves públicas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Sistema | Parametros | Contexto | GSM8K | Licencia | Pesos |
|---|---|---|---|---|---|
| Ring of Alefbet | no disponible | no disponible | 97,2 % (autodeclarado) | CC BY 4.0 (solo documentacion) | No publicados |
| Modelos Claude (Opus 5.5, Sonnet 5.5, Haiku 5.5) | no disponible | no disponible | no disponible en esta ficha | Propietaria (Anthropic) | No publicos |
| Otros sistemas multiagente de matematicas | no disponible | no disponible | no disponible | Variable | Variable |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- Resultados autodeclarados: no han sido verificados de forma independiente ni externa.
- Posible solapamiento con datos de entrenamiento no descartado por el autor.
- Protocolo de evaluación distinto al oficial (un intento por problema frente a 4 épocas y pass@1 en GSM8K).
- Las claves de respuesta estaban en el mismo disco que los solucionadores y podrían haber sido técnicamente accesibles, aunque los registros de commit y hash respaldan la integridad de los envíos.
- Ocho casos de clave disputada se mantienen puntuados como incorrectos, lo que introduce un sesgo conservador documentado.
- La licencia CC BY 4.0 cubre solo la documentación publicada; el código fuente, la arquitectura interna y los materiales de desarrollo no se liberan, lo que impide su reproducción completa.
- El sistema no es un modelo desplegable: depende de la API de Anthropic y de la infraestructura del autor.
- Los idiomas declarados (hebreo e inglés) no van acompañados de detalles técnicos de cobertura lingüística.
- Riesgo de alucinación y sesgos: no evaluados en la documentación disponible.
- El uso comercial del sistema ring queda limitado por la ausencia de código y por los términos de los proveedores de inferencia subyacentes.

## Enlaces

- Hugging Face: https://huggingface.co/Elihu3tz/ring-of-alefbet
- Fichero de resultados firmado: `ring/exam_results.csv` (SHA-256 `aa157531c1c6691c37e959856e63e50419fc22c2637f458bfbbca66b6fe032b7`)
- Firma separada: `ring/exam_results.csv.asc`
- Clave pública de verificación: `ring/ring-author-public-key.asc` (huella `0F64 C91E BAE3 C819 B292 32A6 0C3E 9AC9 631E F2EE`)
- Informe del verificador: SHA-256 `512dd6efb84ab64893b64d117b1d865a921a1e5febde1080e0d6c8e3c4c3fa55`, commit `f9e0d12`
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
