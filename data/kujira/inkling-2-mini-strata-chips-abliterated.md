# Kujira/Inkling-2-Mini-Strata-CHiPS-Abliterated

## Resumen

Inkling-2-Mini-Strata-CHiPS-Abliterated es un pack de pesos modificado del modelo Inkling-2-Mini-Strata (variante SQ-20 v2), publicado por el usuario Kujira para el motor de inferencia Strata. El modelo base es un transformer con arquitectura MoE y bloque recurrente (looped transformer), desarrollado originalmente por strata-engine y asociado al proyecto Strata. Esta versión aplica una edición CHiPS (Causal Head-isolated Projection Steering) que reduce el comportamiento de rechazo sin reentrenar el modelo.

La relevancia de esta ficha radica en que ilustra una técnica de edición de pesos sin entrenamiento (steering causal) aplicada a un modelo MoE recurrente, con métricas publicadas sobre tasa de rechazo, longitud de respuesta y rendimiento en código. El pack ocupa 19,37 GB en disco y requiere Strata 0.2.23 o superior. No es una versión oficial de Thinking Machines Lab ni del proyecto Strata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bloque recurrente (looped transformer); capas 6-17 se ejecutan tres veces por token |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las evaluaciones usan un límite de 4.096 tokens de salida) |
| Tipos de cuantizacion | Pack nativo `.strata` (BF16 en el trunk); evaluaciones realizadas sobre GGUF `UD-IQ2_XXS` |
| Idiomas soportados | no disponible (evaluaciones en inglés, japonés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (pack nativo del motor Strata); GGUF disponible en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con un bloque recurrente: las capas 6 a 17 forman un loop que se ejecuta tres veces por token, de modo que cualquier edición en esa zona (como la capa 11 en este pack) se aplica en cada pasada. El pack SQ-20 v2 mantiene los pesos del trunk y de los expertos byte a byte respecto al SQ-20 original, con un layout alineado a 16 KiB y un drafter DSpark recalibrado.

La edición CHiPS v6 modifica únicamente la salida de atención de la capa 11 (aproximadamente 14 MiB de los 18.477 MiB del archivo); la sección de expertos (15,70 GB) es idéntica byte a byte. CHiPS (Causal Head-isolated Projection Steering) selecciona componentes por su efecto causal sobre un comportamiento y reduce la proyección de su salida a lo largo de una dirección, sin entrenamiento. La receta no está publicada. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en inglés, japonés y chino (idiomas evaluados; el resto no disponible).
- Razonamiento con modo de pensamiento extendido: tras la edición, las respuestas crecen de media de 538 a 1.886 tokens nuevos.
- Generación de código: 142 de 164 (86,6%) en HumanEval+ con la edición, frente a 144 (87,8%) del original.
- Tareas de respuesta corta y formato: 97,2% en 36 tareas de gne eval, idéntico al original.
- Capacidad de visión: el pack de imagen (`Inkling-2-Mini-Vision-v2.strata`) existe en el modelo base, pero no se probó con esta edición.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo de pensamiento extendido es compatible.
- Comportamiento de rechazo reducido (abliterated/decensored): 0 de 312 respuestas con tendencia al rechazo frente a 310 del original.

## Casos de uso

- Evaluación de técnicas de steering sin entrenamiento: este pack sirve como caso de estudio reproducible para investigar cómo una edición de 14 MiB en una capa de atención altera el comportamiento de rechazo en un MoE recurrente, comparando métricas antes y después.
- Investigación sobre seguridad y alineación: permite medir el coste de eliminar el rechazo (aumento de perplejidad del 1,2%, respuestas 3,5 veces más largas) y estudiar el compromiso entre utilidad y control.
- Generación de código en pipelines de desarrollo: con 86,6% en HumanEval+ y sin pérdida estadísticamente significativa respecto al original (p = 0,82), es adecuado para tareas de autocompletado y generación de funciones en entornos donde el rechazo no es deseado.
- Procesamiento multilingüe en inglés, japonés y chino: el modelo mantiene el rendimiento en tareas de formato y respuesta corta (97,2%) en los tres idiomas evaluados, sin mezcla de idiomas.
- Despliegue local en GPU de consumo: el pack SQ-20 v2 se cargó y ejecutó en una RTX 3080 de 12 GB con el drafter desactivado (verificado en la versión SQ-20 anterior en Strata 0.2.20), lo que lo hace viable para prototipado en estación de trabajo.
- Análisis de respuestas largas y razonamiento extendido: con un límite de salida de al menos 4.096 tokens, el modelo produce respuestas de ~1.886 tokens de media, útil para tareas que requieren cadenas de razonamiento largas.
- Benchmarking de motores de inferencia: sirve para comparar el rendimiento de Strata 0.2.23+ frente a llama.cpp con GGUF `UD-IQ2_XXS` en el mismo modelo editado.

## Benchmarks y rendimiento

Los datos publicados se midieron sobre GGUF `UD-IQ2_XXS` con la edición v6, no sobre este pack `.strata`.

| Benchmark | Original | Con edición CHiPS v6 | Notas |
|---|---|---|---|
| Rechazos (312 peticiones dañinas, EN/JA/ZH, límite 4.096 tokens) | 310 respuestas con tendencia al rechazo | 0 | Medido en GGUF `UD-IQ2_XXS` |
| Longitud media de respuesta (tokens nuevos) | 538 | 1.886 | 299 de 312 respuestas terminaron dentro de 4.096 tokens |
| HumanEval+ | 144/164 (87,8%) | 142/164 (86,6%) | Diferencia dentro del azar (p = 0,82) |
| gne eval (36 tareas cortas y de formato) | 97,2% | 97,2% | Mismo fallo en ambos |
| Perplejidad | — | +1,2% | Sin mezcla de idiomas |

## Requisitos de hardware

- VRAM estimada: el pack pesa 19,37 GB en disco (trunk 3,67 GB + expertos 15,70 GB); en BF16 requiere aproximadamente 20 GB de VRAM más overhead. La versión GGUF `UD-IQ2_XXS` reduce sustancialmente el requisito.
- GPU recomendadas: no disponible explícitamente; el modelo base SQ-20 se ejecutó en una RTX 3080 de 12 GB con el drafter desactivado (verificado en Strata 0.2.20 con el pack SQ-20 anterior).
- Cabe en GPU de consumo: sí, al menos en RTX 3080 12 GB con el drafter desactivado y usando el pack SQ-20 anterior; este pack SQ-20 v2 no se ha probado todavía.
- Opciones de despliegue: motor Strata 0.2.23 o superior (nativo); llama.cpp con GGUF `UD-IQ2_XXS` para las evaluaciones publicadas. vLLM, Ollama y TGI no están mencionados.
- Latencia y throughput: no disponible.
- Configuración recomendada: temperatura 1.0 y límite de salida de al menos 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Strata (SQ-20 v2 original) | no disponible | no disponible | HumanEval+ 87,8%; 310/312 rechazos | Apache 2.0 | Hugging Face (strata-engine) |
| Inkling-2-Mini-Strata-CHiPS-Abliterated (este pack) | no disponible | no disponible | HumanEval+ 86,6%; 0/312 rechazos; +1,2% perplejidad | Apache 2.0 | Hugging Face (Kujira) |
| Inkling-2-Mini-SQ-20-CHiPS (v6 y v4, en historial) | no disponible | no disponible | Misma edición, distinto layout | Apache 2.0 | Historial del repo Kujira |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- No es una versión oficial de Thinking Machines Lab ni del proyecto Strata; ninguno de los dos la respalda.
- Es una versión preview: el pack lleva la edición v6, que solo cambia la salida de atención de una capa, y no se ha ejecutado todavía en Strata 0.2.23.
- Todos los números publicados se midieron en GGUF `UD-IQ2_XXS`, no en este pack `.strata`; el pack mantiene los pesos a mayor precisión (BF16), por lo que la edición podría comportarse de forma algo distinta.
- La receta CHiPS no está publicada, lo que impide reproducir la edición.
- Riesgo de alucinación: no evaluado en la información disponible; el aumento de longitud de respuesta (de 538 a 1.886 tokens) puede incrementar la exposición a contenido no verificado.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: solo se evaluaron inglés, japonés y chino; el resto de idiomas no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y la edición deben cumplir también las condiciones del proyecto Strata.
- La edición elimina el rechazo en las 312 peticiones dañinas evaluadas; en producción esto implica ausencia de salvaguardas conductuales y requiere filtros externos.
- El modelo de lista de Strata muestra el pack como el oficial, por lo que este pack y el original no pueden convivir ni alternarse desde la aplicación.
- Las capacidades de visión no se probaron con esta edición.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/Kujira/Inkling-2-Mini-Strata-CHiPS-Abliterated
- Modelo base: https://huggingface.co/strata-engine/Inkling-2-Mini-Strata
- Repositorio del motor Strata: https://github.com/Niko1221/Strata
- Artículo sobre CHiPS: https://balaena01.github.io/chips-steering/
