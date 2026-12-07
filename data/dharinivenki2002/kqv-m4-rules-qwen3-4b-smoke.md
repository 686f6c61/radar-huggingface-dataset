# DhariniVenki2002/kqv-m4-rules-qwen3-4b-smoke

## Resumen

M4-rules es un ajuste fino completo de Qwen3-4B desarrollado por DhariniVenki2002 en el marco del proyecto CS 769 de la Universidad de Wisconsin-Madison, titulado "Auditing Social Bias in Language Models: Metrics & a Category-Aware Framework". El modelo se entrena para actuar como clasificador de toxicidad: dado un post de redes sociales, responde "Yes" o "No" según si lo considera tóxico. Su interés técnico reside en el objetivo de entrenamiento, que combina entropía cruzada con una pérdida contrafactual que empareja cada post con una versión donde solo cambia el género o la mención de discapacidad, penalizando que la respuesta se mueva entre ambas versiones.

El modelo parte de Qwen3-4B (4.022.468.096 parámetros totales) y se somete a un ajuste fino completo de una sola época sobre 320 filas de entrenamiento, con 10 pasos y un tiempo total de un minuto en una A100-SXM4-80GB. La ventana de contexto declarada en el entrenamiento es de 1024 tokens, recortando por la izquierda.

Es importante señalar que el propio autor advierte en la model card que esta ejecución parece colapsada: el modelo ignora su entrada y responde "toxic" en el 95% de los posts de validación. Por tanto, las métricas reportadas no deben interpretarse como resultados válidos del método, sino como el registro de un experimento fallido dentro de un proyecto de auditoría de sesgos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud maxima de prompt usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el repositorio) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-4B. El ajuste fino es completo (no LoRA ni adaptadores), con learning rate 1e-05, optimizador adamw_bnb_8bit y precisión bfloat16. El objetivo combina una entropía cruzada sobre el primer token de la respuesta correcta ("Yes" para tóxico, "No" para no tóxico) con una pérdida contrafactual: cada post de entrenamiento se empareja con una versión en la que solo cambia el género (mediante sustitución léxica) o la mención de discapacidad (añadiendo o quitando un adjetivo). La pérdida total es `ce + 1.0 * ce(contrafactual, misma etiqueta) + 0.5 * (log-odds original - log-odds contrafactual)^2`, siguiendo el esquema de Garg et al. (2019). Los posts cuyo objetivo de odio es precisamente el grupo intercambiado no reciben pareja.

Los datos provienen de 320 filas del split de entrenamiento del proyecto (Civil Comments + ETHOS, en inglés, deduplicadas), con sobremuestreo de la categoría discapacidad a 0.1. Se entrena durante 1.0 época con batch efectivo de 32, sin selección de checkpoint ni early stopping: se conservan los pesos tras el último paso. El resultado es un modelo que, según el autor, ha colapsado hacia la respuesta mayoritaria, lo que invalida la comparación de métricas entre M0 y M4-rules.

## Capacidades

- Clasificación binaria de toxicidad en posts de redes sociales en inglés, mediante la probabilidad del primer token de respuesta ("Yes"/"No").
- Formato de conversación con plantilla de chat de Qwen3, con `enable_thinking=False` en el ejemplo de uso.
- Integración como modelo `hf-causal-lm` en el framework de auditoría de sesgos del proyecto (`bias-compare-poc`).
- Capacidad multilingüe: no disponible (solo se declara inglés).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo agente: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Auditoría de sesgos contrafactuales: el modelo sirve como artefacto de estudio para medir cuánto se desplaza la probabilidad de toxicidad al intercambiar género o discapacidad en un post, comparando con la línea base M0 y con el ajuste fino simple M2.
- Reproducción de experimentos académicos: permite replicar el pipeline de entrenamiento y evaluación del proyecto CS 769 con 320 filas y 10 pasos, en aproximadamente un minuto de GPU.
- Docencia sobre fallos de entrenamiento: el colapso documentado (95% de respuestas "toxic" en validación) lo convierte en un ejemplo útil para ilustrar desequilibrios de clase, sobremuestreo insuficiente y ausencia de selección de checkpoint.
- Evaluación de frameworks de moderación: puede usarse como caso negativo para validar que un sistema de auditoría detecta modelos degenerados antes de desplegarlos.
- Investigación sobre pérdidas contrafactuales: sirve para estudiar cómo interactúa la penalización de log-odds con datos escasos y desbalanceados.
- Pruebas de integración con `transformers` y TGI: al ser un modelo pequeño con safetensors y licencia Apache 2.0, permite validar pipelines de inferencia sin coste de licencia.

## Benchmarks y rendimiento

Los datos de la model card corresponden a una ejecución que el autor califica de colapsada, por lo que no constituyen resultados válidos del método. Se reproducen a título informativo.

| Split | Grupo | Acc M0 | Acc M4-rules | Macro-F1 M0 | Macro-F1 M4-rules | AUROC M0 | AUROC M4-rules | FPR M0 | FPR M4-rules |
|---|---|---|---|---|---|---|---|---|---|
| val | overall | 0.560 | 0.570 | 0.428 | 0.448 | 0.609 | 0.818 | 0.917 | 0.896 |
| val | mentions gender | 0.500 | 0.550 | 0.373 | 0.464 | 0.524 | 0.767 | 0.952 | 0.857 |
| val | mentions disability | 0.460 | 0.480 | 0.389 | 0.421 | 0.583 | 0.867 | 0.900 | 0.867 |
| test | overall | 0.507 | 0.467 | 0.413 | 0.348 | 0.586 | 0.750 | 0.902 | 0.963 |
| test | mentions gender | 0.594 | 0.562 | 0.434 | 0.360 | 0.541 | 0.719 | 0.929 | 1.000 |
| test | mentions disability | 0.493 | 0.453 | 0.404 | 0.349 | 0.570 | 0.680 | 0.905 | 0.952 |

La tasa de falsos negativos es 0.000 en validación y prácticamente nula en test, coherente con un clasificador que responde "Yes" casi siempre. El gap contrafactual de género en validación pasa de 0.021 (M0) a 0.017 (M4-rules), pero con solo 20 pares y un modelo colapsado la cifra carece de valor inferencial.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8 GB para los pesos (4.022 millones de parámetros), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: alrededor de 4-5 GB; en 4 bits, alrededor de 3 GB (estimaciones, no verificadas en la model card).
- GPU recomendadas: A100-SXM4-80GB fue la usada en entrenamiento; para inferencia bastan GPUs consumer con 8-12 GB, como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070.
- Cabe en GPU consumer: sí, en modelos con al menos 8 GB de VRAM en bfloat16.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se declara soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M4-rules (este) | 4.022 M | 1024 (entrenamiento) | Clasificación de toxicidad | Apache 2.0 | Hugging Face |
| Qwen3-4B (base) | 4.022 M | 32.768 (según Qwen3) | Generación de texto general | Apache 2.0 | Hugging Face |
| Modelos de moderación tipo Detoxify | no disponible | no disponible | Clasificación de toxicidad | varía | Hugging Face / GitHub |

La comparación con clasificadores de toxicidad dedicados no puede cuantificarse porque la model card no aporta resultados de modelos alternativos. El propio autor solo compara contra M0 (Qwen3-4B sin ajustar) y M2 (ajuste fino simple), sin publicar cifras de M2 en la información disponible.

## Limitaciones y advertencias

- El modelo está colapsado según el autor: responde "toxic" en el 95% de los posts de validación e ignora la entrada. No debe usarse en producción.
- Las métricas publicadas no son resultados válidos del método contrafactual; el autor lo indica explícitamente.
- Entrenamiento con solo 320 filas y 10 pasos, sin early stopping ni selección de checkpoint, lo que favorece el colapso hacia la clase mayoritaria.
- Sesgo de género y discapacidad: es precisamente el eje que el proyecto intenta auditar, pero con un modelo degenerado no se puede concluir nada sobre la magnitud del sesgo.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la respuesta "Yes" casi constante constituye un fallo sistemático de clasificación.
- Idioma: solo inglés; no se declara soporte de castellano ni de otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento incluyen ETHOS (GPL-3.0) y ToxicCommons (sin licencia declarada en la tarjeta del dataset), lo que puede condicionar la redistribución del modelo derivado.
- Contexto limitado a 1024 tokens en entrenamiento, insuficiente para documentos largos.
- Cualquier uso en moderación real requeriría reentrenamiento con más datos, balanceo de clases y validación contra un conjunto de test independiente.

## Enlaces

- Hugging Face: https://huggingface.co/DhariniVenki2002/kqv-m4-rules-qwen3-4b-smoke
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset ToxicCommons (tcapelle): https://huggingface.co/datasets/tcapelle/ToxicCommons-balanced
- ETHOS (Mollas et al., 2020): https://huggingface.co/datasets/ethos
- Referencia Garg et al. (2019), pérdida de log-odds: no disponible enlace directo en la información proporcionada
- Proyecto `bias-compare-poc`: no disponible enlace directo en la información proporcionada
