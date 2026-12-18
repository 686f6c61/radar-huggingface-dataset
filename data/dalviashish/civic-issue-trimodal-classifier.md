# dalviashish/civic-issue-trimodal-classifier

## Resumen

El modelo `civic-issue-trimodal-classifier` es una red neuronal trimodal en PyTorch desarrollada por el usuario dalviashish, pensada para la clasificación automática de quejas ciudadanas urbanas en ocho categorías municipales balanceadas. Combina tres ramas de entrada: una rama visual basada en EfficientNet-B0, una rama textual basada en DistilBERT y una rama tabular con un MLP de dos capas que procesa metadatos de la incidencia (severidad, denuncias previas, presencia de GPS, tipo de denunciante, etc.).

El modelo resuelve el problema de triaje automático en portales de incidencias ciudadanas (smart cities y civic-tech), donde las entradas reales llegan en formatos heterogéneos: a veces con foto y texto, a veces solo con texto, a veces solo con imagen. Gracias al entrenamiento con modality dropout dinámico, un único modelo puede operar en los tres modos sin necesidad de cabezales separados, alcanzando un 96,25 % de accuracy en modo multimodal completo, un 92,92 % en modo solo texto y un 87,92 % en modo solo imagen sobre el conjunto de test.

Es relevante porque demuestra un patrón de fusión tardía (late fusion) sencillo y reproducible para clasificación multimodal de bajo coste, con un repositorio de solo 0,3 GB y entrenamiento en una única GPU Tesla T4. No es un modelo de propósito general: es un clasificador específico de dominio entrenado sobre un dataset propio de 2.400 registros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión tardía trimodal: EfficientNet-B0 (visión) + DistilBERT (texto) + MLP tabular, con cabeza clasificadora de 8 clases |
| Parametros totales | no disponible (pesos en disco ~280 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 96 tokens (longitud máxima de entrada del tokenizador DistilBERT) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `state_dict`, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch `state_dict` (`civic_trimodal_best.pt`) + `preprocessing_artifacts.pkl` + tokenizador DistilBERT |

## Arquitectura y entrenamiento

La arquitectura es una red de fusión tardía con tres ramas independientes que se concatenan antes de la cabeza clasificadora. La rama visual parte de EfficientNet-B0 y proyecta su salida a un embedding de 256 dimensiones con LayerNorm, GELU y Dropout(0,25). La rama textual parte de `distilbert-base-uncased`, toma el token `[CLS]` con longitud máxima de 96 y lo proyecta también a 256 dimensiones. La rama tabular es un MLP de dos capas que produce un vector de 64 dimensiones a partir de `severity_score` y `prior_complaints_count` escalados, variables binarias (`has_gps_location`, `repeat_complainant`, `has_photo_evidence`) y `complainant_type` en one-hot. Los tres vectores se concatenan en un vector de 576 dimensiones que pasa por una capa oculta de 192 con LayerNorm, GELU y Dropout(0,3) hasta producir los logits de 8 clases.

El entrenamiento se realizó durante 8 épocas en una NVIDIA Tesla T4 con precisión mixta (fp16), AdamW con tasas de aprendizaje diferenciales (3e-5 para los encoders preentrenados, 3e-4 para las capas de proyección y fusión) y modality dropout dinámico: 60 % multimodal completo, 20 % solo imagen y 20 % solo texto. El dataset es el Civic Issues Multimodal Dataset de Kaggle, con 2.400 registros balanceados (300 por clase en 8 categorías), dividido en 80 % entrenamiento, 10 % validación y 10 % test. No se menciona RLHF, DPO ni técnicas de alineación adicionales.

## Capacidades

- Clasificación de texto e imagen en 8 categorías municipales: Broken Road Sign, Damaged Concrete Structure, Damaged Electric Wires and Poles, Fallen or Dangerous Tree, Illegal Parking, Pothole and Road Damage, Solid Waste and Garbage y Vandalism and Graffiti.
- Operación en tres modos de entrada sin reentrenamiento: multimodal completo (imagen + texto + metadatos), solo texto (texto + metadatos) y solo imagen (imagen + metadatos).
- Procesamiento de metadatos tabulares estructurados (severidad, número de denuncias previas, flags binarios, tipo de denunciante).
- Fusión de evidencia visual y textual en una única salida de clasificación.
- No soporta tool calling, function calling, generación de texto, razonamiento multi-paso ni capacidades de agente: es exclusivamente un clasificador.
- No tiene modo de razonamiento (thinking mode), visión generativa, audio ni otras modalidades más allá de las tres descritas.
- Multilingüe: no; solo inglés, según la model card.

## Casos de uso

- Triaje automático en portales de incidencias ciudadanas: el modelo recibe la foto, el texto de la queja y los metadatos del formulario y devuelve la categoría municipal en una sola inferencia, reduciendo el trabajo manual de clasificación en un flujo de atención al ciudadano.
- Enrutado a departamentos municipales: con la categoría predicha, el sistema puede asignar automáticamente la incidencia al servicio competente (obras públicas, alumbrado, limpieza, parques y jardines, etc.) antes de la revisión humana.
- Priorización de riesgos críticos: las categorías `Damaged Electric Wires and Poles` y `Fallen or Dangerous Tree` pueden marcarse como críticas y escalarse a revisión humana cuando la probabilidad sea inferior a 0,65, tal como recomienda el autor.
- Procesamiento de denuncias solo texto: cuando el ciudadano no adjunta foto, el modo text-only mantiene un 92,92 % de accuracy, permitiendo clasificar quejas recibidas por formulario, correo o chat sin necesidad de imagen.
- Análisis de imágenes de calle en modo solo imagen: el modo image-only (87,92 % de accuracy) permite clasificar fotos recibidas por canales donde el texto es escaso o en blanco, como apps móviles con envío rápido.
- Enriquecimiento de datasets históricos: el modelo puede etiquetar retroactivamente incidencias antiguas no clasificadas para construir series temporales por categoría y alimentar cuadros de mando de smart city.
- Filtrado y moderación de contenido en plataformas cívicas: detección de categorías de vandalismo o vertidos ilegales en publicaciones ciudadanas antes de su publicación o derivación.

## Benchmarks y rendimiento

| Modo de evaluación | Modalidades de entrada | Accuracy en test | Macro F1 |
|---|---|---|---|
| Multimodal completo | Imagen + texto + metadatos | 96,25 % | 0,963 |
| Solo texto | Texto + metadatos (`photo=0`) | 92,92 % | no disponible |
| Solo imagen | Imagen + metadatos (texto en blanco) | 87,92 % | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores corresponden al conjunto de test del dataset propio del autor (2.400 registros, 10 % de test, es decir, unas 240 muestras).

## Requisitos de hardware

- VRAM estimada para inferencia: el `state_dict` ocupa unos 280 MB en disco; en fp32 la inferencia completa (EfficientNet-B0 + DistilBERT + MLP + cabeza) requiere aproximadamente 1-2 GB de VRAM, y en fp16 alrededor de 1 GB. No se han publicado mediciones oficiales de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor entrenó en una NVIDIA Tesla T4, por lo que GPUs de gama media como RTX 3060, RTX 4060 o superiores funcionan sin problema.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 20/30/40 series, incluso GPUs integradas con suficiente memoria compartida).
- Opciones de despliegue: el modelo se distribuye como `state_dict` de PyTorch con tokenizador local, por lo que el despliegue natural es un script Python con `torch.load` y `transformers.AutoTokenizer`. No hay versiones publicadas para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `dalviashish/civic-issue-trimodal-classifier` | Clasificador multimodal trimodal (visión + texto + tabular) | ~280 MB en disco | 96 tokens (texto) | 96,25 % accuracy multimodal en su dataset | Apache 2.0 | Hugging Face |
| CLIP (ViT-B/32) | Modelo visión-lenguaje de propósito general | ~150 M | 77 tokens | No aplica a clasificación de incidencias sin fine-tuning | MIT (según versión) | Hugging Face, OpenAI |
| DistilBERT base uncased | Clasificador de texto | ~66 M | 512 tokens | No multimodal | Apache 2.0 | Hugging Face |
| EfficientNet-B0 | Clasificador de imagen | ~5,3 M | no aplica | ImageNet top-1 ~77 % | Apache 2.0 | TensorFlow Hub, PyTorch |

La comparativa directa con modelos de la misma categoría (clasificadores multimodales de dominio cívico) no está disponible: no se han identificado alternativas públicas equivalentes en la información proporcionada. Los modelos listados son los componentes base del propio clasificador o alternativas genéricas de visión-lenguaje, no clasificadores cívicos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó sobre un dataset de 2.400 registros con 300 muestras por clase, lo que limita la diversidad de escenarios urbanos, países y condiciones de iluminación o calidad de imagen. No se documentan análisis de sesgo por género, raza o localización geográfica.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede asignar categorías erróneas con alta confianza en entradas fuera de distribución. El autor recomienda revisión humana para predicciones con probabilidad inferior a 0,65 y para riesgos eléctricos o estructurales críticos.
- Limitaciones de contexto e idioma: el texto se trunca a 96 tokens, insuficiente para quejas largas o descripciones detalladas; el modelo solo soporta inglés, por lo que no es directamente aplicable a quejas en castellano sin reentrenamiento o traducción previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución, pero el dataset de entrenamiento (Kaggle) tiene sus propias condiciones que deben verificarse antes de un uso comercial.
- Caveats para producción: no se han publicado métricas de calibración, latencia ni throughput; el modelo no incluye versiones cuantizadas ni formatos de despliegue estándar (ONNX, TorchScript, GGUF); depende de `preprocessing_artifacts.pkl` (pickle) para el escalado y las codificaciones, lo que introduce un riesgo de seguridad al cargar ficheros pickle de terceros; el tokenizador debe cargarse desde la carpeta local incluida en el repositorio.
- El modelo no es un sistema de decisión autónoma: el autor lo describe explícitamente como un clasificador de triaje de soporte a la decisión, no como sustituto de operadores humanos.

## Enlaces

- Hugging Face: https://huggingface.co/dalviashish/civic-issue-trimodal-classifier
- Dataset de entrenamiento en Kaggle: https://www.kaggle.com/datasets/dalviashish/civic-issues-multimodal-dataset
- Modelo base de texto: https://huggingface.co/google-bert/distilbert-base-uncased
- Modelo base de visión: https://huggingface.co/google/efficientnet-b0
- Repositorio de EfficientNet en PyTorch (referencia): https://github.com/lukemelas/EfficientNet-PyTorch
- Repositorio de Transformers (referencia): https://github.com/huggingface/transformers
