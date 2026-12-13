# maxffarrell/clef-2-student-4b

## Resumen

Clef 2 student 4B es un experimento de destilación de conocimiento de tipo "head-only" publicado por el desarrollador independiente maxffarrell. No es un modelo generativo al uso: parte del backbone congelado de Qwen3.5-4B, que procesa cada pregunta por separado, y añade una cabeza lineal entrenada que proyecta el estado oculto final a probabilidades sobre un conjunto cerrado de opciones. El modelo no genera texto; emite decisiones de elección múltiple.

El objetivo es destilar el comportamiento de un "teacher" local, la conversión LUT4 del modelo Clef 2 de Cloudflare, en un estudiante que corre en PyTorch sobre Apple Silicon. El paquete incluye el checkpoint original de Qwen en BF16 (unos 9,3 GB) más una cabeza de decisión separada en float32 y safetensors, con código propio para ejecutar la inferencia. La licencia es Apache 2.0.

Su relevancia es acotada y experimental: sirve como prueba de concepto de destilación sobre cabezas de clasificación con backbone congelado, y como comparación entre ejecución nativa en PyTorch y un paquete cuantizado para Core AI. No está pensado para uso en producción ni para tareas abiertas: el propio autor advierte que el benchmark es sintético y estrecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5-4B) con backbone congelado + cabeza lineal de decisión (proyección de 16 vías, bias y temperatura) |
| Parametros totales | 4B en el backbone (no se detalla el recuento exacto de la cabeza) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 192 tokens codificados por pregunta, incluyendo estado, imagen y plantilla (runner Core AI); sin contexto conjunto entre preguntas |
| Tipos de cuantizacion | BF16 (checkpoint original de Qwen) y float32 para la cabeza; paquete Core AI con pesos cuantizados (LUT4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch); paquete separado para Core AI |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder de Qwen3.5-4B utilizado como extractor de características congelado. Cada pregunta se procesa de forma aislada: el backbone lee la instrucción y el estado, y su estado oculto final se pasa a una cabeza lineal aprendida que produce probabilidades sobre las opciones disponibles. No hay generación de texto ni decodificación autoregresiva en la salida. La cabeza consiste en una proyección de 16 vías inicializada a partir de los embeddings de tokens de letra, más un sesgo y un parámetro de temperatura.

El entrenamiento emplea destilación de conocimiento con objetivos suaves: entropía cruzada sobre las etiquetas suaves del teacher a temperatura 2 (equivalente a KL) combinada con entropía cruzada sobre las etiquetas gold. El teacher es la conversión cuantizada LUT4 de Cloudflare Clef 2, con enrutamiento de expertos MLX sobre los registros de validación. El conjunto de entrenamiento consta de 24 registros generados localmente con 288 preguntas, cubriendo búsquedas en JSON, categorización de mensajes, comparaciones y formas de colores. Cuatro registros seleccionan el punto de parada y después la cabeza se reajusta sobre los 24 durante 150 pasos de optimizador. Los ocho registros de validación quedan excluidos del ajuste. La referencia metodológica citada es el artículo de Hinton, Vinyals y Dean sobre destilación (2015).

## Capacidades

- Clasificación de decisiones de elección múltiple sobre un conjunto cerrado de opciones, sin generación de texto.
- Preguntas de tipo sí/no mediante el modo `noul`.
- Preguntas de elección con un diccionario de descripciones de opciones (modo `choice`).
- Puntuación de opciones ordenadas mediante una lista de descripciones (modo `score`).
- Procesamiento de una imagen por pregunta (una PIL image en el campo `images`), limitado a formas de colores simples en el entrenamiento.
- Soporte de hasta 16 preguntas por ejecución en el runner Core AI, con 2 a 16 opciones cada una.
- Sin soporte de vídeo ni de herramientas (tool calling no disponible).
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de pipelines de destilación: sirve como referencia práctica para medir cuánto se acerca una cabeza destilada al comportamiento de un teacher cuantizado en tareas de clasificación cerrada.
- Clasificación de mensajes en prototipos: el generador de entrenamiento incluye categorización de mensajes, por lo que el modelo puede usarse para etiquetar textos breves en un conjunto fijo de categorías dentro de un entorno controlado.
- Respuestas a preguntas de opción múltiple sobre un estado estructurado: el modo `choice` permite resolver preguntas cuya respuesta depende de datos aportados en el propio prompt.
- Verificación de extracción de datos JSON: el conjunto de entrenamiento cubre búsquedas en JSON, así que el modelo puede emplearse para comprobar si una respuesta coincide con el valor esperado de una estructura.
- Comparaciones numéricas y aritmética simple: los resultados del autor muestran 20/24 aciertos en preguntas de comparación y aritmética, lo que permite usarlo en validaciones internas de este tipo de tareas.
- Investigación sobre ejecución en Apple Silicon: el paquete incluye runner nativo en PyTorch con MPS y un paquete Core AI, útil para comparar latencia y precisión entre backends en hardware Apple.
- Docencia y reproducción de experimentos: la receta de reproducción y el código de generación de datos permiten replicar el entrenamiento y estudiar el efecto de la cuantización sobre la cabeza.

## Benchmarks y rendimiento

Resultados sobre ocho registros sintéticos de validación con 96 preguntas (los registros están agrupados, por lo que no equivalen a 96 ejemplos independientes):

| Modelo | Aciertos gold | Acuerdo con teacher | KL media respecto al teacher | Log loss gold | Segundos medianos por registro de 12 preguntas |
|---|---:|---:|---:|---:|---:|
| Teacher (Clef 2 LUT4) | 95/96 | 96/96 | 0.0000 | 0.0507 | 18.7 |
| Backbone (Qwen sin cabeza) | 86/96 | 87/96 | 0.1341 | 0.1724 | no disponible |
| Student (PyTorch) | 91/96 | 92/96 | 0.0803 | 0.1080 | 4.0 |
| Core AI | 93/96 | 92/96 | 0.0856 | 0.1028 | 35.8 |

En las 24 preguntas de comparación y aritmética, el backbone sin entrenar acertó 15, el estudiante PyTorch 20 y el estudiante Core AI 22. Las 24 preguntas de imagen las acertaron ambos formatos de estudiante, pero solo evaluaban formas de colores simples. Los dos aciertos adicionales de Core AI no demuestran una ventaja general de la cuantización. El estudiante original y el de Core AI coincidieron en 94/96 respuestas principales, con un cambio absoluto máximo de probabilidad de 0,2364 por opción.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 9,3 GB en disco; en BF16 el backbone de 4B requiere aproximadamente 8 GB de memoria, más la cabeza en float32 (tamaño no detallado).
- GPU recomendadas: no hay datos publicados para GPU dedicadas; el autor solo documenta ejecución en Apple Silicon.
- Consumer GPU: no se han publicado pruebas en GPU de consumo; el hardware de referencia es un Apple M4 Max con 64 GB de memoria unificada.
- Opciones de despliegue: runner nativo en PyTorch con backend MPS (`PYTORCH_ENABLE_MPS_FALLBACK=1`), entorno Python 3.12 con `uv`, y paquete separado para Core AI.
- Latencia: en el benchmark del autor, 4,0 segundos medianos por registro de 12 preguntas en PyTorch y 35,8 segundos en Core AI; los tiempos incluyen preprocesado y posible sobrecarga de primera llamada, y no son estimaciones de throughput independientes del hardware.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef 2 student 4B (este) | 4B (backbone) + cabeza | 192 tokens por pregunta | Clasificación de opción múltiple | Apache 2.0 | Hugging Face, paquete PyTorch y Core AI |
| Clef 2 LUT4 (teacher) | no disponible | no disponible | Inferencia de decisión conjunta | no disponible en la información | Hugging Face (`maxffarrell/clef-2-coreai-lut4`) |
| Qwen3.5-4B (backbone) | 4B | no disponible en la información | Generación de texto general | no disponible en la información | Hugging Face (`Qwen/Qwen3.5-4B`) |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El benchmark de validación es sintético, estrecho y con registros agrupados; no permite inferir fiabilidad en dominio abierto, calibración ni preparación para producción.
- El entrenamiento cubre entre 2 y 5 opciones; más opciones no están validadas.
- El modelo no hereda el comportamiento completo del teacher y puede cometer errores con alta confianza.
- Cada pregunta recibe su propio contexto de avance, a diferencia de la inferencia de esquema conjunta de Clef 2, lo que limita la coherencia entre preguntas relacionadas.
- No soporta vídeo ni herramientas; las imágenes deben ser pequeñas (por ejemplo 256×256) y el entrenamiento solo cubrió formas de colores simples.
- Cargar solo el backbone sin la cabeza entrenada omite el comportamiento aprendido.
- El autor recomienda revisar el código incluido antes de ejecutarlo.
- Sesgos conocidos: no disponible en la información.
- Idiomas soportados: no disponible en la información.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías de idoneidad para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxffarrell/clef-2-student-4b
- Paquete Core AI: https://huggingface.co/maxffarrell/clef-2-student-4b-coreai
- Teacher LUT4: https://huggingface.co/maxffarrell/clef-2-coreai-lut4
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo Clef 2 de Cloudflare: https://huggingface.co/Cloudflare/clef-2
- Implementación de Qwen3.5 en Transformers: https://github.com/huggingface/transformers/tree/v5.27.1/src/transformers/models/qwen3_5
- Artículo de destilación de conocimiento: https://arxiv.org/abs/1503.02531
- Core AI de Apple: https://developer.apple.com/core-ai/
- MLX: https://github.com/ml-explore/mlx
