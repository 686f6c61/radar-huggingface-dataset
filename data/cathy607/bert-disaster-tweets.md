# cathy607/bert-disaster-tweets

## Resumen
`cathy607/bert-disaster-tweets` es un modelo de clasificación binaria de texto en inglés, obtenido mediante ajuste fino de `bert-base-uncased` sobre el conjunto de datos Kaggle Disaster Tweets (7.613 tuits en inglés, divididos de forma estratificada 8:1:1). Su tarea es determinar si un tuit describe un desastre real (etiqueta `1 = disaster`) o no (etiqueta `0 = non-disaster`), un problema clásico de desambiguación entre uso literal y figurado del lenguaje en redes sociales.

El modelo está empaquetado para su uso con `transformers.js` e incluye un ONNX cuantizado dinámicamente a int8 (`onnx/model_quantized.onnx`, unos 110 MB frente a 438 MB en fp32), lo que permite ejecutar inferencia en el navegador mediante WebAssembly sin servidor. Está pensado como ejemplo educativo y como componente ligero de filtrado en tiempo real de contenido en inglés.

Su relevancia es acotada: se trata de un modelo pequeño, de un solo epoch de entrenamiento y con métricas modestas (F1 de 0,7935 en el conjunto de test), útil como referencia de despliegue de BERT en el cliente más que como sistema de producción para gestión de emergencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, `bert-base-uncased`) |
| Parametros totales | 110 millones (arquitectura base de BERT; no se indica el conteo exacto tras el ajuste) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 64 tokens (`max_seq_length` usado en el ajuste fino) |
| Tipos de cuantizacion | ONNX dinámica int8 (`q8`); también pesos fp32 (ONNX de 438 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (incluye `onnx/model_quantized.onnx`); librería `transformers.js` |
| Pipeline | `text-classification` |
| Etiquetas | `0 = non-disaster`, `1 = disaster` |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento
El modelo parte de `bert-base-uncased`, un encoder transformer bidireccional de 12 capas y 110 millones de parámetros con tokenizador WordPiece en minúsculas. Sobre esa base se añade una cabeza de clasificación para dos clases y se ajusta con los siguientes hiperparámetros: 1 epoch, `max_seq_length` de 64, tamaño de lote 32, tasa de aprendizaje 2e-5, semilla 42 y entrenamiento en CPU.

Los datos provienen del conjunto Kaggle Disaster Tweets: 7.613 tuits en inglés divididos de forma estratificada en proporción 8:1:1 (aproximadamente 6.090 de entrenamiento, 761 de validación y 762 de test). No se documenta ningún tipo de alineamiento adicional como RLHF o DPO, ni técnicas de aumento de datos o decodificación especulativa. La innovación práctica del repositorio es el empaquetado para el navegador: exportación a ONNX y cuantización dinámica a int8 para ejecución con `transformers.js` sobre WebAssembly.

## Capacidades
- Clasificación binaria de texto en inglés: devuelve las etiquetas `disaster` y `non-disaster` con sus puntuaciones de confianza.
- Inferencia en el navegador mediante `transformers.js` con `device: "wasm"` y `dtype: "q8"`.
- Procesamiento de entradas de hasta 64 tokens, suficiente para tuits y mensajes cortos.
- Salida con `top_k: null` para obtener las puntuaciones de ambas clases.
- No soporta generación de texto, tool calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Filtrado de alertas en tiempo real en el cliente: el modelo puede ejecutarse en el navegador con el ONNX int8 de 110 MB y clasificar tuits o mensajes cortos sin enviar datos a un servidor, lo que reduce latencia y coste de infraestructura.
- Prototipado de sistemas de monitorización de emergencias: sirve como línea base rápida para clasificar avalanchas de mensajes en inglés durante un evento y priorizar los que probablemente describen un desastre real.
- Componente de pre-filtrado en un pipeline mayor: al ser ligero, puede actuar como primera etapa que descarta mensajes claramente no relacionados antes de pasar los candidatos a un modelo mayor o a revisión humana.
- Aplicación educativa de despliegue de modelos: el repositorio ilustra el flujo completo de ajuste de BERT, exportación a ONNX, cuantización int8 y consumo desde JavaScript, útil para formar a desarrolladores en inferencia en el borde.
- Moderación de contenido en aplicaciones de mensajería: clasificar mensajes cortos en inglés que puedan referirse a incidentes, para activar flujos de escalado o notificación.
- Análisis retrospectivo de corpus de tuits: procesar lotes de mensajes históricos en inglés para etiquetar eventos y alimentar estudios de respuesta ante desastres, con la advertencia de revisar el recall de 0,7523.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre el conjunto de test (762 ejemplos):

| Metrica | Valor |
|---|---|
| Accuracy | 0,8320 |
| Precision | 0,8396 |
| Recall | 0,7523 |
| F1 | 0,7935 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 110 MB con el ONNX cuantizado int8 y unos 438 MB con los pesos fp32.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizó en CPU y la inferencia está pensada para WebAssembly en el navegador.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: `transformers.js` (navegador o Node.js con `device: "wasm"`), y en servidor mediante ONNX Runtime o los runners compatibles con modelos ONNX de BERT.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de un BERT base con contexto de 64 tokens, la inferencia en CPU/WASM es de milisegundos por ejemplo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cathy607/bert-disaster-tweets` | BERT base (110 M) | 64 tokens | F1 0,7935 en test propio | Apache 2.0 | Hugging Face, ONNX para `transformers.js` |
| `bert-base-uncased` (Google) | 110 M | 512 tokens | No disponible para esta tarea sin ajuste | Apache 2.0 | Hugging Face, ampliamente soportado |
| `distilbert-base-uncased` | 66 M | 512 tokens | No disponible para esta tarea sin ajuste | Apache 2.0 | Hugging Face, ONNX disponible |

La comparativa se limita a la arquitectura base, ya que no hay resultados publicados de otros modelos ajustados específicamente al conjunto Disaster Tweets en la información disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan análisis de sesgo; el entrenamiento con un único epoch sobre 7.613 tuits puede producir un modelo poco calibrado y sensible a la distribución concreta del conjunto Kaggle.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede asignar alta confianza a predicciones erróneas, especialmente en mensajes ambiguos o con lenguaje figurado.
- Limitaciones de contexto e idioma: solo inglés y ventana de 64 tokens; los mensajes más largos se truncan, lo que puede eliminar información relevante.
- Recall de 0,7523: aproximadamente uno de cada cuatro desastres reales del conjunto de test no se detecta, por lo que no es adecuado como único sistema de alerta.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el conjunto de datos Kaggle tiene sus propias condiciones que deben revisarse por separado.
- Caveats para producción: el modelo se entrenó en CPU con un solo epoch y no se ha validado fuera del conjunto de test; conviene reentrenar con más datos y evaluar en dominios distintos antes de usarlo en sistemas críticos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cathy607/bert-disaster-tweets
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/cathy607/text-classification
- Documentación de `transformers.js`: https://huggingface.co/docs/transformers.js
