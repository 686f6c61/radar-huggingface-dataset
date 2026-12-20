# jpalmela/modernbert-base-snapcall

## Resumen

`modernbert-base-snapcall` es un modelo de decisión de tipo "System One" desarrollado por el usuario jpalmela, obtenido mediante ajuste fino del encoder `answerdotai/ModernBERT-base`. A diferencia de un modelo generativo, no produce texto libre: recibe un estado (texto o JSON) y una pregunta tipada con opciones cerradas, y devuelve una probabilidad calibrada para cada opción en un único forward pass. El modelo no puede emitir una opción que no se le haya ofrecido.

La tarea concreta para la que se ha entrenado es la pregunta `noul` ("Does this requirement specify a functional behavior or action that the system should perform?"), con respuesta binaria sí/no y probabilidad P(yes). El modelo se ha entrenado con el toolkit open source Snapcall v0.1.2 (AI Anytime) mediante SFT seguido de RLCD (Reinforcement Learning for Calibrated Decisions) y temperature scaling posterior.

Su relevancia radica en que propone un patrón alternativo a los LLM generativos para tareas de clasificación y enrutado: decisiones cerradas, auditables y calibradas, con un coste de inferencia muy bajo (149,6 M de parámetros, encoder) y sin riesgo de alucinar opciones fuera del conjunto permitido. No obstante, el conjunto de evaluación es muy pequeño (6 ejemplos de validación y 6 de test), por lo que las métricas deben interpretarse con cautela.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Transformer (ModernBERT) con mean pooling y cabeza de decisión tipada (option-span pooling) |
| Parametros totales | 149,6 M (149,61 M entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens (`max_length` de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,6 GB) |
| Modelo base | answerdotai/ModernBERT-base |
| Librería | snapcall |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder Transformer moderno, y le añade una cabeza de decisión tipada basada en pooling sobre los spans de las opciones, con barajado del orden de las opciones durante el entrenamiento. El ajuste fino fue completo (full fine-tuning) durante 3 épocas, con learning rate 5e-5, batch size 16, scheduler coseno, warmup ratio 0,06, weight decay 0,01, `max_length` 384 y semilla 42. El tiempo de entrenamiento declarado es de 0,4 minutos en `mps`.

El método combina dos fases: primero SFT sobre la tarea de decisión tipada, y después RLCD (Reinforcement Learning for Calibrated Decisions), un objetivo de scoring propio anclado por KL contra la política SFT, con un término de consistencia frente al orden de opciones. Los hiperparámetros de RLCD son `rlcd_epochs` 0,5, `rlcd_beta` 0,1, `rlcd_brier_weight` 1,0 y `rlcd_consistency_weight` 0,5. Finalmente se aplica temperature scaling sobre el split de validación (temperatura post-hoc: 1,000). El conjunto de entrenamiento es `softreq1`, con 48 ejemplos de entrenamiento, 6 de validación y 6 de test.

## Capacidades

- Clasificación binaria tipada: responde a la pregunta `noul` devolviendo P(yes) para cada estado de entrada.
- Decisión con opciones cerradas: el modelo solo puede elegir entre las opciones ofrecidas; no genera texto libre ni opciones nuevas.
- Salida calibrada: devuelve probabilidades calibradas (con temperature scaling), pensadas para umbrales y enrutado.
- Procesamiento de estados en texto o JSON en un único forward pass.
- Integración con el toolkit Snapcall mediante `DecisionModel.from_pretrained` y servidor compatible con API System One (`/v1/systemone`).
- Soporte de múltiples preguntas por llamada (`questions` como diccionario).
- No soporta visión, audio, tool calling ni razonamiento multi-paso generativo.

## Casos de uso

- Clasificación de requisitos de producto: dado un requisito en texto, determinar con una probabilidad calibrada si describe un comportamiento funcional o una acción del sistema, como en la tarea `noul` para la que se entrenó.
- Enrutado de tickets o incidencias: usar la probabilidad devuelta para decidir si un ticket entra en la cola funcional o en otra categoría, aprovechando la calibración para fijar umbrales.
- Filtrado previo en pipelines de requisitos: procesar lotes de requisitos en JSON y separar los funcionales antes de pasarlos a un LLM generativo, reduciendo coste.
- Validación de especificaciones en CI: integrar el modelo como paso de verificación que marque requisitos ambiguos o no funcionales antes de un merge.
- Sistemas de decisión auditables: usar decisiones cerradas y probabilísticas donde se necesita trazabilidad y no se admite texto generado.
- Servicio de decisión ligero en producción: desplegar el endpoint `/v1/systemone` con `snapcall serve` para consultas de baja latencia en CPU o GPU pequeña.
- Etiquetado asistido: priorizar ejemplos para revisión humana según la confianza del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Split | Accuracy | Macro F1 | ECE ↓ | Brier ↓ | NLL ↓ | N |
|---|---|---|---|---|---|---|
| validation | 1,0000 | 1,0000 | 0,4970 | 0,4940 | 0,6871 | 6 |
| test | 1,0000 | 1,0000 | 0,4959 | 0,4919 | 0,6850 | 6 |

Temperatura post-hoc: 1,000. El ECE se calcula con 15 bins. El model-index declara accuracy 1, f1 macro 1 y ece 0,4959 sobre el dataset `softreq1` (tarea "Typed decision (noul)"), con `verified: false`. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 149,6 M de parámetros; en fp32 ocupa aproximadamente 0,6 GB de pesos, y en fp16/bf16 alrededor de 0,3 GB, más el overhead de activaciones para secuencias de hasta 384 tokens.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU y en Apple Silicon (`mps`, donde se entrenó en 0,4 minutos).
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: `snapcall serve` (API System One en el puerto 8000) y la librería Python `snapcall` con `DecisionModel.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-base-snapcall | 149,6 M | 384 tokens | Decisión tipada binaria (noul) | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base | 149,6 M | No disponible en esta ficha | Encoder base (MLM) | Apache 2.0 | Hugging Face |
| Otros clasificadores fine-tuned sobre ModernBERT | No disponible | No disponible | Clasificación de texto | Variable | Hugging Face |

No hay datos de rendimiento de alternativas en la información disponible para comparar accuracy, calibración o latencia.

## Limitaciones y advertencias

- Entrenado únicamente sobre `softreq1` con 48 ejemplos de entrenamiento; la calibración es in-distribution y debe re-verificarse el ECE sobre tráfico propio.
- El conjunto de evaluación tiene 6 ejemplos por split, por lo que las métricas de accuracy y F1 de 1,0000 no son estadísticamente significativas.
- El ECE declarado (≈0,496) es alto: las probabilidades no están bien calibradas pese a la etiqueta "calibrated" y al temperature scaling aplicado.
- Solo procesa estados de texto (no imágenes ni cajas).
- El modelo juzga únicamente con las opciones que se le ofrecen; descripciones vagas de opciones producen decisiones vagas.
- No puede generar texto libre ni devolver opciones no ofrecidas.
- Idiomas soportados no declarados; el entrenamiento y la tarea están en inglés.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; revisar los términos completos antes de producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jpalmela/modernbert-base-snapcall
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Toolkit Snapcall: https://github.com/AIAnytime/snapcall
- Canal de AI Anytime: https://www.youtube.com/@AIAnytime
