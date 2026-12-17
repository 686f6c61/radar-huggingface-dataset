# laiking/Cloxodon-9B

## Resumen

Cloxodon-9B es un modelo de decisión genómica de 9.000 millones de parámetros desarrollado por Mathieu Laï-king, ajustado a partir de `baselabs/elephant-1` (Qwen3.5-9B) y destilado del profesor `HuggingFaceBio/Carbon-X` (14,8B). Su propuesta es un modelo de "Sistema Uno": en lugar de generar trazas de razonamiento de cientos de tokens, lee secuencias de ADN y preguntas biológicas en una sola pasada hacia delante y emite probabilidades calibradas sobre opciones candidatas mediante la lectura `slot_lm` de `OneJev`.

La arquitectura es un transformer híbrido con DeltaNet con compuertas y atención completa bidireccional por bloques, con tokenización híbrida de 6-mer para ADN (IUPAC/ACGT). Sobre cinco benchmarks genómicos adaptados (6.091 filas de evaluación, ninguna omitida), el modelo eleva la media del 40,61 % del modelo base al 55,88 % (+15,27 pp), alcanza 0,830 de AUROC en variantes no-SNV y conserva el 83,8 % de la puntuación de un profesor de cadena de pensamiento de 14,8B con una inferencia aproximadamente 4,2 veces más rápida (9,2 decisiones por segundo en H100).

Es relevante ahora porque demuestra que la destilación de conocimiento hacia un modelo de decisión de una sola pasada puede acercarse al rendimiento de un modelo de razonamiento explícito en tareas de efecto de variante, con un coste de inferencia mucho menor, lo que lo hace viable para cribado a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + atención completa bidireccional por bloques (`Qwen3_5ForCausalLM` con lectura de opciones `OneJev` `slot_lm`) |
| Parametros totales | 8.998.892.032 (aproximadamente 9B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (se mencionan ventanas de 8.192 pb en la tarea FrontierVEP) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés y secuencias de ADN IUPAC/ACGT (tokenización híbrida de 6-mer) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

Cloxodon-9B parte de `baselabs/elephant-1`, un modelo de decisión basado en Qwen3.5-9B con la arquitectura `Qwen3_5ForCausalLM` y un mecanismo de lectura de opciones denominado `OneJev` `slot_lm`. La arquitectura combina capas Gated DeltaNet (atención lineal con compuertas) con atención completa bidireccional por bloques, lo que permite procesar secuencias largas de ADN de forma eficiente y, a la vez, mantener interacción global entre posiciones dentro de cada bloque. La entrada se tokeniza con un esquema híbrido de 6-mer que representa nucleótidos y códigos IUPAC.

El entrenamiento se basa en destilación de conocimiento desde `HuggingFaceBio/Carbon-X` (14,8B), un profesor de cadena de pensamiento, hacia un modelo de decisión de una sola pasada. Los conjuntos de datos de entrenamiento y evaluación son versiones adaptadas al formato de decisión de corpus públicos: FineDNA, `wanglab/variant_effect_coding`, `wanglab/variant_effect_non_snv`, GenomeQA, ClinVar-VEP, `GenerTeam/variant-effect-prediction` y `GenerTeam/sequence-recovery`. El autor no detalla el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La innovación central es el paradigma "System One": sustituir la generación autoregresiva de razonamiento por una clasificación calibrada en un único forward pass, con una latencia de aproximadamente 109 ms por decisión en una NVIDIA H100.

## Capacidades

- Clasificación y puntuación calibrada de variantes genómicas (SNV codificantes, inserciones/deleciones y variantes complejas) en formato de elección múltiple.
- Predicción de efecto de variante (VEP) sobre ventanas de hasta 8.192 pb en el benchmark FrontierVEP de ClinVar.
- Comprensión de secuencias de ADN con tokenización híbrida de 6-mer y códigos IUPAC.
- Respuesta a preguntas biológicas de elección múltiple (GenomeQA, seis subtareas).
- Recuperación de la siguiente base en secuencia (NextBase-Choice, selección de +1 base).
- Decisión en una sola pasada con probabilidades calibradas, sin trazas de razonamiento explícitas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el diseño es explícitamente de un solo paso).
- Capacidades multilingües: limitadas a inglés y secuencias de ADN.
- Capacidades especiales: modo de decisión calibrado con lectura `slot_lm`; no se mencionan visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Cribado de efecto de variante a gran escala: el modelo puntúa variantes codificantes y no-SNV en una sola pasada a unas 9 decisiones por segundo en H100, lo que permite priorizar variantes benignas frente a patogénicas en cohortes de miles de individuos antes de una revisión clínica manual.
- Triaje de variantes en ventanas ClinVar de 8.192 pb: con una precisión del 55,5 % y AUROC de 0,612 en FrontierVEP, sirve como primera capa de filtrado en pipelines de interpretación clínica, dejando las variantes ambiguas para modelos de razonamiento más costosos.
- Análisis de indels y variantes complejas: su AUROC de 0,830 en variantes no-SNV lo hace adecuado para tareas donde los modelos basados solo en SNV rinden peor, como la anotación de inserciones y deleciones en paneles de cáncer.
- Recuperación de bases en secuencias de ADN: la tarea NextBase-Choice (+1 base) permite usarlo en pipelines de imputación o validación de secuencias, comparando la base predicha con la observada para detectar errores de ensamblado.
- Evaluación educativa o de QA biológico: con un 54,23 % de precisión macro en las seis subtareas de GenomeQA, puede integrarse en sistemas de preguntas y respuestas de biología como componente de scoring calibrado.
- Destilación y ajuste fino posterior: al ser un modelo de 9B con licencia Apache 2.0 y pesos safetensors, un equipo puede reentrenarlo sobre sus propios datos de decisión genómica sin restricciones comerciales.
- Inferencia de bajo coste frente a modelos de razonamiento: con un 83,8 % de la puntuación de Carbon-X (14,8B) y 4,2 veces más throughput, es adecuado para entornos donde el presupuesto de latencia o de GPU es limitado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| BioReason Coding (`wanglab/variant_effect_coding`, test) | Balanced Accuracy | 58,44 |
| BioReason Coding (`wanglab/variant_effect_coding`, test) | AUROC | 0,6158 |
| BioReason Non-SNV (`wanglab/variant_effect_non_snv`, test) | Balanced Accuracy | 75,72 |
| BioReason Non-SNV (`wanglab/variant_effect_non_snv`, test) | AUROC | 0,8296 |
| GenomeQA, 6 subtareas (`mcq_carbon`, train) | Subtask Macro Accuracy | 54,23 |
| NextBase-Choice (`GenerTeam/sequence-recovery`, test) | Accuracy | 35,5 |
| FrontierVEP (`HuggingFaceBio/clinvar-vep`, test) | Accuracy | 55,5 |
| FrontierVEP (`HuggingFaceBio/clinvar-vep`, test) | AUROC | 0,612 |
| Media de 5 benchmarks (6.091 filas, test) | Mean Primary Score | 55,88 |

Datos adicionales de la model card: la media de 5 benchmarks sube del 40,61 % del modelo base `baselabs/elephant-1` al 55,88 % (+15,27 pp), con una media de 2 semillas de 55,30 % ± 0,57 pp. El modelo retiene el 83,8 % de la puntuación de `HuggingFaceBio/Carbon-X` (14,8B) con aproximadamente 4,2 veces más throughput en H100 (9,2 decisiones por segundo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño (9B parámetros), en FP16 requeriría del orden de 18 GB de pesos más overhead, y en cuantizaciones de 8 y 4 bits bajaría a rangos de 9-10 GB y 5-6 GB respectivamente; el autor no publica estas cifras.
- GPU recomendadas: NVIDIA H100 (el autor reporta ~109 ms por decisión y 9,2 decisiones por segundo en H100). No se mencionan otras GPU.
- Cabe en GPU de consumo: no confirmado por el autor; por tamaño, sería viable en GPUs de 24 GB en cuantización de 8 bits, pero no hay datos publicados.
- Opciones de despliegue: `transformers` (librería declarada), con la arquitectura `Qwen3_5ForCausalLM` y la lectura `OneJev` `slot_lm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~109 ms por decisión y 9,2 decisiones por segundo en H100; 8,5-8,8 decisiones por segundo en el rango citado para cribado de alto rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cloxodon-9B | ~9B | No disponible (ventanas de 8.192 pb en FrontierVEP) | Media 5 benchmarks 55,88 %; AUROC no-SNV 0,830 | Apache 2.0 | Hugging Face |
| `baselabs/elephant-1` (base) | No disponible (deriva de Qwen3.5-9B) | No disponible | Media 5 benchmarks 40,61 % | No disponible | Hugging Face |
| `HuggingFaceBio/Carbon-X` (profesor) | 14,8B | No disponible | Cloxodon retiene el 83,8 % de su puntuación | No disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría (decisión genómica de una sola pasada) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse sobre corpus genómicos públicos (ClinVar, FineDNA, GenomeQA), heredará los sesgos de anotación de esas bases de datos.
- Riesgo de alucinación: el modelo es de clasificación calibrada, no generativo libre; aun así, las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento y no deben interpretarse como diagnóstico clínico.
- Limitaciones de contexto o idioma: solo inglés y secuencias de ADN IUPAC/ACGT; no hay datos publicados sobre la longitud máxima de contexto soportada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `baselabs/elephant-1` y el profesor `HuggingFaceBio/Carbon-X` tienen licencias no detalladas en la información disponible, lo que conviene verificar antes de un despliegue comercial.
- Caveats para producción: los benchmarks están declarados por el autor y marcados como no verificados; la precisión en FrontierVEP (55,5 %) y en NextBase-Choice (35,5 %) es modesta y no apta como única fuente de decisión clínica; no se publican requisitos de VRAM ni opciones de despliegue fuera de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laiking/Cloxodon-9B
- Modelo base: https://huggingface.co/baselabs/elephant-1
- Profesor de destilación: https://huggingface.co/HuggingFaceBio/Carbon-X
- Repositorio de entrenamiento y evaluación: https://github.com/mathieulaiking/decision-dna
- Corpus de entrenamiento adaptado: https://huggingface.co/datasets/laiking/FineDNA-decision
- Suite de evaluación adaptada: https://huggingface.co/datasets/laiking/variant_effect_coding-decision, https://huggingface.co/datasets/laiking/variant_effect_non_snv-decision, https://huggingface.co/datasets/laiking/genomeqa-decision, https://huggingface.co/datasets/laiking/clinvar-vep-decision, https://huggingface.co/datasets/laiking/sequence-recovery-decision
