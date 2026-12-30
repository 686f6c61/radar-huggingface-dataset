# amine0110/fennecseg

## Resumen

FennecSeg es una familia de modelos compactos de segmentacion 3D de tomografias computarizadas (CT), desarrollada por PYCAD (publicada bajo la cuenta de Hugging Face `amine0110`). Cada conjunto de estructuras anatomicas (denominado "familia") tiene su propia linea de versiones con etiquetas inmutables del tipo `familia-vversion`, lo que permite fijar exactamente el modelo usado en produccion o en estudios reproducibles.

El objetivo declarado es igualar la calidad de segmentacion de TotalSegmentator con una fraccion del coste computacional: los modelos procesan un volumen CT completo en torno a 1,2-1,5 segundos en una RTX 4070 y se entrenan en horas, no en semanas. El repositorio ocupa 1,1 GB e incluye diez variantes orientadas a abdomen, torax, vasos, columna, costillas, esqueleto, musculos, organos y vasos pulmonares, con 149 estructuras segmentables sobre un CT completo de cuerpo entero.

El proyecto se apoya en la libreria `fennecseg` (repositorio `pycadd/FennecSeg`) y en el conjunto de datos TotalSegmentator v3.0.0. La version `lungvessels4` anade segmentacion de arterias pulmonares, venas pulmonares y vias aereas, y la version `limbs28` cubre extremidades entrenandose tambien con ENHANCE.PET. Los pesos se publican bajo licencia Apache-2.0 desde diciembre de 2026, incluida la antigua version premium `limbs28`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de segmentacion 3D (detalles concretos no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica (modelo de segmentacion de imagenes, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (© 2026 PYCAD); los datos de entrenamiento tienen licencias propias (CC BY 4.0, CC BY 3.0) |
| Formato de pesos | No disponible; el repositorio pesa 1,1 GB y se consume mediante la libreria `fennecseg` |

Datos adicionales de las versiones publicadas:

| Etiqueta | Estructuras | Dice | NSD 2 mm | s/scan | Notas |
|---|---|---|---|---|---|
| `abdomen14-v0.1.0` | 14 | 0.886 | 0.893 | 1,50 | Primer modelo, ~4,5 h de entrenamiento (57k iteraciones) |
| `abdomen14-v0.2.0` | 14 | 0.901 | 0.915 | 1,52 | 150k iteraciones, muestreo 2x de organos debiles |
| `abdomen14-v0.3.0` | 14 | 0.884 | 0.900 | 1,16 | 256k iteraciones, perdida Dice por clases presentes, eliminacion de fragmentos < 337,5 mm3 |
| `spine26-v0.1.0` | 26 | 0.894 | 0.934 | 1,22 | Vertebras C1-L6 y sacro, 178k iteraciones, inicializado desde abdomen14 0.2.0 |
| `lungvessels4` | 4 (arterias, venas, via aerea interior, pared) | 0,908 / 0,914 / 0,899 / 0,745 | No disponible | No disponible | Inicializado desde `thorax7`, datos AirRC y LIDC-IDRI |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (tipo de backbone, atencion, resolucion de entrada o estrategia de parcheo). Se sabe que los modelos operan sobre volumenes CT 3D completos, que la inferencia se ejecuta mediante la libreria `fennecseg` con un comando `fennecseg predict` y que algunos modelos encadenan etapas: `lungvessels4` localiza primero los pulmones y despues segmenta los vasos, lo que implica al menos dos redes o dos fases de inferencia.

El entrenamiento parte del conjunto TotalSegmentator v3.0.0 (Wasserthal et al., CC BY 4.0), split oficial de entrenamiento, y las evaluaciones se realizan sobre el split oficial de test (109 CTs en las versiones mas recientes). `limbs28` usa ademas ENHANCE.PET 1.6k (CC BY 4.0; sitios Leipzig, Careggi y UC Davis) y se evalua en 74 scans reservados. `lungvessels4` se entrena con etiquetas AirRC (CC BY 4.0) de CTs de LIDC-IDRI (CC BY 3.0), remuestreados y recortados a los pulmones, con evaluacion en 45 scans reservados; AeroPath (CC BY 4.0) se usa solo en test.

Entre las innovaciones tecnicas documentadas destacan: la perdida Dice calculada sobre las clases presentes en cada lote, el sobremuestreo 2x de organos de baja calidad en `abdomen14-v0.2.0`, la inicializacion en caliente entre familias (`spine26` parte de `abdomen14 0.2.0`; `lungvessels4` parte de `thorax7`), y un postprocesado de eliminacion de componentes connexos menores de 337,5 mm3 (100 voxeles a 1,5 mm), calibrado sobre validacion y desactivable con `--min-mm3 0`. No se menciona RLHF/DPO ni tecnicas propias de modelos de lenguaje.

## Capacidades

- Segmentacion 3D de estructuras anatomicas en CT: hasta 149 estructuras combinando las diez familias.
- Familias disponibles: `abdomen14`, `thorax7`, `vessels14`, `spine26`, `ribs26`, `skeleton11`, `muscles10`, `organs9`, `limbs28` y `lungvessels4`.
- Segmentacion vascular fino: arterias pulmonares, venas pulmonares y vias aereas, incluidas paredes de via aerea (carcasa calculada de un voxel).
- Segmentacion de extremidades: brazos, manos, piernas y pies (`limbs28`).
- Encadenamiento automatico de modelos: `lungvessels4` detecta pulmones y luego vasos.
- Ejecucion en GPU CUDA y en Apple Silicon mediante `--device mps`.
- Control de versiones exacto por etiqueta inmutable (`familia@version`).
- Postprocesado configurable: umbral de volumen minimo (`--min-mm3`).
- No soporta generacion de texto, tool calling, agentes ni razonamiento conversacional: es un modelo de vision/segmentacion.

## Casos de uso

- Planificacion quirurgica abdominal: usar `abdomen14-v0.3.0` para segmentar higado, bazo, rinones, pancreas y demas organos en 1,16 s por scan, lo que permite generar modelos 3D preoperatorios casi instantaneos.
- Analisis de columna vertebral: `spine26-v0.1.0` segmenta vertebras C1-L6 y sacro con Dice 0,894 y NSD 0,934, adecuado para medicion de angulos, cifosis y planificacion de cirugia de fusion.
- Cardiologia y neumologia: `lungvessels4` separa arterias y venas pulmonares e incluye la auricula izquierda en la etiqueta venosa, util para planificar ablacion o analizar vasculatura pulmonar.
- Ortopedia y rehabilitacion: `limbs28` delimita brazos, manos, piernas y pies sobre CT de cuerpo entero (entrenado con ENHANCE.PET), aplicable a estudio de masa muscular y amputaciones.
- Estudios longitudinales de composicion corporal: `muscles10` y `skeleton11` permiten cuantificar area y volumen muscular por region a lo largo del tiempo.
- Investigacion reproducible en imagen medica: las etiquetas inmutables `familia@version` y los benchmarks sobre el split de test de TotalSegmentator v3 permiten publicar resultados verificables.
- Despliegue en estacion de trabajo: 1-1,5 s por scan en una RTX 4070 hace viable procesar lotes de cientos de exploraciones en pocas horas con un unico equipo.
- Integracion en pipelines de datos: la libreria `fennecseg` acepta NIfTI (`.nii.gz`) y puede invocarse programaticamente para generar mascaras previas a modelos predictivos aguas abajo.

## Benchmarks y rendimiento

Segmentacion pediátrica/multiorgano comparada con TotalSegmentator 2.18 (`lung_vessels`) en 45 scans reservados de LIDC-IDRI:

| Estructura | FennecSeg `lungvessels4` (Dice) | TotalSegmentator 2.18 (Dice) |
|---|---|---|
| Arterias pulmonares | 0,908 | 0,898 |
| Venas pulmonares | 0,914 | 0,905 |
| Via aerea interior | 0,899 | 0,893 |
| Pared de via aerea | 0,745 | 0,727 |

Deteccion de vasos finos: TotalSegmentator recupera el 97,7 % frente al 94,3 % de `lungvessels4`, pero `lungvessels4` genera menos falsos positivos. En 27 scans de AeroPath (otro hospital), ambos metodos detectan el 98 % de las vias aereas anotadas.

Resultados del split oficial de test de TotalSegmentator v3 (109 CTs) en RTX 4070:

| Modelo | Dice | NSD 2 mm | Tiempo por scan |
|---|---|---|---|
| `abdomen14-v0.1.0` | 0,886 | 0,893 | 1,50 s |
| `abdomen14-v0.2.0` | 0,901 | 0,915 | 1,52 s |
| `abdomen14-v0.3.0` | 0,884 | 0,900 | 1,16 s |
| `spine26-v0.1.0` | 0,894 | 0,934 | 1,22 s |

No hay datos publicados de benchmarks para el resto de familias (`thorax7`, `vessels14`, `ribs26`, `skeleton11`, `muscles10`, `organs9`, `limbs28`) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tiempo por scan se mide en una RTX 4070 (12 GB) y el repositorio completo pesa 1,1 GB, por lo que los pesos caben holgadamente en GPUs de consumo.
- GPU recomendadas: RTX 4070 es la referencia declarada en los benchmarks; compatible con CUDA y con Apple Silicon via MPS (`--device mps`).
- GPU de consumo: si cabe, al menos en RTX 4070; el consumo exacto de memoria no esta publicado.
- Opciones de despliegue: libreria `fennecseg` instalada con `pip install "fennecseg[hub] @ git+https://github.com/pycadd/FennecSeg"`; no se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de segmentacion).
- Latencia y throughput: 1,16-1,52 s por scan en RTX 4070 segun version, incluyendo lectura, filtrado y escritura en `abdomen14-v0.3.0`.

## Comparativa con modelos similares

| Caracteristica | FennecSeg | TotalSegmentator 2.18 |
|---|---|---|
| Tipo de tarea | Segmentacion CT 3D multi-familia | Segmentacion CT 3D multi-organo |
| Estructuras | Hasta 149 combinando 10 familias | Conjunto amplio de organos (no detallado aqui) |
| Dice abdomen14 | 0,884-0,901 segun version | No disponible en la informacion proporcionada |
| Dice vasos pulmonares | 0,908 / 0,914 / 0,899 / 0,745 | 0,898 / 0,905 / 0,893 / 0,727 |
| Vasos finos detectados | 94,3 % | 97,7 % |
| Tiempo por scan | 1,16-1,52 s (RTX 4070) | No disponible |
| Licencia | Apache-2.0 | No disponible en la informacion proporcionada |
| Datos de entrenamiento | TotalSegmentator v3.0.0 (CC BY 4.0), ENHANCE.PET, LIDC-IDRI/AirRC | No disponible |

No se dispone de datos de otros modelos comparables (nnU-Net, Swin UNETR, MedSAM) en la informacion proporcionada.

## Limitaciones y advertencias

- Uso de investigacion unicamente: los modelos no son dispositivos medicos y no deben emplearse para diagnostico ni para decisiones de tratamiento.
- Sesgos no evaluados: no se publican analisis de sesgo por edad, sexo, etnia o tipo de escaner.
- Riesgo de alucinacion estructural: el propio autor senala que `lungvessels4` dibuja menos falsos positivos pero tambien detecta menos vasos finos que TotalSegmentator (94,3 % frente a 97,7 %); puede omitir estructuras muy pequenas.
- La pared de via aerea es una carcasa calculada de un voxel, no apta para medir grosor real.
- La etiqueta de venas pulmonares incluye la auricula izquierda, lo que afecta a mediciones vasculares puras.
- Los resultados de `lungvessels4` se obtuvieron en scans de la misma coleccion que el entrenamiento (LIDC-IDRI), sin evaluacion externa de arterias y venas todavia; solo las vias aereas tienen prueba en AeroPath.
- `spine26` excluye de su media la vertebra L6 (presente en un unico scan de test), lo que introduce una ligera diferencia metodologica.
- El postprocesado por defecto elimina componentes menores de 337,5 mm3, lo que puede borrar estructuras pequenas (glandulas suprarrenales pequenas); hay que desactivarlo con `--min-mm3 0`.
- Licencia Apache-2.0 en los pesos, pero los datos de entrenamiento imponen atribucion: hay que acreditar TotalSegmentator (CC BY 4.0) y los demas datasets citados.
- La version `limbs28` fue premium hasta diciembre de 2026; proyectos con dependencias fijadas a licencias anteriores deben revisar cambios.
- No hay datos de cuantizacion ni de despliegue en entornos sin GPU: el funcionamiento en CPU o en GPUs con poca memoria no esta documentado.
- El modelo no cubre idiomas ni tareas de texto: cualquier uso fuera de segmentacion de CT queda fuera de su ambito.

## Enlaces

- Hugging Face: https://huggingface.co/amine0110/fennecseg
- Repositorio de la libreria: https://github.com/pycadd/FennecSeg
- Articulo (arXiv:2611.38223): https://arxiv.org/abs/2611.38223
- Segunda referencia arXiv: https://arxiv.org/abs/2612.31303
- Dataset TotalSegmentator v3.0.0 (Wasserthal et al., CC BY 4.0): referencia citada en la model card
- ENHANCE.PET 1.6k (CC BY 4.0): doi:10.57760/sciencedb.34150
- Etiquetas AirRC (CC BY 4.0): doi:10.1038/s41597-025-06074-6; datos: doi:10.6084/m9.figshare.26878867
- LIDC-IDRI (CC BY 3.0): doi:10.7937/K9/TCIA.2015.LO9QL9SX
- AeroPath (CC BY 4.0): doi:10.5281/zenodo.10069289
