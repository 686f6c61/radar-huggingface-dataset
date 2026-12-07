# Cheatallin/GrowthFactorIdentifier

## Resumen

GrowthFactorIdentifier es un repositorio de clasificación de secuencias proteicas desarrollado por el usuario Cheatallin, orientado a la identificación de factores de crecimiento en proteínas de vertebrados. No se trata de un modelo generativo ni de un LLM, sino de un conjunto de cuatro cabezales de clasificación (dos pipelines completos) entrenados sobre representaciones congeladas de dos encoders proteicos preentrenados: ESM-2 150M (biohub/esm2_t30_150M_UR50D) y ProtT5-XL-UniRef50 (Rostlab/prot_t5_xl_half_uniref50-enc). Cada pipeline aplica primero un cribado binario (¿es un factor de crecimiento?) y, si la secuencia pasa, asigna una de ocho familias.

El modelo resuelve un problema concreto de anotación funcional de proteínas: dado un FASTA con secuencias completas de 1 a 1.022 aminoácidos estándar, determina si la proteína es un factor de crecimiento y a qué familia pertenece (EGF/ErbB, FGF, PDGF, VEGF, TGF-β, IGF, neurotrofinas clásicas o HGF). Es relevante como herramienta de triaje bioinformático, no como modelo de propósito general: su valor está en el rendimiento reportado sobre un panel externo de 713 secuencias de 69 unidades taxonómicas, con una tasa de acierto final del 97,76% (ESM-2) y del 99,30% (ProtT5 + Ridge).

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, tamaño de 0,0 GB (solo contiene los cabezales y el manifiesto, no los pesos de los encoders) y fue creado el 7 de diciembre de 2026. La licencia no está declarada, lo que constituye una limitación importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de cabezales clásicos (LightGBM, Ridge) sobre representaciones congeladas de encoders transformer proteicos (ESM-2 150M y ProtT5-XL) |
| Parametros totales | No disponible para los cabezales; encoders base: ESM-2 150M (150M) y ProtT5-XL (~3B, según checkpoint upstream) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Secuencias de 1 a 1.022 aminoácidos estándar |
| Tipos de cuantizacion | No disponible (el pipeline reporta float32 para ESM-2 y float16 en GPU para ProtT5) |
| Idiomas soportados | No aplica (entrada de secuencias proteicas, no texto natural) |
| Licencia | No disponible |
| Formato de pesos | Cabezales en `heads/` (LightGBM y Ridge); encoders cargados desde checkpoints upstream; manifiesto en `manifest.json` |

## Arquitectura y entrenamiento

El repositorio contiene dos pipelines independientes. El primero, denominado Base ESM-2, usa ESM-2 150M con representaciones de residuos de la capa final, aplica un cribado BiTimeMix-6 sobre 32 bins ordenados de residuos y un clasificador de familia LightGBM sobre la media de la proteína completa. El segundo, ProtT5 + Ridge, usa el encoder-only ProtT5-XL-UniRef50 con regresión Ridge tanto en el cribado como en la clasificación de familia, operando sobre la media de la proteína completa. En ambos casos los encoders permanecen congelados y solo se entrenan los cabezales.

El entrenamiento se realizó sobre el benchmark Growth Factor Family Binary V2: 3.161 registros de ajuste y 802 de tuning para el cribado binario, y 1.729 y 442 registros respectivamente para los cabezales de familia. Cada cabezal se seleccionó tras ocho trials de Optuna sobre la partición de tuning y se congeló antes de la evaluación externa. La evaluación externa usó 713 secuencias de 69 unidades taxonómicas ausentes de seis datasets previos del proyecto, con 270 positivos y 443 controles; el panel combinó 629 secuencias basadas en ortología uno-a-uno de alta confianza de Ensembl y 84 registros revisados de UniProtKB/Swiss-Prot. Los controles incluyeron proteínas de vías relacionadas como receptores y otros no ligandos.

## Capacidades

- Clasificación binaria de secuencias proteicas como factor de crecimiento o control (cribado de primera etapa).
- Asignación de familia entre ocho clases: EGF/ErbB, FGF, PDGF, VEGF, TGF-β, IGF, neurotrofinas clásicas y HGF.
- Procesamiento de secuencias completas de 1 a 1.022 aminoácidos estándar en formato FASTA.
- Ejecución de ambos pipelines en paralelo mediante `--pipeline both`, con salida a CSV.
- Uso de umbrales de cribado congelados y registrados en `manifest.json`, lo que garantiza reproducibilidad.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un clasificador de secuencias, no un modelo generativo.

## Casos de uso

- Triaje de anotación funcional en genomas recién secuenciados: dado un proteoma predicho, el pipeline criba secuencias candidatas a factor de crecimiento y asigna familia, reduciendo el número de proteínas que requieren revisión manual.
- Priorización en estudios de familias génicas: permite separar rápidamente miembros de las ocho familias soportadas frente a proteínas de vías relacionadas (receptores, otros ligandos) que actúan como controles negativos.
- Curaduría de bases de datos biológicas: uso como pre-filtro antes de la revisión experta en UniProtKB o Ensembl, aprovechando la tasa de acierto final del 99,30% del pipeline ProtT5 + Ridge sobre el panel externo.
- Análisis comparativo entre pipelines: el repositorio permite ejecutar ESM-2 y ProtT5 + Ridge sobre el mismo FASTA y comparar decisiones, útil para investigación metodológica sobre representaciones proteicas congeladas.
- Docencia y benchmarking de encoders proteicos: sirve como caso de estudio reproducible de clasificación con encoders congelados y cabezales ligeros, con particiones y umbrales documentados.
- Filtrado en pipelines de descubrimiento de ligandos: descarta secuencias que no son factores de crecimiento antes de análisis más costosos (modelado estructural, docking), ahorrando cómputo.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el panel externo de 713 secuencias (270 positivos, 443 controles):

| Resultado externo | Base ESM-2 | ProtT5 + Ridge |
|---|---:|---:|
| Positivos que pasan el cribado | 269/270 | 269/270 |
| Rechazo correcto de controles | 434/443 | 439/443 |
| Positivo aceptado y familia correcta | 263/270 | 269/270 |
| Decisión final correcta | 697/713 (97,76%) | 708/713 (99,30%) |
| Matthews correlation coefficient binario | 0,9706 | 0,9852 |

Desglose por familia (aciertos tras ambas etapas):

| Familia positiva | Registros externos | Base ESM-2 | ProtT5 + Ridge |
|---|---:|---:|---:|
| EGF/ErbB | 35 | 30 | 34 |
| FGF | 74 | 73 | 74 |
| PDGF | 17 | 17 | 17 |
| VEGF | 14 | 14 | 14 |
| TGF-β | 95 | 94 | 95 |
| IGF | 8 | 8 | 8 |
| Neurotrofinas clásicas | 22 | 22 | 22 |
| HGF | 5 | 5 | 5 |

No se han publicado resultados de benchmarks estándar de LLM (MMLU, HumanEval, GSM8K) porque no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del encoder cargado. ESM-2 150M en float32 requiere del orden de 0,6 GB solo para pesos, más overhead de activaciones; ProtT5-XL (~3B) en float16 requiere varios GB y se reporta ejecución en GPU con float16.
- GPU recomendadas: no especificadas por el autor; ProtT5-XL en float16 se beneficia de GPU con al menos 8-16 GB de VRAM. ESM-2 150M puede ejecutarse en GPU consumer modestas o incluso en CPU para lotes pequeños.
- Cabe en GPU consumer: ESM-2 150M sí; ProtT5-XL probablemente en RTX 3090/4090 (24 GB) en float16, aunque no está confirmado en la información disponible.
- Opciones de despliegue: el repositorio proporciona `predict.py` con dependencias en `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia |
|---|---|---|---|---|---|
| GrowthFactorIdentifier (ProtT5 + Ridge) | Clasificador sobre encoder congelado | Encoder ~3B + cabezal Ridge | 1-1.022 aa | 99,30% decisión final en panel externo | No disponible |
| GrowthFactorIdentifier (Base ESM-2) | Clasificador sobre encoder congelado | Encoder 150M + cabezal LightGBM | 1-1.022 aa | 97,76% decisión final en panel externo | No disponible |
| ESM-2 150M (biohub) | Encoder proteico | 150M | No disponible | No aplica (modelo base) | No disponible en esta ficha |
| ProtT5-XL-UniRef50 (Rostlab) | Encoder proteico | ~3B | No disponible | No aplica (modelo base) | No disponible en esta ficha |

No se dispone de comparativas con otros clasificadores específicos de familias de factores de crecimiento en la información proporcionada.

## Limitaciones y advertencias

- Ámbito restringido a ocho familias de factores de crecimiento de vertebrados; cualquier proteína fuera de ese ámbito recibe `CONTROL`, lo que puede confundirse con un negativo real.
- Sesgo de evaluación: de los 270 positivos externos, 233 comparten un gen de referencia humano con un registro del conjunto de ajuste original, y las cinco entradas de HGF corresponden a un único gen de referencia. Las afirmaciones sobre grupos de homología independientes requieren una evaluación con grupos retenidos.
- Las etiquetas de evidencia combinan anotaciones funcionales revisadas con asignaciones apoyadas en ortología; algunas secuencias externas podrían haber aparecido en los corpus de preentrenamiento de los encoders upstream.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y de asignación errónea de familia en secuencias atípicas o truncadas.
- Los resultados reportados corresponden a configuraciones congeladas (float32 para ESM-2, float16 en GPU para ProtT5) y a un conjunto concreto de controles; no deben extrapolarse sin revalidación.
- Licencia no declarada: no está claro si se permite uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Repositorio con 0 descargas y 0 likes, creado recientemente: no hay evidencia de validación independiente por la comunidad.
- Uso previsto limitado a investigación, benchmarking y triaje de anotación; la actividad biológica debe confirmarse experimentalmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Cheatallin/GrowthFactorIdentifier
- Checkpoint ESM-2: https://huggingface.co/biohub/esm2_t30_150M_UR50D
- Checkpoint ProtT5: https://huggingface.co/Rostlab/prot_t5_xl_half_uniref50-enc
- Código fuente FAIR ESM: https://github.com/facebookresearch/esm
- Documentación de confianza en ortología Ensembl: https://static.ensembl.org/info/genome/compara/Ortholog_qc_manual.html
- Registros revisados UniProtKB: https://www.uniprot.org/uniprotkb?query=reviewed%3Atrue
