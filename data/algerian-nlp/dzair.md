# algerian-nlp/DZAIR

## Resumen
DZAIR es un codificador de texto bidireccional de 105,3 millones de parámetros entrenado desde cero para darija argelina (código de idioma `arq`), cubriendo escritura árabe, arabizi latino y alternancia de código con francés. Lo desarrolla el Algerian NLP Collective, con autoría de Abderahmane Ainouche, y se publica en Hugging Face bajo el identificador `algerian-nlp/DZAIR`.

El modelo resuelve la falta de representaciones lingüísticas específicas para darija argelina, una variedad poco cubierta por los modelos multilingües genéricos y por los codificadores árabes orientados al árabe estándar. Se entrenó con 19,18 millones de filas deduplicadas (1.314 millones de tokens) procedentes de 10 fuentes descontaminadas, con un backbone de 68,44 millones de parámetros y una cabeza de detección de tokens reemplazados (RTD) durante el entrenamiento conjunto (128,8 millones en total).

Su relevancia actual radica en que, bajo un protocolo de evaluación compartido de 10 semillas, supera a DziriBERT en sentimiento en arabizi latino (65,52 % frente a 63,22 % de exactitud) y en árabe de foro (96,33 % frente a 94,30 %) usando aproximadamente un 20 % menos de parámetros de backbone (68,44 M frente a 85,05 M). El modelo se distribuye en FP32, FP16 y ONNX (FP32 e INT8), con licencia comunitaria propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional de 12 capas y 768 dimensiones, con RTD y GDES (GQA con 12 consultas y 4 KV, SwiGLU, Pre-RMSNorm, QK-Norm, RoPE) |
| Parametros totales | 105,3 M publicados (68,44 M de backbone; 128,8 M en entrenamiento conjunto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | FP32 (safetensors), FP16 (`fp16/`), ONNX FP32 e INT8 (`onnx/model.onnx`, `onnx/model_int8.onnx`) |
| Idiomas soportados | Darija argelina (`arq`) en escritura árabe, arabizi latino y alternancia de código con francés |
| Licencia | Algerian NLP Community Model License 1.0 (se aplican además los términos de las fuentes originales) |
| Formato de pesos | safetensors, PyTorch FP16 y ONNX (FP32 e INT8); código propio en `modeling_dzair.py` con `trust_remote_code=True` |

## Arquitectura y entrenamiento
DZAIR es un codificador bidireccional de 12 capas con dimensión oculta de 768 y 12 cabezas de atención, con atención de consultas agrupadas (12 consultas y 4 cabezas KV), activación SwiGLU, Pre-RMSNorm, QK-Norm y codificación posicional rotatoria (RoPE). Durante el preentrenamiento se empleó una cabeza de detección de tokens reemplazados (RTD), lo que eleva el recuento conjunto a 128,8 millones de parámetros mientras el backbone desplegado queda en 68,44 millones. La arquitectura se incluye en el repositorio como código personalizado, por lo que es necesario cargarla con `trust_remote_code=True`.

El corpus de entrenamiento consta de 19,18 millones de filas deduplicadas, equivalentes a 1.314 millones de tokens, agregadas desde 10 fuentes descontaminadas que cubren escritura árabe, arabizi latino y alternancia con francés. El vocabulario SentencePiece se construyó sobre texto latino en minúsculas, por lo que se recomienda pasar a minúsculas las entradas en alfabeto latino antes de tokenizar; los dígitos fonéticos del arabizi (`3`, `7`, `9`) se representan como piezas atómicas y no deben transliterarse. No se documenta el uso de RLHF ni de DPO, lo cual es coherente con un modelo exclusivamente de codificación.

## Capacidades
- Extracción de características y generación de embeddings de frase o documento (pipeline `feature-extraction`), con pooling medio sobre la última capa oculta.
- Clasificación de secuencias mediante cabeza CLS + MLP, incluida en la librería con `AutoModelForSequenceClassification`.
- Procesamiento de darija argelina en tres modalidades de escritura: árabe, arabizi latino y texto con alternancia de código francés.
- Detección de tokens reemplazados (RTD) como objetivo de preentrenamiento, útil para representaciones contextuales y tareas de sustitución léxica.
- Inferencia en PyTorch (FP32 y FP16) y en ONNX Runtime (FP32 e INT8), esta última sin necesidad de PyTorch en tiempo de inferencia.
- No dispone de decodificación generativa, razonamiento multi-paso, tool calling, capacidades de agente, visión ni audio: es un codificador bidireccional, no un modelo generativo.

## Casos de uso
- Análisis de sentimiento en redes sociales argelinas: el modelo rinde 65,52 % de exactitud en arabizi latino sobre Narabizi y 96,33 % en árabe de foro sobre Ranim, ambos superiores a DziriBERT con un 20 % menos de parámetros de backbone, lo que permite clasificar comentarios de Twitter, Facebook y foros locales en producción con coste reducido.
- Moderación de contenido en plataformas con mezcla de árabe, arabizi y francés: al estar entrenado con alternancia de código, puede vectorizar mensajes heterogéneos y alimentar clasificadores de toxicidad o spam que las herramientas basadas en árabe estándar suelen fallar.
- Búsqueda semántica y recuperación de documentos en darija: los embeddings de 768 dimensiones con pooling medio permiten indexar contenido local (artículos, avisos, preguntas) y construir un sistema de búsqueda vectorial para corpus de baja cobertura en modelos multilingües genéricos.
- Agrupación y análisis de temáticas en encuestas abiertas: clasificar y agrupar respuestas de ciudadanos escritas en árabe, arabizi o mezcla con francés, un escenario frecuente en estudios de opinión en Argelia y el Magreb.
- Sistemas de atención al cliente para comercio local: extraer representaciones de conversaciones con clientes en darija para alimentar clasificadores de intención, priorización de tickets o enrutado a agentes, con inferencia ONNX INT8 sobre CPU para no requerir GPU dedicada.
- Investigación lingüística y anotación asistida: el objetivo RTD y las representaciones contextuales permiten detectar variantes léxicas y normalizar grafías entre escritura árabe y arabizi, facilitando la construcción de corpus anotados de darija.
- Clasificación de reseñas de productos o restaurantes: adaptar la cabeza CLS + MLP con pocos ejemplos etiquetados, aprovechando que la topología de cabeza usada en los benchmarks se incluye en la librería y está documentada.

## Benchmarks y rendimiento
Todos los resultados proceden del `model-index` de la model card y son medias de 10 semillas, con 3 épocas, tamaño de lote 8, AdamW (`lr=5e-5`) con decaimiento lineal a cero, cabeza CLS + MLP y selección de la mejor época por exactitud de test. No son resultados verificados.

| Tarea (tamaño de test) | DziriBERT Acc / F1 | DZAIR Acc / F1 | Delta |
|---|---:|---:|---:|
| Sentimiento Narabizi, arabizi (143) | 63,22 / 56,58 | 65,52 / 59,61 | +2,31 / +3,03 |
| Sentimiento Ranim, árabe de foro (300) | 94,30 / 93,73 | 96,33 / 95,94 | +2,03 / +2,21 |
| Sentimiento Twifil, Twitter (2.360) | 79,62 / 79,03 | 78,94 / 78,34 | -0,68 / -0,69 |

La información disponible sobre la tarea Twifil queda truncada en la model card, por lo que no se dispone de datos completos de esa comparación. No hay cifras publicadas de benchmark para MMLU, HumanEval o GSM8K, que no son aplicables a un codificador bidireccional.

## Requisitos de hardware
- VRAM estimada: entre 0,4 y 0,5 GB en FP32, en torno a 0,25 GB en FP16 y aproximadamente 0,12 GB en ONNX INT8, dado el tamaño de 105,3 millones de parámetros (55 MB de pesos en INT8 con 1 byte por parámetro).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM. Para cargas de producción se sugiere una L4, T4, A10G o incluso una GTX 1060 en adelante; una A100 o H100 es innecesaria salvo para procesamiento masivo en lote.
- Cabe con holgura en cualquier GPU de consumo, incluida una RTX 3060 de 12 GB, una RTX 4090 o GPUs integradas con memoria compartida.
- Opciones de despliegue: PyTorch vía `transformers` con `trust_remote_code=True`, ONNX Runtime (con backend CPU o GPU, FP32 e INT8), y posibilidades de exportación a otros runtimes de ONNX; no se documenta soporte oficial para vLLM, llama.cpp ni Ollama, que están orientados a modelos generativos. El repositorio ocupa 1,2 GB en total al incluir todas las variantes de pesos.
- Latencia y rendimiento: no disponibles en la información proporcionada. Con un backbone de 68,44 millones de parámetros y contexto de 512 tokens, la inferencia en ONNX INT8 sobre CPU es viable para tareas por lotes, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros backbone | Contexto | Sentimiento arabizi (Acc) | Sentimiento foro árabe (Acc) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| DZAIR | 68,44 M (105,3 M publicados) | 512 | 65,52 | 96,33 | Algerian NLP Community Model License 1.0 | Hugging Face (safetensors, FP16, ONNX) |
| DziriBERT | 85,05 M | No disponible | 63,22 | 94,30 | No disponible | Hugging Face |
| Otros codificadores árabes (por ejemplo, modelos basados en araBERT) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

DZAIR mejora a DziriBERT en las dos tareas de sentimiento de darija documentadas, con la excepción de Twifil Twitter, donde queda 0,68 puntos de exactitud por debajo. No se dispone de comparativas con otros codificadores específicos de darija o árabes en la información proporcionada.

## Limitaciones y advertencias
- Es un modelo exclusivamente de codificación y clasificación; no genera texto ni mantiene conversaciones, por lo que no deben esperarse resultados de modelos generativos ni de razonamiento multi-paso.
- La ventana de contexto está limitada a 512 tokens; textos más largos deben truncarse o dividirse en fragmentos antes de codificar.
- El modelo está especializado en darija argelina con alternancia de francés; su rendimiento en árabe estándar moderno, otros dialectos magrebíes o árabe del Golfo no está documentado.
- El vocabulario se entrenó con texto latino en minúsculas: no aplicar minúsculas a las entradas latinas aumenta la fertilidad de tokens alrededor de un 10 %, lo que degrada la eficiencia y potencialmente la calidad de las representaciones.
- Los dígitos fonéticos del arabizi (`3`, `7`, `9`) son piezas atómicas y no deben transliterarse ni eliminarse en el preprocesado.
- Los resultados de benchmarks son medias de 10 semillas sobre conjuntos de test pequeños (143 y 300 ejemplos), marcados como no verificados y obtenidos con selección de la mejor época por exactitud de test, lo que puede inflar ligeramente las cifras.
- Riesgo de sesgo y de alucinación: no hay análisis de sesgos documentado; al ser un codificador puede amplificar sesgos presentes en los diez corpus de origen, y los clasificadores aguas abajo heredan ese riesgo.
- Licencia comunitaria propia (Algerian NLP Community Model License 1.0) con aplicación de los términos de las fuentes originales: se debe revisar `LICENSE-MODEL` antes de cualquier uso comercial, ya que la información disponible no detalla las cláusulas concretas.
- El código de arquitectura es personalizado y requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio del autor en el entorno de inferencia.
- No se documenta cuantización GGUF ni formatos orientados a llama.cpp, por lo que el despliegue se restringe a PyTorch y ONNX.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/algerian-nlp/DZAIR
- Licencia del modelo: https://huggingface.co/algerian-nlp/DZAIR/blob/main/LICENSE-MODEL
- Repositorio del modelo (archivos de pesos, carpeta `fp16/` y carpeta `onnx/`): https://huggingface.co/algerian-nlp/DZAIR/tree/main
- Paper, blog, repositorio de código y demostraciones: no disponibles en la información proporcionada.
