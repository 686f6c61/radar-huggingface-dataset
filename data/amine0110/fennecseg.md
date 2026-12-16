# amine0110/fennecseg

## Resumen

FennecSeg es una familia de modelos de segmentación 3D de tomografías computarizadas (CT) desarrollada por amine0110 (PYCAD) para la librería de código abierto `fennecseg`. Cada familia de órganos se publica como una línea de versiones independiente con etiquetas inmutables del tipo `<familia>-v<versión>`, y el conjunto cubre abdomen, tórax, vasos, columna, costillas, esqueleto, músculos y órganos. El objetivo declarado en el artículo (arXiv:2611.38223) es igualar la precisión de TotalSegmentator con una fracción del coste computacional: los modelos son compactos y procesan un escaneo completo en torno a 1-1,5 segundos en una RTX 4070.

La relevancia actual está en que ofrecen una alternativa ligera y con licencia Apache-2.0 para pipelines de imagen médica en investigación, entrenada sobre el conjunto público TotalSegmentator v3.0.0 (CC BY 4.0) y evaluada sobre su split de test oficial. El repositorio ocupa 0,9 GB e incluye todos los pesos de las familias publicadas. No son dispositivos médicos y no deben usarse para diagnóstico ni decisiones de tratamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de segmentación 3D; detalles en arXiv:2611.38223) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: modelo de segmentación de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: entrada de imagen, salida de máscaras) |
| Licencia | Apache-2.0 (© 2026 PYCAD); datos de entrenamiento TotalSegmentator v3.0.0, CC BY 4.0 |
| Formato de pesos | no disponible (pesos cargados mediante la librería `fennecseg`; repositorio de 0,9 GB) |

Familias y versiones publicadas en el repositorio:

| Etiqueta | Estructuras | Dice | NSD 2 mm | s/escaneo |
|---|---|---|---|---|
| `abdomen14-v0.1.0` | 14 | 0.886 | 0.893 | 1.50 |
| `abdomen14-v0.2.0` | 14 | 0.901 | 0.915 | 1.52 |
| `abdomen14-v0.3.0` | 14 | 0.884 | 0.900 | 1.16 |
| `spine26-v0.1.0` | 26 | 0.894 | 0.934 | 1.22 |
| `thorax7-v0.1.0` | 7 | 0.917 | 0.903 | 1.10 |
| `ribs26-v0.1.0` | 26 | 0.893 | 0.935 | 1.17 |
| `skeleton11-v0.1.0` | 11 | 0.888 | 0.922 | 1.13 |
| `muscles10-v0.1.0` | 10 | 0.946 | 0.962 | 1.05 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (capas, bloques o mecanismo de atención); remite al artículo arXiv:2611.38223 para los detalles. Lo que sí se documenta es el procedimiento de entrenamiento: todos los modelos se entrenan sobre el split de entrenamiento oficial de TotalSegmentator v3.0.0 (Wasserthal et al., CC BY 4.0) y se evalúan sobre el split de test oficial, que ningún modelo vio durante el entrenamiento.

El entrenamiento es secuencial y con inicialización cálida entre familias: `abdomen14-v0.2.0` parte de v0.1.0 con 150k iteraciones y muestreo 2x de órganos débiles; `abdomen14-v0.3.0` parte de v0.2.0 con 256k iteraciones, función de pérdida Dice sobre las clases presentes en el lote y eliminación de componentes menores de 337,5 mm³ (100 vóxeles a 1,5 mm, umbral elegido en validación, configurable con `--min-mm3 0`). A partir de ahí, `spine26` se inicializa desde `abdomen14 0.2.0` (178k iteraciones), `thorax7` desde `abdomen14 0.3.0` (262k iteraciones, 19,5 horas de GPU), `ribs26` desde `spine26` (166k iteraciones, 15,5 horas de GPU), `skeleton11` desde `ribs26` (204k iteraciones, 15,8 horas de GPU) y `muscles10` desde `skeleton11` (277k iteraciones). No se aplica post-procesado en las familias distintas de abdomen14 v0.3.0.

## Capacidades

- Segmentación 3D de estructuras anatómicas en CT: abdomen (14 estructuras), tórax (5 lóbulos pulmonares, tráquea y corazón), vasos (14), columna (vértebras C1-L6 y sacro, 26), costillas (24 costillas, esternón y cartílagos costales, 26), esqueleto (cráneo, húmeros, escápulas, clavículas, fémures y huesos de la cadera, 11), músculos (glúteos mayor, medio y menor, músculos profundos de la espalda y iliopsoas bilaterales, 10) y órganos (9).
- Entrada en formato NIfTI (`.nii.gz`) y salida de máscaras de segmentación en el mismo formato.
- Ejecución por línea de comandos mediante `fennecseg predict scan.nii.gz -o seg.nii.gz --model abdomen14` o fijando versión con `--model abdomen14@0.1.0`.
- Selección de versión inmutable por etiqueta, lo que permite reproducibilidad de resultados.
- Filtrado opcional de estructuras pequeñas por volumen (`--min-mm3`).
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión/segmentación.

## Casos de uso

- Segmentación automática de órganos abdominales en estudios de investigación: `abdomen14-v0.3.0` procesa un CT completo en 1,16 s en una RTX 4070 con Dice 0,884 sobre 109 CTs de test, adecuado para cohortes grandes donde el coste por escaneo importa.
- Cuantificación de volumen pulmonar y cardíaco: `thorax7-v0.1.0` segmenta los cinco lóbulos, la tráquea y el corazón con Dice 0,917 y NSD 0,903, útil para estudios de función respiratoria o planificación torácica en investigación.
- Análisis de columna vertebral: `spine26-v0.1.0` etiqueta vértebras C1-L6 y sacro (Dice 0,894, NSD 0,934), aplicable a estudios de escoliosis o densitometría en pipelines de investigación.
- Segmentación de costillas y esternón: `ribs26-v0.1.0` (Dice 0,893) para reconstrucciones torácicas y estudios de fracturas costales en entornos de investigación.
- Análisis de composición corporal: `muscles10-v0.1.0` obtiene Dice 0,946 y NSD 0,962 en glúteos, músculos profundos de la espalda e iliopsoas, adecuado para estudios de sarcopenia o masa muscular en cohortes.
- Segmentación esquelética de grandes huesos: `skeleton11-v0.1.0` (Dice 0,888) para localización de cráneo, fémures, húmeros, escápulas, clavículas y caderas en pipelines de registro o planificación.
- Procesamiento por lotes en equipos modestos: al ejecutar un escaneo en ~1 s en una GPU de consumo, la familia completa puede procesar cientos de CTs en una sola máquina sin infraestructura de centro de datos.
- Integración en pipelines de investigación reproducible: las etiquetas de versión inmutables (`abdomen14@0.1.0`) permiten fijar exactamente el modelo usado en un estudio.

## Benchmarks y rendimiento

Resultados publicados en la model card (todos sobre el split de test de TotalSegmentator v3, RTX 4070, ejecutados con la librería `fennecseg`):

| Modelo | Estructuras | Dice | NSD 2 mm | s/escaneo | Conjunto de evaluación |
|---|---|---|---|---|---|
| `abdomen14-v0.1.0` | 14 | 0.886 | 0.893 | 1.50 | 30 CTs |
| `abdomen14-v0.2.0` | 14 | 0.901 | 0.915 | 1.52 | 30 CTs |
| `abdomen14-v0.3.0` | 14 | 0.884 | 0.900 | 1.16 | 109 CTs |
| `spine26-v0.1.0` | 26 | 0.894 | 0.934 | 1.22 | 109 CTs |
| `thorax7-v0.1.0` | 7 | 0.917 | 0.903 | 1.10 | 109 CTs |
| `ribs26-v0.1.0` | 26 | 0.893 | 0.935 | 1.17 | 109 CTs |
| `skeleton11-v0.1.0` | 11 | 0.888 | 0.922 | 1.13 | 109 CTs |
| `muscles10-v0.1.0` | 10 | 0.946 | 0.962 | 1.05 | 109 CTs |

Comparaciones con TotalSegmentator v3.1 en los mismos 109 CTs de test: `ribs26` obtiene Dice 0,893 frente a 0,912 de TotalSegmentator v3.1 (NSD 0,935 frente a 0,954); `skeleton11` obtiene Dice 0,888 frente a 0,913 (NSD 0,922 frente a 0,951). La model card indica que la familia iguala a TotalSegmentator con una fracción del cómputo, pero no publica el resto de comparaciones numéricas.

## Requisitos de hardware

- Los tiempos de referencia se midieron en una NVIDIA RTX 4070: entre 1,05 y 1,52 segundos por escaneo completo según familia y versión.
- VRAM estimada: no disponible en la información proporcionada; el repositorio completo de pesos ocupa 0,9 GB, pero no se especifica el consumo en inferencia.
- Cabe en GPU de consumo: la RTX 4070 se usa como referencia de benchmark, lo que confirma que el modelo es ejecutable en GPU consumer.
- Opciones de despliegue: la vía documentada es la librería `fennecseg` (`pip install "fennecseg[hub] @ git+https://github.com/pycadd/FennecSeg"`), con interfaz de línea de comandos. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación).
- Latencia: 1,05-1,52 s por escaneo en RTX 4070, incluyendo lectura, filtrado y escritura en el caso de `abdomen14-v0.3.0`. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Estructuras | Dice (109 CTs) | NSD 2 mm | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FennecSeg `ribs26-v0.1.0` | 26 | 0.893 | 0.935 | Apache-2.0 | Hugging Face (amine0110/fennecseg) |
| TotalSegmentator v3.1 (costillas) | 26 | 0.912 | 0.954 | no disponible en la información | no disponible en la información |
| FennecSeg `skeleton11-v0.1.0` | 11 | 0.888 | 0.922 | Apache-2.0 | Hugging Face (amine0110/fennecseg) |
| TotalSegmentator v3.1 (esqueleto) | 11 | 0.913 | 0.951 | no disponible en la información | no disponible en la información |

La model card también menciona modelos premium con licencia comercial en repositorios separados con acceso restringido, como `amine0110/fennecseg-limbs28`, entrenados con datos adicionales; no se publican métricas de esos modelos en la información disponible. No hay datos de benchmarks de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- No son dispositivos médicos: la model card indica explícitamente que no deben usarse para diagnóstico ni para decisiones de tratamiento.
- Sesgos conocidos: no disponibles; los modelos se entrenan exclusivamente con el split de entrenamiento de TotalSegmentator v3.0.0, por lo que su generalización fuera de esa distribución (otros escáneres, protocolos o poblaciones) no está documentada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de segmentaciones erróneas o incompletas en estructuras pequeñas; `abdomen14-v0.3.0` elimina componentes menores de 337,5 mm³ por defecto, lo que puede borrar estructuras pequeñas como glándulas suprarrenales pequeñas (desactivable con `--min-mm3 0`).
- En `spine26-v0.1.0`, la vértebra L6 (presente en 1 escaneo de test) queda excluida de la media de Dice.
- Licencia Apache-2.0 para los pesos, pero la model card pide acreditar también el conjunto TotalSegmentator (CC BY 4.0); el uso comercial de los modelos premium requiere licencia comercial separada.
- Los pesos del repositorio público no incluyen los modelos premium (entrenados con datos adicionales), que están en repositorios con acceso restringido.
- No se documentan requisitos de VRAM ni compatibilidad con formatos de pesos alternativos.

## Enlaces

- Hugging Face: https://huggingface.co/amine0110/fennecseg
- Repositorio de la librería: https://github.com/pycadd/FennecSeg
- Artículo: https://arxiv.org/abs/2611.38223
- Modelo premium (acceso restringido): https://huggingface.co/amine0110/fennecseg-limbs28
- Vídeo de demostración: https://huggingface.co/amine0110/fennecseg/resolve/main/assets/fennecseg_showcase.mp4
