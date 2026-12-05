# deerfieldgreen/usagi-decider-laya-0.1

## Resumen

usagi-decider-laya-0.1 es un modelo de clasificación de texto desarrollado por el usuario deerfieldgreen como fine-tune de convaiinnovations/laya. Se trata de un encoder ModernBERT-large (421 millones de parámetros) combinado con la cabeza de puntuación de marcadores de dos capas propia de Laya, especializada en responder preguntas tipadas sobre un estado representado en JSON o texto: preguntas de sí/no (`noul`), de elección (`choice`) y de puntuación ordinal (`score`). El modelo se entrenó sobre el dataset LocalLLaMA/typed-decisions y se distribuye con licencia Apache 2.0.

El problema que aborda es la toma de decisiones estructurada y calibrada sobre estados: en lugar de generar texto libre, el modelo emite decisiones tipadas con distribuciones calibradas, lo que lo hace adecuado para integrarse en bucles de agente o sistemas de enrutamiento donde se necesita una respuesta categórica fiable. El autor lo describe explícitamente como un proyecto de aprendizaje, y los resultados publicados reproducen (no superan) el fine-tune oficial de Laya sobre el mismo dataset.

La relevancia actual del modelo es limitada pero concreta: demuestra que un encoder de 421M con una cabeza de decisión bien diseñada puede acercarse al techo de imitación de un profesor de ~4B en tareas de decisión tipada, con un error de calibración (ECE) de 0,022, muy por debajo del 0,265 del modelo base en zero-shot. No es un modelo generativo ni un LLM conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder) + cabeza de puntuación de marcadores de 2 capas (Laya) |
| Parametros totales | 421.293.830 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en bf16; no se documentan GGUF ni otras) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo combina un encoder ModernBERT-large con la cabeza de decisión de Laya, que puntúa marcadores para producir distribuciones sobre respuestas tipadas. La entrada se construye con `rl_common.encode_record` a partir de un estado en JSON o texto y una pregunta tipada; la salida es una distribución calibrada sobre las opciones de la pregunta (`noul`, `choice`, `score`). No se utiliza el bucle de RL de Laya.

El entrenamiento se realizó con el `Trainer` de Hugging Face sobre Apple MPS (M3 Pro, 18 GB), con autocast bf16 y gradient checkpointing. La pérdida combina entropía cruzada suave contra la distribución del profesor (media de 3 muestras de un profesor de ~4B) más RPS en las preguntas de tipo `score`. Se planificaron 3 épocas pero se detuvo pronto: el checkpoint final es el 800 (paso 800 de 1014, época 2,37), con batch 2 × acumulación 8, LR 2e-05, schedule coseno, warmup 0,06 y semilla 42. La validación fueron 120 estados estratificados por flujo de trabajo y el test se mantuvo intacto hasta la evaluación final. Se ajustaron temperaturas por tipo sobre validación: `[0.463, 0.413, 0.622]` para choice, score y noul respectivamente.

## Capacidades

- Clasificación de texto con decisiones tipadas: responde preguntas de sí/no (`noul`), de elección entre opciones (`choice`) y de puntuación ordinal (`score`).
- Decisiones calibradas: produce distribuciones de probabilidad con ECE de 0,022 en el test split, adecuadas para umbrales y enrutamiento.
- Razonamiento sobre estados estructurados: interpreta un estado en JSON o texto y emite una decisión sobre él.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No soporta tool calling ni function calling en el sentido de los LLM generativos.
- No soporta agentes multi-paso por sí mismo; está pensado como componente de decisión dentro de un bucle externo.
- Capacidades multilingües: solo inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Enrutamiento de decisiones en pipelines de agentes: dado un estado en JSON (por ejemplo, el resultado de una herramienta), el modelo decide la siguiente acción entre un conjunto cerrado de opciones mediante preguntas `choice`, con distribuciones calibradas para aplicar umbrales de confianza.
- Validación de condiciones en flujos de trabajo: preguntas `noul` sobre si un estado cumple un criterio (por ejemplo, "¿el pedido está listo para enviar?"), aprovechando el 0,860 de accuracy en ese tipo de pregunta.
- Puntuación ordinal de calidad: preguntas `score` para clasificar un estado en una escala ordenada (por ejemplo, severidad de una incidencia), con RPS como métrica de entrenamiento y 0,756 de accuracy.
- Filtrado previo en sistemas RAG o de moderación: usar el modelo como clasificador barato (421M) que decide si un estado o documento requiere una acción costosa antes de invocar un LLM mayor.
- Automatización de triaje en atención al cliente: decidir entre categorías de respuesta (`choice`) a partir del estado de la conversación serializado, con calibración para derivar a un humano cuando la confianza es baja.
- Componente de decisión en sistemas "system-one": el tag del modelo sugiere su uso como capa rápida de decisión refleja antes de un razonamiento más costoso, dado su tamaño reducido y su baja latencia esperada en encoder.
- Evaluación de imitación de profesor: servir como referencia para medir hasta qué punto un modelo pequeño puede replicar las decisiones de un profesor de ~4B en dominios estructurados.

## Benchmarks y rendimiento

Resultados en el test split de typed-decisions (2000 decisiones; accuracy = argmax frente al argmax del profesor):

| Modelo | Overall | noul | choice | score | ECE |
|---|---|---|---|---|---|
| usagi-decider-laya-0.1 (este modelo) | 0,779 | 0,860 | 0,728 | 0,756 | 0,022 |
| convaiinnovations/laya (base, zero-shot) | 0,361 | 0,487 | 0,288 | 0,323 | 0,265 |
| convaiinnovations/laya-typed-decisions (publicado) | 0,766 | 0,857 | 0,733 | 0,723 | no disponible |
| deerfieldgreen/usagi-decider-0.3 (ModernBERT-base + S1 heads) | 0,546 | 0,793 | 0,413 | 0,459 | no disponible |
| Jev 1.13.0 (publicado) | 0,727 | no disponible | no disponible | no disponible | no disponible |
| Techo de autoacuerdo del profesor | 0,735 | no disponible | no disponible | no disponible | no disponible |

El autor señala que el 0,766 del fine-tune publicado de Laya cae dentro de su intervalo de confianza del 95% (0,760–0,797), por lo que ambos deben considerarse equivalentes, no una mejora. Las etiquetas son la media de 3 muestras de un profesor de ~4B, de modo que una accuracy por encima de ~0,735 mide principalmente imitación del profesor. Los resultados por flujo de trabajo e intervalos de confianza están en `eval/test/results.md` del repositorio fuente.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 421M parámetros ocupan aproximadamente 0,85 GB de pesos; con overhead de activaciones y tokenizador, cabe holgadamente en menos de 2 GB de VRAM en fp16/bf16.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; las RTX 4090, A100 y H100 son sobredimensionadas para este modelo. También funciona en CPU y en Apple Silicon (el propio autor entrenó en un M3 Pro de 18 GB).
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (RTX 3060 en adelante, e incluso GPUs de gama baja con 4 GB).
- Opciones de despliegue: transformers con el código personalizado (`LayaForDecisions` y `rl_common.py` deben estar en un paquete `usagi_laya/`); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo estos motores no aplican directamente.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder de 421M se espera latencia de milisegundos por decisión en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Overall (typed-decisions) | ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| usagi-decider-laya-0.1 | 421M | no disponible | 0,779 | 0,022 | Apache 2.0 | Hugging Face |
| convaiinnovations/laya-typed-decisions | no disponible (base Laya) | no disponible | 0,766 | no disponible | Apache 2.0 (según base) | Hugging Face |
| deerfieldgreen/usagi-decider-0.3 | ModernBERT-base (tamaño no indicado) | no disponible | 0,546 | no disponible | no disponible | Hugging Face |
| Jev 1.13.0 | no disponible | no disponible | 0,727 | no disponible | no disponible | publicado (referencia) |

La comparación se limita al mismo dataset y tarea; no hay datos publicados frente a clasificadores genéricos como DeBERTa o ModernBERT sin la cabeza de decisión de Laya.

## Limitaciones y advertencias

- El propio autor lo describe como un proyecto de aprendizaje, no como un modelo listo para producción.
- La accuracy por encima de ~0,735 mide principalmente imitación del profesor de ~4B; el techo real de la tarea está en ese entorno y no se supera.
- Los resultados reproducen el fine-tune oficial de Laya, no lo mejoran; el intervalo de confianza solapa con el 0,766 publicado.
- Solo soporta inglés, lo que limita su uso en entornos en castellano sin reentrenamiento o adaptación.
- No es un modelo generativo: no puede usarse para chat, generación de código ni tareas de texto libre.
- Requiere código personalizado (`modeling.py`, `rl_common.py`) para cargarse; no es plug-and-play con `AutoModelForSequenceClassification`.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de decisiones erróneas cuando el estado de entrada queda fuera de la distribución de entrenamiento.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera del test split de typed-decisions.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el código vendorizado (`rl_common.py`) provienen de convaiinnovations/laya, también Apache 2.0 según la model card.
- Sin descargas ni likes en el momento de la consulta: no hay validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deerfieldgreen/usagi-decider-laya-0.1
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Dataset de entrenamiento: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Resultados de evaluación detallados: `eval/test/results.md` en el repositorio fuente (no se proporciona URL directa)
- Configuración de entrenamiento: `training/` en el repositorio fuente (no se proporciona URL directa)
