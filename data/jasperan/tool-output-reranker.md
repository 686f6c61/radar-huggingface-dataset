# jasperan/tool-output-reranker

## Resumen

Tool Output Reranker es un cross-encoder de 22,7 millones de parámetros desarrollado por jasperan, obtenido mediante fine-tuning de `cross-encoder/ms-marco-MiniLM-L6-v2` sobre el dataset Squeez (KRLabsOrg/tool-output-extraction-swebench). Su propósito es puntuar cada línea de la salida de una herramienta (logs, resultados de tests, volcados de ficheros) frente a la pregunta o tarea que intenta resolver un agente de código, de modo que las líneas relevantes se conserven y el ruido se descarte.

El modelo se integra en el motor Oracle Vector Agent dentro de Oracle AI Database 26ai, donde actúa como ranker para podar el contexto que consumen los agentes. Es relevante porque aborda un cuello de botella real en agentes de programación: el exceso de salida de herramientas que infla el contexto y degrada la señal. Al ser un modelo compacto (91 MB, 22,7 M de parámetros), puede ejecutarse en CPU o en GPUs de gama media con baja latencia.

La arquitectura es la de un transformer tipo BERT con clasificación por pares (cross-encoder), entrenado en inglés y especializado en ejemplos de proyectos Python, aunque el dataset incluye casos sintéticos en JavaScript, Rust, Go y Docker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (cross-encoder), base `cross-encoder/ms-marco-MiniLM-L6-v2` |
| Parametros totales | 22.713.601 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 62 tokens para la pregunta y 192 para la línea (longitudes de entrenamiento); longitud máxima del backbone no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización ONNX vía onnx2oracle) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también convertible a ONNX para Oracle AI Database) |

## Arquitectura y entrenamiento

El modelo parte de `cross-encoder/ms-marco-MiniLM-L6-v2`, un transformer BERT de tipo MiniLM entrenado originalmente para ranking de pasajes en MS MARCO. Sobre esa base se realizó un fine-tuning con pérdida de entropía binaria cruzada, 3 épocas, batch de 64, tasa de aprendizaje 4e-5 y optimizador AdamW, completado en 19 minutos sobre una NVIDIA A10. La mejor época se seleccionó con el split de desarrollo.

Los datos de entrenamiento provienen del split de entrenamiento de Squeez (10.508 ejemplos, licencia Apache 2.0, revisión `f7a861808a1bd40acb8c9e9ed858f5d3986568fe`), sin datos privados ni de usuarios. Cada ejemplo incluye hasta 10 líneas marcadas por resultado y varias líneas no marcadas, algunas adyacentes a las marcadas. La pregunta combina la petición, la tarea o ambas. El formato de entrada esperado es `line | line before | line after`, con recortes a 300, 100 y 100 caracteres respectivamente. Las etiquetas del dataset se generaron con un modelo de lenguaje; el split de test fue revisado manualmente por los autores de Squeez.

## Capacidades

- Ranking de líneas de salida de herramientas frente a una pregunta o tarea de agente.
- Puntuación por pares (cross-encoder) con logits que ordenan líneas dentro de un mismo resultado.
- Integración con `sentence-transformers` mediante `CrossEncoder`.
- Conversión y ejecución dentro de Oracle AI Database 26ai mediante `onnx2oracle` y la función SQL `PREDICTION`.
- Compatible con Text Embeddings Inference y endpoints compatibles.
- Especialización en salidas de herramientas de agentes de código (logs, tests, volcados de ficheros).
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento: es exclusivamente un ranker.

## Casos de uso

- Poda de contexto en agentes de programación: dado un resultado de herramienta extenso (por ejemplo, la salida de `pytest` o un log de compilación), el modelo puntúa cada línea frente a la pregunta del agente y permite conservar solo las relevantes, reduciendo el tamaño del contexto antes de reinyectarlo al LLM.
- Localización de errores en logs de producción: ante una pregunta como "por qué falla el refresh del token", el modelo prioriza líneas de error sobre ruido de requests informativos, como muestra el ejemplo de la model card.
- Integración en bases de datos con Oracle AI Database: usando `PREDICTION` en SQL sobre una tabla de salida de herramienta, se ordenan las líneas por relevancia junto a los datos, sin moverlos a otro sistema.
- Pipelines de CI/CD para resumen de fallos: tras ejecutar tests, el ranker selecciona las líneas que explican el fallo y las envía al agente o al desarrollador, descartando salidas de tests correctos.
- Reducción de coste de tokens en agentes SWE: al recortar la salida de herramientas antes de pasarla al modelo principal, se disminuye el consumo de contexto y se permite trabajar con ventanas más pequeñas.
- Sistemas de análisis de logs exploratorios: un analista formula una pregunta en lenguaje natural y el ranker ordena las líneas de un fichero de log para mostrar primero las candidatas relevantes.
- Evaluación de herramientas de agentes: como componente de ranking en benchmarks internos que miden cuánta información útil sobrevive tras la poda.

## Benchmarks y rendimiento

Resultados en el split de test held-out de Squeez, ejecutados dentro del motor Oracle Vector Agent (Oracle AI Database 26ai). De 618 resultados, el motor acortó unos 460; el resto eran demasiado pequeños para recortar. "Lines kept" es la proporción de líneas marcadas que sobreviven, promediada sobre los resultados.

| Modelo | Lines kept | Al menos una conservada | Tamano despues | Tiempo mediano |
|---|---:|---:|---:|---:|
| ms-marco-MiniLM-L12-v2 | 53,8% | 78,8% | 20,4% | 1.619 ms |
| este modelo | 62,4% | 85,8% | 21,0% | 767 ms |

Comparación frente a su modelo base en una ejecución anterior fuera de la base de datos:

| Modelo | Lines kept | Al menos una conservada | Tamano despues |
|---|---:|---:|---:|
| ms-marco-MiniLM-L6-v2 | 53,6% | 79,3% | 20,7% |
| este modelo | 60,0% | 84,1% | 21,0% |

Los números incluyen reglas del propio motor (por ejemplo, que los fallos siempre se conservan), por lo que no describen al modelo aislado. Las comparaciones solo son válidas dentro de una misma tabla. Los tiempos se midieron en una máquina con carga.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (91 MB de pesos, 22,7 M de parámetros); puede ejecutarse en CPU sin GPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o profesional (A10, A100, H100); el entrenamiento se realizó en una NVIDIA A10 en 19 minutos.
- Cabe holgadamente en cualquier GPU consumer y en CPU.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), endpoints compatibles y Oracle AI Database 26ai mediante `onnx2oracle`.
- Latencia y throughput: tiempo mediano de 767 ms por resultado dentro del motor Oracle (frente a 1.619 ms de MiniLM-L12-v2); no se publican cifras de throughput aislado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / uso | Rendimiento (lines kept) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tool Output Reranker (este) | 22,7 M | 62 + 192 tokens (pregunta + línea) | 62,4% (motor Oracle) / 60,0% (base) | Apache 2.0 | Hugging Face |
| ms-marco-MiniLM-L6-v2 (base) | 22,7 M | Ranking general de pasajes | 53,6% | Apache 2.0 | Hugging Face |
| ms-marco-MiniLM-L12-v2 | ~33 M (no confirmado en la información) | Ranking general de pasajes | 53,8% | Apache 2.0 | Hugging Face |
| Modelos de Squeez (KR Labs) | no disponible | Poda de salida de herramientas | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo inglés, y la mayoría de ejemplos reales provienen de proyectos Python; los ejemplos de JavaScript, Rust, Go y Docker son sintéticos.
- Las etiquetas del dataset se generaron con un modelo de lenguaje, no con anotación humana (el split de test sí fue revisado a mano).
- Las líneas irrelevantes reciben puntuaciones más altas que con el modelo base (aproximadamente -3 frente a -11 en un log citado); un umbral ajustado para el base deja pasar más ruido.
- Pierde más de un tercio de las líneas marcadas a este tamaño; se recomienda mantener la salida original accesible al agente.
- No está diseñado para búsqueda web ni recuperación de documentos.
- Los scores son logits que ordenan líneas de un mismo resultado, no probabilidades.
- La rama `main` puede cambiar; se recomienda fijar una etiqueta de versión (por ejemplo `v1`).
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del dataset Squeez y del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasperan/tool-output-reranker
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Dataset Squeez: https://huggingface.co/datasets/KRLabsOrg/tool-output-extraction-swebench
- Repositorio Squeez: https://github.com/KRLabsOrg/squeez
- Herramienta onnx2oracle: https://github.com/jasperan/onnx2oracle
- Paper Squeez (arXiv): https://arxiv.org/abs/2604.04979
- Sentence Transformers: https://www.sbert.net/
