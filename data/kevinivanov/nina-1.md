# kevinivanov/nina-1

## Resumen

Nina-1 es un modelo de clasificación de texto entrenado para triaje de mensajes de WhatsApp en portugués brasileño. Lo desarrolla kevinivanov como "research preview" y clasifica cada mensaje en cinco categorías: `pedido`, `duvida`, `reclamacao`, `urgencia` y `outro`, devolviendo probabilidades calibradas y una señal de escalado a humano cuando la confianza calibrada baja de 0.77.

Está construido sobre el encoder `jhu-clsp/mmBERT-small` (ModernBERT multilingüe de ~144 millones de parámetros) con una cabeza de clasificación de 5 clases, y se distribuye como ONNX en fp16 (282 MB). Su relevancia radica en que demuestra que un encoder pequeño ajustado a la tarea puede superar a un LLM genérico de 8.000 millones de parámetros en zero-shot sobre conjuntos sintéticos, con aproximadamente 55 veces menos parámetros y ejecución en CPU (~29 ms por mensaje en secuencia de 32 tokens).

Es importante señalar que **no es un modelo generativo ni de chat**: no produce texto, solo etiquetas y probabilidades. Además, su entrenamiento se realizó exclusivamente con datos sintéticos, por lo que sus métricas no validan su comportamiento sobre mensajes reales de atención al cliente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (base `jhu-clsp/mmBERT-small`) con cabeza de clasificación de 5 clases |
| Parámetros totales | ~144 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card solo menciona inferencia en secuencia de 32 tokens para la medición de latencia) |
| Tipos de cuantización | ONNX en fp16 (282 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | Portugués (pt), con foco en portugués brasileño |
| Licencia | Apache 2.0 (heredada de mmBERT-small) |
| Formato de pesos | ONNX (`model_fp16.onnx`) y `tokenizer.json` en Git LFS |
| Tarea | Clasificación de texto (`text-classification`), 5 clases |
| Calibración | Temperature scaling, T = 3.846 (ajustada solo en validación) |
| Umbral de escalado | Confianza calibrada < 0.77 |
| Librería | `onnx`, con compatibilidad con `text-embeddings-inference` y `endpoints_compatible` |

## Arquitectura y entrenamiento

Nina-1 reutiliza el encoder `jhu-clsp/mmBERT-small`, un ModernBERT multilingüe de aproximadamente 144 millones de parámetros, sobre el que se añade una cabeza de clasificación de cinco clases. El modelo se exporta a ONNX en precisión fp16, lo que permite ejecutarlo en CPU con `onnxruntime` sin necesidad de GPU. La salida se calibra mediante temperature scaling con T = 3.846, ajustada únicamente sobre el conjunto de validación, y se acompaña de un umbral de escalado a agente humano cuando la confianza calibrada cae por debajo de 0.77.

El entrenamiento se realizó **solo con datos sintéticos en portugués**: plantillas adversariales que incluyen jerga, erratas fuertes, transcripción de audio simulada, ambigüedad y doble intención. Además, se aplicó destilación a partir de un profesor `Qwen3-8B` que generaba mensajes sintéticos difíciles, con replay ponderado. La model card afirma explícitamente que no se utilizó ningún mensaje real ni dato personal. No se documentan el número de tokens de entrenamiento ni detalles de composición del dataset más allá de esta descripción.

## Capacidades

- Clasificación de mensajes de texto en cinco clases: `pedido`, `duvida`, `reclamacao`, `urgencia` y `outro`.
- Salida de probabilidades calibradas por clase y clase dominante con confianza calibrada.
- Señal de escalado a humano (`escalar_humano`) basada en el umbral de confianza calibrada < 0.77.
- Procesamiento específico de portugués brasileño, incluyendo jerga, erratas y transcripciones de audio simuladas.
- Ejecución en CPU con baja latencia (~29 ms por mensaje en secuencia de 32 tokens), pensada para volúmenes altos de mensajería.
- Soporte de inferencia sobre historial de conversación: según la model card, enviar el contexto completo elevó la precisión de 27,0 % a 99,5 % en mensajes ambiguos en un test controlado.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- **Triaje automático de bandeja de entrada de WhatsApp en atención al cliente**: el modelo clasifica cada mensaje entrante en una de las cinco categorías y genera una señal de escalado a humano cuando la confianza calibrada es inferior a 0.77, permitiendo enrutar `urgencia` y `reclamacao` a agentes prioritarios y `duvida` o `pedido` a respuestas automáticas o colas secundarias. Su latencia de ~29 ms en CPU lo hace viable para picos de decenas de mensajes por segundo en hardware modesto.
- **Enrutado de conversaciones en un CRM o helpdesk**: integrado como microservicio ONNX, puede etiquetar mensajes en el momento de entrada para asignarlos a colas, departamentos o SLAs distintos según la clase detectada, sin necesidad de GPU ni de un LLM de gran tamaño.
- **Detección de urgencias en comercio electrónico**: mensajes como reclamaciones por pedidos no entregados se marcan como `urgencia` o `reclamacao` con probabilidades calibradas, permitiendo activar alertas o notificaciones internas en tiempo real.
- **Preclasificación para modelos generativos**: usar Nina-1 como filtro previo para decidir qué mensajes requieren una respuesta generada por un LLM (por ejemplo, `duvida` compleja) y cuáles pueden resolverse con plantillas o respuestas predefinidas, reduciendo el coste de inferencia en producción.
- **Análisis de volumen y calidad de servicio**: agregando las clases asignadas a lo largo de una jornada o semana, se pueden construir métricas de distribución de tipos de mensaje (`pedido` vs `reclamacao` vs `urgencia`) para monitorizar la carga operativa y detectar picos.
- **Investigación sobre destilación y clasificación sintética**: el modelo sirve como caso de estudio reproducible para evaluar recetas de entrenamiento solo con datos sintéticos y destilación desde LLMs, dado que la model card detalla hiperparámetros como T = 3.846 y los conjuntos de evaluación internos.
- **Prototipado rápido en CPU**: con ~350 MB de disco y `onnxruntime` sobre CPU, es adecuado para pruebas de concepto y demos en entornos sin GPU, como el Space público enlazado en la model card.

## Benchmarks y rendimiento

Resultados sobre conjuntos internos sintéticos (según la model card):

| Conjunto | Acurácia |
|---|---|
| Teste sintético limpo v1 (n=500) | 95,2 % |
| Adversarial v2 (n=250) | 90,0 % |
| Destilado Qwen (n=300) | 81,7 % |

Transferencia pública del mismo encoder y receta, con protocolos propios y no comparables directamente con otros modelos:

| Conjunto | Métrica | Resultado |
|---|---|---|
| MASSIVE pt-PT | escenario | 89,95 % |
| MASSIVE pt-PT | intención | 85,04 % |
| Banking77 | acurácia | 90,36 % |
| CLINC150 | acurácia | 85,45 % |

Comparación con Qwen3-8B zero-shot (mismo modelo usado como profesor, temperatura 0, parse estricto, GPU T4):

| Modelo | v1 (n=500) | Adversarial v2 (n=250) | Latencia |
|---|---|---|---|
| Nina-1 (144M) | 95,2 % | 90,0 % | ~29 ms CPU |
| Qwen3-8B zero-shot | 90,8 % | 80,8 % | 153–187 ms GPU (batch 25) |

Errores principales documentados de Qwen3-8B: `dúvida`→`outro` (24/500) y `urgência`→`reclamação` (10/500).

## Requisitos de hardware

- **VRAM**: no requiere GPU; el modelo está exportado en ONNX fp16 (282 MB) y se ejecuta en CPU. Con `onnxruntime` en CPU el consumo de memoria es de unos cientos de megabytes.
- **GPU recomendadas**: no aplica para el uso previsto; cualquier GPU compatible con ONNX Runtime podría acelerar la inferencia, pero no se documentan medidas en GPU para Nina-1.
- **Consumer GPU**: cabe y funciona en cualquier equipo con CPU moderna, sin GPU dedicada.
- **Almacenamiento**: ~350 MB de disco, incluyendo el modelo ONNX y el tokenizador en Git LFS.
- **Dependencias**: Python 3.10+, `onnxruntime` 1.32, `tokenizers` 0.22.1 / 0.22.2 / 1.0.1, `numpy` 2.5.
- **Opciones de despliegue**: ONNX Runtime directo, `text-embeddings-inference` (etiqueta `text-embeddings-inference`), endpoints compatibles de Hugging Face (`endpoints_compatible`).
- **Latencia**: ~29 ms por mensaje en CPU con secuencia de 32 tokens; en el ejemplo de la model card, la latencia de inferencia reportada fue de 104 ms y el tiempo total (incluyendo carga) de 4.880,8 ms.
- **Throughput**: no disponible de forma explícita más allá de la latencia por mensaje.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en los conjuntos sintéticos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nina-1 | ~144 M (encoder) | No disponible | v1 95,2 %; Adv v2 90,0 % | Apache 2.0 | Hugging Face (`kevinivanov/nina-1`) |
| Qwen3-8B zero-shot | ~8 B | No disponible | v1 90,8 %; Adv v2 80,8 % | No disponible | No disponible |
| `jhu-clsp/mmBERT-small` (base) | ~144 M | No disponible | No disponible (modelo base, sin cabeza de triaje) | Apache 2.0 | Hugging Face |

La model card subraya que, en estos conjuntos sintéticos, Nina-1 con ~144 M de parámetros supera al Qwen3-8B zero-shot con ~55 veces menos parámetros y con inferencia en CPU en lugar de GPU.

## Limitaciones y advertencias

- **Sin validación en mensajes reales**: todas las métricas proceden de datos sintéticos y no estiman el rendimiento en atención al cliente real. Es un "research preview".
- **Confusión documentada**: una duda con tono de contestación puede clasificarse como reclamación.
- **Una sola clase por mensaje**: los mensajes con doble intención devuelven solo la clase dominante.
- **Dependencia del contexto**: en mensajes ambiguos, la precisión cambia de 27,0 % a 99,5 % según se envíe o no el historial de conversación. Se recomienda enviar el historial cuando sea posible.
- **No es un modelo de chat**: no genera texto bajo ninguna circunstancia.
- **Idioma**: entrenado específicamente en portugués brasileño; no se documentan capacidades en otros idiomas ni en portugués de Portugal más allá de la transferencia reportada sobre MASSIVE pt-PT.
- **Datos de entrenamiento sintéticos**: aunque elimina riesgos de privacidad, puede no cubrir la distribución real de mensajes en producción.
- **Licencia**: Apache 2.0, heredada de `mmBERT-small`; no se documentan restricciones adicionales para uso comercial, pero conviene revisar los términos de la base.
- **Calibración**: el temperature scaling (T = 3.846) se ajustó solo en validación sintética; la fiabilidad de las probabilidades calibradas en datos reales no está verificada.
- **Formato de pesos**: `model_fp16.onnx` y `tokenizer.json` están en Git LFS; clonar sin LFS descarga solo punteros de texto y falla la carga del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevinivanov/nina-1
- Demo en vivo: https://huggingface.co/spaces/kevinivanov/nina-1
- Base `jhu-clsp/mmBERT-small`: https://huggingface.co/jhu-clsp/mmBERT-small
- Sistema de instalación de Git LFS: https://git-lfs.com
