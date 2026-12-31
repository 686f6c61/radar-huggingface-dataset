# CSBL-at-Korea-University/bionemo-evo2-7b-8k-smallphages-ms2

## Resumen

bionemo-evo2-7b-8k-smallphages-ms2 es un modelo de lenguaje especializado en genomica de fagos, desarrollado por el CSBL de la Universidad de Corea (Korea University). Se trata de un ajuste fino supervisado de `evo2_7b_base` (8k de contexto), la arquitectura genomica de Arc Institute, realizado sobre 26.296 genomas de bacteriofagos de longitud igual o inferior a 10 kb mediante el framework BioNeMo 2.7.1 de NVIDIA.

El modelo resuelve un problema concreto de biologia sintetica: la generacion condicionada de genomas de fagos pequenos con un grado de identidad controlado respecto al fago MS2 (NC_001417.2). Para ello, cada secuencia de entrenamiento se prefija con una etiqueta de control que codifica la identidad nucleotidica con MS2, de modo que la generacion puede dirigirse hacia genomas mas o menos proximos a MS2. Se publican dos esquemas de etiquetado (cubos fijos de identidad, `tag-Arc`, y quintiles por rangos, `tag-Rank`) y ocho checkpoints en formato NeMo2 con los pesos unicamente (unos 12 GiB cada uno, 207,4 GB de repositorio total).

Su relevancia actual es alta porque aplica el paradigma de modelos fundacionales de genomas a diseno controlado de fagos, un area de interes para terapia fagica y para estudiar la relacion secuencia-funcion en virus bacterianos. El modelo base sigue el ajuste fino supervisado descrito por King et al. (*Science*, 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evo2 (modelo genomico de Arc Institute), base `evo2/7b-8k:1.0` convertido a formato NeMo2; detalles internos de capas no disponibles |
| Parametros totales | 7.000 millones (segun denominacion 7b del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens nominales (modelo 8k); 10.240 nt por muestra usados en entrenamiento |
| Tipos de cuantizacion | Checkpoints en precision FP8 (Transformer Engine, formato hibrido) con el estado de escalado FP8 conservado; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de secuencias genomicas, no de lenguaje natural) |
| Licencia | NVIDIA Open Model License (licencia "other"); segun la model card, NVIDIA Open Model License + Apache 2.0 |
| Formato de pesos | Checkpoint NeMo2 (carpetas `context/` y `weights/`, sin estado del optimizador); no safetensors ni GGUF |

Otros datos tecnicos: biblioteca `nemo`, pipeline `text-generation`, tamano del repositorio 207,4 GB, creado el 26-11-2026 y actualizado el 30-12-2026, 1.332 descargas y 1 "like".

## Arquitectura y entrenamiento

El modelo parte de `arcinstitute/savanna_evo2_7b_base` (equivalente a `evo2/7b-8k:1.0` de BioNeMo NGC), un modelo fundacional de secuencias genomicas de Arc Institute. La model card no detalla las capas internas ni la innovacion concreta de Evo2, por lo que esos detalles figuran como no disponibles. El ajuste fino se realizo en BioNeMo Framework 2.7.1 con precision FP8 usando Transformer Engine en formato hibrido, y el checkpoint conserva el estado de escalado FP8.

El entrenamiento se hizo en modo de ajuste fino supervisado sobre 26.296 genomas de bacteriofagos filtrados por longitud (<= 10 kb), procedentes de NCBI Virus, OpenGenome2 IMG/VR, MGV, GPD y PhageScope, con deduplicacion consciente de rotacion para genomas circulares. El reparto fue de 24.718 genomas de entrenamiento, 263 de validacion y 1.315 de test, con PhiX174 (NC_001422.1), M13 (NC_003287.2) y MS2 (NC_001417.2) fijados en entrenamiento. Cada secuencia tiene el formato `<tag><genome>` seguido de un token de fin de documento que el modelo aprende a predecir. Hiperparametros principales: batch global de 32 (8 GPUs x 1 micro-batch x 4 de acumulacion), learning rate de 1e-5 con decaimiento coseno (minimo 1e-6, 1.039 pasos de warmup), 20.780 pasos en unos 27 epocas, clipping de gradiente de 1,0, weight decay de 0,1 y dropout 0,0. El hardware fue de 8 GPU NVIDIA (modelo exacto no disponible en la informacion).

Las etiquetas de identidad se calculan mediante alineamiento semiglobal de la hebra directa frente a NC_001417.2 con `biotite.sequence.align.align_optimal` (matriz de nucleotidos estandar, penalizacion de gap lineal de -10, sin penalizacion en huecos terminales), redondeando la identidad a entero. En `tag-Arc` corresponden a cubos fijos: `+~` (>= 95 %), `+^` (80-95 %), `+#` (70-80 %), `+$` (50-70 %) y `+!` (< 50 %). En `tag-Rank` son quintiles recalculados dentro del entrenamiento: `+~` (top 20 %), `+^` (60-80), `+#` (40-60), `+$` (20-40) y `+!` (bottom 20 %).

## Capacidades

- Generacion de secuencias de genomas de bacteriofagos pequenos (<= 10 kb) condicionada por una etiqueta de identidad con MS2.
- Generacion autoregresiva con parada automatica: el modelo predice el token de fin de documento que aprendio en entrenamiento.
- Condicionamiento por similitud controlada: el usuario elige el cubo o quintil de identidad con la etiqueta de control y puede completar un genoma a partir de los primeros N nucleotidos (el formato de prompt de ejemplo para generacion similar a MS2 es `+~` seguido de los primeros N nt del genoma de MS2).
- Control por prefijo: al ser un modelo autoregresivo sobre nucleotidos, admite completado de secuencias dadas las primeras bases.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, function calling, agentes y multilingue: no disponibles; no son capacidades documentadas para este modelo de secuencias genomicas.
- Capacidad especial: ajuste fino especializado en fagos MS2-like mediante BioNeMo Framework y checkpoints NeMo2 listos para carga.

## Casos de uso

- Diseno computacional de fagos candidatos a terapia fagica: el modelo genera genomas <= 10 kb con etiquetas `+~`/`+^` para explorar secuencias proximas a MS2, un fago modelo bien caracterizado, antes de cualquier sintesis.
- Exploracion de espacio secuencial alrededor de MS2: partiendo de los primeros N nt de NC_001417.2 con etiqueta `+~`, se completan genomas para estudiar que variantes mantienen similitud alta; util para analisis de motivos conservados.
- Generacion de fagos de baja identidad para estudios comparativos: con etiquetas `+$` o `+!` se obtienen disenos lejanos a MS2 que sirven como controles negativos en experimentos de especificidad de hospedador.
- Analisis de perdida de probabilidad (NLL) como medida de similitud: los checkpoints reportan NLL sobre el conjunto de validacion/test, de modo que pueden usarse para puntuar genomas existentes de *Leviviricetes* o de fagos completos y detectar secuencias atipicas.
- Procesamiento de genomas circulares en pipeline bioinformatico: combinado con BioNeMo y las fuentes NCBI/PhageScope, el modelo sirve para generar variantes de disenos en entornos de investigacion con prefijos de control reproducibles.
- Estudio de relacion entre identidad de secuencia y calidad del modelo: la disponibilidad de dos esquemas (`tag-Arc` frente a `tag-Rank`) permite comparar como el formato de etiqueta afecta a la generacion condicionada, con tablas de NLL por epoca ya publicadas.
- Generacion por lotes en entornos NeMo2 con FP8: los checkpoints FP8 con estado de escalado permiten inferencia en GPU de centro de datos reduciendo el ancho de banda de memoria frente a FP16/BF16 (no se documentan metricas de latencia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible; no son aplicables a un modelo de secuencias genomicas. Se ofrecen, en su lugar, perdidas de validacion y test en NLL por checkpoint:

| Checkpoint | Esquema | Paso | NLL val (completo) | NLL test (completo) | NLL val (*Leviviricetes*) | NLL test (*Leviviricetes*) |
|---|---|---|---|---|---|---|
| `tag-Arc/epoch-05-minval` | cubos fijos | 3.864 | 0,795 | 0,803 | 0,977 | 0,978 |
| `tag-Arc/epoch-08` | cubos fijos | 6.183 | 0,844 | 0,846 | 1,041 | 1,039 |
| `tag-Arc/epoch-16` | cubos fijos | 12.367 | 1,663 | 1,673 | 2,054 | 2,063 |
| `tag-Arc/epoch-27-last` | cubos fijos | 20.779 | 2,707 | 2,709 | 3,463 | 3,467 |
| `tag-Rank/epoch-05-minval` | quintiles | 3.864 | 0,795 | 0,803 | 0,979 | 0,980 |
| `tag-Rank/epoch-08` | quintiles | 6.183 | 0,850 | 0,856 | 1,044 | 1,044 |
| `tag-Rank/epoch-16` | quintiles | 12.367 | 1,667 | 1,675 | 2,060 | 2,058 |
| `tag-Rank/epoch-27-last` | quintiles | 20.779 | 2,720 | 2,723 | 3,481 | 3,482 |

Conjuntos: validacion n=46 (*Leviviricetes*) y 263 (completo); test n=237 (*Leviviricetes*) y 1.315 (completo). Los mejores resultados se obtienen en el checkpoint epoch-05-minval en ambos esquemas (NLL 0,795 en val completo), con un deterioro claro por sobreajuste a partir de la epoca 16.

## Requisitos de hardware

- VRAM estimada para inferencia: cada checkpoint pesa unos 12 GiB en FP8; el repositorio completo (8 checkpoints) ocupa 207,4 GB. El pico de memoria para inferencia con contexto de 8k-10k tokens depende de la implementacion y no se documenta.
- GPU recomendadas: el entrenamiento se ejecuto en 8 GPU NVIDIA de centro de datos (H100 o equivalente; modelo exacto no disponible). Para inferencia con FP8 y Transformer Engine se recomienda GPU NVIDIA con soporte FP8 (H100/H200 o posterior); el modelo exacto de inferencia recomendado no esta documentado.
- Cabe en GPU consumer: no disponible; no se documenta ejecucion en RTX 4090 u otras. Un modelo de 7B en FP8 requiere del soporte de esa precision, que las consumer actuales no ofrecen de forma nativa.
- Opciones de despliegue: BioNeMo Framework 2.7.1 (formato NeMo2) es la via documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI; sin pesos GGUF ni safetensors, estas herramientas no son aplicables directamente segun la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bionemo-evo2-7b-8k-smallphages-ms2 (este) | 7B | 8k (10.240 nt en entrenamiento) | NLL val 0,795 (epoch-05-minval) | NVIDIA Open Model License (+ Apache 2.0 segun model card) | Hugging Face, formato NeMo2 |
| arcinstitute/savanna_evo2_7b_base | 7B | 8k | NLL no disponible | no disponible | Hugging Face (modelo base) |
| evo2/7b-8k:1.0 (NGC) | 7B | 8k | NLL no disponible | NVIDIA Open Model License | NGC (BioNeMo) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa numerica de calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo solo se entreno con genomas de bacteriofagos, sin secuencias de virus eucariotas, por lo que su comportamiento fuera de ese dominio es desconocido.
- Riesgo de alucinacion: es alto en el sentido de que genera secuencias plausibles sin garantia funcional; la model card advierte de que las secuencias generadas son disenos computacionales no validados experimentalmente salvo indicacion contraria.
- Limitacion de contexto y longitud: el entrenamiento usa muestras de 10.240 nt y el modelo esta ajustado a genomas <= 10 kb; las capacidades del modelo con contextos mayores o secuencias mas largas no se documentan.
- Sobreajuste: la NLL se degrada de forma considerable en epocas tardias (2,7 en epoch-27-last frente a 0,795 en epoch-05-minval); se recomienda usar el checkpoint `epoch-05-minval`.
- Restricciones de licencia: NVIDIA Open Model License con terminos adicionales; aunque la model card menciona Apache 2.0, la licencia declarada en el hub es "other". Es obligatorio revisar los terminos de la NVIDIA Open Model License antes de uso comercial.
- Uso previsto restringido: generacion de genomas de fagos pequenos con etiquetas de identidad para investigacion. No sustituye a validacion experimental en bioseguridad ni en evaluacion funcional.
- Formato de pesos: solo NeMo2; la integracion con ecosistemas de inferencia genericos (vLLM, llama.cpp, Ollama, TGI) no esta documentada y el peso de 207 GB del repositorio complica el almacenamiento local.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/CSBL-at-Korea-University/bionemo-evo2-7b-8k-smallphages-ms2)
- [Modelo base](https://huggingface.co/arcinstitute/savanna_evo2_7b_base)
- [BioNeMo Framework 2.7.1 (NVIDIA NGC)](https://catalog.ngc.nvidia.com/orgs/nvidia/clara/containers/bionemo-framework/-)
- [NVIDIA Open Model License](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/)
- Referencia cientifica citada en la model card: King et al., *Science*, 2026 (URL no disponible)
