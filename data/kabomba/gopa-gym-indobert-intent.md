# kabomba/gopa-gym-indobert-intent

## Resumen

`kabomba/gopa-gym-indobert-intent` es un modelo de clasificación de intenciones publicado por el usuario kabomba en Hugging Face, construido sobre una arquitectura BERT (IndoBERT) y almacenado en formato safetensors. El nombre sugiere un ajuste fino orientado a la detección de intenciones en el dominio de gimnasio ("gopa-gym"), aunque la model card no documenta el conjunto de datos ni el procedimiento de entrenamiento.

Con 124.452.110 parámetros de pesos completos y un tamaño de repositorio de 1.0 GB, el modelo encaja en la categoría de encoder pequeño, adecuado para inferencia en CPU o GPU de gama baja. Su relevancia es limitada: se trata de un modelo de uso muy restringido (36 descargas, 0 likes) y sin licencia, idiomas ni pipeline declarados en los metadatos del Hub, por lo que debe tratarse como un artefacto experimental más que como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (IndoBERT, encoder transformer) |
| Parametros totales | 124.452.110 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en BERT, un transformer encoder bidireccional con atención completa. El tag `bert` y el nombre `indobert` indican que parte de una variante IndoBERT, preentrenada originalmente sobre texto en indonesio. El ajuste fino posterior se habría realizado para una tarea de clasificación de intenciones, presumiblemente con una cabeza de clasificación secuencial sobre el token `[CLS]`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de ajuste (RLHF, DPO u otras) ni innovaciones técnicas. Tampoco se documenta la longitud máxima de secuencia ni la tokenización empleada, aunque por herencia de IndoBERT se esperaría un vocabulario WordPiece de aproximadamente 30.000 tokens y una ventana típica de 512 tokens; estos datos no están confirmados en la información proporcionada.

## Capacidades

- Clasificación de intenciones (intent classification) sobre texto, presumiblemente en el dominio de gimnasio o fitness.
- Codificación de texto en representaciones vectoriales mediante el encoder BERT, aprovechables para tareas derivadas.
- No se documenta soporte de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en los metadatos).
- No se documenta ningún modo especial (thinking mode, audio, etc.).

## Casos de uso

- Enrutamiento de consultas en un chatbot de gimnasio: el modelo clasificaría cada mensaje del usuario en una intención predefinida (por ejemplo, reserva de clase, consulta de horario o cancelación de membresía) para derivarlo al flujo correspondiente.
- Moderación y triaje de formularios: procesar mensajes entrantes de socios y etiquetarlos por intención antes de pasarlos a un agente humano o a un sistema de tickets.
- Analítica de conversaciones: clasificar históricos de chat o reseñas para medir la distribución de intenciones y detectar temas recurrentes.
- Preprocesado para sistemas RAG: usar las representaciones del encoder para filtrar o agrupar documentos y consultas por intención antes de la recuperación.
- Filtrado previo en pipelines de atención al cliente: descartar o priorizar mensajes según su intención antes de invocar un modelo generativo más costoso.
- Prototipado académico: servir como base para experimentos de clasificación de texto en indonesio o en dominios fitness, siempre que se valide su comportamiento real antes de usarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (124,45 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en fp16, alrededor de 0,25 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; también es viable en CPU.
- Cabe en GPU de consumo: sí, en cualquier RTX moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en GPUs integradas con suficiente memoria.
- Opciones de despliegue: al ser un modelo BERT en safetensors, puede servirse con la librería `transformers` de Hugging Face, con `text-embeddings-inference` o con ONNX Runtime tras conversión; no se documenta compatibilidad con vLLM, llama.cpp ni Ollama (estas herramientas están orientadas a modelos generativos, no a encoders de clasificación).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kabomba/gopa-gym-indobert-intent | 124,45 M | no disponible | Clasificación de intenciones | no disponible | Hugging Face (36 descargas) |
| indobenchmark/indobert-base-p1 | ~124 M | 512 tokens (típico) | Encoder general (MLM) | MIT (según el repositorio original) | Hugging Face |
| bert-base-multilingual-cased | ~178 M | 512 tokens (típico) | Encoder multilingüe | Apache 2.0 | Hugging Face |

La comparativa se ofrece como referencia estructural: el modelo de kabomba es un ajuste fino de un encoder del orden de 124 M de parámetros, por lo que su huella y requisitos de hardware son equivalentes a los de IndoBERT base. No hay datos de rendimiento que permitan comparar calidad.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si el uso comercial está permitido; debe contactarse con el autor o asumirse restricciones hasta aclararlo.
- Idiomas no declarados: aunque el nombre sugiere indonesio, no hay confirmación oficial en los metadatos.
- Sin model card ni documentación: se desconocen el dataset de entrenamiento, las etiquetas de intención y el procedimiento de evaluación, lo que impide estimar su fiabilidad.
- Riesgo de alucinación y errores de clasificación: al ser un clasificador, el riesgo se traduce en etiquetas incorrectas; no hay métricas publicadas (accuracy, F1) que permitan acotarlo.
- Sesgos desconocidos: sin información sobre la distribución del dataset, no es posible evaluar sesgos de género, edad u otros.
- Longitud de contexto no confirmada: si hereda la ventana típica de BERT (512 tokens), los textos largos requerirán truncado o segmentación.
- Uso en producción desaconsejado sin validación previa: el bajo número de descargas y la ausencia de documentación indican que se trata de un artefacto experimental.
- Dependencia de la tokenización de IndoBERT: cualquier cambio en el tokenizador o en el preprocesado puede degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/kabomba/gopa-gym-indobert-intent
