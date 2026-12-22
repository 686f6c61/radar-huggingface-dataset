# ai-journey-india/bhasha-bodh-muril

## Resumen
Bhasha Bodh: MuRIL es un modelo de clasificación de intenciones para hindi y hinglish, desarrollado por el proyecto ai-journey-india (Raj y Bhavesh Patil). Se trata de un fine-tuning de google/muril-base-cased, un transformer tipo BERT preentrenado para 16 idiomas indios y inglés, al que se le añade una capa de clasificación para 60 intenciones del dataset MASSIVE.

El modelo resuelve la tarea de enrutar peticiones cortas en hindi o hinglish hacia una de 60 intenciones (alarma, tiempo, música, etc.), lo que lo hace útil como componente de enrutamiento en asistentes conversacionales. Su relevancia radica en que mantiene un rendimiento alto tanto en escritura devanagari como en transliteración latina (hinglish), algo poco común en modelos entrenados casi exclusivamente con datos en devanagari.

Con 238 millones de parámetros y una ventana de entrada de 64 word pieces, el modelo se distribuye en formato safetensors y ONNX, incluyendo una versión cuantizada a int8 de 143 MB pensada para ejecución en navegador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (google/muril-base-cased) + capa de clasificación para 60 intenciones |
| Parámetros totales | 237.602.364 (238 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 word pieces (entrada) |
| Tipos de cuantización | int8 (ONNX, 143 MB); fp16 en entrenamiento |
| Idiomas soportados | hindi (devanagari y transliteración latina/hinglish) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento
El modelo parte de google/muril-base-cased, un transformer BERT preentrenado para 16 idiomas indios e inglés, y le añade una capa de clasificación con 60 salidas correspondientes a las intenciones del dataset MASSIVE. Los vectores de palabras (151 millones de los 238 millones de pesos) permanecieron congelados durante el fine-tuning para ahorrar memoria.

El entrenamiento se realizó sobre la partición hindi (`hi-IN`) de AmazonScience/massive (FitzGerald et al., 2022, arXiv:2204.08582, CC BY 4.0): 11.514 frases de entrenamiento, 2.033 de validación y 2.974 de test. Todas las frases se normalizaron a Unicode NFC, minúsculas y sin puntuación. El fine-tuning se llevó a cabo en una única GPU RTX 3050 Ti (4 GB) en fp16, durante 10 épocas y 14 minutos, con batches de 16, AdamW (learning rate 1e-4 para MuRIL y 1e-3 para el pooler y la nueva capa) y selección de la época con mejor macro-F1 en validación.

## Capacidades
- Clasificación de texto en 60 intenciones del dataset MASSIVE (alarma, tiempo, música, taxi, calendario, etc.).
- Procesamiento de hindi en escritura devanagari y en transliteración latina (hinglish).
- Salida de 60 puntuaciones por frase, compatible con pipeline `text-classification` de transformers.
- Ejecución en navegador mediante el modelo ONNX cuantizado a int8 (`model_int8.onnx`, 143 MB) con vocabulario reducido (`vocab_small.txt`, 65.198 word pieces).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador.
- No soporta visión, audio ni modo de razonamiento.

## Casos de uso
- Enrutamiento de peticiones en asistentes de voz en hindi: el modelo clasifica una frase corta en una de 60 intenciones para despachar al handler correspondiente (alarma, tiempo, música), aprovechando su buen rendimiento en devanagari (93,3% de precisión en el conjunto propio).
- Detección de intención en chats con hinglish: al mantener un 85,0% de precisión en transliteración latina frente al 26,7% de un bi-GRU entrenado solo con datos propios, es adecuado para usuarios que escriben hindi con alfabeto latino.
- Ejecución en cliente web sin servidor: la versión ONNX int8 de 143 MB permite clasificar frases en el navegador (mediana de 178 ms en un portátil) sin enviar datos a un backend.
- Clasificación por lotes en CPU: con 9,6 ms p95 por frase en ONNX sobre CPU, es viable procesar volúmenes moderados de peticiones en servidores sin GPU.
- Componente de un pipeline mayor de comprensión: como primer paso para decidir si una consulta va a un módulo de calendario, clima o música antes de invocar un LLM generativo.
- Prototipado y docencia: el modelo está pensado explícitamente para aprender cómo se hace fine-tuning de un transformer preentrenado, con notebook de evaluación y código de limpieza disponibles en el repositorio.

## Benchmarks y rendimiento

| Métrica | bi-GRU | MuRIL (este modelo) |
|---|---|---|
| Hindi test, macro-F1 | 0,784 (0,760–0,814) | 0,839 (0,818–0,866) |
| Hindi test, accuracy | 0,821 (0,807–0,835) | 0,870 (0,857–0,882) |
| Hindi test, F1 en las 10 intenciones más raras | 0,567 | 0,668 |
| Frases propias en devanagari, accuracy | 0,817 (0,750–0,883) | 0,933 (0,883–0,975) |
| Frases propias en hinglish, accuracy | 0,267 (0,183–0,350) | 0,850 (0,783–0,908) |
| Tiempo CPU por frase con ONNX, p95 | 0,3 ms | 9,6 ms |
| Navegador en el mismo portátil, mediana | 0,2 ms | 178 ms |

Los intervalos entre paréntesis indican dónde cae el 95% de las puntuaciones al remuestrear el conjunto de test. El macro-F1 se calcula sobre las 59 intenciones presentes en test. El conjunto propio consta de 120 frases escritas por los autores, cada una en latín y en devanagari, sin usar en entrenamiento ni selección.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16: aproximadamente 0,5 GB para los 238 M de parámetros, más overhead de activaciones; cómodo en GPUs de 4 GB o superiores.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB (RTX 3050 Ti fue la usada en entrenamiento); para producción en servidor, A100, H100 o L4 son sobredimensionadas pero válidas.
- Cabe en GPU consumer: sí, en RTX 3050 Ti, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: transformers (pipeline `text-classification`), ONNX Runtime (versión int8 de 143 MB), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles.
- Latencia y throughput: 9,6 ms p95 por frase en CPU con ONNX; 178 ms de mediana en navegador en el mismo portátil. No se han publicado cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy hindi test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bhasha Bodh: MuRIL (este) | 238 M | 64 word pieces | 0,870 | Apache-2.0 | Hugging Face, ONNX |
| Bhasha Bodh: bi-GRU | no disponible | no disponible | 0,821 | no disponible | Hugging Face |
| google/muril-base-cased (base) | ~237 M | 512 tokens | no aplica (no clasifica intenciones) | Apache-2.0 | Hugging Face |

El bi-GRU es el modelo "challenger" del mismo proyecto, más rápido en CPU (0,3 ms frente a 9,6 ms) pero con peor rendimiento en hinglish (0,267 frente a 0,850). google/muril-base-cased es el modelo base sin fine-tuning, por lo que no es directamente comparable en la tarea de clasificación de intenciones.

## Limitaciones y advertencias
- El modelo es demasiado confiado: el 99% de sus respuestas vienen con al menos un 50% de probabilidad, pero solo el 88% de esas son correctas. Ejemplo documentado: "balcony ki batti on karo" se clasifica como `transport_taxi` con un 99% de confianza.
- Debe elegir obligatoriamente una de las 60 intenciones, incluso cuando ninguna encaja; no existe clase "ninguna de estas".
- El hinglish solo se ha evaluado en 120 frases escritas por los propios autores; la variabilidad real de escritura es mucho mayor.
- La intención `general_quirky` (cajón de sastre) se confunde con hechos, noticias y calendario.
- Las intenciones raras son débiles: `cooking_query` se aprendió con solo 4 frases y falló en las dos frases propias.
- Los datos provienen de traducción del inglés adaptada a India: hindi formal y escrito, sin dialectos, con números escritos como palabras y algunas etiquetas erróneas.
- El modelo es grande para la tarea: un TF-IDF sobre hindi se queda a 4 puntos de accuracy con un trigésimo del tamaño.
- No apto para decisiones donde un error tenga coste económico, temporal o de seguridad, ni para preguntas fuera de las 60 intenciones.
- La licencia Apache-2.0 permite uso comercial, pero las limitaciones de dominio y fiabilidad desaconsejan producción sin validación adicional.

## Enlaces
- Hugging Face: https://huggingface.co/ai-journey-india/bhasha-bodh-muril
- Modelo base: https://huggingface.co/google/muril-base-cased
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Paper MASSIVE: https://arxiv.org/abs/2204.08582
- Repositorio del proyecto: https://github.com/bhaveshvinodpatil20/ai-journey/tree/main/05-bhasha-bodh
- Notebook de evaluación: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/05-bhasha-bodh/notebooks/04_evaluation.ipynb
- Código de limpieza de datos: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/05-bhasha-bodh/src/data.py
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ai-journey-india/bhasha-bodh
- Modelo challenger bi-GRU: https://huggingface.co/ai-journey-india/bhasha-bodh-gru
