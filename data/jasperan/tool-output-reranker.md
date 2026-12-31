# jasperan/tool-output-reranker

## Resumen

`tool-output-reranker` es un cross-encoder de tipo BERT de 22,7 millones de parámetros, afinado a partir de `cross-encoder/ms-marco-MiniLM-L6-v2`, que puntúa cada línea del resultado de una herramienta frente a la pregunta o intención de un agente de programación. Su propósito es el podado de contexto: conservar las líneas relevantes (fallos de build, errores de test, entradas de log útiles) y descartar el ruido (tests que pasan, líneas de log irrelevantes, volcados de ficheros completos) antes de inyectar el resultado en la ventana de contexto del LLM.

Lo desarrolla el usuario `jasperan` y se publica con licencia Apache 2.0. Es relevante ahora porque el consumo de contexto por salidas de herramientas es uno de los cuellos de botella económicos y de calidad en agentes de código: el modelo ocupa 91 MB en PyTorch, funciona en CPU y se integra como funcionalidad nativa dentro de Oracle AI Database Free mediante un único comando, además de servir como ranqueador por defecto de Oracle Vector Agent.

Se distribuye en varias variantes (PyTorch, ONNX fp32/fp16/int8 y OpenVINO) con distintas fidelidades respecto al original; la variante int8 de 23 MB reproduce el 96 % de las líneas top del modelo original en 266 salidas reservadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en BERT (MiniLM-L6), derivado de `cross-encoder/ms-marco-MiniLM-L6-v2` |
| Parámetros totales | 22.713.601 (22,7 M) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible como ventana declarada; el autor indica que las preguntas se entrenaron con hasta 62 tokens (unas 45 palabras) y recomienda recortar las más largas |
| Tipos de cuantización | FP32 (pesos safetensors/PyTorch), ONNX fp32, ONNX fp16, ONNX int8, OpenVINO int8 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (incluida una versión de 24 MB con tokenizador embebido para Oracle AI Database), OpenVINO |

## Arquitectura y entrenamiento

El modelo es un cross-encoder BERT pequeño entrenado para ranking de pares (pregunta, línea contextualizada). La entrada no es la línea aislada, sino una vista construida como `línea | encabezado o inicio de su bloque | 4 líneas anteriores | 4 líneas siguientes`, de modo que el modelo dispone de contexto estructural (indentación, jerarquía de secciones) para puntuar. Las puntuaciones son logits: ordenan las líneas dentro de un mismo resultado y no deben interpretarse como probabilidades.

El autor documenta tres conjuntos de datos de entrenamiento: `jasperan/tool-output-reranker-data`, `KRLabsOrg/tool-output-extraction-swebench` y `ayanami-kitasan/swe-pruner-pro-training-corpus`. No se detallan en la información disponible el número total de tokens, la composición exacta ni si se aplicaron etapas de RLHF o DPO. El modelo se describe como el ranqueador por defecto de Oracle Vector Agent y aparece asociado a dos referencias arXiv (2604.04979 y 2607.18213).

## Capacidades

- Ranking de líneas de salida de herramientas contra una pregunta o intención del agente.
- Puntuación con contexto de bloque (encabezados, líneas previas y posteriores), orientada a logs, salidas de build y ejecuciones de tests.
- Podado de contexto para agentes de programación: selección de las líneas que merece la pena conservar.
- Ejecución en CPU, sin GPU y sin necesidad de PyTorch en el despliegue (variante ONNX).
- Integración directa en Oracle AI Database mediante SQL (`PREDICTION` sobre el modelo cargado con `CREATE MINING MODEL`).
- Compatibilidad con la librería `sentence-transformers` (clase `CrossEncoder`) y con `text-embeddings-inference`.
- Capacidad de reentrenamiento y ajuste fino a partir de los pesos PyTorch publicados.
- No soporta tool calling, agentes, visión, audio ni modos de razonamiento: es exclusivamente un modelo de ranking de texto.

## Casos de uso

- Podado de salidas de build en agentes de CI: ante un fallo de compilación de cientos de líneas, el modelo puntúa cada línea junto a su bloque y conserva las primeras posiciones para que el LLM reciba solo el error real y su contexto inmediato.
- Reducción de logs de tests: en ejecuciones de suites largas, se descartan las líneas de tests que pasan y se retienen los asertos fallidos y las trazas relevantes, reduciendo el consumo de tokens en cada iteración del agente.
- Ranking dentro de base de datos: con Oracle AI Database Free y el ONNX de 24 MB, la selección se ejecuta en SQL (`ORDER BY score DESC FETCH FIRST 20 ROWS ONLY`) junto a los datos, sin mover el resultado completo al cliente.
- Limpieza de logs de servicios en producción: para diagnosticar incidentes, el modelo ordena las líneas por relevancia respecto a una pregunta como "por qué falla la renovación de token" y conserva las de mayor puntuación.
- Filtrado previo en pipelines RAG sobre trazas y logs: se usa como etapa de reordenación antes de enviar fragmentos de resultados de herramientas al modelo generador.
- Componente de agentes que inspeccionan repositorios: al leer ficheros o salidas de comandos, se seleccionan las líneas candidatas y se evita volcar ficheros completos en la ventana de contexto.
- Evaluación y ajuste fino: los pesos PyTorch permiten reentrenar el cross-encoder con datos propios de un dominio de logs concreto manteniendo la misma interfaz de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval ni GSM8K; es un modelo de ranking). El autor publica una métrica propia de fidelidad entre variantes: porcentaje de líneas del top 10 % del modelo original que cada versión también selecciona, sobre 266 salidas reservadas.

| Variante | Tamaño | Líneas top coincidentes | Licencia |
|---|---:|---:|---|
| PyTorch (este repositorio) | 91 MB | 100,0 % | Apache 2.0 |
| ONNX fp32 | 91 MB | 100,0 % | Apache 2.0 |
| ONNX fp16 | 46 MB | 99,9 % | Apache 2.0 |
| ONNX int8 | 23 MB | 96,0 % | Apache 2.0 |
| OpenVINO int8 | 23 MB | 99,0 % | Apache 2.0 |
| OpenVINO fp32 | 91 MB | 100,0 % | Apache 2.0 |
| ONNX embebido para Oracle (24 MB) | 24 MB | 96,0 % | Apache 2.0 |

Respecto a latencia, la model card describe una medición en segundos para rankear 100 líneas con dos hilos de CPU (el máximo que usa Oracle AI Database Free), como mediana sobre 12 salidas reservadas de 80 a 120 líneas; el valor concreto no está disponible en la información proporcionada.

## Requisitos de hardware

- Inferencia en CPU viable: el modelo tiene 22,7 M de parámetros (91 MB en FP32, 23 MB en int8) y el autor lo ejecuta en CPU con dos hilos.
- VRAM para GPU: no disponible de forma explícita; por tamaño de pesos, el FP32 ocupa del orden de 0,1 GB en memoria, por lo que cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), aunque no es su escenario principal.
- Cabe en consumer GPU y en CPU de portátil; también en navegador mediante la demo ONNX int8.
- Opciones de despliegue: `sentence-transformers` (`CrossEncoder`), ONNX Runtime (variantes ONNX), OpenVINO (variantes OpenVINO), Oracle AI Database Free mediante `install.py` o `onnx2oracle`, y `text-embeddings-inference` como pipeline `text-ranking`.
- No hay fichero GGUF: llama.cpp no permite distinguir la pregunta de la línea, y el autor indica que sin esa separación el modelo encuentra muchas menos líneas necesarias.
- No requiere PyTorch para el despliegue en base de datos ni en las variantes ONNX/OpenVINO.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| tool-output-reranker | 22,7 M | Entrenado con preguntas de hasta 62 tokens | Apache 2.0 | Hugging Face, ONNX, OpenVINO, Oracle AI Database | Especializado en ranking de líneas de salida de herramientas |
| cross-encoder/ms-marco-MiniLM-L6-v2 (modelo base) | ~22,7 M | No disponible | Apache 2.0 | Hugging Face | Reranker genérico de pasajes de búsqueda web; no entrenado para salidas de herramientas |
| Rerankers BERT cross-encoder genéricos (familia MiniLM/bge-reranker) | No disponible | No disponible | No disponible | Hugging Face | Orientados a ranking de documentos, sin la vista de bloque (encabezado + líneas previas/posteriores) |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: la model card declara `language: en`; el rendimiento en otros idiomas no está documentado.
- Las puntuaciones son logits y no probabilidades: solo son comparables dentro de un mismo resultado y no deben usarse como umbrales absolutos.
- Las preguntas de más de 62 tokens (unas 45 palabras) deben recortarse; las variantes ONNX cargadas con `onnx2oracle` no recortan automáticamente, a diferencia del fichero usado por `install.py`.
- La calidad depende del formato de entrada: usar la línea aislada funciona peor que la vista con encabezado y líneas vecinas.
- Sin GGUF ni soporte para llama.cpp; no es un modelo generativo y no puede usarse para responder preguntas, solo para ordenar líneas.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí hay riesgo de descartar líneas relevantes cuando la pregunta está mal formulada o fuera del dominio de entrenamiento.
- La variante int8 reproduce el 96 % del top 10 % del original, por lo que introduce pérdida de fidelidad medible.
- La información disponible no detalla sesgos conocidos ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasperan/tool-output-reranker
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/jasperan/tool-output-reranker-demo
- Dataset de entrenamiento: https://huggingface.co/datasets/jasperan/tool-output-reranker-data
- Código de Oracle Vector Agent: https://github.com/jasperan/oracle-vector-agent
- Colección "Tools for coding agents": https://huggingface.co/collections/jasperan/tools-for-coding-agents-6b35d7b760932d4afcf7a113
- Variante ONNX int8: https://huggingface.co/jasperan/tool-output-reranker-ONNX-int8
- Variante ONNX fp16: https://huggingface.co/jasperan/tool-output-reranker-ONNX-fp16
- Variante ONNX fp32: https://huggingface.co/jasperan/tool-output-reranker-ONNX
- Variante OpenVINO int8: https://huggingface.co/jasperan/tool-output-reranker-OpenVINO-int8
- Variante OpenVINO fp32: https://huggingface.co/jasperan/tool-output-reranker-OpenVINO
- ONNX embebido para Oracle AI Database: https://huggingface.co/jasperan/tool-output-reranker/blob/main/oracle/tool-output-reranker.onnx
- Utilidad onnx2oracle: https://github.com/jasperan/onnx2oracle
- Perfil del autor: https://huggingface.co/jasperan
- Referencias arXiv citadas en etiquetas: 2604.04979 y 2607.18213 (enlaces no disponibles en la información proporcionada)
