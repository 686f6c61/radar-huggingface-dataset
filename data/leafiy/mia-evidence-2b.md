# leafiy/mia-evidence-2b

## Resumen

Mia Evidence 2B es un modelo de 2.000 millones de parámetros derivado de Qwen/Qwen3.5-2B mediante un ajuste fino con LoRA, desarrollado por el autor leafiy dentro de la serie Mia de modelos de análisis de sentimiento en chino. Su tarea no es clasificar el sentimiento global de un texto, sino localizar en el texto original los fragmentos que sustentan una valoración, indicar la polaridad propia de cada fragmento y determinar su dirección de contribución al conjunto de la frase, además de clasificar el patrón expresivo (por ejemplo, negación, inversión o concesión) en una de doce categorías.

El modelo resuelve un problema concreto del análisis de opiniones: una palabra positiva dentro de una estructura negativa puede contribuir negativamente a la frase, y un texto con sentimiento global neutro puede contener simultáneamente fragmentos positivos y negativos. Mia Evidence devuelve hasta cinco fragmentos de evidencia en formato estructurado, con campos como `evidence[].word`, `evidence[].reason.polarity`, `evidence[].contribution` y `logic.pattern`.

Es relevante por su eficiencia y su enfoque de generación directa: frente a una aproximación inicial basada en selección entre candidatos (unos 12.500 tokens de entrada y 0,9 textos por segundo), la versión publicada genera la salida estructurada de forma directa y alcanza unos 15 textos por segundo en una RTX 4090. El modelo se publica con licencia Apache-2.0 y pesos en BF16 de aproximadamente 4,4 GB. La model card no indica la longitud de contexto del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only generativo (base Qwen/Qwen3.5-2B), clase `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 2B (modelo base Qwen3.5-2B); no disponible el recuento exacto tras el ajuste |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, ~4,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer generativo decoder-only, y se especializa mediante ajuste fino supervisado con adaptadores de bajo rango. Según la model card, se entrenó LoRA de rango 32 sobre 186 capas lineales del tronco de texto, con aproximadamente 33 millones de parámetros entrenables, tasa de aprendizaje 1e-4 y 3 épocas (714 pasos en total, unos 219 segundos en una RTX 4090). Tras el entrenamiento, el incremento LoRA se fusionó en los pesos publicados, por lo que la inferencia no requiere cargar adaptadores.

Los datos de entrenamiento proceden del conjunto de entrenamiento de clasificación de la serie Mia: 1.400 muestras negativas, 1.400 positivas y 1.200 neutras, anotadas por el sistema Luna; 3.800 se usaron para entrenamiento y 200 para desarrollo, con un conjunto de test de 400 textos extraído de forma independiente (826 fragmentos de referencia). La entrada combina el texto original y la actitud global prevista (positiva, negativa o neutra), formateada mediante la plantilla definida en `final/evidence-config.json`. La salida es un objeto estructurado con hasta cinco fragmentos, categoría de palabra, polaridad léxica, dirección de contribución y patrón lógico de la frase (incluyendo marcadores de negación y de giro). La model card no menciona RLHF ni DPO; el procedimiento descrito es un ajuste supervisado sobre anotaciones.

## Capacidades

- Extracción de fragmentos de evidencia: localiza hasta cinco segmentos literales del texto que sustentan la valoración global.
- Anotación de polaridad léxica frente a dirección de contribución: distingue la carga propia de una palabra (`reason.polarity`) de su efecto en el contexto (`contribution`), lo que permite tratar negaciones e inversiones.
- Clasificación de patrones expresivos en 12 categorías (`logic.pattern`), con marcadores de negación (`logic.negation`) y de giro (`logic.pivot`).
- Identificación de textos con evaluaciones mixtas (positivas y negativas coexistiendo en la misma frase).
- Generación estructurada directa en formato JSON a partir de la plantilla del modelo.
- Ajuste condicionado por la actitud global: admite como entrada la etiqueta positiva, negativa o neutra.
- Capacidad multilingüe: no disponible; la model card solo declara chino.
- Soporte de tool calling y de agentes: no disponible en la documentación.
- Modo de razonamiento: el ejemplo de la model card desactiva las etiquetas think en la plantilla de chat (`enable_thinking=False`), por lo que el uso previsto es sin razonamiento explícito.

## Casos de uso

- Análisis de opiniones a nivel de aspecto en reseñas de productos o servicios: el modelo devuelve fragmentos literales con su dirección de contribución, lo que permite atribuir cada queja o elogio a un aspecto concreto (por ejemplo, «管理太差了» como contribución negativa o «风景是真的好» como positiva).
- Monitorización de reputación en redes sociales: al procesar textos con sentimiento global neutro pero con mezcla de valoraciones, el modelo extrae los segmentos positivos y negativos por separado, facilitando informes de crisis sin revisar manualmente cada publicación.
- Revisión humana asistida: la model card muestra un caso cada 400 textos donde el modelo propone 21 textos para revisión con 16 aciertos y 5 falsos positivos, frente a 117 propuestas y 100 falsos positivos del modelo de 0,8B; reduce el volumen de revisión manual en 96 textos.
- Enriquecimiento de pipelines de analítica de encuestas abiertas: al acoplar la salida estructurada a un almacén de datos, se obtienen fragmentos citables y etiquetas de patrón lógico para trazar negaciones y giros en respuestas abiertas.
- Detección de negación e inversión en textos publicitarios o contractuales: `logic.negation` y `logic.pivot` permiten filtrar frases donde una palabra positiva aparece bajo negación y, por tanto, no debe contabilizarse como elogio.
- Procesamiento por lotes en GPU de gama media: con un rendimiento de unos 15 textos por segundo en RTX 4090 (batch 32) y de 7,54 textos por segundo en RTX 3080 (batch 32, BF16), es viable procesar conjuntos de decenas de miles de textos al día en una sola tarjeta.
- Generación de datos de entrenamiento para modelos de sentimiento: los fragmentos y etiquetas estructuradas sirven como pseudoetiquetas supervisadas en corpus chinos no anotados.

## Benchmarks y rendimiento

Evaluación sobre 400 textos chinos cortos anotados por Luna, con 826 fragmentos de referencia y hasta 5 fragmentos por texto. La coincidencia de fragmentos es exacta carácter a carácter y la F1 se calcula en micro-promedio sobre el total de aciertos, predicciones y referencias.

| Modelo y ajuste | Precisión | Recall | F1 de coincidencia exacta | F1 con dirección |
|---|---:|---:|---:|---:|
| Mia Evidence 2B | 59,18 % | 57,75 % | 58,46 % | 51,96 % |
| Chinese Decision Unified 0,8B, desplazamiento por defecto (0,75) | 41,67 % | 4,84 % | 8,68 % | 6,07 % |
| Chinese Decision Unified 0,8B, ajuste de desarrollo | 20,71 % | 29,54 % | 24,35 % | 14,17 % |
| Chinese Decision Unified 0,8B, ajuste de desarrollo + actitud global | 22,22 % | 22,03 % | 22,13 % | 16,66 % |

Sobre textos con evaluación mixta (30 casos de referencia con contribuciones positivas y negativas simultáneas):

| Modelo | Propuestos para revisión | Aciertos | Falsos positivos | Omitidos |
|---|---:|---:|---:|---:|
| Mia Evidence 2B | 21 | 16 | 5 | 14 |
| Chinese Decision Unified 0,8B, ajuste de desarrollo | 117 | 17 | 100 | 13 |

Rendimiento medido (precalentamiento incluido, contando tokenización, inferencia y análisis de la salida):

| Entorno | Modelo | Lote | Throughput |
|---|---|---:|---:|
| RTX 3080, BF16 | Mia Evidence 2B | 32 | 7,54 textos/s |
| RTX 3080, BF16 | Chinese Decision Unified 0,8B | Hasta 16 (6.144 tokens) | 62,33 textos/s |
| RTX 4090 | Mia Evidence 2B | 32 | ~15 textos/s |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria para inferencia: pesos en BF16 de ~4,4 GB; en la práctica se recomienda al menos 8 GB de VRAM para cargar el modelo en BF16 con margen para activaciones y lote.
- GPUs de referencia: la model card reporta inferencia correcta en RTX 3080 (BF16, lote 32) y en RTX 4090 (lote 32, ~15 textos/s). No se documentan despliegues en A100 ni H100.
- Cabe en GPU de consumo: sí, en modelos con 8 GB de VRAM o más (por ejemplo, RTX 3060 Ti/3070/3080/4080/4090). El entrenamiento LoRA descrito se realizó en una RTX 4090.
- Opciones de despliegue: la documentación oficial solo describe el uso con `transformers` (AutoTokenizer, `Qwen3_5ForConditionalGeneration`) y `torch`, con dependencias `torch>=2.14` y `transformers>=5.17`. No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI, ni cuantizaciones GGUF/AWQ/GPTQ.
- Latencia y throughput: 7,54 textos/s en RTX 3080 (BF16, lote 32) y ~15 textos/s en RTX 4090 (lote 32). La carga puede verificar la integridad con `sha256sum -c final.sha256`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 coincidencia exacta (400 textos) | F1 con dirección | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mia Evidence 2B | 2B | No disponible | 58,46 % | 51,96 % | Apache-2.0 | Hugging Face y ModelScope |
| Chinese Decision Unified 0,8B | 0,8B | No disponible | 24,35 % (mejor ajuste) | 16,66 % (con actitud) | No disponible | ModelScope |
| Mia Decider 2B (misma serie) | 2B | No disponible | No disponible (tarea de clasificación global, no de extracción) | No disponible | No disponible | GitHub de la serie Mia |

La comparación directa solo está disponible frente a Chinese Decision Unified 0,8B, modelo de un cuarto de tamaño que prioriza throughput (62,33 frente a 7,54 textos/s en RTX 3080) a costa de una precisión notablemente inferior.

## Limitaciones y advertencias

- Dominio y idioma: el modelo solo declara soporte de chino y está entrenado con textos cortos y anotaciones de un único sistema (Luna); no hay evidencia de generalización a otros géneros, dominios o idiomas.
- Sesgos: no se documentan análisis de sesgos en la model card. Los datos de entrenamiento son de tamaño reducido (3.800 muestras), lo que aumenta el riesgo de sobreajustar al estilo de anotación de Luna.
- Alucinación: al generar los fragmentos de forma directa, el modelo puede producir segmentos que no existan literalmente en el texto o alterar su redacción; conviene validar que cada `evidence[].word` sea una subcadena del texto original.
- Depende de la actitud global: la entrada requiere una etiqueta global (positiva, negativa o neutra) que debe provenir de otro modelo, como Mia Decider; errores en esa etiqueta pueden propagarse a la extracción.
- Límite de evidencia: se devuelven como máximo cinco fragmentos, por lo que textos con más de cinco segmentos relevantes quedan truncados (recall del 57,75 % en la evaluación reportada).
- Rendimiento en textos mixtos: en los 30 casos de referencia con contribuciones contrapuestas, omite 14; conviene usar la salida como propuesta de revisión, no como verificación definitiva.
- Licencia: Apache-2.0 permite uso comercial, pero no se documenta una cláusula sobre reclamaciones ni sobre la trazabilidad de los datos de anotación; el modelo base Qwen3.5-2B debe revisarse por separado antes de su uso en producción.
- Madurez y soporte: repositorio con 0 descargas y 0 «likes» en el momento de la consulta, publicación reciente (diciembre de 2026) y ausencia de resultados en plataformas de despliegue estándar (vLLM, llama.cpp, Ollama); la dependencia de `transformers>=5.17` y `torch>=2.14` puede limitar la integración en entornos estables.
- Riesgo de que la salida estructurada no siga el formato JSON esperado, ya que se trata de un modelo generativo sin gramática forzada documentada; se recomienda validación sintáctica.

## Enlaces

- Hugging Face: https://huggingface.co/leafiy/mia-evidence-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- ModelScope: https://modelscope.cn/models/leafiy2/mia-evidence-2b
- Repositorio GitHub (modelo): https://github.com/leafiy/mia/tree/main/models/mia-evidence-2b
- Repositorio GitHub (informes de evaluación): https://github.com/leafiy/mia/tree/main/reports/mia-evidence-2b
- Repositorio GitHub (raíz de la serie Mia): https://github.com/leafiy/mia
- Ejemplo de uso de Decider y Evidence: https://github.com/leafiy/mia#五整体判为中性怎样提取里面的正负评价
- Notas de entrenamiento de la serie: https://github.com/leafiy/mia/blob/main/docs/mia-series.md
- Evaluation JSON: https://github.com/leafiy/mia/blob/main/reports/mia-evidence-2b/eval.json
- Modelo de comparación: https://modelscope.cn/models/quincyqiang/chinese-decision-unified-0.8b
- Cabeza de spans del modelo de comparación: https://github.com/yanqiangmiffy/chinese-decision/tree/4708ede2c40e31fb8a851d58413c0e24e75f632
