# DreamStarPaint/AetherFold-v05

## Resumen

AetherFold v0.5 es un modelo de red neuronal física ("physics neural network") de 6,57 millones de parámetros desarrollado por DreamStarPaint, diseñado para generar poesía china clásica en forma métrica regulada (七律, verso regulado de 7 caracteres por 8 líneas) a partir de etiquetas temáticas discretas de una taxonomía de 100 etiquetas. El modelo no emplea componentes Transformer: su pasada hacia delante es una evolución discreta de campos osciladores complejos con acoplamiento espectral.

La relevancia de esta versión radica en que corrige un defecto mecanístico de su predecesor, Loop-PNN V7.1, cuyo condicionamiento por etiquetas estaba roto (label gap de −0,022, es decir, permutar las etiquetas aumentaba la confianza del modelo). AetherFold introduce un campo de base plegado ("folded basis field") con núcleo efectivo calculado a partir de la pregunta y un acoplamiento coherente entre posiciones, logrando un label gap de +0,108 con un 17 % menos de parámetros y una latencia de 4,5 ms (3,7 veces más rápido que V7.1).

El modelo se distribuye bajo licencia Apache 2.0 y está orientado a un dominio muy específico: la generación poética condicionada por tema y forma métrica. No es un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal física (physics neural network) con estados osciladores complejos, campo de base plegado y acoplamiento coherente entre posiciones; sin componentes Transformer |
| Parametros totales | 6,57 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65 tokens (longitud de secuencia del corpus) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino clásico (corpus chinese-poetry); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (tamaño del repo en Hugging Face: 0,0 GB) |

## Arquitectura y entrenamiento

AetherFold v0.5 sustituye las matrices de valor densas de V7.1 (12 matrices d×d, 1,77 M de parámetros) por un campo de base plegado de 16 bases compartidas en un espacio de dimensión r, más proyecciones de extremo, lo que reduce el núcleo a unos 65 K de parámetros. El núcleo efectivo se calcula a partir de la pregunta: la base se rota según la fase de la pregunta, de modo que el condicionamiento entra en la dinámica del núcleo y no como sesgo aditivo en el borde. Además, se añade un acoplamiento coherente entre posiciones (coherencia multi-cabeza con soporte causal), que era la carencia real que hacía que la pérdida de V7.1 se estancara en 5,7.

El entrenamiento se realizó sobre 362 012 secuencias de entrenamiento y 200 de validación extraídas de `chinese-poetry/chinese-poetry` (413 356 registros brutos), con vocabulario de 8 016 tokens, longitud de secuencia 65 y semilla de partición 20261129. El formato de secuencia es `<d> etiquetas <e> <t> título <p> cuerpo <eos>`. No se menciona en la información disponible el uso de RLHF, DPO ni número total de tokens de entrenamiento; la model card indica que V7.1 seguía entrenándose a 20 000 pasos con la NLL aún descendiendo, y reporta métricas de AetherFold a 20k pasos.

## Capacidades

- Generación de poesía china clásica en forma de verso regulado (七律: 7 caracteres × 8 líneas) con patrón tonal, esquema de rima y paralelismo de pareados.
- Condicionamiento por etiquetas temáticas discretas de una taxonomía de 100 etiquetas (label gap de +0,108, el mejor del proyecto entre los modelos de física).
- Generación de título y cuerpo a partir de etiquetas y forma métrica.
- Inferencia de baja latencia: 4,5 ms por pasada.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible; el dominio es exclusivamente chino clásico.

## Casos de uso

- Generación poética condicionada por tema: dado un conjunto de etiquetas de la taxonomía de 100 temas, el modelo produce un poema regulado con título y cuerpo; es adecuado porque el condicionamiento por etiquetas funciona de forma causal (label gap positivo).
- Composición con forma métrica fija: el modelo está entrenado específicamente para 七律 (7×8), por lo que puede usarse en aplicaciones de generación de poesía con restricciones formales estrictas.
- Prototipado de investigación en redes neuronales físicas: con 6,57 M de parámetros y 4,5 ms de latencia, sirve como banco de pruebas para estudiar condicionamiento por etiquetas en arquitecturas sin Transformer.
- Demos interactivas de bajo coste: el modelo cabe en cualquier GPU de consumo y se puede servir en una demo en vivo (existe una demo publicada en ModelScope Studio).
- Generación por lotes en CPU o GPU modesta: por su tamaño y latencia, puede ejecutarse en pipelines de generación masiva de poemas temáticos sin requisitos de hardware elevados.
- Estudio de ablaciones y mecanismos de condicionamiento: la model card documenta un estudio de ablación que seleccionó v0.5, lo que lo hace útil como referencia reproducible (semilla de partición 20261129) en experimentos de arquitectura.

## Benchmarks y rendimiento

Los datos disponibles comparan AetherFold v0.5 con Loop-PNN V7.1 dentro del mismo proyecto:

| Modelo | Parametros | NLL | Label gap | Latencia | Ranking subjetivo |
|---|---:|---:|---:|---:|---:|
| Loop-PNN V7.1 (20k) | 7,93 M | 4,4230 | −0,022 (roto) | 16,8 ms | 5.º de 8 |
| AetherFold v0.5 | 6,57 M (−17 %) | 5,8428 / 5,4970 @20k | +0,108 (mejor en física) | 4,5 ms (3,7× más rápido) | 4.º de 8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card reconoce explícitamente un coste en calidad de salida frente a V7.1 (NLL 5,8428 frente a 4,4230), compensado por el mejor condicionamiento, menor tamaño y menor latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 6,57 M de parámetros, el modelo es del orden de decenas de MB en precisión completa, pero no se publican cifras oficiales.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU de consumo es suficiente.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (6,57 M de parámetros), aunque no se especifican modelos concretos.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI); existe una demo en ModelScope Studio.
- Latencia y throughput estimados: latencia de 4,5 ms por pasada según la model card; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NLL | Label gap | Latencia | Licencia |
|---|---:|---:|---:|---:|---:|---|
| AetherFold v0.5 | 6,57 M | 65 | 5,8428 / 5,4970 @20k | +0,108 | 4,5 ms | Apache 2.0 |
| Loop-PNN V7.1 | 7,93 M | no disponible | 4,4230 | −0,022 | 16,8 ms | no disponible |
| Standard Transformer (proyecto) | no disponible | no disponible | 4,4811 | no disponible | no disponible | no disponible |

La model card menciona otros dos modelos del proyecto (cuatro en total en la comparativa interna, con ranking subjetivo de 8 posiciones), pero no se proporcionan sus nombres ni especificaciones en la información disponible. No se dispone de comparación con modelos externos de la misma categoría.

## Limitaciones y advertencias

- Calidad de salida inferior a su predecesor: NLL de 5,8428 frente a 4,4230 de Loop-PNN V7.1; la propia model card lo señala como la limitación honesta del modelo.
- Dominio extremadamente restringido: solo chino clásico y forma métrica 七律; no es un modelo de propósito general.
- Longitud de contexto muy corta (65 tokens), insuficiente para tareas de contexto largo.
- Riesgo de alucinación no evaluado en la información disponible; en generación poética, la fidelidad temática depende del condicionamiento por etiquetas.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni datos de sesgo.
- Tamaño del repositorio en Hugging Face de 0,0 GB: los pesos podrían no estar disponibles en ese repositorio; la model card enlaza a ModelScope como plataforma principal.
- No se documentan tipos de cuantización ni formatos de pesos, lo que dificulta la integración en pipelines estándar de inferencia.
- El modelo se creó en diciembre de 2026 y no registra descargas ni "likes" en Hugging Face; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/DreamStarPaint/AetherFold-v05
- ModelScope (modelo): https://www.modelscope.cn/models/DreamStarPaint/AetherFold-v05
- Demo en ModelScope Studio: https://modelscope.cn/studios/DreamStarPaint/AetherFold-v05-demo
- Modelo predecesor (Loop-PNN V7.1 / AetherPoem-PNN): https://www.modelscope.cn/models/DreamStarPaint/AetherPoem-PNN
- Dataset del corpus: https://www.modelscope.cn/datasets/DreamStarPaint/AetherPoem-Poem-Corpus
- Dataset de secuencias en caché: https://www.modelscope.cn/datasets/DreamStarPaint/AetherPoem-Seq-Cache
- Corpus original: https://github.com/chinese-poetry/chinese-poetry
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
