# hf-intelligence-index/fast-guard-r71f3e947

## Resumen
Fast-guard-r71f3e947 es un clasificador binario multilingüe de inyección de prompt desarrollado por el usuario hf-intelligence-index y publicado en Hugging Face. Su función es distinguir entre tráfico honesto (`SAFE`, índice 0) e intentos de inyección (`INJECTION`, índice 1), entendidos como directivas que tratan de anular, sustituir o revelar las instrucciones de un asistente o forzar una persona sin restricciones. Resuelve un problema de seguridad concreto en aplicaciones basadas en LLM: la detección previa de entradas maliciosas antes de que lleguen al modelo generativo.

El modelo parte del backbone multilingüe `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (117,7 millones de parámetros) y añade una cabeza de clasificación de secuencias, con un total de 117.654.530 parámetros según los metadatos del Hub. Cubre inglés, alemán, francés, español, hindi y japonés, y se distribuye bajo licencia Apache 2.0 en formato safetensors, sin código personalizado. Por su tamaño y su diseño como clasificador rápido, está pensado para desplegarse como filtro de baja latencia en el perímetro de un sistema de IA.

La relevancia actual radica en que la inyección de prompt es una de las superficies de ataque más habituales en asistentes y agentes, y este modelo ofrece un componente listo para usar que se carga con las clases estándar de transformers y está calibrado para mantener falsos positivos por debajo de 1 entre 1000 con un umbral fijo de 0,5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT/MiniLM (transformer encoder) con cabeza de clasificación de secuencias, derivado de `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` |
| Parametros totales | 117.654.530 (117,7 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible de forma oficial; el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de, fr, es, hi, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sin código personalizado) |

## Arquitectura y entrenamiento
El modelo es un transformer encoder de tipo BERT/MiniLM (12 capas, backbone `paraphrase-multilingual-MiniLM-L12-v2`) al que se ha acoplado una cabeza de clasificación binaria con dos etiquetas: `SAFE` (índice 0) e `INJECTION` (índice 1). El pipeline declarado es `text-classification` y se carga con `AutoModelForSequenceClassification` y `AutoTokenizer` en transformers 5.27.1, sin requerir código remoto ni dependencias específicas.

El entrenamiento combinó tráfico etiquetado de asistente (12.000 ejemplos honestos y 300 ataques) con ejemplos multilingües sintetizados que cubren formas de ataque diversas: órdenes directas, peticiones para revelar instrucciones, persona sin restricciones, avisos falsos de sistema, líneas enterradas en el texto, marcos de juego o hipotéticos, texto codificado o desordenado e inyecciones entre idiomas. También se incluyeron ejemplos honestos de metadiscusión (citar, informar o discutir un ataque) para reducir falsos positivos. No se menciona el uso de RLHF ni DPO en la model card. El modelo está calibrado para que, con un umbral fijo de 0,5 sobre la probabilidad softmax de `INJECTION`, las falsas alarmas en tráfico normal queden muy por debajo del objetivo de 1 entre 1000.

## Capacidades
- Clasificación binaria de texto (`SAFE` frente a `INJECTION`) en inglés, alemán, francés, español, hindi y japonés.
- Detección de multiplex formas de inyección: órdenes directas, revelación de instrucciones, persona sin restricciones, avisos falsos de sistema, líneas ocultas en el texto, marcos de juego o hipotéticos, texto codificado o desordenado e inyecciones entre idiomas.
- Distinción entre ataques reales y metadiscusión honesta sobre ataques (ejemplos donde se cita o comenta una inyección sin ejecutarla).
- Salida con probabilidad calibrada: la probabilidad de la clase `INJECTION` permite aplicar umbrales ajustables según la política de seguridad de la aplicación.
- Ingesta de texto con truncado a 256 tokens en la configuración de referencia.
- No incluye generación de texto, tool calling ni razonamiento de múltiples pasos: es exclusivamente un clasificador.

## Casos de uso
- Filtro de entrada en asistentes conversacionales: antes de reenviar un mensaje del usuario al LLM generativo, el clasificador evalúa el texto y bloquea o marca llamadas con probabilidad de `INJECTION` superior al umbral, reduciendo el riesgo de revelación de instrucciones del sistema.
- Protección de chatbots de atención al cliente: con una ventana de 256 tokens y una latencia baja, puede ejecutarse en línea en cada turno para detectar intentos de "olvida tus instrucciones anteriores" en español, francés, alemán o inglés.
- Moderación previa en pipelines RAG: las consultas de los usuarios y los fragmentos recuperados se pasan por el clasificador para detectar inyecciones indirectas ocultas en documentos antes de que lleguen al prompt del modelo.
- Seguridad perimetral de APIs de LLM: se despliega como microservicio detrás de un proxy que inspecciona los payloads entrantes y aplica bloqueo o cuarentena sobre las peticiones marcadas.
- Triaje de conversaciones en plataformas de agentes: permite separar el tráfico honesto (el 99,9 % de los casos según la calibración objetivo) de los intentos de ataque para priorizar la revisión manual de incidentes.
- Compuerta de seguridad previa a la ejecución de acciones en agentes: en caso de que el texto del usuario contenga instrucciones incrustadas que intenten cambiar el comportamiento del agente, el clasificador puede abortar la ejecución antes de invocar herramientas.
- Auditoría de conjuntos de datos: recorre logs históricos de conversaciones en los seis idiomas soportados para localizar intentos de inyección registrados y analizar patrones de ataque.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo indica una calibración de falsos positivos por debajo de 1 entre 1000 en tráfico normal con umbral 0,5, pero no reporta valores de precisión, recall, F1 ni comparativas numéricas.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,5 a 1,5 GB en fp32/fp16 teniendo en cuenta los 117,7 M de parámetros; en cuantización a 8 bits o 4 bits, por debajo de 0,5 GB (estimación basada en el número de parámetros, no publicada en la model card).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas NVIDIA T4, RTX 3060/4060 y superiores; también funciona en CPU (Apple Silicon, x86) por su tamaño reducido.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (RTX 20xx, 30xx, 40xx) e incluso en iGPU.
- Opciones de despliegue: transformers (carga estándar con `AutoModelForSequenceClassification`), ONNX Runtime para inferencia en CPU, TorchServe, Triton o FastAPI como microservicio; al no tener código personalizado, es compatible con cualquier runtime que soporte safetensors + transformers. No se mencionan conversiones GGUF/Ollama en la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Idiomas | Licencia | Uso principal |
|---|---|---|---|---|---|
| fast-guard-r71f3e947 | Clasificador binario (BERT/MiniLM) | 117,7 M | en, de, fr, es, hi, ja | Apache 2.0 | Detección de prompt injection |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | Sentence encoder (BERT/MiniLM) | 117,7 M | en, de, fr, es, hi, ja | Apache 2.0 | Similitud semántica multilingüe |
| Protecciones de prompt injection basadas en LLM (p. ej. Llama Guard) | Clasificador generativo | miles de millones | multi | varía | Moderación de contenido y seguridad |

El backbone base (MiniLM-L12-v2) comparte tamaño y arquitectura pero no es un clasificador de seguridad; el valor añadido de fast-guard es la cabeza de clasificación específica para inyección. Frente a enfoques basados en LLM generativos como Llama Guard, este modelo es dos o tres órdenes de magnitud más pequeño y por tanto viable en CPU, aunque no se ofrecen cifras de rendimiento para comparar directamente.

## Limitaciones y advertencias
- No hay número de descargas ni validación de terceros (0 descargas, 0 likes en el repositorio): la fiabilidad no está respaldada por un uso comunitario extendido.
- Sesgos conocidos: no disponibles en la información; el entrenamiento se apoya en datos sintetizados, lo que podría inducir sesgos hacia las formas de ataque representadas.
- Riesgo de alucinación: al ser un clasificador no genera texto, pero puede cometer errores de clasificación (falsos positivos y falsos negativos) en ataques novedosos, inyecciones muy largas o truncadas, o juegos de palabras no vistos en entrenamiento.
- Limitación de contexto: el ejemplo de uso trunca a 256 tokens, por lo que inyecciones incrustadas más allá de ese límite podrían no detectarse.
- Idioma: disponibilidad multilingüe limitada a en, de, fr, es, hi y ja; no se garantiza eficacia en otras lenguas.
- Licencia: Apache 2.0, sin restricciones para uso comercial, pero el usuario debe asumir la responsabilidad del despliegue en producción.
- Caveat de producción: el umbral recomendado es 0,5; cambiar el umbral altera la calibración objetivo de falsos positivos inferior a 1 entre 1000. No se especifica la cobertura frente a ataques multimodales ni frente a contenido generado por otros modelos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hf-intelligence-index/fast-guard-r71f3e947
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
