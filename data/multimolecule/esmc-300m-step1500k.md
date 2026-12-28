# multimolecule/esmc-300m-step1500k

## Resumen
`multimolecule/esmc-300m-step1500k` es un checkpoint de 300 millones de parámetros de ESM Cambrian (ESMC), un modelo de lenguaje de proteínas de tipo encoder-only entrenado con objetivo de modelado de lenguaje enmascarado (MLM) sobre miles de millones de secuencias de proteínas. Lo publica el equipo de MultiMolecule como implementación no oficial del trabajo "Language Modeling Materializes a World Model of Protein Biology" de Biohub (Candido, Hayes, Derry, Rao, Lin, Rives y colaboradores), y deriva del checkpoint original `biohub/ESMC-300M-step1500k`.

Este checkpoint concreto pertenece al estudio de escalado de ESMC y corresponde a 1.500.000 pasos de entrenamiento; según la model card, sus pesos difieren de los del modelo `multimolecule/esmc-300m` estándar. La tarea principal es `fill-mask` sobre secuencias de aminoácidos: dado un contexto proteico con un residuo enmascarado (`<mask>`), el modelo predice la distribución de probabilidad sobre los aminoácidos posibles. Es relevante porque permite obtener representaciones de proteínas de alta calidad para anotación funcional, diseño y análisis de variantes sin necesidad de entrenar desde cero, y porque el equipo de MultiMolecule ha verificado que las representaciones intermedias coinciden con la implementación original.

El modelo se distribuye en formato safetensors con la librería `multimolecule`, tiene 332.945.317 parámetros según los metadatos del Hub, ocupa 2,7 GB en el repositorio y se publica bajo licencia AGPL-3.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (ESM Cambrian, ESMC) |
| Parámetros totales | 332.945.317 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones de terceros no documentadas) |
| Idiomas soportados | no aplica: modelo de secuencias de proteínas (alfabeto de aminoácidos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (PyTorch) |
| Librería | multimolecule |
| Pipeline | fill-mask |
| Modelo base | biohub/ESMC-300M-step1500k |
| Token de máscara | `<mask>` |
| Tamaño del repositorio | 2,7 GB |
| Datasets de entrenamiento | multimolecule/uniref, multimolecule/mgnify, multimolecule/jgi |

## Arquitectura y entrenamiento
ESMC es un transformer encoder-only entrenado de forma auto-supervisada sobre secuencias de proteínas con objetivo MLM: el modelo predice tokens de aminoácidos enmascarados a partir del contexto de la secuencia. Este checkpoint de 300M corresponde al estudio de escalado de ESMC en el paso 1.500.000, y la model card indica que sus pesos son distintos de los del modelo `multimolecule/esmc-300m` publicado como versión estándar. La familia ESMC incluye variantes de 300M, 600M y 6B parámetros, además de 14 checkpoints intermedios del estudio de escalado.

Los datos de entrenamiento citados en los metadatos son UniRef, MGnify y JGI, es decir, bases de secuencias de proteínas a gran escala; la model card menciona "miles de millones de secuencias de proteínas" entrenadas de forma auto-supervisada. No se detallan en la información disponible el número exacto de tokens, la composición porcentual del dataset ni si hubo etapas de ajuste fino adicionales (RLHF/DPO no aplican a un modelo MLM de proteínas). MultiMolecule declara que las representaciones intermedias del modelo coinciden con las de la implementación oficial de Biohub, lo que respalda la fidelidad de la reimplementación.

## Capacidades
- Predicción de residuos enmascarados (`fill-mask`) sobre secuencias de aminoácidos, devolviendo una distribución de probabilidad sobre el alfabeto de aminoácidos.
- Generación de representaciones (embeddings) de proteínas por residuo y por secuencia, útiles como features para tareas downstream.
- Puntuación de secuencias y de variantes mediante verosimilitud de tokens enmascarados o marginales.
- Manejo del alfabeto proteico estándar y de tokens especiales; en los ejemplos de la model card aparecen aminoácidos como L, J, V, I, F, A, G, S, R, E, Y, P.
- No es un modelo de chat ni de generación de texto libre: no dispone de tool calling, modo agente ni razonamiento multi-paso.
- No soporta visión, audio ni capacidades multimodales.
- Capacidad multilingüe: no aplica (dominio proteico, no lenguaje natural).

## Casos de uso
- Anotación de variantes missense: enmascarar la posición de una variante en la secuencia y comparar la probabilidad del aminoácido original frente al mutante para priorizar variantes potencialmente deletéreas o benignas.
- Rellenado de huecos en alineamientos y secuencias incompletas: usar `fill-mask` para reconstruir residuos ausentes en fragmentos proteicos y validar la coherencia de la secuencia.
- Extracción de embeddings para clasificación funcional: generar representaciones por secuencia y entrenar clasificadores ligeros para predicción de localización subcelular, familia enzimática o función molecular.
- Búsqueda y agrupamiento de proteínas: calcular embeddings de secuencias y usar similitud coseno para clustering o recuperación de homólogos sin depender exclusivamente de alineamientos múltiples.
- Filtrado en pipelines de diseño de proteínas: puntuar candidatos generados por modelos generativos y descartar secuencias con baja verosimilitud bajo ESMC antes de validación experimental.
- Predicción de sitios funcionales y residuos conservados: analizar la sensibilidad de la probabilidad de cada posición al enmascararla para identificar residuos críticos en estudios de mutagénesis.
- Análisis de proteínas virales y patógenas: los ejemplos de la model card incluyen proteína prión, interleucina 10, Zaire ebolavirus, SARS coronavirus, insulina, CDKN2A y HPV16 E6, lo que ilustra su uso en caracterización de secuencias de interés biomédico.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye ejemplos cualitativos de `fill-mask` con sus puntuaciones (por ejemplo, para la proteína prión en la posición enmascarada, L con 0,339274, J con 0,207956, V con 0,134749, I con 0,127465 y F con 0,071334), que no constituyen una evaluación de benchmarks.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB solo de pesos (332,9M × 4 bytes), más activaciones y overhead; en fp16/bf16 alrededor de 0,7 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en precisión reducida; A100, H100, L40S o RTX 4090 son adecuadas y permiten lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4090) en fp16/bf16; en CPU es viable para secuencias individuales.
- Opciones de despliegue: la librería `multimolecule` (recomendada por el autor) y PyTorch; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, y al ser un encoder MLM de proteínas no es un caso de uso típico de servidores de generación de texto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multimolecule/esmc-300m-step1500k | 332,9M | no disponible | fill-mask / embeddings | AGPL-3.0 | Hugging Face (MultiMolecule) |
| multimolecule/esmc-300m | 300M (aprox.) | no disponible | fill-mask / embeddings | no disponible en la información | Hugging Face (MultiMolecule) |
| multimolecule/esmc-600m | 600M (aprox.) | no disponible | fill-mask / embeddings | no disponible en la información | Hugging Face (MultiMolecule) |
| multimolecule/esmc-6b | 6B (aprox.) | no disponible | fill-mask / embeddings | no disponible en la información | Hugging Face (MultiMolecule) |
| biohub/ESMC-300M-step1500k | 300M (aprox.) | no disponible | fill-mask / embeddings | no disponible en la información | Hugging Face (Biohub, modelo base) |

La comparativa se limita a la propia familia ESMC, ya que la información proporcionada no incluye datos de otros modelos de proteínas (por ejemplo, ESM-2) ni resultados de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias
- Es una implementación no oficial: la model card de este repositorio la ha redactado el equipo de MultiMolecule, no el equipo que entrenó ESMC. El repositorio oficial es Biohub/esm.
- Los pesos de este checkpoint (paso 1.500.000 del estudio de escalado) son distintos de los de `multimolecule/esmc-300m`; no deben intercambiarse sin revalidar resultados.
- Riesgo de alucinación en sentido biológico: el modelo produce distribuciones de probabilidad sobre aminoácidos, no anotaciones verificadas; las predicciones deben validarse experimentalmente o con herramientas complementarias.
- Sesgos de datos: el entrenamiento con UniRef, MGnify y JGI refleja la composición y los sesgos de esas bases de datos (sobrerrepresentación de organismos modelo y de proteínas bien estudiadas).
- Limitaciones de contexto: la longitud máxima de secuencia no está documentada en la información disponible; secuencias muy largas pueden requerir truncado o estrategias por fragmentos.
- Restricción de licencia: AGPL-3.0 impone obligaciones de copyleft para uso comercial y distribución de obras derivadas; conviene revisar el cumplimiento antes de integrarlo en productos propietarios.
- Al no ser un modelo generativo de texto, no ofrece garantías de formato de salida ni de seguimiento de instrucciones; su uso en producción debe encapsularse en pipelines que interpreten las puntuaciones.
- No hay datos publicados de benchmarks, latencia ni throughput, por lo que la evaluación de rendimiento debe realizarse por cuenta propia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/multimolecule/esmc-300m-step1500k
- Modelo base: https://huggingface.co/biohub/ESMC-300M-step1500k
- Variante ESMC 6B: https://huggingface.co/multimolecule/esmc-6b
- Variante ESMC 600M: https://huggingface.co/multimolecule/esmc-600m
- Variante ESMC 300M: https://huggingface.co/multimolecule/esmc-300m
- Checkpoint ESMC-6B paso 250k: https://huggingface.co/multimolecule/esmc-6b-step250k
- Checkpoint ESMC-6B paso 500k: https://huggingface.co/multimolecule/esmc-6b-step500k
- Checkpoint ESMC-6B paso 750k: https://huggingface.co/multimolecule/esmc-6b-step750k
- Checkpoint ESMC-6B paso 1000k: https://huggingface.co/multimolecule/esmc-6b-step1000k
- Repositorio oficial de ESMC (Biohub): https://github.com/Biohub/esm
- Artículo de referencia: https://doi.org/10.64898/2026.06.03.729735
