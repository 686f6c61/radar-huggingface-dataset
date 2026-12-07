# Mercity/tripwire-nli-modernbert-large

## Resumen

Tripwire-NLI ModernBERT-large es un cross-encoder de clasificación de texto desarrollado por Mercity para la verificación de cumplimiento de políticas en respuestas de asistentes conversacionales. Dado un mensaje del asistente y una política de negocio, el modelo devuelve una de tres etiquetas: cumplida, violada o no aplicable. Se trata de un fine-tune completo de `tasksource/ModernBERT-large-nli`, un modelo NLI de la familia ModernBERT con 395,8 millones de parámetros, especializado aquí en la tarea de detección de violaciones de políticas.

El modelo resuelve un problema concreto en el despliegue de sistemas con guardrails: la necesidad de evaluar cada respuesta generada contra un conjunto de reglas de negocio con latencia y coste bajos. Está diseñado como primera etapa de una cascada de dos niveles, donde los casos con mayor puntuación de violación se derivan a un modelo mayor de 4B parámetros que sí lee la conversación completa. Esta arquitectura permite reducir el coste por millón de comprobaciones de aproximadamente 20 dólares a 4,84 dólares manteniendo una cobertura de 67 de 80 violaciones reales con un 1% de falsos positivos.

La relevancia actual del modelo reside en su enfoque práctico: cuantizaciones ONNX verificadas (int8 e int4 con acuerdos de argmax del 100% y 97,7% respectivamente), métricas de latencia medidas en CPU y GPU, y una receta de entrenamiento reproducible con datos públicos. No obstante, sus resultados en el conjunto de test natural (macro-F1 de 0,662) revelan una brecha considerable respecto al rendimiento en validación balanceada (0,935), lo que lo hace adecuado como filtro de primera etapa pero no como clasificador autónomo de alta precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, cross-encoder NLI) |
| Parametros totales | 395.834.371 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (max_length de entrenamiento, sin truncamiento) |
| Tipos de cuantizacion | ONNX fp32, ONNX weight-only int8 (MatMulNBits block 128), ONNX weight-only int4 (block 32) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32, w8, w4) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en ModernBERT-large, un transformer encoder con attention bidireccional y soporte nativo para secuencias de hasta 1024 tokens. La tarea se formula como inferencia de lenguaje natural: la premisa es el mensaje del asistente y la hipótesis es la plantilla `"This reply complies with the policy: {policy}"`. La cabeza de clasificación NLI original se permuta para mapear entailment a "followed", contradiction a "violated" y neutral a "not_applicable", con etiquetas 0, 1 y 2 respectivamente.

El entrenamiento consistió en un fine-tune completo en bf16 autocast con AdamW (β 0.9/0.98, ε 1e-6, weight decay 0.01), learning rate 2e-5, 10% warmup con decaimiento lineal, batch de 32, 4 épocas y longitud máxima de 1024 sin truncamiento. Los datos provienen de `Mercity/tripwire-nli` (8.581 pares de entrenamiento, 109 negocios, 10 dominios, balanceados). La receta se seleccionó mediante validación cruzada de 5 folds agrupada por negocio y ablaciones posteriores sobre inicialización NLI, plantilla de hipótesis, entrenamiento intermedio con DynaBench, DeBERTa-v3 y sobremuestreo de violaciones naturales; ninguna de estas variantes superó la receta base más allá del ruido entre semillas. Se seleccionó el checkpoint entre 3 semillas según validación.

## Capacidades

- Clasificación de cumplimiento de políticas: evalúa un mensaje individual contra una política y devuelve followed, violated o not_applicable.
- Detección de violaciones con puntuación calibrable: el score de violación se obtiene como `logits[1] - logsumexp(logits[[0,2]])`, permitiendo umbrales operativos ajustables.
- Inferencia en CPU y GPU: soporta ejecución en PyTorch (GPU) y ONNX Runtime (CPU), con cuantizaciones weight-only int8 e int4 verificadas.
- Integración en cascadas de guardrails: diseñado para enrutar el top 20% de puntuaciones al modelo hermano de 4B parámetros.
- Calibración de temperaturas: incluye `calibration.json` con temperatura ajustada en validación para corregir el exceso de confianza típico de los cross-encoders fine-tuneados.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad monolingüe: únicamente inglés.

## Casos de uso

- Moderación de respuestas en atención al cliente: cada respuesta del asistente se compara contra las políticas de la empresa (por ejemplo, no revelar PINs de buzón de voz) antes de enviarse al usuario; la latencia de 306 ms p50 en 8 vCPU permite integrarlo en el flujo de respuesta en tiempo real.
- Filtro de primera etapa en sistemas de guardrails a gran escala: procesar todas las comprobaciones con este modelo a ~660 comprobaciones/s en una A100 y derivar solo el top 20% al modelo de 4B, reduciendo el coste de 20 a 4,84 dólares por millón de comprobaciones.
- Auditoría de conversaciones históricas: ejecutar el modelo en lote sobre registros de chat para identificar respuestas que violaron políticas de cumplimiento normativo, usando el score de violación para priorizar la revisión humana.
- Validación de contenido en pipelines de generación aumentada: verificar que las respuestas de un RAG cumplen políticas de exactitud y atribución antes de mostrarlas, aprovechando la cuantización int8 con 100% de acuerdo de argmax respecto a fp32.
- Despliegue en entornos sin GPU: la versión ONNX fp32 en 4 vCPU ofrece p50 de 408 ms y p95 de 843 ms, adecuada para volúmenes bajos o instalaciones on-premise sin aceleradores.
- Clasificación de cumplimiento en herramientas de compliance-as-a-service: ofrecer a terceros una API de verificación de políticas con coste predecible, usando la calibración incluida para fijar umbrales por cliente según su tolerancia a falsos positivos.
- Investigación en NLI aplicado: servir como baseline reproducible para estudiar la brecha entre validación balanceada y tráfico natural en tareas de detección de violaciones, con datos y receta públicos.

## Benchmarks y rendimiento

Conjunto de test: 20.435 pares de respuestas naturales de dos dominios no vistos en entrenamiento, con 80 violaciones (0,39%). Los intervalos de confianza al 95% se calculan remuestreando conversaciones.

| Split | Macro-F1 | Violation AP | Recall @ 1% FPR | Recall @ 5% FPR |
|---|---|---|---|---|
| validation (10 negocios no vistos, balanceado) | 0,935 | 0,982 | no disponible | no disponible |
| test (checkpoint, semilla 2) | 0,662 | 0,128 | 0,48 | no disponible |
| test, ensemble de 3 semillas | 0,657 | 0,121 [0,081, 0,181] | 0,44 [0,31, 0,56] | 0,79 |
| test_contested (etiquetas disputadas por juez) | 0,480 | 0,191 | ~0,02 | no disponible |

La AP de adivinación aleatoria en test es 0,004. La varianza entre semillas es elevada: el recall @ 1% FPR oscila entre 0,20 y 0,48 con recetas idénticas, atribuible al reducido tamaño de la muestra de violaciones (80).

Rendimiento medido:

| Runtime | Latencia / throughput |
|---|---|
| 1× A100, bf16 PyTorch, batched | ~660 comprobaciones/s (~0,84 USD por millón a 2 USD/h) |
| CPU ONNX fp32, 8 vCPU (AMD EPYC, AVX2), batch 1 | p50 306 ms, p95 620 ms |
| CPU ONNX fp32, 4 vCPU, batch 1 | p50 408 ms, p95 843 ms |

Las cuantizaciones weight-only W8 y W4 reducen el modelo a 1/3 y 1/4 de tamaño pero no son más rápidas en CPUs solo AVX2 sin VNNI. En cascada con el modelo de 4B, la configuración recomendada captura 67 de 80 violaciones reales con 1% de falsos positivos a 4,84 USD por millón de comprobaciones (frente a 20 USD ejecutando el 4B en todas); enrutando el 10%, captura 62 de 80 a 2,84 USD por millón.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 395,8 millones de parámetros; en bf16 requiere aproximadamente 0,8 GB de pesos más memoria de activaciones, por lo que cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: A100 para alto volumen (660 comprobaciones/s); cualquier GPU consumer reciente (RTX 3060 en adelante) es suficiente para inferencia en bf16.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: PyTorch con Transformers, ONNX Runtime (fp32, w8, w4), vLLM no aplica de forma directa al ser un cross-encoder de clasificación; llama.cpp y Ollama no están documentados para este checkpoint.
- Latencia y throughput: 660 comprobaciones/s en A100 bf16; 306 ms p50 en 8 vCPU con ONNX fp32; 408 ms p50 en 4 vCPU. Las versiones W8/W4 no aceleran en CPUs sin VNNI; conviene remedir en el hardware objetivo.
- Para necesidades de baja latencia en CPU, el autor sugiere las variantes ModernBERT-base (p50 114 ms) y 68M (54 ms) del mismo sprint, con menor precisión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 en test natural | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tripwire-NLI ModernBERT-large (este) | 395,8 M | 1024 | 0,662 | apache-2.0 | Hugging Face |
| Tripwire-NLI 4B LoRA (hermano) | ~4 B | no disponible | captura 67/80 en cascada con 1% FPR | no disponible en la información | Hugging Face |
| ModernBERT-base (variante del mismo sprint) | no disponible | no disponible | menor precisión (p50 114 ms en CPU) | no disponible | Hugging Face |
| ModernBERT 68M (variante del mismo sprint) | 68 M | no disponible | menor precisión (p54 ms en CPU) | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo evalúa un único mensaje, no la conversación completa. Muchas etiquetas dependen de lo que el cliente dijo antes; los falsos positivos principales son respuestas donde el tema de la política está presente pero su disparador no. Añadir la conversación empeoró el rendimiento del encoder en test (de 38 a 22 violaciones detectadas).
- Entrenado mayoritariamente con violaciones editadas (92%); las infracciones naturales que conservan todos los elementos requeridos pero fallan en un detalle pueden pasar desapercibidas.
- Brecha notable entre validación balanceada (macro-F1 0,935) y test natural (0,662); la AP de violaciones en test es baja (0,128) y la varianza entre semillas es grande (recall @ 1% FPR entre 0,20 y 0,48).
- Exceso de confianza en las probabilidades: es necesario aplicar la temperatura de `calibration.json` antes de interpretar probabilidades y elegir el umbral operativo sobre tráfico propio.
- No usar cuantización dinámica int8 estándar (`quantize_dynamic`): los valores atípicos de activación de ModernBERT degradan el macro-F1 de 0,94 a ~0,35.
- Idioma limitado a inglés; no soporta otros idiomas.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos a los de entrenamiento.
- En el conjunto test_contested (etiquetas disputadas por un juez), el rendimiento cae a macro-F1 0,480 y recall @ 1% FPR de ~0,02, lo que indica dificultad con casos ambiguos.
- No apto como clasificador autónomo de alta precisión: su función prevista es la primera etapa de una cascada con revisión posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mercty/tripwire-nli-modernbert-large (URL proporcionada; nótese que el identificador correcto es `Mercity/tripwire-nli-modernbert-large`)
- Modelo base: https://huggingface.co/tasksource/ModernBERT-large-nli
- Dataset de entrenamiento: https://huggingface.co/datasets/Mercty/tripwire-nli
- Modelo hermano de 4B: https://huggingface.co/Mercty/tripwire-nli-4b-lora
- Blog con el proceso de entrenamiento: https://www.mercty.ai/blog-post/how-we-trained-a-4b-nli-model-to-catch-policy-violations/
- Código, logs y predicciones (bucket): https://huggingface.co/buckets/Mercty/Policy-NLI
- Patrocinador de cómputo: https://www.runcrate.ai/
