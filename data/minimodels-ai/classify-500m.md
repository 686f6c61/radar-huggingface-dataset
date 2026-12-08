# minimodels-ai/classify-500m

## Resumen

classify-500m es un clasificador multilingüe de zero-shot basado en inferencia de lenguaje natural (NLI), desarrollado por minimodels-ai. Se inicializa a partir del checkpoint Horizon-Labs/multilingual-zeroshot-large, que a su vez deriva de la arquitectura BAAI/bge-m3, y se presenta como una alternativa totalmente limpia a nivel comercial bajo licencia Apache-2.0. El modelo resuelve el problema de clasificar texto en categorías arbitrarias definidas en tiempo de inferencia, sin necesidad de reentrenamiento, lo que lo hace útil para clasificación de intenciones, enrutamiento de peticiones y etiquetado flexible en entornos multilingües.

Con 567.756.802 parámetros (aproximadamente 568M) y una ventana de contexto de 8.192 tokens, el modelo emplea la arquitectura XLMRobertaForSequenceClassification sobre los pesos de BAAI/bge-m3. Su relevancia actual radica en que encabeza la Multilingual Zero-Shot Classification Leaderboard de Horizon Labs con un 0,6045 de macro media en intenciones, superando a alternativas de tamaño similar, y lo hace sin emplear datos de entrenamiento de los splits oficiales de evaluación y con un proceso de descontaminación en cuatro niveles sobre 22.936 elementos de evaluación.

El modelo está pensado para escenarios de producción en los que la licencia importa: frente a otros clasificadores zero-shot que arrastran componentes no comerciales, classify-500m ofrece una cadena de licencias limpia (Apache-2.0 sobre pesos derivados de BAAI/bge-m3 con licencia MIT) y cobertura de más de 30 idiomas, incluyendo español, con especial énfasis en la discriminación fina entre intenciones y pares acción-objeto confundibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLMRobertaForSequenceClassification sobre BAAI/bge-m3 (transformer encoder) |
| Parametros totales | 567.756.802 (568M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Multilingüe: en, de, fr, es, pt, it, nl, pl, ru, uk, cs, tr, ar, fa, he, hi, bn, zh, ja, ko, vi, id, th, sw, el (más de 30) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo XLM-RoBERTa configurado como clasificador de secuencias (XLMRobertaForSequenceClassification), inicializado desde Horizon-Labs/multilingual-zeroshot-large, que a su vez deriva de BAAI/bge-m3. La formulación es la convencional de NLI: la etiqueta se predice mediante la convención `id2label = {0: "not_entailment", 1: "entailment"}`, de modo que el texto de entrada se contrasta con una hipótesis generada a partir de cada etiqueta candidata. El modelo acepta secuencias de hasta 8.192 tokens.

El entrenamiento parte del checkpoint upstream y se refina mediante cuatro mejoras metodológicas, entre las que la model card destaca la eliminación del espacio nulo en el softmax del clasificador (con `w_0 = -w_1` y `b_0 = -b_1`), que corrige la ausencia de gradiente en la dirección `w_1 + w_0` del softmax estándar de dos clases. Los datos de entrenamiento incluyen PolyAI/minds14, Horizon-Labs/multilingual-zeroshot-synthetic, alisawuffles/WANLI, nyu-mll/multi_nli y doce conjuntos Bitext de dominios verticales (banca minorista, atención al cliente, viajes, telco, medios, restaurantes, hostelería, ticketing de eventos, ecommerce, seguros, gestión de patrimonios e hipotecas). La optimización se orienta a la discriminación entre 32 y 36 acciones y modificadores hermanos confundibles, y la model card declara explícitamente que no se usaron splits de entrenamiento de los benchmarks oficiales, con descontaminación en cuatro niveles.

## Capacidades

- Clasificación zero-shot de texto: asigna texto a etiquetas arbitrarias definidas en inferencia sin reentrenamiento.
- Clasificación de intenciones (intent classification) multilingüe en más de 30 idiomas.
- Discriminación fina de pares acción-objeto y modificadores confundibles (32 a 36 vías).
- Clasificación multietiqueta opcional mediante el parámetro `multi_class` del pipeline.
- Inferencia de lenguaje natural (NLI) como tarea base, con etiquetas entailment/not_entailment.
- Clasificación de topics generales (noticias, categorías amplias), con rendimiento algo inferior al checkpoint upstream.
- Integración directa con el pipeline `zero-shot-classification` de transformers.
- Compatible con endpoints (tag endpoints_compatible).
- No dispone de tool calling, agentes, visión, audio ni modo de razonamiento extendido: es un clasificador, no un modelo generativo.

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: clasificar cada turno del usuario en etiquetas como "refund request", "shipping question" o "account problem" para dirigirlo al flujo adecuado, aprovechando la ventana de 8.192 tokens para incluir contexto de conversación.
- Atención al cliente automatizada multilingüe: el modelo clasifica peticiones en español, inglés, alemán, francés y más de 30 idiomas con las mismas etiquetas, lo que permite un único modelo para mercados internacionales.
- Clasificación de tickets de soporte en dominios verticales: los doce datasets Bitext de entrenamiento (banca, seguros, viajes, telco, hipotecas) respaldan el etiquetado de solicitudes en estos sectores sin datos propios etiquetados.
- Moderación y triaje de contenido: clasificar mensajes entrantes en categorías definidas por política (spam, queja, consulta legal) en tiempo de inferencia, ajustando las etiquetas sin reentrenar.
- Análisis de encuestas y feedback abierto: agrupar respuestas de texto libre en temas predefinidos por el analista, con la ventaja de que las etiquetas pueden cambiar entre iteraciones de análisis.
- Clasificación de comandos de voz o texto en asistentes de dispositivos: el ejemplo de la model card ("set alarm", "cancel alarm", "check weather", "play music") ilustra el uso para parsear comandos de usuario en múltiples idiomas.
- Etiquetado de datos para pipelines de anotación: usar el modelo como preetiquetador zero-shot antes de la revisión humana, reduciendo el coste de anotación en proyectos multilingües.
- Filtrado y organización de documentación interna: clasificar documentos o correos en categorías departamentales definidas ad hoc, sin corpus de entrenamiento específico.

## Benchmarks y rendimiento

Resultados según los scripts de evaluación sin modificar de Horizon Labs (`evaluate_zs.py`), con splits de test semilla 0:

| Modelo | Tamaño | Datos comerciales | intent macro | MASSIVE (16L) | MTOP (6L) | Banking77 | CLINC150 | SIB-200 (16L) | AG News | Yahoo | Emotion | SST-2 | XNLI (12L) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| classify-500m | 568M | sí (Apache-2.0) | 0,6045 | 0,568 | 0,479 | 0,652 | 0,719 | 0,817 | 0,792 | 0,649 | 0,525 | 0,882 | 0,842 |
| MoritzLaurer/bge-m3-zeroshot-v2.0 | 568M | no (parcialmente NC) | 0,6022 | 0,611 | 0,442 | 0,695 | 0,661 | 0,837 | 0,886 | 0,654 | 0,677 | 0,905 | 0,818 |
| Horizon-Labs/multilingual-zeroshot-large | 568M | sí (Apache-2.0) | 0,5654 | 0,535 | 0,424 | 0,623 | 0,680 | 0,834 | 0,814 | 0,658 | 0,511 | 0,880 | 0,800 |
| Horizon-Labs/multilingual-zeroshot-base | 308M | sí (Apache-2.0) | 0,5412 | 0,505 | 0,420 | 0,568 | 0,672 | 0,826 | 0,839 | 0,649 | 0,488 | 0,891 | 0,798 |
| MoritzLaurer/deberta-v3-base-zeroshot-v2.0 | 184M | no (parcialmente NC) | 0,5004 | 0,366 | 0,307 | 0,714 | 0,615 | 0,602 | 0,884 | 0,672 | 0,737 | 0,947 | 0,708 |
| Horizon-Labs/multilingual-zeroshot-small | 141M | sí (Apache-2.0) | 0,4768 | 0,418 | 0,350 | 0,543 | 0,596 | 0,797 | 0,832 | 0,626 | 0,413 | 0,841 | 0,758 |
| MoritzLaurer/bge-m3-zeroshot-v2.0-c | 568M | sí (MIT) | 0,4354 | 0,411 | 0,303 | 0,430 | 0,597 | 0,782 | 0,726 | 0,564 | 0,476 | 0,865 | 0,825 |

El modelo mejora a su checkpoint upstream en los cuatro benchmarks centrales de intenciones (MASSIVE +3,3 puntos, MTOP +5,5, Banking77 +2,9, CLINC150 +3,9; intent macro +3,91), así como en XNLI (+4,2), Emotion (+1,4) y SST-2 (+0,2). Como contrapartida declarada, cede algo de precisión en clasificación de topics generales de 4 a 10 clases frente al upstream (SIB-200 de 0,834 a 0,817, AG News de 0,814 a 0,792, Yahoo de 0,658 a 0,649).

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 568M parámetros ocupan unos 2,3 GB de pesos; en fp16 aproximadamente 1,1 GB; en int8 en torno a 0,6 GB. A ello hay que sumar memoria para activaciones y la ventana de hasta 8.192 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 con secuencias cortas; A100 o H100 para lotes grandes y secuencias largas de 8.192 tokens.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4090 y similares con 8 GB o más para trabajar con comodidad en fp16.
- Opciones de despliegue: pipeline `zero-shot-classification` de transformers, servidores de inferencia compatibles con transformers (por ejemplo TGI), y exportación a ONNX para entornos de producción; el tag endpoints_compatible indica compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | intent macro | Licencia / datos comerciales |
|---|---|---|---|---|
| classify-500m | 568M | 8.192 tokens | 0,6045 | Apache-2.0, cadena limpia |
| MoritzLaurer/bge-m3-zeroshot-v2.0 | 568M | no disponible | 0,6022 | parcialmente no comercial |
| Horizon-Labs/multilingual-zeroshot-large | 568M | no disponible | 0,5654 | Apache-2.0 |
| Horizon-Labs/multilingual-zeroshot-base | 308M | no disponible | 0,5412 | Apache-2.0 |
| MoritzLaurer/deberta-v3-base-zeroshot-v2.0 | 184M | no disponible | 0,5004 | parcialmente no comercial |

Frente a bge-m3-zeroshot-v2.0, classify-500m obtiene una macro media ligeramente superior (0,6045 frente a 0,6022) y una ventaja clara en CLINC150 (0,719 frente a 0,661) y XNLI (0,842 frente a 0,818), aunque cede en Banking77 (0,652 frente a 0,695), MASSIVE (0,568 frente a 0,611) y en las tareas de topic y emoción. Frente a deberta-v3-base-zeroshot-v2.0, el modelo de minimodels-ai es más del triple en parámetros y gana en intenciones multilingües, mientras que el deberta mantiene ventaja en clasificación de topics y análisis de sentimiento en inglés.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso; su única salida es una distribución sobre etiquetas candidatas.
- El rendimiento en clasificación de topics generales de 4 a 10 clases es inferior al de su checkpoint upstream (SIB-200, AG News y Yahoo), por lo que no es la mejor opción para categorización temática amplia.
- El rendimiento depende críticamente de la formulación de las etiquetas y de la plantilla de hipótesis; etiquetas ambiguas o solapadas degradan la precisión.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al derivar de bge-m3 y de datasets de intenciones comerciales, puede heredar los sesgos de esos corpus.
- Riesgo de alucinación: limitado al ámbito de la clasificación, pero puede asignar etiquetas con confianza alta a entradas fuera de distribución.
- Cobertura idiomática desigual: aunque declara más de 30 idiomas, los benchmarks de intenciones cubren 16 idiomas (MASSIVE) y 6 (MTOP); el rendimiento en idiomas no evaluados no está garantizado.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar la cadena de licencias de los datasets de entrenamiento en despliegues regulados.
- La model card advierte de que el modelo se entrenó sin usar splits de entrenamiento de los benchmarks oficiales y con descontaminación en cuatro niveles; aun así, la evaluación procede del propio autor del modelo y no de un tercero independiente.
- Fecha de creación del repositorio en 2026 y cero descargas en el momento de la consulta: ecosistema y soporte comunitario aún incipientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minimodels-ai/classify-500m
- Modelo base: https://huggingface.co/Horizon-Labs/multilingual-zeroshot-large
- Modelo del que deriva la cadena: https://huggingface.co/BAAI/bge-m3
- Script de evaluación: https://huggingface.co/Horizon-Labs/multilingual-zeroshot-base/tree/main/code/zeroshot
- Leaderboard de clasificación zero-shot multilingüe: https://huggingface.co/spaces/Horizon-Labs/multilingual-zeroshot-leaderboard
- Modelo comparable: https://huggingface.co/MoritzLaurer/bge-m3-zeroshot-v2.0
- Modelo comparable: https://huggingface.co/MoritzLaurer/deberta-v3-base-zeroshot-v2.0
- Dataset PolyAI/minds14: https://huggingface.co/datasets/PolyAI/minds14
- Dataset alisawuffles/WANLI: https://huggingface.co/datasets/alisawuffles/WANLI
- Dataset nyu-mll/multi_nli: https://huggingface.co/datasets/nyu-mll/multi_nli
