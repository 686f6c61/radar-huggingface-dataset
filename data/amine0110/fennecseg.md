# amine0110/fennecseg

## Resumen

FennecSeg es un conjunto de modelos de segmentación 3D de tomografías computarizadas (CT) desarrollado por PYCAD (publicado bajo el usuario de Hugging Face amine0110). A diferencia de los modelos generativos de texto, estos pesos resuelven una tarea de visión médica: delimitar estructuras anatómicas en volúmenes CT, divididas en familias de órganos (abdomen14, thorax7, vessels14, spine26, ribs26, skeleton11, muscles10, organs9 y limbs28). El proyecto se distribuye tanto a través de la librería `fennecseg` como en este repositorio de 1.0 GB con pesos en formato propio.

Su relevancia actual radica en el compromiso que propone su paper (arXiv:2611.38223): modelos compactos que igualan a TotalSegmentator con una fracción del cómputo. Las versiones publicadas reportan Dice entre 0.884 y 0.946 y tiempos de inferencia de aproximadamente 1,05-1,52 segundos por escaneo en una RTX 4070, un régimen de latencia bajo que facilita el despliegue en infraestructura de gama media. La arquitectura concreta, el número de parámetros y la longitud de contexto no están documentados en la información disponible.

La última actualización del repositorio es del 21 de diciembre de 2026 y la licencia es Apache-2.0. El autor advierte explícitamente de que estos modelos no son dispositivos médicos y no deben usarse para diagnóstico ni decisiones de tratamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos de segmentación 3D de CT; la model card no detalla la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible (no aplica a la tarea de segmentación) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (se distribuyen mediante la librería `fennecseg`; el repo ocupa 1.0 GB) |

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura interna de los modelos (bloques convolucionales, transformer 3D u otras variantes). Sí se detalla el proceso de entrenamiento: todos los modelos de segmentación se entrenaron con el dataset TotalSegmentator v3.0.0 (Wasserthal et al., CC BY 4.0), usando la partición oficial de entrenamiento, y se evaluaron sobre la partición oficial de test, que ningún modelo vio durante el entrenamiento. La familia limbs28 añade además el dataset ENHANCE.PET 1.6k (sitios CC BY 4.0: Leipzig, Careggi y UC Davis; doi:10.57760/sciencedb.34150) y se puntúa sobre 74 escaneos reservados de ese conjunto.

Las familias se entrenaron de forma incremental mediante warm-start entre versiones: abdomen14-v0.2.0 partió de v0.1.0; spine26-v0.1.0 partió de abdomen14-v0.2.0; thorax7-v0.1.0 partió de abdomen14-v0.3.0; ribs26-v0.1.0 partió de spine26-v0.1.0; skeleton11-v0.1.0 partió de ribs26-v0.1.0. Se empleó una función de pérdida Dice calculada solo sobre las clases presentes en cada lote y, en abdomen14-v0.3.0, un post-procesado que elimina piezas menores de 337,5 mm³ (100 vóxeles a 1,5 mm), desactivable con `--min-mm3 0` para conservar estructuras pequeñas como las glándulas suprarrenales pequeñas. Los modelos spine26, thorax7, ribs26, skeleton11 y muscles10 no aplican post-procesado. El número de iteraciones varía entre 150k y 262k (19,5 horas de GPU en thorax7, 15,8 en skeleton11, 15,5 en ribs26). No se menciona RLHF ni DPO.

## Capacidades

- Segmentación 3D de estructuras anatómicas en volúmenes CT, con familias especializadas: abdomen14 (14 estructuras), thorax7 (5 lóbulos pulmonares, tráquea y corazón), vessels14, spine26 (vértebras C1-L6 y sacro), ribs26 (24 costillas, esternón y cartílagos costales), skeleton11 (cráneo, húmeros, escápulas, clavículas, fémures y huesos de la cadera), muscles10 (glúteo mayor, medio y menor, musculatura profunda de la espalda), organs9 y limbs28 (brazos, manos, piernas y pies).
- Ejecución por línea de comandos con selección de familia y versión: `fennecseg predict scan.nii.gz -o seg.nii.gz --model abdomen14` o `--model abdomen14@0.1.0` para una versión exacta.
- Versiones inmutables etiquetadas como `<family>-v<version>`, lo que permite fijar resultados reproducibles.
- Inferencia rápida: entre 1,05 y 1,52 segundos por escaneo en una RTX 4070, con tiempos que incluyen lectura, filtrado y escritura en los benchmarks ejecutados con la librería.
- Las nueve familias pueden ejecutarse sobre un mismo CT de cuerpo entero para obtener 145 estructuras en un solo escaneo (demostración sobre ENHANCE.PET, CC BY 4.0).
- No se documentan capacidades de texto, generación, tool calling ni agentes; el modelo es exclusivamente de segmentación de imagen médica.

## Casos de uso

- Segmentación automatizada de órganos abdominales: con `abdomen14` se obtienen 14 estructuras en aproximadamente 1,16 segundos por CT, útil para preprocesar estudios en pipelines de investigación de imagen abdominal.
- Delimitación de costillas y esternón para planificación de radioterapia: `ribs26` segmenta 24 costillas, esternón y cartílagos costales con Dice 0,893 y NSD 0,935, un paso previo a la contorneación de órganos en riesgo.
- Análisis vertebral completo: `spine26` cubre vértebras C1-L6 y sacro con Dice 0,894 y NSD 0,934, aplicable a estudios de alineación y morfometría vertebral.
- Cuantificación de masa muscular: `muscles10` alcanza Dice 0,946 y NSD 0,962 en glúteos y musculatura profunda de la espalda, adecuado para estudios de sarcopenia o composición corporal.
- Segmentación torácica: `thorax7` delimita los cinco lóbulos pulmonares, la tráquea y el corazón en 1,10 segundos por escaneo, con Dice 0,917 y NSD 0,903.
- Segmentación de extremidades completas: `limbs28` cubre brazos, manos, piernas y pies y se entrenó también con ENHANCE.PET 1.6k, útil para estudios de cuerpo entero en PET/CT.
- Reproducibilidad en investigación: el versionado inmutable (`family@version`) permite fijar la versión exacta del modelo en un análisis publicado y comparar resultados entre versiones.
- Despliegue en hardware de gama media: los tiempos de 1-2 segundos por CT en una RTX 4070 facilitan el procesado por lotes de cohortes grandes sin clúster de alto rendimiento.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre la partición de test oficial de TotalSegmentator v3 (109 CTs salvo donde se indica), ejecutados en una RTX 4070:

| Versión | Estructuras | Dice | NSD 2 mm | s/escaneo | Conjunto de evaluación |
|---|---|---|---|---|---|
| `abdomen14-v0.1.0` | 14 | 0,886 | 0,893 | 1,50 | 30 escaneos (subconjunto del test) |
| `abdomen14-v0.2.0` | 14 | 0,901 | 0,915 | 1,52 | 30 escaneos (subconjunto del test) |
| `abdomen14-v0.3.0` | 14 | 0,884 | 0,900 | 1,16 | 109 escaneos (test completo) |
| `spine26-v0.1.0` | 26 | 0,894 | 0,934 | 1,22 | 109 escaneos (`vertebrae_L6`, presente en 1 test, excluida de la media) |
| `thorax7-v0.1.0` | 7 | 0,917 | 0,903 | 1,10 | 109 escaneos |
| `ribs26-v0.1.0` | 26 | 0,893 | 0,935 | 1,17 | 109 escaneos |
| `skeleton11-v0.1.0` | 11 | 0,888 | 0,922 | 1,13 | 109 escaneos |
| `muscles10-v0.1.0` | 10 | 0,946 | 0,962 | 1,05 | 109 escaneos |

Comparaciones con TotalSegmentator v3.1 en los mismos escaneos: `ribs26-v0.1.0` frente a Dice 0,912 y NSD 0,954; `skeleton11-v0.1.0` frente a Dice 0,913 y NSD 0,951. No se publican resultados para vessels14, organs9 ni limbs28 en la información disponible.

## Requisitos de hardware

- Todos los benchmarks publicados se ejecutaron en una NVIDIA RTX 4070, por lo que el modelo cabe en una GPU de consumo de gama alta con 12 GB de VRAM.
- La VRAM exacta necesaria no está documentada; el repositorio de pesos ocupa 1,0 GB, lo que sugiere requisitos de memoria moderados.
- No se indican GPU de centro de datos (A100, H100) ni requisitos de múltiples GPU.
- Opciones de despliegue: librería `fennecseg` instalable con `pip install "fennecseg[hub] @ git+https://github.com/pycadd/FennecSeg"` y ejecución por CLI. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a esta tarea.
- Latencia: 1,05-1,52 segundos por escaneo en RTX 4070, incluyendo lectura, filtrado y escritura en las ejecuciones con la librería. El throughput por lotes no está documentado.

## Comparativa con modelos similares

| Modelo | Estructuras | Dice | NSD 2 mm | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FennecSeg `ribs26-v0.1.0` | 26 | 0,893 | 0,935 | Apache-2.0 | Hugging Face / librería `fennecseg` |
| TotalSegmentator v3.1 (ribs) | 26 | 0,912 | 0,954 | No disponible en la información | No disponible en la información |
| FennecSeg `skeleton11-v0.1.0` | 11 | 0,888 | 0,922 | Apache-2.0 | Hugging Face / librería `fennecseg` |
| TotalSegmentator v3.1 (skeleton) | 11 | 0,913 | 0,951 | No disponible en la información | No disponible en la información |

TotalSegmentator es la única alternativa comparable mencionada en la información proporcionada, y solo con resultados en dos familias (ribs y skeleton), donde FennecSeg queda entre 0,019 y 0,025 puntos de Dice por debajo. No se dispone de datos de parámetros, contexto ni licencia de TotalSegmentator en la información disponible.

## Limitaciones y advertencias

- Los modelos no son dispositivos médicos y no deben usarse para diagnóstico ni para decisiones de tratamiento; su uso declarado es de investigación.
- La arquitectura, el número de parámetros y los requisitos exactos de VRAM no están documentados, lo que dificulta estimar costes de despliegue a priori.
- TotalSegmentator v3.1 obtiene Dice y NSD superiores en las dos familias donde hay comparación directa (ribs y skeleton), por lo que FennecSeg no iguala en precisión a la referencia en todos los casos.
- La versión `abdomen14-v0.3.0` elimina piezas menores de 337,5 mm³, lo que puede suprimir estructuras pequeñas como glándulas suprarrenales pequeñas; es necesario usar `--min-mm3 0` para conservarlas.
- El modelo `abdomen14-v0.1.0` se detuvo en 57k iteraciones cuando aún mejoraba, y `abdomen14-v0.2.0` solo se evaluó sobre 30 escaneos, no sobre los 109 del test completo; sus métricas no son directamente comparables con las de v0.3.0.
- En `spine26-v0.1.0`, la estructura `vertebrae_L6` aparece en un solo escaneo de test y queda excluida de la media, lo que reduce la cobertura real de esa vértebra.
- La evaluación se limita al dataset TotalSegmentator y, para limbs28, a ENHANCE.PET; no hay datos de generalización a otros protocolos, fabricantes o poblaciones.
- No se documentan sesgos conocidos ni comportamiento multilingüe (no aplica a la tarea), pero tampoco hay análisis de sesgo por edad, sexo o patología.
- El crédito a TotalSegmentator (CC BY 4.0) es obligatorio además de la licencia Apache-2.0 de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/amine0110/fennecseg
- Librería FennecSeg: https://github.com/pycadd/FennecSeg
- Paper (arXiv:2611.38223): https://arxiv.org/abs/2611.38223
- Referencia adicional (arXiv:2612.31303): https://arxiv.org/abs/2612.31303
- Dataset ENHANCE.PET: doi:10.57760/sciencedb.34150
- Vídeo demostrativo: https://huggingface.co/amine0110/fennecseg/resolve/main/assets/fennecseg_showcase.mp4
