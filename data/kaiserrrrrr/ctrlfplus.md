# Kaiserrrrrr/ctrlfplus

## Resumen

ctrlfplus es un modelo de embeddings de frases derivado de Snowflake/snowflake-arctic-embed-s, publicado por el usuario Kaiserrrrrr en Hugging Face. Se trata de un encoder BERT de 33 millones de parámetros con una dimensión de salida de 384, afinado con MultipleNegativesRankingLoss sobre pares consulta-pasaje y tripletes de NLI, y posteriormente exportado a ONNX con cuantización dinámica de 8 bits. Su propósito declarado es alimentar una función de "Ctrl+F semántico" que se ejecuta íntegramente en el navegador mediante Transformers.js, sin backend.

La relevancia del modelo reside en su huella: el archivo ONNX cuantizado ocupa aproximadamente 33 MB, lo que permite descargarlo y ejecutarlo en un cliente web con WebAssembly o WebGPU. Mapea consultas cortas y párrafos de páginas web a un mismo espacio vectorial de 384 dimensiones, de modo que la coincidencia se produce por similitud semántica y no por coincidencia literal de cadenas.

El modelo está pensado exclusivamente para inglés, trunca entradas por encima de 512 tokens y se distribuye bajo licencia Apache 2.0. No es un modelo generativo: su pipeline es feature-extraction y su única salida son vectores normalizados con pooling CLS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (hidden_size 384, max_position_embeddings 512) |
| Parametros totales | 33 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado por la cola) |
| Tipos de cuantizacion | ONNX con cuantizacion dinamica a 8 bits sin signo (QUInt8) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 14+), archivo model_quantized.onnx de ~33 MB |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT con dimensión oculta de 384 y longitud máxima de posición de 512, heredada de Snowflake/snowflake-arctic-embed-s. El pooling es CLS seguido de normalización L2, de modo que los embeddings resultantes son vectores unitarios de 384 dimensiones comparables mediante producto escalar o distancia coseno. La exportación a ONNX con cuantización dinámica de 8 bits reduce el peso a unos 33 MB, lo que hace viable la inferencia en el navegador.

El ajuste fino empleó MultipleNegativesRankingLoss, una función de pérdida contrastiva que aprovecha los negativos del propio lote, con el objetivo de afinar el emparejamiento asimétrico consulta-pasaje. Se usaron dos conjuntos de datos: sentence-transformers/natural-questions (15.000 pares reales de consulta y pasaje de respuesta, CC BY-SA 3.0) y el subconjunto triplet de sentence-transformers/all-nli (15.000 tripletes ancla-positivo-negativo, con licencia permisiva). No se documentan fases de RLHF ni de DPO, algo esperable en un modelo de embeddings.

## Capacidades

- Generación de embeddings de frases y pasajes en un espacio compartido de 384 dimensiones.
- Búsqueda semántica y recuperación de información (retrieval) consulta-a-pasaje.
- Distinción de sinónimos, relaciones de implicación (entailment) y negativos difíciles, gracias al entrenamiento con tripletes de NLI.
- Ejecución en cliente mediante Transformers.js, con ONNX Runtime Web (WASM o WebGPU).
- Compatible con text-embeddings-inference y con endpoints de Hugging Face, según las etiquetas del repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo puramente de extracción de características.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Ctrl+F semántico en el navegador: un bookmarklet carga el modelo ONNX de 33 MB y vectoriza los párrafos de la página, permitiendo buscar por significado en lugar de por cadena literal; el tamaño reducido hace viable la descarga y la inferencia en cliente.
- Búsqueda semántica en documentación técnica: indexar secciones de manuales y recuperar los fragmentos relevantes para una consulta en lenguaje natural, aprovechando el ajuste sobre natural-questions.
- Deduplicación y agrupación de textos cortos: calcular embeddings de titulares o descripciones y agrupar por similitud coseno para detectar contenido redundante.
- Clasificación y filtrado por similitud: usar los vectores como características de entrada para un clasificador ligero (por ejemplo, detección de temas o moderación aproximada) sin necesidad de GPU.
- Recuperación aumentada en aplicaciones edge: construir un índice vectorial local en una extensión de navegador o una app de escritorio con Transformers.js, sin depender de un servicio de embeddings remoto.
- Enrutamiento de consultas en asistentes: comparar la consulta del usuario con un conjunto de intenciones predefinidas y derivar al flujo adecuado, con latencia baja al ejecutarse en el propio cliente.
- Búsqueda dentro de aplicaciones de notas o correo: indexar el contenido del usuario localmente y ofrecer búsqueda semántica sin enviar datos a un servidor, lo que ayuda a cumplir requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recuperación (Recall@k, nDCG, MTEB) ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el archivo ONNX cuantizado ocupa unos 33 MB y el modelo base tiene 33 millones de parámetros.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. En servidor, cualquier GPU (T4, A10, A100, H100) sobra para este tamaño.
- Cabe en cualquier GPU de consumo e incluso en CPU y en el navegador mediante WebAssembly o WebGPU.
- Opciones de despliegue: Transformers.js (navegador), ONNX Runtime, text-embeddings-inference, y servidores de embeddings compatibles con los endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Notas |
|---|---|---|---|---|---|
| ctrlfplus | 33 M | 512 | 384 | Apache 2.0 | ONNX QUInt8, orientado a navegador |
| Snowflake/snowflake-arctic-embed-s (base) | 33 M | 512 | 384 | Apache 2.0 | Modelo original sin cuantizar; referencia de partida |
| all-MiniLM-L6-v2 | ~22 M | 256 | 384 | Apache 2.0 | Alternativa ligera muy extendida para embeddings en cliente |
| bge-small-en-v1.5 | ~33 M | 512 | 384 | MIT | Alternativa de tamano similar con buen rendimiento en retrieval en inglés |

Los datos de rendimiento comparado no están disponibles en la información proporcionada; la comparación se limita a parámetros, contexto, dimensión y licencia.

## Limitaciones y advertencias

- Solo inglés: el entrenamiento y la evaluación se hicieron primarily sobre texto en inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Truncado a 512 tokens: las entradas más largas se cortan por la cola; para artículos largos hay que dividir en párrafos o ventanas deslizantes antes de vectorizar.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos en la recuperación: la similitud semántica puede devolver pasajes relacionados temáticamente pero no pertinentes.
- Sesgos: no se documentan análisis de sesgo; al derivar del modelo base y entrenarse con natural-questions y all-nli, puede heredar sesgos de esos corpus.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (natural-questions es CC BY-SA 3.0, lo que puede imponer obligaciones de atribución o compartir igual sobre datos derivados).
- El repositorio tiene un tamaño declarado de 0.0 GB y solo 52 descargas, con fecha de creación en 2026; la adopción y el mantenimiento son mínimos, por lo que no hay garantías de soporte.
- La cuantización a 8 bits puede introducir una pérdida de precisión en los embeddings frente al modelo base; no se documenta la magnitud de esa degradación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kaiserrrrrr/ctrlfplus
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-s
- Dataset natural-questions: https://huggingface.co/datasets/sentence-transformers/natural-questions
- Dataset all-nli: https://huggingface.co/datasets/sentence-transformers/all-nli
- Transformers.js: https://github.com/huggingface/transformers.js
- Paper de Sentence-BERT (referencia de MultipleNegativesRankingLoss): https://arxiv.org/abs/1908.10084
