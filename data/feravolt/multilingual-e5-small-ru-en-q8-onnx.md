# FeraVolt/Multilingual-E5-Small-RU-EN-Q8-ONNX

## Resumen

Multilingual-E5-Small-RU-EN-Q8-ONNX es una cuantización en 8 bits del modelo de embeddings Xenova/multilingual-e5-small, que a su vez deriva de intfloat/multilingual-e5-small. Lo publica el usuario FeraVolt en la Hugging Face Hub bajo el nombre de versión "RU/EN R1", con el objetivo de ejecutar búsqueda semántica local sobre CPU en ruso e inglés. El modelo, en su versión de referencia, es un transformer encoder de 118 millones de parámetros y 512 tokens de contexto que proyecta texto a vectores de dimensión 384, y esta variante mantiene ese vector de 384 dimensiones tras la cuantización.

La aportación concreta de esta versión no es un modelo nuevo, sino una recalibración de la tabla de embeddings: 517 filas (las correspondientes a tokens frecuentes en ruso e inglés) se conservan en precisión FP32 exacta, y el resto se cuantiza a INT8 mediante mínimos cuadrados con escala y sesgo. El autor informa de que la similitud coseno media frente a FP32 sube de 0,994604 a 0,999999 en 24 ejemplos cortos, y que el tamaño del artefacto pasa de 118 MB a 186 MB.

Es relevante ahora porque permite búsqueda semántica multilingüe (ru/en) en entornos con recursos limitados y sin GPU, con un único fichero ONNX ejecutable con ONNX Runtime. Conviene tener en cuenta que el repositorio tiene 0 descargas y 0 likes, y que las métricas publicadas son una muestra pequeña no representativa: no demuestran precisión generalizada ni velocidad en otras cargas de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia E5), cuantizado a INT8 en la tabla de embeddings |
| Parametros totales | 118 M (el autor indica tamaño de artefacto FP32 de 118 MB; el número de parámetros no se publica explícitamente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base tiene 512 tokens) |
| Tipos de cuantizacion | INT8 (Q8) con escala y sesgo por fila calculados por mínimos cuadrados; 517 filas de la tabla de embeddings conservadas en FP32 |
| Idiomas soportados | ruso (ru) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_int8.onnx`, SHA-256 `7b44e0bc6c7651a2a8c7bcc545bae99d629549df3d540b06fb6cd3bad0f7d75e`); requiere tokenizer.json aparte |

## Arquitectura y entrenamiento

El modelo es un transformer encoder tipo E5 de 118 M de parámetros que genera embeddings de 384 dimensiones, con entrenamiento multimodal previo (el nombre E5 proviene de un entrenamiento contrastivo con texto y pares similares, aunque el detalle de Dataset y tokens entrenados no se detalla en la información disponible). No es un modelo generativo: no hay decodificación autorregresiva, RLHF ni DPO involucrados. El uso previsto es codificar consultas y documentos como vectores y comparar por similitud coseno.

Esta variante de FeraVolt interviene solo en la tabla de embeddings: para cada fila se calculan códigos de 8 bits, una escala y un sesgo mediante mínimos cuadrados, y las filas correspondientes a tokens frecuentes en frases sintéticas en ruso e inglés se dejan sin redondear. En la inferencia se reconstruyen únicamente las filas seleccionadas; el resto de capas permanece en FP32. La calibración se hizo sin datos de conversaciones. El script de calibración está publicado en GitHub (`feravolt/nekko-agent/scripts/calibrate-helpers.py`).

## Capacidades

- Generación de embeddings de 384 dimensiones para búsqueda semántica y recuperación (texto a vector)
- Similitud coseno para comparación de consultas y pasajes
- Soporte de bilingüismo ruso/inglés en el mismo espacio vectorial
- Recomendación explícita y concreta de prefijos `query: ` y `passage: ` en la entrada
- Ejecución en CPU mediante ONNX Runtime
- No incluye generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes

## Casos de uso

- Búsqueda semántica local en aplicaciones de escritorio o agentes que ya usan este modelo: el fichero ONNX permite mantener el índice de embeddings en disco y咨询ar en CPU sin servidor GPU.
- Clasificación por similitud de ejemplos pocos: se codifican preguntas en ruso o inglés y se buscan las etiquetas más cercanas, usando los prefijos `query:` y `passage:`.
- Deduplicación y clustering de textos bilingües: agrupar documentos o tickets por vecindad en el espacio de 384 dimensiones.
- Recomendación de contenidos: comparar la consulta del usuario con un corpus indexado previamente en el mismo espacio.
- Filtro previo en pipelines RAG: recuperación de pasajes candidatos antes de enviar el texto a un modelo generativo, reduciendo coste computacional.
- Cumplimiento de privacidad en búsqueda: como el modelo se ejecuta en local y la calibración no usa historial de conversaciones, puede desplegarse sin enviar textos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas internas sobre una muestra de 24 ejemplos cortos:

| Metrica | Version previa UINT8 | Esta version Q8 (R1) |
|---|---|---|
| Similitud coseno media frente a FP32 | 0,994604 | 0,999999 |
| Busqueda con respuesta correcta | 9 de 12 casos | 9 de 12 casos |
| Latencia mediana (4 hilos) | 4,258 ms | 5,451 ms |
| Tamano del artefacto | 118 MB | 186 MB |

La prueba de latencia se hizo en Xeon E5-1680 v3, ONNX Runtime CPU, tras calentar, con tres repeticiones. El propio autor advierte que la muestra es pequeña y no demuestra precisión ni aceleración general.

## Requisitos de hardware

- Inferencia en CPU: es el escenario principal; 186 MB de artefacto permiten ejecución en portátiles y servidores con CPU moderna.
- VRAM estimada: no aplica como requisito mínimo; si se ejecuta en GPU, el modelo entra holgadamente en cualquier GPU con 1 GB o más de memoria, aunque no es su destino.
- GPU recomendadas: no disponible (no se reportan pruebas con GPU).
- ¿Cabe en GPU de consumo? Sí, en cualquier RTX de consumo actual; también en CPU de portátil y en entornos sin acelerador.
- Despliegue: ONNX Runtime (CPU), y por compatibilidad de formato puede cargarse en runtimes de ONNX; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un encoder de embeddings.
- Latencia estimada: mediana de 5,451 ms en Xeon E5-1680 v3 con 4 hilos en los ejemplos de prueba del autor; el throughput no se ha publicado y no debe extrapolarse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| FeraVolt/Multilingual-E5-Small-RU-EN-Q8-ONNX | 118 M (aproximado, no publicado) | no disponible | ru, en | MIT | ONNX INT8 |
| Xenova/multilingual-e5-small | 118 M | 512 tokens (base) | multilingüe | MIT | ONNX FP32 |
| intfloat/multilingual-e5-small | 118 M | 512 tokens | multilingüe | MIT | PyTorch / ONNX |
| LaBSE (sentence-transformers) | no disponible en la informacion | no disponible | multilingüe | Apache 2.0 | PyTorch |

No hay datos comparativos de rendimiento en la información disponible más allá de las métricas del propio autor. La versión cuantizada de FeraVolt se posiciona como alternativa de tamaño de 186 MB a la referencia FP32 de 118 MB, priorizando proximidad a FP32 frente a la versión UINT8 anterior (118 MB, similitud 0,994604).

## Limitaciones y advertencias

- La cuantización solo afecta a la tabla de embeddings; no se especifica el tamaño total exacto en parámetros ni el contexto efectivo tras la conversión.
- Las métricas reportadas (24 ejemplos) son una muestra pequeña; no hay evidencia de precisión general ni de aceleración en otras cargas.
- El modelo no es generativo: no admite prompts de chat, tool calling ni razonamiento multi-paso.
- Sesgos: no se documentan análisis de sesgo; los datos de calibración son frases sintéticas en ruso e inglés, lo que puede introducir sesgo hacia ese tipo de frases.
- Las filas no seleccionadas se cuantizan a 8 bits, lo que puede degradar la representación de tokens poco frecuentes en ruso/inglés o de otros idiomas.
- Requiere descargar y colocar `tokenizer.json` de forma separada; el repositorio no lo incluye.
- Licencia MIT del modelo base; conviene mantener la atribución a intfloat y Xenova.
- Riesgo de alucinación de relevancia: una búsqueda por similitud puede recuperar pasajes semánticamente próximos pero incorrectos, como muestran los 9/12 aciertos en la prueba del autor.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni mantenimiento demostrado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FeraVolt/Multilingual-E5-Small-RU-EN-Q8-ONNX
- Modelo base (versión ONNX FP32 de Xenova): https://huggingface.co/Xenova/multilingual-e5-small
- Modelo base original de intfloat: https://huggingface.co/intfloat/multilingual-e5-small
- Tokenizer requerido: https://huggingface.co/intfloat/multilingual-e5-small/resolve/614241f622f53c4eeff9890bdc4f31cfecc418b3/onnx/tokenizer.json
- Script de calibración: https://github.com/feravolt/nekko-agent/blob/main/scripts/calibrate-helpers.py
- ONNX de referencia (blob): https://huggingface.co/Xenova/multilingual-e5-small/blob/761b726dd34fb83930e26aab4e9ac3899aa1fa78/onnx/model.onnx
