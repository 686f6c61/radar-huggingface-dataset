# NeelSabharwal/tradelens-intent-distilbert

## Resumen

TradeLens intent classifier es un modelo de clasificación de texto basado en DistilBERT, desarrollado por NeelSabharwal como parte de TradeLens AI, un proyecto universitario de investigación y educación sobre patrones de trading horario histórico de BTC y ETH. El modelo resuelve un problema muy acotado: enrutar preguntas de usuario hacia una de seis intenciones predefinidas, de modo que la aplicación pueda adjuntar la tarjeta de resultados históricos adecuada o rechazar preguntas que no debería responder.

Se trata de un fine-tuning de `distilbert-base-uncased`, con 66.958.086 parámetros totales y una ventana de contexto limitada a 64 tokens en entrenamiento. El modelo no genera texto ni razona: únicamente asigna una etiqueta y una probabilidad a una pregunta corta en inglés. Su relevancia es la de un componente de enrutamiento ligero dentro de un sistema mayor, no la de un modelo de propósito general.

El proyecto está etiquetado como educativo y de investigación, con licencia Apache-2.0. El autor advierte explícitamente que el modelo clasifica el tema de una pregunta y no dice nada sobre mercados, y que no constituye asesoramiento financiero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT-base) |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (no se documentan en la model card) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de tipo DistilBERT, la variante destilada de BERT-base con 6 capas y 66,9 millones de parámetros. Sobre esa base se añade una cabeza de clasificación de 6 clases. La tarea es de clasificación de secuencias cortas: la longitud máxima configurada es de 64 tokens, coherente con el uso previsto (preguntas breves en inglés).

El entrenamiento se realizó sobre 1.418 preguntas en inglés (976 de entrenamiento, 221 de validación, 221 de test), con entre 212 y 258 ejemplos por clase. Los datos proceden de 90 preguntas semilla (15 por clase) redactadas y revisadas por el autor, expandidas mediante paráfrasis basadas en reglas y mediante un modelo local Qwen2.5-7B-Instruct, que generó hasta 6 paráfrasis y 2 "hard negatives" por semilla (preguntas cercanas a la semilla pero pertenecientes a una intención vecina). Se eliminaron casi-duplicados y la partición train/val/test mantiene juntas todas las filas de un mismo grupo semilla. Los hiperparámetros fueron: learning rate 5e-5, batch size 16, hasta 4 épocas con selección de época por macro-F1 de validación, weight decay 0.01, warm-up del 10 %, max length 64 y pesos de pérdida balanceados por clase. Se entrenaron tres semillas (42, 43, 44); el checkpoint publicado corresponde a la semilla 42. No se documenta RLHF ni DPO, algo esperable en un clasificador.

## Capacidades

- Clasificación de intención en seis etiquetas fijas: `momentum_trend`, `mean_reversion`, `volatility_regime`, `volume_orderflow`, `backtest_methodology` y `out_of_scope`.
- Detección de preguntas fuera de alcance (previsiones de precio, consejo de trading, temas no relacionados) mediante la etiqueta `out_of_scope`.
- Salida de probabilidad por clase, que permite aplicar umbrales en la aplicación: si la probabilidad máxima es inferior a 0,5 se recurre a `backtest_methodology`; si `out_of_scope` supera 0,6 se emite un rechazo fijo.
- Latencia muy baja en CPU: mediana de aproximadamente 11 ms por pregunta con 4 hilos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe: únicamente inglés; no se documenta soporte de otros idiomas.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Enrutamiento de preguntas en la aplicación TradeLens AI: el modelo recibe la pregunta del usuario y devuelve la intención, de modo que la app adjunta la tarjeta de resultados históricos correspondiente (por ejemplo, patrones de media móvil para `momentum_trend`).
- Filtro de seguridad conversacional: la etiqueta `out_of_scope` con probabilidad alta permite rechazar solicitudes de predicción de precios o consejo de inversión antes de que lleguen a un componente generativo.
- Clasificación previa en pipelines RAG: usar la intención como metadato para seleccionar el subconjunto de documentos o resultados de backtest que se recuperan, reduciendo el espacio de búsqueda.
- Enrutamiento de bajo coste en producción: con 11 ms de latencia mediana en CPU y 67 millones de parámetros, puede ejecutarse en el mismo servidor de aplicación sin GPU dedicada y sin añadir latencia perceptible.
- Telemetría y análisis de uso: agregar las intenciones predichas para medir qué tipos de pregunta hacen los usuarios y detectar huecos en la documentación o en los resultados disponibles.
- Prototipado docente: servir como ejemplo reproducible de fine-tuning de un encoder pequeño con datos sintéticos y control de procedencia, adecuado para un proyecto universitario.
- Componente de un clasificador en cascada: usar este modelo como primer filtro barato y derivar solo los casos de baja confianza a un modelo mayor, como el prompt con Qwen2.5-1.5B que el autor evaluó.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de validación (221 preguntas):

| Modelo | Macro-F1 | Recall de out-of-scope |
|---|---|---|
| Este checkpoint (semilla 42) | 0,79 | 0,75 |
| Media ± desviación sobre semillas 42/43/44 | 0,80 ± 0,02 | 0,70 ± 0,05 |
| Prompt con Qwen2.5-1.5B (un ejemplo por clase) | 0,86 | no disponible |

El propio autor advierte que el split de validación se usó también para elegir la época, por lo que estas cifras son in-sample respecto a esa decisión. El split de test reservado y un conjunto difícil escrito por el autor se mantienen sellados para la evaluación final del proyecto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (67 millones de parámetros), y del orden de 130-270 MB en fp16 o int8. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU con latencia de aproximadamente 11 ms por pregunta (4 hilos). Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales y en muchas integradas.
- Opciones de despliegue: pipeline de transformers, Text Embeddings Inference (el modelo está marcado como compatible con endpoints), exportación a ONNX y serving con servidores de inferencia estándar. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput: mediana de 11 ms por pregunta en CPU con 4 hilos, según el autor. El throughput no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TradeLens intent classifier (DistilBERT) | 66,9 M | 64 tokens | 0,79 | Apache-2.0 | Hugging Face |
| Prompt con Qwen2.5-1.5B-Instruct (evaluado por el autor) | 1.500 M | no disponible | 0,86 | no disponible en la información | Requiere serving de un LLM |
| DistilBERT-base-uncased (modelo base, sin fine-tuning) | 66,9 M | 512 tokens | no aplica (no es clasificador de intención) | Apache-2.0 | Hugging Face |

La comparación relevante es con el prompt de Qwen2.5-1.5B: un LLM mayor obtiene mejor macro-F1 (0,86 frente a 0,79) a costa de un modelo 22 veces más grande y una latencia muy superior. El clasificador DistilBERT se justifica cuando priman el coste y la latencia, no la precisión máxima.

## Limitaciones y advertencias

- Solo inglés y solo preguntas cortas; la longitud máxima de entrenamiento es de 64 tokens.
- El espacio de etiquetas es fijo: seis intenciones, sin posibilidad de añadir clases sin reentrenar.
- Entrenado sobre paráfrasis sintéticas, por lo que se espera una precisión menor con el fraseo real de los usuarios; algunas filas generadas llevan etiquetas ruidosas.
- Puede clasificar mal solicitudes de predicción o consejo formuladas de forma poco habitual, lo que afecta al filtro de seguridad.
- Las métricas publicadas son optimistas: el split de validación se usó para seleccionar la época y las paráfrasis de una misma semilla comparten redacción.
- El modelo clasifica el tema de una pregunta y no emite juicios sobre mercados; el proyecto es educativo y no constituye asesoramiento financiero.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos del previsto.
- Para producción, la aplicación debe añadir umbrales de recuperación y comprobaciones de respuesta encima del clasificador, tal como hace TradeLens AI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeelSabharwal/tradelens-intent-distilbert
- Código del proyecto: https://github.com/NeelSabharwal/tradelens-ai
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
