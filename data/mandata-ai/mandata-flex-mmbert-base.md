# mandata-ai/mandata-flex-mmbert-base

## Resumen

Mandata Flex mmBERT-base es un clasificador de texto desarrollado por mandata-ai que estima el nivel mínimo de modelo necesario para atender un turno de agente. Clasifica el último mensaje del usuario y, opcionalmente, el mensaje previo del asistente, asignando una de cuatro etiquetas o tiers: `fast`, `standard`, `big` y `heavy`. No responde al prompt ni elige proveedor concreto, tan solo decide el tier.

El modelo se obtiene mediante fine-tuning de jhu-clsp/mmBERT-base, una arquitectura ModernBERT multilingüe, y cuenta con 307.533.316 parámetros en pesos BF16 en formato safetensors. Soporta inglés y francés, y se publica bajo licencia Apache-2.0. El repositorio ocupa 0,6 GB.

Su relevancia radica en el enrutamiento de agentes: permite a un orquestador decidir qué modelo (de menor o mayor coste) debe atender cada turno. Es una release candidate sin benchmark público independiente; las métricas disponibles son diagnósticos heredados sobre 50 turnos privados etiquetados a mano y 148 turnos sintéticos retenidos, con una precisión de coincidencia exacta de 45/50 (90,0 %) y 113/148 (76,4 %) respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base jhu-clsp/mmBERT-base |
| Parametros totales | 307.533.316 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada (incluyendo tokens especiales; se retienen los últimos 150 tokens de contexto) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; cuantizaciones derivadas no documentadas) |
| Idiomas soportados | en, fr |
| Licencia | Apache-2.0 (pesos y predict.py); modelo base MIT |
| Formato de pesos | safetensors (BF16), SHA-256 `4b2fb2c901a82f1757c1b2877ee2a25e14cd930a843b1e9394817907b2661fc6` |

## Arquitectura y entrenamiento

Se trata de un classifier head sobre el encoder ModernBERT de jhu-clsp/mmBERT-base, con salida de 4 clases correspondientes a los tiers `fast`, `standard`, `big` y `heavy`. El modelo no genera texto: produce logits que, tras aplicar `softmax(logits / 0.8165812561799001)` con una temperatura ajustada sobre etiquetas de validación, dan probabilidades por tier. El preprocesado de la referencia retiene los últimos 150 tokens de contexto y ajusta el mensaje del usuario al resto de la ventana de 512 tokens, conservando el final de los mensajes largos.

El entrenamiento se realizó sobre un corpus de 13.748 filas: 9.928 prompts de LMArena reetiquetados y 3.820 turnos sintéticos de agente. El split fue de 12.375 filas de entrenamiento y 1.373 de validación. Las etiquetas provienen de jueces modelo (no de pruebas end-to-end con cuatro modelos por turno); cuando los jueces emparejados discrepaban se tomaba la etiqueta superior, y 32 filas tuvieron un solo juez. El checkpoint publicado corresponde a la semilla 0, seleccionada por pérdida de validación entre tres ejecuciones de la receta elegida. La mayoría de ejemplos del tier `heavy` provienen de filas sintéticas (788 de 882).

## Capacidades

- Clasificación de texto en 4 clases (tiers de enrutamiento: `fast`, `standard`, `big`, `heavy`).
- Clasificación opcional con contexto: acepta el mensaje previo del asistente además del último mensaje del usuario.
- Soporte multilingüe limitado a inglés y francés.
- Compatible con el pipeline `text-classification` de Transformers y con text-embeddings-inference / endpoints compatibles (según tags del Hub).
- Preprocesado con recorte específico: últimos 150 tokens de contexto y ajuste de la ventana de 512 tokens con conservación del final de mensajes largos.
- Calibración mediante temperatura (`0.8165812561799001`) aplicada sobre los logits antes del softmax.
- No realiza generación de texto, tool calling ni razonamiento multi-paso; su función es exclusivamente de enrutamiento.

## Casos de uso

- Enrutamiento de agentes en producción: antes de llamar a un LLM grande, se clasifica el turno y se decide enviarlo al modelo de tier adecuado (por ejemplo, `fast` para resúmenes breves y `heavy` para tareas complejas), reduciendo coste en los turnos rutinarios.
- Orquestadores multi-modelo con presupuesto: un router externo puede usar las probabilidades por tier como señal para decidir si aplica un override o un fallback, dejando las reglas y los fallbacks en el propio router.
- Triaje de conversaciones de soporte: clasificar un turno con contexto del mensaje previo del asistente para distinguir consultas rutinarias de casos que requieren un modelo más potente.
- Análisis de trazas de agentes: clasificar turnos passados de logs para estimar cuántas interacciones podrían haberse resuelto con tiers inferiores.
- Filtrado previo en pipelines de evaluación: identificar turnos `heavy` o `big` antes de lanzar pruebas más costosas, priorizando qué prompts evaluar con modelos grandes.
- Integración vía text-embeddings-inference o endpoints compatibles con el Hub: desplegar el clasificador como microservicio de bajo coste delante de la capa de modelos generativos.

## Benchmarks y rendimiento

| Coincidencia exacta en 4 tiers | 50 turnos privados etiquetados a mano | 148 turnos sintéticos retenidos |
|---|---:|---:|
| Este checkpoint | 45/50 (90,0 %) | 113/148 (76,4 %) |
| Referencia snap:2b | 43/50 | 97/148 |
| TF-IDF + regresión logística | 32–33/50 | 90–92/148 |
| Siempre `fast` | 12/50 | 41/148 |

Excluyendo coincidencias de texto normalizado con el split de entrenamiento (6 turnos sintéticos y 5 turnos privados), los resultados son 108/142 (76,1 %) y 41/45 (91,1 %) respectivamente. El autor indica que estos resultados son diagnósticos heredados y no un benchmark público independiente: el conjunto sintético compartía los jueces de entrenamiento y excluía algunos ejemplos ambiguos. En el conjunto sintético, 11 de 32 turnos `heavy` se clasificaron como `big`. No se miden ahorros reales, calidad de respuesta bajo enrutamiento ni generalización a un conjunto público etiquetado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 0,6 GB de pesos más overhead de activaciones y runtime; cabe cómodamente en GPUs consumer.
- Compatible con GPUs consumer como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4090, además de A100, H100 y similares en despliegues servidor.
- Opciones de despliegue: Transformers (pipeline `text-classification`, con PyTorch 2.15.0 y Transformers 5.20.2 según la model card), text-embeddings-inference y endpoints compatibles con el Hub.
- La model card advierte que el pipeline por defecto de Transformers no aplica el preprocesado de recorte ni la calibración de temperatura; debe usarse el script `predict.py` de referencia para reproducir el comportamiento.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mandata-flex-mmbert-base | 307,5 M | 512 tokens | Apache-2.0 | Hugging Face |
| Referencia snap:2b | no disponible | no disponible | no disponible | no disponible |
| TF-IDF + regresión logística | no disponible | no disponible | no disponible | no disponible |
| jhu-clsp/mmBERT-base (base) | no disponible | no disponible | MIT | Hugging Face |

La comparativa con alternativas de enrutamiento genericas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Release candidate sin benchmark público independiente; los conjuntos de evaluación disponibles son diagnósticos privados o sintéticos que comparten jueces con el entrenamiento.
- Las etiquetas provienen de jueces modelo, no de pruebas end-to-end; puede haber sesgo hacia los criterios de esos jueces.
- Riesgo de alucinación no aplicable al ser un clasificador, pero sí riesgo de errores de enrutamiento: en el conjunto sintético, 11 de 32 turnos `heavy` se clasificaron como `big`.
- No se debe interpretar la confianza del modelo como garantía para decisiones de alto impacto; se recomienda combinar con reglas, overrides y fallbacks en el router.
- Ventana de 512 tokens: el contexto se recorta a los últimos 150 tokens y los mensajes largos se recortan por el principio, lo que puede perder información relevante.
- Idiomas limitados a inglés y francés; el rendimiento real disponible no cubre otros idiomas.
- Sesgos específicos no disponibles; no se documentan análisis de sesgo.
- Licencia Apache-2.0 permite uso comercial; el modelo base es MIT. Los prompts de LMArena usados en entrenamiento están bajo CC-BY-4.0 y el repositorio no incluye prompts de entrenamiento ni del benchmark privado, pero la atribución debe respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mandata-ai/mandata-flex-mmbert-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base (referencia citada en los metadatos del Hub)
