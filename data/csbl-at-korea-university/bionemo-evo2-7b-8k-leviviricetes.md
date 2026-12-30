# CSBL-at-Korea-University/bionemo-evo2-7b-8k-leviviricetes

## Resumen

`bionemo-evo2-7b-8k-leviviricetes` es un modelo de lenguaje genómico de 7.000 millones de parámetros desarrollado por el laboratorio CSBL de la Universidad de Corea (Korea University), consistente en un ajuste fino supervisado de `evo2/7b-8k` (conversión NeMo2 de `arcinstitute/savanna_evo2_7b_base`) sobre 4.745 genomas de bacteriófagos de la clase *Leviviricetes*, virus ARN monocatenario de sentido positivo.

El objetivo del modelo es la generación y evaluación de secuencias genómicas virales condicionadas mediante etiquetas de control que codifican la identidad nucleotídica respecto al bacteriófago MS2 (NC_001417.2), de modo que la generación pueda dirigirse hacia genomas con un grado de similitud determinado con MS2. Se publican ocho checkpoints correspondientes a dos esquemas de etiquetado: `tag-Arc` (bins fijos de identidad, siguiendo a King et al.) y `tag-Rank` (quintiles de identidad recalculados sobre los datos de entrenamiento).

Es relevante porque aplica la línea de trabajo de Evo 2 (modelos de lenguaje genómico a escala de 7B y 40B) al diseño computacional de genomas víricos con control fino sobre la distancia genética al virus de referencia, un área de interés creciente en biología sintética y virología computacional. El modelo se entrenó exclusivamente con secuencias de *Leviviricetes*, sin datos virales eucariotas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evo 2 (`evo2/7b-8k`), modelo de lenguaje genómico de tipo transformer con capas híbridas; no se detalla la configuración exacta en la información disponible |
| Parametros totales | 7B (7.000 millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 8k en el modelo base; 10.240 nucleótidos por muestra usados durante el ajuste fino |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje natural; se aplica a secuencias de nucleótidos) |
| Licencia | NVIDIA Open Model License + Apache 2.0 |
| Formato de pesos | Checkpoints NeMo2 (`context/` + `weights/`), en precisión FP8 con estado de escalado FP8 incluido en el checkpoint; ≈12 GiB por checkpoint |

## Arquitectura y entrenamiento

El modelo parte de `evo2/7b-8k:1.0` distribuido por BioNeMo en NGC (conversión NeMo2 de `arcinstitute/savanna_evo2_7b_base`), un modelo de lenguaje genómico de 7B parámetros con ventana de 8k. El ajuste fino se realizó con el framework BioNeMo 2.7.1 siguiendo el procedimiento de ajuste supervisado de King et al. (*Science*, 2026). Los datos de entrenamiento son 4.745 genomas de *Leviviricetes* (ARN monocatenario, lineal) procedentes de NCBI Virus, OpenGenome2 IMG/VR, MGV, GPD y PhageScope, con deduplicación sensible a rotación para genomas circulares; el conjunto se dividió en 24.718 genomas de entrenamiento, 263 de validación y 1.315 de test. ΦX174 (NC_001422.1), M13 (NC_003287.2) y MS2 (NC_001417.2) se fijaron en el conjunto de entrenamiento.

Cada secuencia de entrenamiento tiene el formato `<tag><genome>` seguido de un token de fin de documento, de modo que el modelo aprende a detener la generación. Las etiquetas `tag-Arc` (`+~`, `+^`, `+#`, `+$`, `+!`) codifican bins fijos de identidad frente a MS2 (≥95 %, 80–95 %, 70–80 %, 50–70 %, <50 %), calculada mediante alineamiento semi-global con `biotite.sequence.align.align_optimal` (matriz de nucleótidos estándar, penalización de gap lineal −10, sin penalización de gap terminal). Las etiquetas `tag-Rank` codifican quintiles de identidad recalculados dentro de los datos de entrenamiento. El ajuste fino empleó precisión FP8 con Transformer Engine en formato híbrido, batch global de 32 (8 GPU × micro-batch 1 × acumulación de gradientes 4), tasa de aprendizaje 1e-5 con decaimiento coseno (188 pasos de calentamiento, mínimo 1e-6), recorte de gradiente 1.0, weight decay 0.1, dropout 0.0 y 3.750 pasos (≈27 épocas) sobre 8 × NVIDIA H200. Cada época ptiene 140 pasos.

## Capacidades

- Generación autónoma de secuencias genómicas de *Leviviricetes* condicionada por etiqueta de identidad respecto a MS2, con parada automática mediante el token de fin de documento.
- Puntuación de verosimilitud de secuencias (log-prob) para evaluación de genomas candidatos.
- Generación dirigida hacia genomas más o menos similares a MS2 según la etiqueta empleada (`+~` para ≥95 % de identidad, `+!` para <50 %).
- Modelado de secuencias de ARN monocatenario sensible a la longitud del genoma (hasta 10.240 nt en entrenamiento).
- Capacidad limitada al dominio biológico: no es un modelo de propósito general de lenguaje natural ni soporta tool calling, agentes, visión o audio en la información disponible.
- Multilingüismo: no aplica (no procesa idiomas naturales).

## Casos de uso

- **Diseño computacional de genomas de bacteriófagos**: generar secuencias de *Leviviricetes* con un nivel de similitud controlado a MS2 usando el prefijo de etiqueta `+~` o `+^`, útil para explorar el espacio de variantes víricas que conservan características de MS2 sin ser copias exactas.
- **Análisis de plausibilidad de genomas candidatos**: usar la puntuación de log-probabilidad (`predict_evo2 --output-log-prob-seqs`) para discriminar secuencias de fagos de *Leviviricetes* realistas frente a secuencias aleatorias o corruptas.
- **Estudios de variación genómica en fagos ARN**: comparar la verosimilitud de variantes mutadas de un genoma de fago para priorizar mutaciones candidatas en estudios de evolución viral.
- **Generación condicionada con búsqueda de diversidad**: emplear las etiquetas `tag-Rank` para muestrear genomas en distintos quintiles de identidad frente a MS2, generando un espectro controlado de diversidad genética.
- **Investigación en biología sintética y virología computacional**: usar el modelo como base de evaluación para pipelines que proponen genomas modelos de *Leviviricetes* que posteriormente se validarán experimentalmente.
- **Desarrollo de modelos genómicos específicos de dominio**: servir como punto de partida (checkpoint NeMo2) para ajustes finos posteriores sobre nuevas colecciones de fagos o subfamilias víricas.

## Benchmarks y rendimiento

La model card publica pérdidas de validación y test (NLL) por checkpoint en lugar de benchmarks estándar de lenguaje. No se han publicado resultados de benchmarks de tipo MMLU, HumanEval o GSM8K, que no aplican a este dominio.

| Checkpoint | Esquema | Paso | Pérdida val (NLL) | Pérdida test (NLL) |
|---|---|---|---|---|
| `tag-Arc/epoch-03-minval` | Arc | 419 | 0,966 | 0,966 |
| `tag-Arc/epoch-08` | Arc | 1.119 | 1,065 | 1,068 |
| `tag-Arc/epoch-16` | Arc | 2.139 | 2,298 | 2,301 |
| `tag-Arc/epoch-27-last` | Arc | 3.749 | 2,893 | 2,897 |
| `tag-Rank/epoch-04-minval` | Rank | 559 | 0,960 | 0,963 |
| `tag-Rank/epoch-08` | Rank | 1.119 | 1,070 | 1,067 |
| `tag-Rank/epoch-16` | Rank | 2.239 | 2,294 | 2,297 |
| `tag-Rank/epoch-27-last` | Rank | 3.749 | 2,890 | 2,893 |

Los checkpoints seleccionados por menor pérdida de validación son `tag-Arc/epoch-03-minval` (NLL 0,966 en test) y `tag-Rank/epoch-04-minval` (NLL 0,963 en test), con una degradación clara de la pérdida en las épocas 16 y 27, indicativo de sobreajuste en ese régimen de entrenamiento.

## Requisitos de hardware

- **Inferencia**: los checkpoints pesan ≈12 GiB cada uno en FP8; el despliegue en GPUs H100 o H200 permite alojar el modelo en una única GPU de 80 GB con margen para el estado de inferencia. La model card muestra ejemplos con `--tensor-parallel-size 1`.
- **GPU recomendadas**: una sola NVIDIA H100 u H200 de 80 GB es suficiente para inferencia en FP8. GPUs de 48 GB (A6000, L40) o 24 GB (RTX 4090) probablemente no permiten cargar el checkpoint en FP8 sin cuantización adicional no documentada.
- **GPU de consumo**: no hay información disponible sobre cuantizaciones GGUF o similares que permitan ejecución en GPU de gama consumidora.
- **Despliegue**: BioNeMo Framework 2.7.1 (contenedor NGC), con las herramientas `predict_evo2` (puntuación) e `infer_evo2` (generación); soporte de `--tensor-parallel-size` para repartir el modelo en varias GPUs.
- **Entrenamiento**: se usaron 8 × NVIDIA H200 con precisión FP8.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Dominio | Notas |
|---|---|---|---|---|---|
| `bionemo-evo2-7b-8k-leviviricetes` | 7B | 8k (10.240 nt en entrenamiento) | NVIDIA Open Model License + Apache 2.0 | *Leviviricetes* (ARNss, fagos) | Ajuste fino específico con etiquetas de identidad a MS2 |
| `arcinstitute/savanna_evo2_7b_base` | 7B | 8k | No disponible en la información | Genómico general | Modelo base del que parte este ajuste |
| `evo2_40b` | 40B | No disponible | No disponible | Genómico general | Versión mayor de la familia Evo 2, fuera del alcance de 7B |
| Otros fine-tunes de Evo 2 | No disponible | No disponible | No disponible | Genómico | No se ha encontrado información en los datos proporcionados |

No se dispone de información comparativa con benchmarks frente a alternativas de la misma categoría; la única referencia temporal es la similitud arquitectónica con el modelo base `savanna_evo2_7b_base`.

## Limitaciones y advertencias

- **Dominio extremadamente restringido**: el modelo se entrenó solo con genomas de *Leviviricetes*; no generará secuencias fiables de otros virus, bacterias, eucariotas ni secuencias de ADN.
- **Diseño computacional, no validado**: las secuencias generadas son propuestas computacionales y no han sido validadas experimentalmente.
- **Sesgos de los datos**: proceden de bases de datos públicas (NCBI Virus, IMG/VR, MGV, GPD, PhageScope), por lo que heredan los sesgos de muestreo de estos repositorios.
- **Riesgo de alucinación**: como todo modelo generativo, puede producir secuencias de fagos con apariencia plausible pero que no correspondan a virus viables.
- **Sobreajuste**: los checkpoints de épocas 16 y 27 muestran pérdidas de test mucho mayores (≈2,3 y ≈2,9) que los de épocas 3 y 8 (≈0,96 y ≈1,06), por lo que conviene usar los checkpoints `minval` salvo evidencia contraria.
- **Restricciones de licencia**: NVIDIA Open Model License, además de Apache 2.0; debe revisarse antes de cualquier uso comercial.
- **Soporte de despliegue**: solo NeMo2/BioNeMo; no hay conversiones GGUF, safetensors estándar ni soporte documentado en vLLM, llama.cpp u Ollama.
- **Contexto**: 8k tokens en el modelo base, con secuencias de entrenamiento de hasta 10.240 nt; genomas más largos podrían requerir truncado.
- **Bajo uso de la comunidad**: 219 descargas y 1 like en el momento de la ficha, lo que reduce la probada fiabilidad de la integración en producción.

## Enlaces

- Hugging Face: https://huggingface.co/CSBL-at-Korea-University/bionemo-evo2-7b-8k-leviviricetes
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- BioNeMo Framework en NGC: https://catalog.ngc.nvidia.com/orgs/nvidia/clara/containers/bionemo-framework
- Modelo base: https://huggingface.co/arcinstitute/savanna_evo2_7b_base
