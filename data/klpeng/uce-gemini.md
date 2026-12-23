# klpeng/uce-gemini

## Resumen

UCE Gemini (Universal Concept Encoder) es un modelo de codificación de conceptos desarrollado por el usuario klpeng que transforma embeddings de texto de `gemini-embedding-2` (vectores de dimensión 3072) en representaciones dispersas sobre un diccionario de 69.397 conceptos con etiquetas en lenguaje natural. No es un modelo generativo, sino un encoder especializado en interpretabilidad y anotación estructurada de datos no estructurados.

La arquitectura es una proyección lineal seguida de ReLU y selección de las 128 activaciones máximas por documento, lo que produce una matriz CSR dispersa donde cada columna corresponde a un concepto (semántico, léxico o estructural). El modelo cuenta con aproximadamente 213 millones de parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0.

Su relevancia actual radica en que permite convertir corpus de texto en datasets etiquetados con conceptos interpretables y medibles (prevalencia, ejemplos representativos) sin necesidad de API externa en tiempo de inferencia, facilitando análisis exploratorios, auditoría de contenido y clasificación temática a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de conceptos (proyección lineal + ReLU + top-128) sobre embeddings de gemini-embedding-2 |
| Parametros totales | 213.190.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre embeddings precomputados de 3072 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

UCE Gemini toma como entrada embeddings de `gemini-embedding-2` de dimensión 3072, centra el vector, aplica una proyección lineal y una activación ReLU, y conserva únicamente las 128 activaciones más altas por documento. El resultado es una matriz SciPy CSR de 69.397 columnas con como máximo 128 entradas no nulas por fila. Las puntuaciones son valores en la escala interna del encoder, sin calibrar y sin umbral binario por defecto; la model card menciona un umbral histórico del profesor de 0,05 usado en los ejemplos.

El diccionario de conceptos se divide en 43.261 conceptos semánticos, 22.089 patrones léxicos y 4.047 de lenguaje y estructura. Cada entrada incluye etiqueta corta, descripción (`discussion`), categoría y puntuación de fidelidad (`f1`). El modelo base es `klpeng/uce-gemini-80k`. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Proyección de embeddings de `gemini-embedding-2` a un espacio disperso de 69.397 conceptos interpretables.
- Anotación automática de documentos con conceptos semánticos, léxicos y estructurales.
- Cálculo de prevalencia de conceptos sobre un corpus (fracción de documentos que superan un umbral).
- Recuperación de ejemplos representativos por concepto (top-k documentos con mayor activación).
- Análisis exploratorio de datasets de texto sin requerir API externa en inferencia.
- Exploración del diccionario de conceptos sin cargar pesos (modo solo metadatos).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales, de audio ni modo de pensamiento.

## Casos de uso

- Análisis de opinión pública en redes sociales: procesar un corpus de tuits (como el ejemplo de 1.000 tuits de la model card) y obtener los conceptos más prevalentes (por ejemplo, "Twitter and its use" al 86,0 % o "Political and legislative content" al 83,7 %) para caracterizar temas dominantes sin etiquetado manual.
- Auditoría de contenido y moderación: detectar la presencia de conceptos sensibles (salud, política, militares) en grandes volúmenes de texto mediante umbrales configurables sobre las activaciones del encoder.
- Construcción de datasets etiquetados: convertir texto no estructurado en tablas anotadas con conceptos y puntuaciones, útiles como entrada para clasificadores supervisados o para análisis estadísticos.
- Investigación en interpretabilidad: inspeccionar qué conceptos activa un documento y recuperar los ejemplos con mayor score para validar cualitativamente el comportamiento del encoder.
- Segmentación temática de corpus documentales: agrupar documentos por conceptos dominantes y medir su prevalencia para priorizar revisiones o muestreos.
- Enriquecimiento de pipelines de búsqueda y recomendación: añadir etiquetas conceptuales interpretables a documentos indexados para filtrado y explicabilidad de resultados.
- Análisis de series temporales de discurso: medir la evolución de la prevalencia de conceptos (por ejemplo, sanitarios o legislativos) a lo largo de un corpus cronológico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 213 millones de parámetros; en precisión completa (fp32) ocuparía aproximadamente 0,85 GB de pesos, y en fp16/bf16 alrededor de 0,43 GB. El repositorio ocupa 1,8 GB en disco.
- GPU recomendadas: no se especifican; el ejemplo de la model card se ejecuta en CPU (`device="cpu"`).
- Cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) e incluso en CPU para lotes moderados.
- Opciones de despliegue: paquete Python `gemini_uce` con `GeminiUCE.from_pretrained(".", device="cpu")`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La inferencia es local y no requiere clave de API; el coste principal es la generación previa de embeddings con `gemini-embedding-2`.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card menciona quick starts equivalentes para Gemma y Nemotron sobre el mismo conjunto de 1.000 tuits, pero no incluye datos comparativos de parámetros, contexto, rendimiento ni licencia de esos modelos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UCE Gemini | 213.190.656 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las puntuaciones de salida no están calibradas y no existe un umbral binario por defecto; el umbral de 0,05 es histórico y debe validarse por caso de uso.
- El modelo depende de embeddings de `gemini-embedding-2`; cualquier cambio en el modelo de embeddings subyacente puede alterar la distribución de activaciones.
- Los conceptos están limitados al diccionario fijo de 69.397 entradas; fenómenos fuera de ese vocabulario conceptual no se representan.
- No se documentan idiomas soportados; la cobertura multilingüe es desconocida.
- Riesgo de falsos positivos y negativos en la detección de conceptos, especialmente en textos cortos o ambiguos.
- No es un modelo generativo: no debe usarse para tareas de generación, razonamiento o diálogo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de uso de `gemini-embedding-2` para la generación de embeddings.
- El modelo tiene pocas descargas (81) y likes (4); la madurez y el soporte de la comunidad son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/klpeng/uce-gemini
- Modelo base: https://huggingface.co/klpeng/uce-gemini-80k
- Página del proyecto UCE: https://kennypeng.me/uce
