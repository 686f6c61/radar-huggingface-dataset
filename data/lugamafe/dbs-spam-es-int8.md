# LUGAMAFE/dbs-spam-es-int8

## Resumen

`LUGAMAFE/dbs-spam-es-int8` es una conversión a ONNX con cuantización dinámica int8 del modelo `tanaos/tanaos-spam-detection-spanish`, un clasificador binario de spam en castellano. El autor, LUGAMAFE, lo publica como artefacto de producción para el formulario de contacto de su proyecto Salvaguarda DBS: la inferencia se ejecuta en la propia función de servidor con onnxruntime, de modo que el texto del visitante no abandona la infraestructura y los mensajes clasificados como spam se marcan en el correo de notificación en lugar de descartarse.

El modelo subyacente es un fine-tune de `distilbert/distilbert-base-multilingual-cased` (Apache-2.0), por lo que la arquitectura es un transformer encoder de tipo DistilBERT con 6 capas y aproximadamente 135 MB de pesos en el fichero ONNX publicado. La ventana de entrada está limitada a 256 tokens, suficiente para el cuerpo típico de un formulario de contacto.

Su relevancia es acotada pero clara: no compite en capacidades generales, sino que ofrece un clasificador de spam específico para español, empaquetado en un único fichero ONNX de ~136 MB, con licencia MIT y sin dependencia de PyTorch en tiempo de inferencia. Es un componente de filtrado, no un modelo generativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, fine-tune de `distilbert-base-multilingual-cased`) |
| Parámetros totales | no disponible (pesos ONNX int8: 135.930.863 bytes) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (máximo de entrada) |
| Tipos de cuantización | int8 dinámica (ONNX Runtime) |
| Idiomas soportados | español (`es`) |
| Licencia | MIT (heredada del modelo original de Tanaos) |
| Formato de pesos | ONNX (`spam-es-int8.onnx`) + `tokenizer.json` |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `tanaos-spam-detection-spanish`, que es un fine-tune de DistilBERT multilingüe con case-sensitive: un encoder transformer de 6 capas y dimensión oculta 768, destilado de BERT. Sobre esa base, Tanaos realizó un ajuste supervisado para clasificación binaria con etiquetas `not_spam` (0) y `spam` (1). No se dispone de información sobre el volumen ni la composición del dataset de ajuste, ni sobre si se aplicaron técnicas de RLHF o DPO (poco habituales en clasificadores de este tipo).

La aportación de este repositorio es exclusivamente de formato: conversión a ONNX con `optimum` y `optimum-onnx`, seguida de cuantización dinámica int8 con ONNX Runtime. Las herramientas declaradas son torch 2.15.0, transformers 4.57.6, optimum 2.1.0, optimum-onnx 0.1.0, onnx 1.23.2 y onnxruntime 1.32.0. El tokenizador se mantiene sin cambios respecto al original. La entrada del grafo son `input_ids` y `attention_mask`; la salida es una clasificación de dos clases. No hay innovaciones técnicas adicionales (sin decodificación especulativa, sin atención lineal, sin modo thinking).

## Capacidades

- Clasificación binaria de texto en español: `spam` frente a `not_spam`.
- Detección de mensajes no deseados en formularios de contacto y entradas de texto libre.
- Inferencia ligera sin PyTorch: el grafo ONNX se ejecuta con onnxruntime.
- Procesamiento de entradas de hasta 256 tokens.
- Ejecución local o en servidor sin llamadas a APIs externas, lo que permite mantener el texto del usuario dentro de la infraestructura propia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.

## Casos de uso

- Filtrado de formularios de contacto: el modelo puntúa cada envío y marca como spam los mensajes sospechosos antes de que lleguen al buzón del equipo, manteniendo el mensaje original para revisión manual en lugar de descartarlo.
- Moderación de comentarios en sitios web: integrado como paso previo a la publicación, clasifica comentarios en español y deriva a cola de revisión los positivos, reduciendo el ruido en foros y blogs.
- Prefiltro en pipelines de soporte: descarta o etiqueta tickets con contenido promocional o automatizado antes de entrar en el sistema de ticketing, ahorrando tiempo al equipo de atención.
- Cumplimiento de privacidad (RGPD): al ejecutarse en la propia función de servidor con onnxruntime, el texto del usuario no se envía a terceros, lo que simplifica el análisis de riesgos de tratamiento de datos.
- Despliegue en entornos con recursos limitados: un único fichero de ~136 MB y una ventana de 256 tokens permiten ejecutarlo en contenedores pequeños o incluso en CPU sin GPU, con latencias de milisegundos por petición.
- Registro y auditoría de spam: al conservar el mensaje marcado en el correo de notificación, sirve como mecanismo de trazabilidad para revisar falsos positivos y ajustar umbrales.
- Clasificación por lotes de corpus históricos: procesar grandes volúmenes de mensajes ya almacenados para etiquetarlos y construir datasets de entrenamiento o informes de tendencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo int8 ocupa del orden de 136 MB de pesos más el overhead de activaciones, por lo que cabe holgadamente en cualquier GPU con más de 1 GB de memoria.
- GPU recomendadas: no es necesario GPU; cualquier GPU moderna (RTX 3060 en adelante, A100, H100) lo ejecuta sin problema si se desea acelerar el throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: onnxruntime (Python, C++, JS, Rust), con el grafo `spam-es-int8.onnx` y el `tokenizer.json` del modelo original. No se distribuyen pesos en formato GGUF ni safetensors en este repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo y la ventana de 256 tokens, se espera latencia de milisegundos por petición en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| `LUGAMAFE/dbs-spam-es-int8` | no disponible (ONNX int8 ~136 MB) | 256 tokens | Clasificación spam ES | MIT | ONNX int8 |
| `tanaos/tanaos-spam-detection-spanish` | no disponible (DistilBERT) | 256 tokens | Clasificación spam ES | MIT | safetensors/PyTorch |
| `distilbert-base-multilingual-cased` | ~135 M | 512 tokens | Modelo base multilingüe | Apache-2.0 | safetensors/PyTorch |

La comparación con alternativas de la misma categoría (clasificadores de spam en español) no está disponible en la información proporcionada. Frente al modelo original de Tanaos, la diferencia es de formato y cuantización: menor huella en disco y ejecución sin PyTorch, a costa de una posible pérdida de precisión por la cuantización int8 que no se ha cuantificado públicamente.

## Limitaciones y advertencias

- Es un clasificador binario, no un modelo generativo: no responde preguntas, no razona y no genera texto.
- Ventana de entrada máxima de 256 tokens; los textos más largos se truncan, lo que puede degradar la clasificación de mensajes extensos.
- Solo se declara soporte para español; el rendimiento en otros idiomas no está garantizado pese a partir de un modelo multilingüe.
- Riesgo de falsos positivos y falsos negativos inherente a cualquier clasificador de spam; el autor mitiga el impacto marcando los mensajes en lugar de descartarlos, pero requiere revisión humana.
- No se han publicado métricas de precisión, recall ni F1, ni del modelo original ni de esta conversión int8; la pérdida de calidad por cuantización es desconocida.
- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo multilingüe, puede heredar sesgos del corpus de entrenamiento original.
- Licencia MIT permite uso comercial, pero el crédito del modelo corresponde a Tanaos y el modelo base DistilBERT es Apache-2.0; conviene conservar los avisos de licencia correspondientes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción por terceros ni de validación independiente.
- Fecha de creación declarada en 2026-12-09, posterior a la fecha habitual de consulta; verificar la vigencia del artefacto antes de integrarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LUGAMAFE/dbs-spam-es-int8
- Modelo base: https://huggingface.co/tanaos/tanaos-spam-detection-spanish
- Modelo base del fine-tune: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
