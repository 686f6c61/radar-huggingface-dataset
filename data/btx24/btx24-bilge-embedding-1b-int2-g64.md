# BTX24/BTX24-Bilge-Embedding-1B-INT2-G64

## Resumen

BTX24-Bilge-Embedding-1B-INT2-G64 es una versión experimental cuantizada a 2 bits por peso (con grupos de 64 y escala FP16 compartida) del modelo de embeddings turco Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM y convertido por el usuario BTX24. Se trata de un modelo de extracción de características (feature-extraction) orientado a búsqueda semántica en turco, que produce vectores de 2.048 dimensiones normalizados en L2. El archivo de pesos ocupa 340,26 MiB frente a los 2.418,6 MiB del BF16 original, una reducción de aproximadamente 7 veces.

La relevancia de esta ficha es fundamentalmente metodológica: el propio autor la publica como experimento para estudiar el impacto de la compresión agresiva a INT2. En la evaluación que acompaña a la model card, INT2-G64 solo recupera el documento esperado en primera posición en 2 de 4 consultas, mientras que BF16, INT8 e INT4-G64 aciertan 4 de 4. En el conjunto TQuAD (892 consultas, 275 documentos), el nDCG@10 cae 21,5891 puntos respecto al BF16. El autor desaconseja explícitamente su uso en producción para búsqueda semántica en turco.

Se trata, por tanto, de un artefacto de investigación reproducible (incluye `retrieval_results.json` y código de ejemplo) más que de un modelo listo para desplegar. Su interés radica en documentar con datos concretos dónde falla la cuantización a 2 bits en tareas de recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (familia `llama`, con `custom_code` para la capa de cuantización) |
| Parametros totales | 1.267.990.528 (aproximadamente 1,27 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la evaluación se realizó con límite de 512 tokens) |
| Tipos de cuantizacion | INT2 con grupos de 64 (G64), escala FP16 por grupo; el autor publica también INT8 e INT4-G64 |
| Idiomas soportados | turco (`tr`) |
| Licencia | `bilge-community-1.0` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (340,26 MiB; repositorio de 0,4 GB) |
| Dimension de embeddings | 2.048, normalizados L2 |
| Modelo base | BILGEM-AI/Bilge-embedding-1B |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo base es Bilge-embedding-1B, un encoder de la familia Llama especializado en representaciones vectoriales para turco. Esta versión no ha sido reentrenada: es una conversión directa BF16 → INT2-G64 de los pesos del modelo original. Cada peso se almacena en un código de 2 bits, de modo que un byte contiene cuatro pesos. La cuantización agrupa 64 pesos consecutivos de la misma fila de matriz bajo una única escala FP16, de forma que un grupo completo ocupa 16 bytes de códigos más 2 bytes de escala (18 bytes). En una fila de 2.048 pesos hay 32 grupos y 32 escalas.

Los 1.267.990.528 pesos se representan como múltiplos de la escala del grupo por los factores −3, −1, +1 o +3, y la escala se determina para cada grupo mediante cuatro pasos de actualización. Durante la inferencia, los pesos de las capas lineales se descomprimen a punto flotante cuando es necesario. El autor indica que la revisión de referencia del modelo base es `fe3d333f21dca7dc28d62bffc9d9a8660f2efd16`. No se dispone de información sobre los datos de entrenamiento del modelo original (número de tokens, composición, uso de RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de embeddings de texto en turco para tareas de recuperación y similitud semántica.
- Producción de vectores de 2.048 dimensiones normalizados en L2, aptos para búsqueda por similitud coseno.
- Encodificación diferenciada por rol: admite las tareas `query` y `document`, lo que permite usar instrucciones distintas para consultas y pasajes.
- Ejecución local con requisitos de memoria muy reducidos gracias a la cuantización a 2 bits (340,26 MiB en disco).
- Reproducibilidad del experimento: el repositorio incluye el script de inferencia (`bilge_int2_g64.TextEncoder`) y los resultados de recuperación en JSON.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- Capacidad multilingüe: no disponible; la model card solo declara turco.

## Casos de uso

- Reproducción de experimentos de cuantización: el caso de uso principal y explícitamente declarado por el autor. Permite comparar BF16, INT8, INT4-G64 e INT2-G64 sobre el mismo conjunto de 4 consultas y 5 documentos incluido en `retrieval_results.json`, y medir la degradación de la similitud coseno entre vectores.
- Estudio de la degradación de embeddings por compresión: el modelo sirve para analizar cómo la cuantización a 2 bits colapsa la separabilidad de los vectores (la similitud media entre pares no relevantes sube de 0,207 en BF16 a 0,709 en INT2), lo que puede orientar el diseño de esquemas de cuantización futuros.
- Investigación sobre cuantización por grupos: permite evaluar empíricamente el efecto del tamaño de grupo (G64 frente a G32, donde G32 recupera 463 de 892 consultas frente a 407 de G64) en la calidad de la recuperación.
- Referencia negativa en pipelines de evaluación: puede usarse como caso extremo de compresión en benchmarks internos de búsqueda semántica en turco, para fijar el límite inferior de calidad aceptable.
- Pruebas de infraestructura de inferencia con modelos cuantizados: su tamaño de 340 MiB permite validar cargadores de safetensors con código personalizado y operadores de descompresión en entornos con memoria muy limitada.
- Docencia y formación: sirve como ejemplo práctico y reproducible de los compromisos entre tamaño en disco, memoria y precisión en modelos de embeddings.

## Benchmarks y rendimiento

El autor publica dos evaluaciones. La primera es un experimento reducido con 4 consultas y 5 documentos, con similitud coseno como métrica:

| Version | Peso en disco (MiB) | Documento esperado en 1.ª posicion | Mismo primer resultado que BF16 | Cosino medio de consultas | Cosino medio de documentos |
|---|---:|---:|---:|---:|---:|
| BF16 (fuente) | 2.418,6 | 4/4 | Referencia | Referencia | Referencia |
| INT8 | 1.211,4 | 4/4 | 4/4 | 0,999782 | 0,999809 |
| INT4-G64 | 642,6 | 4/4 | 4/4 | 0,976686 | 0,979425 |
| INT2-G64 | 340,26 | 2/4 | 2/4 | 0,307231 | 0,435654 |

La segunda es la evaluación sobre TQuAD (892 consultas, 275 documentos, 512 tokens, Tesla T4), ordenada por nDCG@10:

| Modelo | Peso (MiB) | nDCG@10 | Diferencia vs BF16 | Recall@10 | MRR@10 | Hit@1 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 (fuente) | 2.418,64 | 86,4782 | 0,0000 | 97,7578 | 82,8293 | 74,8879 |
| INT8 | 1.211,39 | 86,3481 | −0,1301 | 97,7578 | 82,6620 | 74,6637 |
| INT3-G32 | 529,20 | 86,3459 | no disponible | no disponible | no disponible | no disponible |

La información proporcionada se interrumpe en la fila de INT3-G32; no se incluyen las filas de INT4-G64, INT2-G32 e INT2-G64 en esa tabla. Sí se indica en el texto que INT2-G64 recupera el documento relevante en primera posición en 407 de 892 consultas (frente a 463 de INT2-G32) y que su nDCG@10 queda 21,5891 puntos por debajo del BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos en INT2 (340,26 MiB) más las activaciones y la descompresión a punto flotante de las capas lineales; no se publica una cifra exacta de pico de memoria.
- GPU recomendadas: no disponible. La evaluación se ejecutó en una Tesla T4, lo que indica que el modelo cabe holgadamente en GPUs de gama media y baja.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM libre, incluidas RTX 3060, RTX 4060 o incluso iGPU con memoria compartida.
- Opciones de despliegue: el autor proporciona un cargador propio (`bilge_int2_g64.TextEncoder`) sobre `torch`, `transformers==4.57.1`, `accelerate` y `safetensors`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la cuantización personalizada hace improbable el soporte directo en esos motores sin adaptación.
- Latencia y throughput: no disponible. El autor indica explícitamente que la velocidad de inferencia y el pico de memoria no se midieron en el experimento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 (TQuAD) | Peso en disco | Licencia |
|---|---|---|---|---|---|
| BTX24-Bilge-Embedding-1B-INT2-G64 | 1.267.990.528 | no disponible | 407/892 en top-1; −21,5891 vs BF16 | 340,26 MiB | bilge-community-1.0 |
| BTX24-Bilge-Embedding-1B-INT4-G64 | 1.267.990.528 | no disponible | 4/4 en el experimento reducido | 642,6 MiB | bilge-community-1.0 |
| BTX24-Bilge-Embedding-1B-INT8 | 1.267.990.528 | no disponible | 86,3481 | 1.211,39 MiB | bilge-community-1.0 |
| BILGEM-AI/Bilge-embedding-1B (BF16) | 1.267.990.528 | no disponible | 86,4782 | 2.418,64 MiB | bilge-community-1.0 |

No se dispone de datos de otros modelos de embeddings turcos comparables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento degradado de forma severa: el autor recomienda explícitamente no usar esta versión en producción para búsqueda semántica en turco.
- Colapso de la separabilidad: la similitud coseno media entre pares no relevantes pasa de 0,207 en BF16 a 0,709 en INT2, de modo que las puntuaciones altas dejan de discriminar el documento correcto.
- Sesgo hacia un documento dominante: el documento de seguimiento de envíos aparece en primera posición en 3 de las 4 consultas del experimento, incluidas consultas sobre renovación de contraseña y devolución de productos.
- Evaluación muy limitada: el experimento principal se basa en 4 consultas y 5 documentos; los resultados sobre TQuAD se midieron con un límite de 512 tokens en Tesla T4 y no se han replicado en otras condiciones.
- No se han medido velocidad de inferencia ni pico de memoria, por lo que no hay garantías de rendimiento en producción.
- Idioma: solo turco; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Licencia `bilge-community-1.0`: es una licencia comunitaria con condiciones adicionales (el repositorio incluye `LICENSE`, `NOTICE` y `TRADEMARK.md`); deben revisarse antes de cualquier uso comercial o de redistribución.
- Requiere código personalizado (`custom_code`) y una versión concreta de `transformers` (4.57.1), lo que puede complicar la integración en entornos estándar.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí riesgo de recuperación incorrecta silenciosa: el modelo devuelve puntuaciones altas incluso para documentos irrelevantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT2-G64
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Versión INT8 de BTX24: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT8
- Versión INT4-G64 de BTX24: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT4-G64
- Licencia Bilge: https://bilge.gov.tr/license/
- Resultados de recuperación (en el repositorio): `retrieval_results.json`
- Licencia del repositorio: `LICENSE`
- Avisos: `NOTICE`
- Condiciones de marca: `TRADEMARK.md`
