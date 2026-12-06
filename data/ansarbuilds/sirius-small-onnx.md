# ansarbuilds/Sirius-Small-ONNX

## Resumen

Sirius-Small-ONNX es un clasificador de texto de tres clases derivado de BAAI/bge-small-en-v1.5, el encoder BERT de 33 millones de parámetros de BAAI. Lo publica el usuario ansarbuilds bajo licencia MIT y su función es muy concreta: dado un objetivo declarado por el usuario y una traza de ventanas o pestañas abiertas, decide si la ventana activa avanza hacia ese objetivo (ON_TASK), es tangencialmente relacionada (BORDERLINE) o es una distracción (RABBIT_HOLE).

El modelo se distribuye exclusivamente como ONNX cuantizado a int8, con un peso de 32,49 MB, y está pensado para ejecutarse en CPU de escritorio o incluso en el navegador con latencias de milisegundos (p50 de 7,08 ms en un Apple M4 con ventana de 256 tokens). No es un modelo generativo: es un cross-encoder de clasificación que se aplica sobre una cadena que combina el objetivo y la descripción normalizada de la ventana activa, con soporte opcional de un fragmento de texto (SNIPPET) para detectar títulos engañosos.

Su relevancia es de nicho pero clara: cubre la detección de deriva de foco en herramientas de productividad y bienestar digital, un caso de uso donde los LLM generativos son demasiado caros y lentos. Al estar destilado de Qwen3-32B-AWQ y no usar registros personales de navegación, el autor lo presenta como una alternativa offline y respetuosa con la privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (cross-encoder), base BAAI/bge-small-en-v1.5 |
| Parametros totales | 33 M (según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncación en el ejemplo de uso) |
| Tipos de cuantizacion | int8 (ONNX quantized); se menciona el original PyTorch para comparar agreement |
| Idiomas soportados | no disponible (el modelo base es inglés; la model card no declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX (model_quantized.onnx); tokenizer vía transformers |
| Tamano del artefacto | 32,49 MB (int8 ONNX) |
| Salidas | 3 clases: ON_TASK (0), BORDERLINE (1), RABBIT_HOLE (2) |
| Umbral recomendado | 0,81 |
| Ventana de entrada | objetivo + 1-4 ventanas normalizadas `app | title | domain` con `SNIPPET` opcional |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-small-en-v1.5, un encoder BERT pequeño orientado a embeddings y reranking, y lo reutiliza como cross-encoder de clasificación: la entrada concatena el objetivo del usuario y la descripción de la ventana activa separadas por el token `[SEP]`, y la cabeza de clasificación produce tres logits. La cuantización a int8 se aplica sobre el grafo exportado a ONNX, con una concordancia del 98,4 % respecto al modelo PyTorch original según la model card.

El entrenamiento es una destilación offline desde las probabilidades soft-label de Qwen/Qwen3-32B-AWQ (Apache-2.0), combinada con negativos duros sintéticos generados programáticamente (scripts `factory.py`, `build_v2_dataset.py`, `build_v3_dataset.py`) y repetición con divergencia KL en `train_v3_local.py`. El autor declara explícitamente que no se usaron registros personales de navegación ni salidas de OpenAI, Anthropic o Google/Gemma. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de estas fuentes.

## Capacidades

- Clasificación de texto en tres clases (ON_TASK, BORDERLINE, RABBIT_HOLE) sobre pares objetivo-ventana.
- Detección de deriva de foco ("focus drift") en entornos de escritorio y navegador.
- Manejo de títulos engañosos mediante el campo opcional `SNIPPET`, que aporta texto del contenido para contrarrestar títulos que no reflejan la temática real.
- Tratamiento de ventanas utilitarias cotidianas (gestores de contraseñas, calculadora, doble factor de Gmail) como ON_TASK.
- Inferencia offline en CPU con latencias de milisegundos, apta para ejecución en tiempo real.
- Ejecución en navegador vía ONNX Runtime Web (el autor lo describe como "desktop & browser").
- No soporta tool calling, agentes, generación de texto, visión ni audio: es un clasificador puro.
- Capacidades multilingües: no disponibles; el modelo base es de inglés y la model card no declara otros idiomas.

## Casos de uso

- **Detección de distracciones en escritorio**: integrar el modelo en un agente local que, cada vez que cambia la ventana activa, construya la cadena `objetivo [SEP] NOW: app | título | dominio` y consulte la clase predicha. Con 7 ms de latencia p50 en CPU no introduce fricción perceptible.
- **Extensiones de navegador de bienestar digital**: el tamaño de 32,49 MB y el formato ONNX permiten cargarlo en una extensión y ejecutarlo con ONNX Runtime Web sin enviar datos a servidores, lo que encaja con requisitos de privacidad.
- **Filtrado de títulos engañosos**: usar el campo `SNIPPET` para incluir un fragmento del contenido de la página y detectar casos donde el título parece relevante pero el texto revela una tangente (la model card reporta 92,9 % en 14 casos de este tipo).
- **Asistentes de foco con intervención mínima**: la clase BORDERLINE está diseñada para "no interrumpir"; un sistema puede limitar las notificaciones correctivas solo a RABBIT_HOLE, reduciendo la fatiga de alertas.
- **Análisis de sesiones de trabajo en local**: procesar por lotes trazas de ventanas ya registradas para generar informes de deriva de foco sin salir del dispositivo, útil en equipos con políticas estrictas de datos.
- **Prototipado rápido de clasificadores de intención**: al ser un cross-encoder pequeño con licencia MIT, sirve como línea base para experimentos de clasificación de pares (consulta, contexto) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Datos publicados en la model card (umbral 0,81):

| Benchmark | Resultado |
|---|---|
| `v3_realworld_bench.json` (231 ventanas macOS bloqueadas), precisión / recall de RABBIT_HOLE | 92,2 % / 96,0 % (95/99; 2/95 falsos avisos ON_TASK) |
| `v2_realworld_bench.json` (14 casos de título engañoso con SNIPPET) | 92,9 % (13/14) |
| `sirius_bench.json`, split de test bloqueado (364 trazas no vistas) | 90,4 % de recall (141/156; 0 falsos avisos ON_TASK) |
| Concordancia PyTorch vs. ONNX int8 | 98,4 % |
| Latencia en CPU M4 (p50 / p95) | 7,08 ms / 13,27 ms |

No se han publicado resultados en benchmarks estándar de la literatura (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en la práctica; el modelo corre en CPU. En GPU ocuparía menos de 100 MB, pero no es su objetivo.
- GPU recomendadas: no disponibles; el autor solo reporta latencias en CPU (Apple M4).
- Cabe en cualquier equipo consumer: 32,49 MB de pesos int8 más el tokenizer; funciona en portátiles modestos y en navegador.
- Despliegue: ONNX Runtime (Python y Web) según el ejemplo de la model card; tokenizer cargado con `transformers` desde `ansarbuilds/Sirius-Core`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un clasificador de este tamaño).
- Latencia: p50 de 7,08 ms y p95 de 13,27 ms en Apple M4 con ventana de 256 tokens; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Sirius-Small-ONNX (este) | 33 M | 256 tokens | Clasificación de deriva de foco (3 clases) | MIT | ONNX int8 |
| BAAI/bge-small-en-v1.5 (base) | 33 M | 512 tokens (típico del base, no confirmado en la información) | Embeddings / reranking | MIT | safetensors, ONNX |
| Cross-encoders genéricos tipo MiniLM (p. ej. ms-marco-MiniLM) | ~22-33 M | 512 tokens | Reranking de pasajes | Apache-2.0 / MIT según variante | safetensors, ONNX |

La comparación directa con alternativas específicas de detección de distracción no está disponible: no se conocen modelos públicos equivalentes en la información proporcionada. Frente a su modelo base, Sirius añade una cabeza de clasificación de tres clases y un formato int8 listo para producción, a costa de reducir la ventana útil a 256 tokens y perder la función de embeddings.

## Limitaciones y advertencias

- Modelo de nicho: solo clasifica en tres categorías sobre un formato de entrada muy específico; fuera de ese esquema su utilidad es nula.
- Idiomas: no se declara soporte multilingüe; el modelo base es inglés y las entradas en castellano probablemente degraden el rendimiento (no verificado en la información disponible).
- Ventana de 256 tokens: objetivos y trazas largas se truncan, lo que puede eliminar señales relevantes del SNIPPET.
- Riesgo de clasificación errónea: la propia model card reporta 2 falsos avisos ON_TASK sobre 95 en el benchmark v3 y 0 en el split de sirius_bench; en producción conviene calibrar el umbral (0,81 por defecto) según el coste de cada error.
- Sesgos: no documentados; al derivarse de destilación de Qwen3-32B y datos sintéticos, puede heredar sesgos del profesor y de los generadores de negativos, sin que el autor los analice.
- Licencia MIT: permisiva para uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se publicó en noviembre de 2026 con 82 descargas y 0 likes, por lo que la validación comunitaria es mínima.
- Dependencia de la normalización de entrada: el rendimiento depende de que las ventanas se formateen como `app | title | domain`; desviaciones del formato pueden alterar las predicciones.
- No es un modelo generativo: no debe usarse para responder preguntas ni generar texto.

## Enlaces

- Hugging Face: https://huggingface.co/ansarbuilds/Sirius-Small-ONNX
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Modelo profesor citado: https://huggingface.co/Qwen/Qwen3-32B-AWQ
- Tokenizer referenciado en el ejemplo: https://huggingface.co/ansarbuilds/Sirius-Core
- Repositorio, paper o demo adicionales: no disponibles en la información proporcionada.
