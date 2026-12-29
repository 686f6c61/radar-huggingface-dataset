# CSBL-at-Korea-University/bionemo-evo2-7b-8k-smallphages-phix174

## Resumen

bionemo-evo2-7b-8k-smallphages-phix174 es un modelo de lenguaje especializado en genomica entrenado por CSBL (Korea University) a partir de `arcinstitute/savanna_evo2_7b_base`, un transformer de 7.000 millones de parametros con ventana de contexto de 8.000 nucleotidos. El modelo ha sido ajustado por supervisión sobre 26.296 genomas de bacteriofagos filtrados por longitud (≤ 10 kb) con el framework BioNeMo 2.7.1 de NVIDIA, siguiendo el esquema de King et al. (*Science*, 2026).

Su funcion principal es la generacion de secuencias genomicas de bacteriofagos pequenos condicionadas por una etiqueta de identidad nucleotidica respecto al fago ΦX174 (NC_001422.1). Cada secuencia se prefija con una etiqueta de control (`+~`, `+^`, `+#`, `+$`, `+!`) que permite dirigir la generacion hacia genomas mas o menos similares a ΦX174. Se publican dos esquemas de etiquetado: `tag-Arc` (bins fijos de King et al.) y `tag-Rank` (quintiles de identidad calculados dentro de los datos de entrenamiento).

La relevancia actual radica en que se trata de un caso de uso muy especifico de modelos genomicos de lenguaje como herramienta de diseno computacional de fagos (fagoterapia), con 8 checkpoints NeMo2 (pesos sin estado de optimizador, ~12 GiB cada uno) y metricas de validacion/test publicadas (NLL de 0.79 a 2.70 segun epoca).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Evo2 (base `savanna_evo2_7b_base`), entrenado con Transformer Engine en precision FP8 híbrida |
| Parametros totales | 7.000 millones (7B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 8.000 nt nominal (10.240 nt usados durante el entrenamiento por muestra) |
| Tipos de cuantizacion | no disponible (checkpoints FP8 con estado de escalado FP8; precision FP8 Transformer Engine) |
| Idiomas soportados | no disponible (modelo de secuencias genomicas, no de lenguaje natural) |
| Licencia | NVIDIA Open Model License (campo `other`), con componentes Apache 2.0 |
| Formato de pesos | NeMo2 (carpetas `context/` y `weights/`, ~12 GiB por checkpoint, sin estado de optimizador) |

## Arquitectura y entrenamiento

El modelo parte de `evo2/7b-8k:1.0` (conversion NeMo2 de `arcinstitute/savanna_evo2_7b_base`), un transformer de 7.000 millones de parametros con ventana de 8.000 nucleotidos. Sobre esa base se realiza un ajuste supervisado en BioNeMo Framework 2.7.1 empleando precision FP8 con Transformer Engine (formato híbrido) y conservando el estado de escalado FP8 en el checkpoint.

El conjunto de datos comprende 26.296 genomas de bacteriofagos con longitud ≤ 10 kb procedentes de NCBI Virus, OpenGenome2 IMG/VR, MGV, GPD y PhageScope, con deduplicacion consciente de rotaciones para genomas circulares. La particion resultante es de 24.718 genomas de entrenamiento, 263 de validacion y 1.315 de test. Los genomas ΦX174 (NC_001422.1), M13 (NC_003287.2) y MS2 (NC_001417.2) se fijaron dentro del conjunto de entrenamiento. Cada muestra se formatea como `<etiqueta><genoma>` seguido de un token de fin de documento que el modelo aprende a predecir; la perdida incluye la prediccion de EOD.

Hiperparametros: batch global de 32 (8 GPUs × micro-batch 1 × 4 pasos de acumulacion de gradiente), learning rate 1e-5 con decaimiento coseno y 1.039 pasos de warmup (5% del total, LR minimo 1e-6), 20.780 pasos (~27 epocas), gradient clipping 1.0, weight decay 0.1 y dropout 0.0 tanto en hidden como en atencion. Se publican 8 checkpoints: 2 esquemas × {minval, epoca 8, epoca 16, ultima epoca 27}.

## Capacidades

- Generacion de secuencias de ADN de bacteriofagos pequenos (≤ 10 kb) en un solo paso autoregresivo.
- Generacion condicionada por etiqueta de identidad nucleotidica respecto a ΦX174 (`+~` ≥95%, `+^` 80–95% en `tag-Arc`; quintiles en `tag-Rank`).
- Prediccion de token de fin de documento, permitiendo que la generacion termine de forma autonoma.
- Modelado de secuencias largas con contexto de 8.000 a 10.240 nucleotidos por muestra.
- Generacion condicionada con prefijo (prompt): p. ej. etiqueta `+~` seguida de los primeros N nt del genoma de ΦX174.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no aplica (modelo de secuencias genomicas).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Diseno computacional de fagos para fagoterapia: generar genomas de bacteriofagos pequenos condicionados con la etiqueta `+~` para producir secuencias con alta identidad a ΦX174, potencialmente utiles en investigacion sobre terapia fagica contra patogenos de interes.
- Exploracion de diversidad genomica de fagos: usar etiquetas `+!` o `+$` para muestrear genomas de identidad baja a ΦX174 y estudiar el espacio de secuencias alrededor de un genero de referencia.
- Generacion guiada por prefijo: introducir los primeros N nt de un genoma conocido (p. ej. ΦX174) precedidos por la etiqueta adecuada para completar la secuencia de forma coherente.
- Benchmarking de modelos genomicos: los pares de checkpoints `tag-Arc`/`tag-Rank` con NLL publicados (train/val/test, global y *Microviricetes*) permiten evaluar el efecto del esquema de etiquetado en tareas de generacion condicionada.
- Analisis de modelos de lenguaje genomicos: usar el modelo como referencia para estudiar como la etiqueta de control influye en la distribucion de secuencias generadas.
- Investigacion sobre fagos *Microviridae*: el conjunto de validacion y test incluye subconjuntos de *Microviricetes* (176/263 y 889/1.315), lo que permite medir especificamente el rendimiento en ese grupo taxonomico.
- Prototipado de pipelines de BioNeMo: al estar en formato NeMo2, el modelo se integra directamente en flujos de inferencia y ajuste de BioNeMo Framework 2.7.1 en infraestructura NVIDIA.

## Benchmarks y rendimiento

El autor publica perdidas de validacion y test (NLL) para cada checkpoint y esquema de etiquetado:

| Checkpoint | Esquema | Paso | Val NLL (total) | Test NLL (total) | Val *Microviricetes* | Test *Microviricetes* |
|---|---|---|---|---|---|---|
| epoch-04/05 minval | tag-Rank / tag-Arc | 3.091 / 3.864 | 0.794 / 0.795 | 0.804 / 0.803 | 0.718 / 0.720 | 0.747 / 0.743 |
| epoch-08 | ambos | 6.183 | 0.847 / 0.845 | 0.849 / 0.849 | 0.766 / 0.763 | 0.789 / 0.787 |
| epoch-16 | ambos | 12.367 | 1.688 / 1.673 | 1.695 / 1.679 | 1.508 / 1.500 | 1.569 / 1.561 |
| epoch-27-last | ambos | 20.779 | 2.696 / 2.700 | 2.695 / 2.699 | 2.382 / 2.380 | 2.455 / 2.460 |

Tamanos: `val` n=176 (*Microviricetes*) / 263 (total); `test` n=889 (*Microviricetes*) / 1.315 (total). No se publican resultados de benchmarks tipo MMLU, HumanEval o GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Como referencia, un checkpoint NeMo2 sin optimizador ocupa ~12 GiB; en precision FP8 la inferencia requiere del orden de 12–16 GiB de VRAM para pesos mas activaciones de contexto (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas. El entrenamiento se realizo con 8 GPUs NVIDIA y Transformer Engine FP8; para inferencia se asume soporte de FP8 (generacion Ampere/Hopper/Blackwell).
- Cabe en GPU consumer: no confirmado; dependiendo de la cuantizacion y del soporte FP8, podria caber en GPUs de 24 GB como la RTX 4090, pero no hay datos del autor.
- Opciones de despliegue: BioNeMo Framework 2.7.1 (container NGC) en formato NeMo2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| bionemo-evo2-7b-8k-smallphages-phix174 (este) | 7B | 8k nt (10.240 nt en entrenamiento) | NVIDIA Open Model License + Apache 2.0 | HF (963 descargas) |
| arcinstitute/savanna_evo2_7b_base | 7B | 8k nt | (no disponible en la informacion) | HF (base) |
| evo2/7b-8k:1.0 (NVIDIA BioNeMo NGC) | 7B | 8k nt | NVIDIA Open Model License | NGC |
| Modelos genomicos comparables (p. ej. Evo2 40B) | no disponible | no disponible | no disponible | no disponible |

No se han aportado datos de rendimiento comparativo entre alternativas en la informacion disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con genomas de bacteriofagos; no utilizar con secuencias viricas eucariotas ni con ADN no fagico.
- Las secuencias generadas son disenos computacionales no validados experimentalmente.
- El modelo solo cubre genomas pequenos (≤ 10 kb) y secuencias de ADN; no es un modelo de proposito general.
- Riesgo de alucinacion biologica: puede generar secuencias plausibles pero inviables; cualquier resultado debe validarse in silico y en laboratorio.
- El esquema de etiquetas define el comportamiento: usar una etiqueta incorrecta sesga la generacion hacia el nivel de identidad equivocado; verificar la definicion de `+~`, `+^`, `+#`, `+$`, `+!` en cada esquema (`tag-Arc` vs `tag-Rank`).
- Licencia NVIDIA Open Model License (campo `other`): revisar los terminos antes de uso comercial; el autor indica tambien componentes Apache 2.0.
- Formato NeMo2 no estandar: requiere BioNeMo Framework 2.7.1 o conversion para otros runtimes.
- No hay datos publicados de latencia, throughput ni cuantizaciones alternativas.
- Sesgos conocidos no documentados; el conjunto de datos procede de bases publicas (NCBI Virus, IMG/VR, MGV, GPD, PhageScope) y hereda sus sesgos de muestreo.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/CSBL-at-Korea-University/bionemo-evo2-7b-8k-smallphages-phix174)
- [Modelo base: arcinstitute/savanna_evo2_7b_base](https://huggingface.co/arcinstitute/savanna_evo2_7b_base)
- [BioNeMo Framework container (NGC)](https://catalog.ngc.nvidia.com/orgs/nvidia/clara/containers/bionemo-framework/-)
- [NVIDIA Open Model License](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/)
- Referencia: King et al., *Science*, 2026 (supervised fine-tuning)
- Referencia genomica: ΦX174 NC_001422.1, M13 NC_003287.2, MS2 NC_001417.2 (NCBI)
