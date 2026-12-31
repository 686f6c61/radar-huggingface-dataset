# jasperan/tool-output-reranker-ONNX-int8

## Resumen

`tool-output-reranker-ONNX-int8` es un cross-encoder de 23 millones de parámetros derivado de `jasperan/tool-output-reranker` (v2) y publicado por el usuario de Hugging Face `jasperan` bajo licencia Apache 2.0. Su tarea es puntuar cada línea de la salida de una herramienta (logs, listados de ficheros, resultados de búsqueda, respuestas de API) frente a la pregunta que un agente de programación intenta responder, de modo que el agente pueda conservar las líneas relevantes y descartar el resto antes de pasarlas al LLM.

Se trata de la versión cuantizada a 8 bits en formato ONNX: un único fichero de 23 MB, pensado para ejecutarse en CPU o en navegador con ONNX Runtime Web. Frente al original en PyTorch (91 MB), conserva el 96,0 % de las mismas líneas top-10 y reduce el tiempo de ranking de 100 líneas en Python de 2,2 s a 1,5 s con dos hilos de CPU.

Su relevancia actual es acotada pero específica: atiende el problema de la poda de contexto en agentes de código, donde las salidas de herramientas dominan la ventana de contexto y donde un scorer de 23 MB puede ejecutarse en el propio entorno de ejecución sin GPU. El modelo es solo en inglés y su entrenamiento limita las preguntas a unos 62 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en BERT (sentence-transformers) |
| Parametros totales | 23 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el autor indica que se entrenó con preguntas de hasta 62 tokens (unas 45 palabras) y recomienda recortar las más largas |
| Tipos de cuantizacion | INT8 (8 bits); el repo es la variante ONNX cuantizada |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (un único fichero, 23 MB) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de arquitectura BERT con 23 millones de parámetros, empaquetado con la librería `sentence-transformers` y una etiqueta de pipeline `text-ranking`. Recibe un par (pregunta, vista de línea) y devuelve un logit de relevancia; los logits sirven para ordenar las líneas de una misma salida y no son probabilidades.

El entrenamiento se realizó sobre el dataset `jasperan/tool-output-reranker-data` con un formato de entrada muy específico: cada línea se presenta junto a su contexto, en la forma `línea | encabezado o inicio de su bloque | 4 líneas anteriores | 4 líneas posteriores`. El autor indica que el modelo se entrenó con preguntas de hasta 62 tokens (aproximadamente 45 palabras), por lo que conviene recortar las preguntas más largas. La versión publicada es cuantizada a 8 bits respecto al modelo base `jasperan/tool-output-reranker`, con relación `quantized`.

## Capacidades

- Ranking de relevancia línea a línea de salidas de herramientas frente a una pregunta en lenguaje natural.
- Ordenación de resultados mediante logits; útil para seleccionar el top-k de líneas que se mantiene en el contexto.
- Poda de contexto para agentes de programación y flujos con `tool calling`.
- Ejecución en CPU con dos hilos y en navegador mediante ONNX Runtime Web.
- Integración con `sentence-transformers` (backend `onnx`) y con el pipeline de `text-embeddings-inference`.
- Carga en bases de datos Oracle AI Database a través de la herramienta `onnx2oracle`.
- Capacidad multilingüe: no; el modelo está entrenado y etiquetado solo en inglés.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Poda de contexto en agentes de código: antes de inyectar la salida de `grep`, `ls`, `docker logs` o una respuesta HTTP en la ventana del LLM, se puntúa cada línea con la pregunta activa del agente y se conserva solo el top-k. Con 23 MB y 1,5 s por 100 líneas en CPU de dos hilos, cabe en el propio proceso del agente.
- Depuración de logs en producción: dado un error reportado («por qué falla el refresco de token»), el modelo ordena las líneas de un log de 80-120 líneas y deja arriba la línea `ERROR token refresh failed: 401 unauthorized`, como muestra el ejemplo de la model card.
- Filtrado de salidas de herramientas en pipelines de CI/CD: al ejecutar tests o compilaciones, se rankean las líneas de salida frente a la fase que ha fallado para generar un resumen mínimo que se envía al modelo de análisis.
- Agente en navegador: el fichero ONNX de 23 MB se ejecuta con ONNX Runtime Web en el cliente; el `worker.js` del demo oficial sirve como ejemplo completo en JavaScript para integrar el ranking sin backend.
- Ranking dentro de base de datos: con `onnx2oracle` se carga el modelo en Oracle AI Database y se ordena una tabla de salidas de herramientas con `PREDICTION(...)` y `ORDER BY score DESC FETCH FIRST 20 ROWS ONLY`, sin sacar los datos de la base de datos.
- Reducción de coste en pipelines de RAG o búsqueda de código: sustituir un reranker grande por un cross-encoder de 23 MB en CPU cuando solo se necesita reordenar líneas de texto corto y no documentos largos.
- Limpieza de respuestas de API o de salidas JSON/texto plano antes de pasarlas a un LLM que razona sobre errores concretos.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, etc.). La información disponible incluye métricas propias de retención de líneas top-10, tiempos de ranking en CPU y una nota de verificación en base de datos:

| Metrica | Valor |
|---|---|
| Mismas lineas top-10 que el original (91 MB, PyTorch) | 96,0 % |
| Tiempo de ranking de 100 lineas en Python (2 hilos CPU, Xeon Platinum 8358) | 1,5 s |
| Tiempo de ranking de 100 lineas en Oracle AI Database (2 hilos CPU) | 2,2 s |
| Diferencia maxima de score en Oracle AI Database frente al fichero fuera de la base de datos | Hasta 0,023 (limite de `onnx2oracle verify`: 0,01) |

Los tiempos se midieron como mediana sobre 12 salidas retenidas de 80 a 120 líneas, cada una rankeada tres veces, en un servidor compartido. En Python las líneas se procesan en lotes de 32; en base de datos, una a una.

## Requisitos de hardware

- VRAM: no requiere GPU; el fichero ONNX pesa 23 MB y está pensado para CPU.
- GPU recomendadas: no aplica para esta versión. Para GPU el autor recomienda `tool-output-reranker-ONNX-fp16` (46 MB) u `tool-output-reranker-ONNX` (91 MB); el original en PyTorch también admite GPU.
- Cabe en cualquier equipo con CPU moderna; no necesita GPU de consumo (`RTX 4090`, etc.).
- Opciones de despliegue: `sentence-transformers` con `backend="onnx"`, ONNX Runtime Web (navegador), `text-embeddings-inference`, y `onnx2oracle` para Oracle AI Database.
- Latencia y throughput: 1,5 s para 100 líneas en Python con dos hilos de CPU; 2,2 s en Oracle AI Database con dos hilos. El demo en navegador no publica tiempos.

## Comparativa con modelos similares

El autor compara sus propias variantes del mismo modelo base:

| Version | Tamano | Mismas lineas top-10 que el original | Tiempo en Python (100 lineas) | Tiempo en Oracle AI Database |
|---|---:|---:|---:|---:|
| `tool-output-reranker` (PyTorch, base) | 91 MB | 100,0 % | 2,2 s | - |
| `tool-output-reranker-ONNX-int8` (este) | 23 MB | 96,0 % | 1,5 s | 2,2 s |
| `tool-output-reranker-ONNX-fp16` | 46 MB | 99,9 % | 3,0 s | 6,3 s |
| `tool-output-reranker-ONNX` | 91 MB | 100,0 % | 2,5 s | 4,8 s |
| `tool-output-reranker-OpenVINO-int8` | 23 MB | 99,0 % | 2,7 s | - |
| `tool-output-reranker-OpenVINO` | 91 MB | 100,0 % | 3,5 s | - |
| `oracle/tool-output-reranker.onnx` | - | - | - | 2,7 s |

No se dispone de comparación con otros rerankers de la comunidad en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo está etiquetado con `language: en`, por lo que las preguntas y salidas debe tratarse en inglés o asumir una degradación no medida en otros idiomas.
- Ventana de entrada corta: se entrenó con preguntas de hasta 62 tokens (unas 45 palabras); las preguntas más largas deben recortarse y no hay datos sobre el comportamiento con preguntas extensas.
- Los scores son logits, no probabilidades; solo sirven para ordenar líneas dentro de una misma salida y no deben compararse entre salidas o usarse como umbral absoluto.
- Depende del formato de vista específico (`línea | encabezado | 4 antes | 4 después`); usarlo con otro formato degradará los resultados.
- `onnx2oracle verify` reporta para esta versión una diferencia de hasta 0,023 frente al fichero fuera de la base de datos, por encima del límite de 0,01 de la herramienta: el redondeo de los valores de 8 bits en Oracle AI Database no coincide exactamente.
- La cuantización a 8 bits reduce la retención top-10 al 96,0 % respecto al original; si se requiere fidelidad exacta, la model card recomienda las variantes fp16 o no cuantizadas.
- Riesgo de alucinación y sesgos no cuantificados: no se publican evaluaciones de sesgo ni tasas de error en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y sin necesidad de compartir derivados; no se indican restricciones adicionales.
- El repo aparece con 0 descargas y 0 likes y tamaño de repo 0,0 GB en la información proporcionada, lo que sugiere una publicación muy reciente; conviene verificar la integridad del artefacto antes de adoptarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasperan/tool-output-reranker-ONNX-int8
- Modelo base (PyTorch): https://huggingface.co/jasperan/tool-output-reranker
- Demo en navegador (Space): https://huggingface.co/spaces/jasperan/tool-output-reranker-demo
- Ejemplo en JavaScript del demo: https://huggingface.co/spaces/jasperan/tool-output-reranker-demo/blob/main/worker.js
- Dataset de entrenamiento: https://huggingface.co/datasets/jasperan/tool-output-reranker-data
- Repositorio de código: https://github.com/jasperan/oracle-vector-agent
- Colección "Tools for coding agents": https://huggingface.co/collections/jasperan/tools-for-coding-agents-6b35d7b760932d4afcf7a113
- Variante ONNX fp16: https://huggingface.co/jasperan/tool-output-reranker-ONNX-fp16
- Variante ONNX sin cuantizar: https://huggingface.co/jasperan/tool-output-reranker-ONNX
- Variante OpenVINO int8: https://huggingface.co/jasperan/tool-output-reranker-OpenVINO-int8
- Variante OpenVINO sin cuantizar: https://huggingface.co/jasperan/tool-output-reranker-OpenVINO
- Fichero ONNX para Oracle: https://huggingface.co/jasperan/tool-output-reranker/blob/main/oracle/tool-output-reranker.onnx
- Herramienta onnx2oracle: https://github.com/jasperan/onnx2oracle
