# CSBL-at-Korea-University/bionemo-evo2-7b-8k-microviricetes

## Resumen

bionemo-evo2-7b-8k-microviricetes es un ajuste fino de Evo 2 7B (variante de 8k de contexto) especializado en genomas de bacteriófagos de la clase *Microviricetes* (ADN monocatenario circular). Lo desarrolla el CSBL de la Universidad de Corea sobre el modelo base `arcinstitute/savanna_evo2_7b_base`, convertido a formato NeMo2 y entrenado con BioNeMo Framework 2.7.1 siguiendo el protocolo de ajuste supervisado de King et al. (*Science*, 2026).

El modelo resuelve un problema muy concreto: la generación condicionada de genomas de fagos similares a ΦX174. Para ello, cada genoma se prefija con una etiqueta de control que codifica su identidad nucleotídica respecto a ΦX174, de modo que la generación puede dirigirse hacia genomas con un grado de similitud determinado. Se publican dos esquemas de etiquetado: `tag-Arc` (bins fijos de identidad, como en King et al.) y `tag-Rank` (quintiles de identidad calculados dentro del propio conjunto de *Microviricetes*).

Es relevante porque reproduce y amplía el checkpoint `evo2_7b_microviridae` con un conjunto de datos más grande (16.489 genomas frente a 14.466) y libera múltiples checkpoints por época, lo que permite estudiar el compromiso entre ajuste y sobreajuste en modelos de lenguaje genómico. El repositorio ocupa 155,6 GB e incluye 12 checkpoints completos en formato NeMo2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evo 2 (transformer de lenguaje genómico; detalles de capas y atención no disponibles en la información proporcionada) |
| Parametros totales | 7B (según el nombre del modelo y el modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 nt nominales (8k); 10.240 nt usados por muestra durante el entrenamiento |
| Tipos de cuantizacion | no disponible (checkpoints en precisión FP8 con estado de escalado FP8; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no aplica: modelo de secuencias de ADN, no de lenguaje natural |
| Licencia | NVIDIA Open Model License + Apache 2.0 (según la model card) |
| Formato de pesos | NeMo2 (carpetas `context/` + `weights/`, sin estado de optimizador, ≈12 GiB por checkpoint) |

## Arquitectura y entrenamiento

El modelo parte de `evo2/7b-8k:1.0` de BioNeMo NGC, conversión NeMo2 de `arcinstitute/savanna_evo2_7b_base`. Se entrenó con precisión FP8 usando Transformer Engine en formato híbrido, conservando el estado de escalado FP8 en el checkpoint. La secuencia de entrenamiento tiene el formato `<tag><genome>` seguido de un token de fin de documento que el modelo aprende a predecir, lo que permite que la generación se detenga de forma autónoma. El contexto empleado por muestra es de 10.240 nucleótidos.

Los datos provienen de NCBI Virus, OpenGenome2 IMG/VR, MGV, GPD y PhageScope, con deduplicación consciente de rotación para genomas circulares. El reparto es de 16.489 genomas de entrenamiento, 176 de validación y 889 de prueba, con ΦX174 (NC_001422.1) fijado en el conjunto de entrenamiento. Para la reproducción de `evo2_7b_microviridae` se usaron los datos liberados por King et al. (14.466 genomas *Microviridae*, divididos 14.266/100/100). Hiperparámetros: batch global de 32 (8 GPU × 1 micro-batch × 4 acumulación de gradiente), tasa de aprendizaje 1e-5 con decaimiento coseno y 693 pasos de calentamiento (5 % del total).

La innovación principal es el condicionamiento por etiqueta de identidad: `tag-Arc` usa bins fijos (≥95 %, 80–95 %, 70–80 %, 50–70 %, <50 % de identidad a ΦX174, calculada con alineamiento semi-global mediante `biotite.sequence.align.align_optimal`), mientras que `tag-Rank` usa quintiles de identidad recalculados dentro del conjunto de *Microviricetes*.

## Capacidades

- Generación de secuencias de ADN de bacteriófagos *Microviricetes* (ssDNA circular) condicionada por etiqueta de identidad a ΦX174.
- Modelado de lenguaje genómico: puntuación de verosimilitud (NLL) de genomas, útil para evaluación y filtrado.
- Generación con parada automática gracias al token de fin de documento aprendido.
- Condicionamiento por prefijo: la generación puede arrancarse con los primeros N nucleótidos de ΦX174 para sesgar hacia genomas similares.
- Dos esquemas de etiquetado alternativos (`tag-Arc` y `tag-Rank`) para controlar el grado de similitud deseado.
- Soporte de tool calling / function calling: no disponible (no aplica a este tipo de modelo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica.
- Capacidades especiales: ajuste supervisado con precisión FP8 y checkpoints intermedios por época para análisis de dinámica de entrenamiento.

## Casos de uso

- Diseño computacional de genomas de fagos similares a ΦX174: se antepone la etiqueta `+~` y un prefijo del genoma de ΦX174 para generar candidatos con alta identidad, útiles como punto de partida en proyectos de biología sintética de fagos.
- Exploración de diversidad de *Microviricetes*: usando etiquetas de menor identidad (`+#`, `+$`, `+!`) se pueden muestrear genomas sintéticos alejados de ΦX174 para estudiar el espacio de secuencias plausibles.
- Puntuación y filtrado de genomas candidatos: el modelo asigna NLL a secuencias, lo que permite ordenar genomas generados o metagenómicos por verosimilitud bajo la distribución aprendida de *Microviricetes*.
- Estudio de la relación identidad–verosimilitud: los 12 checkpoints (por época y por esquema de etiquetado) permiten analizar cómo evoluciona la capacidad generativa y el sobreajuste a lo largo del entrenamiento.
- Reproducción y comparación metodológica: sirve como referencia reproducible frente a `evo2_7b_microviridae` y frente al esquema de etiquetado de King et al., comparando `tag-Arc` con `tag-Rank`.
- Análisis de genomas circulares de ssDNA: la deduplicación consciente de rotación y el entrenamiento específico en genomas circulares lo hacen adecuado para tareas donde la fase de lectura del genoma es arbitraria.
- Generación condicionada en pipelines de BioNeMo: al estar en formato NeMo2, se integra directamente en flujos de entrenamiento e inferencia del BioNeMo Framework 2.7.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo genómico. La model card sí publica pérdidas de validación y prueba (NLL) por checkpoint:

| Checkpoint | Esquema de etiqueta | Paso | Val loss (NLL) | Test loss (NLL) |
|---|---|---|---|---|
| `reproduce/epoch-04-minval` | bins fijos (King et al.) | 1.783 | 0,653 | 0,722 |
| `reproduce/epoch-08` | bins fijos (King et al.) | 3.567 | 0,716 | 0,792 |
| `reproduce/epoch-16` | bins fijos (King et al.) | 7.135 | 1,448 | 1,649 |
| `reproduce/epoch-27-last` | bins fijos (King et al.) | 11.999 | 2,018 | 2,290 |
| `tag-Arc/epoch-04-minval` | bins fijos (King et al.) | 2.059 | 0,726 | 0,749 |
| `tag-Arc/epoch-08` | bins fijos (King et al.) | 4.119 | 0,782 | 0,801 |
| `tag-Arc/epoch-16` | bins fijos (King et al.) | 8.239 | 1,575 | 1,654 |
| `tag-Arc/epoch-27-last` | bins fijos (King et al.) | 13.860 | 2,281 | 2,373 |
| `tag-Rank/epoch-03-minval` | quintiles de identidad | 1.544 | 0,727 | 0,758 |
| `tag-Rank/epoch-08` | quintiles de identidad | 4.119 | 0,780 | 0,803 |
| `tag-Rank/epoch-16` | quintiles de identidad | 8.239 | 1,603 | 1,677 |
| `tag-Rank/epoch-27-last` | quintiles de identidad | 13.860 | 2,280 | 2,369 |

Tamaños de los conjuntos de evaluación: `reproduce` con n=100 en validación y n=100 en prueba; `tag-Arc` y `tag-Rank` con n=176 en validación y n=889 en prueba. El mejor resultado se obtiene en `reproduce/epoch-04-minval` (NLL de prueba 0,722), y las pérdidas crecen de forma marcada a partir de la época 8, lo que indica sobreajuste en las épocas tardías.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 7B parámetros, en FP16/BF16 se estiman aproximadamente 14–16 GB de pesos más memoria de activaciones y caché KV; en FP8, alrededor de 7–8 GB de pesos.
- GPU recomendadas: no se especifican en la información disponible. El entrenamiento usó 8 GPU (modelo no indicado) con precisión FP8 y Transformer Engine, lo que apunta a hardware NVIDIA Hopper (H100) o superior para el entrenamiento.
- GPU de consumo: no confirmado. Un modelo de 7B en FP8 o cuantizado podría caber en GPUs de consumo con 16–24 GB (por ejemplo, RTX 4090), pero no hay datos publicados de despliegue en consumer.
- Opciones de despliegue: NeMo2 / BioNeMo Framework 2.7.1 (formato nativo de los checkpoints). No se publican versiones GGUF, ni instrucciones para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: cada checkpoint NeMo2 pesa aproximadamente 12 GiB; el repositorio completo ocupa 155,6 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| bionemo-evo2-7b-8k-microviricetes | 7B | 8k nt (10.240 nt en entrenamiento) | NVIDIA Open Model License + Apache 2.0 | Hugging Face (NeMo2) | 16.489 genomas de entrenamiento; dos esquemas de etiqueta; 12 checkpoints |
| evo2_7b_microviridae (`evo-design/evo-2-7b-8k-microviridae`) | 7B | 8k nt | no disponible en la información proporcionada | Hugging Face | Modelo reproducido; 14.466 genomas *Microviridae*; esquema de etiqueta de King et al. |
| arcinstitute/savanna_evo2_7b_base | 7B | 8k nt | no disponible en la información proporcionada | Hugging Face | Modelo base genérico de Evo 2, sin ajuste a *Microviricetes* |

## Limitaciones y advertencias

- Entrenado exclusivamente con genomas de *Microviricetes*; no se usaron secuencias de virus eucariotas, por lo que su comportamiento fuera de ese dominio no está caracterizado.
- Las secuencias generadas son diseños computacionales y no han sido validadas experimentalmente, salvo que se indique lo contrario.
- Riesgo de sobreajuste: las pérdidas de validación y prueba aumentan notablemente desde la época 8 hasta la 27; los checkpoints tardíos no son los de mejor rendimiento.
- Riesgo de alucinación en sentido genómico: el modelo puede generar secuencias verosímiles pero biológicamente inviables; se recomienda validación con herramientas de anotación y alineamiento.
- Sesgo de datos: el conjunto está dominado por genomas disponibles en bases públicas (NCBI Virus, IMG/VR, MGV, GPD, PhageScope), con ΦX174 fijado en entrenamiento, lo que puede sesgar la generación hacia secuencias cercanas a ΦX174.
- El etiquetado de identidad depende de un procedimiento de alineamiento concreto (alineamiento semi-global con `biotite`, penalización de gap lineal −10); usar otra definición de identidad puede degradar el condicionamiento.
- Licencia: NVIDIA Open Model License más Apache 2.0 según la model card; es necesario revisar los términos de la NVIDIA Open Model License antes de uso comercial.
- Formato de pesos NeMo2 sin versiones GGUF ni cuantizaciones estándar publicadas, lo que limita el despliegue fuera del ecosistema BioNeMo/NVIDIA.
- No hay información sobre idiomas ni sobre soporte multilingüe porque no aplica a un modelo de secuencias.
- El contexto nominal es de 8k nucleótidos, pero el entrenamiento usó 10.240 nt por muestra; el comportamiento más allá de 8k no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/CSBL-at-Korea-University/bionemo-evo2-7b-8k-microviricetes
- Modelo reproducido: https://huggingface.co/evo-design/evo-2-7b-8k-microviridae
- Modelo base: https://huggingface.co/arcinstitute/savanna_evo2_7b_base
- BioNeMo Framework (NGC): https://catalog.ngc.nvidia.com/orgs/nvidia/clara/containers/bionemo-framework
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
