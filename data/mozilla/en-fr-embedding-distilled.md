# Mozilla/en-fr-embedding-distilled

## Resumen

`Mozilla/en-fr-embedding-distilled` es un modelo de embeddings de frases (sentence embeddings) bilingüe inglés-francés desarrollado por Mozilla para su uso en el navegador Firefox y en aplicaciones on-device. Se construye a partir de `intfloat/multilingual-e5-small`, al que se le poda el vocabulario a un conjunto conjunto de 24.000 tokens EN+FR y se destila desde `Snowflake/snowflake-arctic-embed-m-v2.0`, un modelo profesor de 311 MB en q8. El resultado es un modelo de 30,7 millones de parámetros que produce vectores de 256 dimensiones en un espacio compartido entre ambos idiomas, de modo que una consulta en inglés puede recuperar texto en francés y viceversa.

La propuesta de valor es el tamaño: 31,6 MB como ONNX int8 (q8 dinámico per-channel), lo que lo hace apto para ejecutarse en el propio navegador mediante transformers.js u ONNX Runtime, sin depender de servidores. Frente a `multilingual-e5-small` (118,3 MB en q8), reduce el peso casi cuatro veces manteniendo o mejorando la calidad en tareas de recuperación EN/FR, aunque cede terreno en benchmarks multilingües amplios como MIRACL.

Es relevante ahora porque cubre el nicho de recuperación semántica local y privada en el navegador: memoria de usuario, historial, agrupación de pestañas y búsqueda bilingüe, casos en los que el coste de descarga y la latencia importan más que el rendimiento bruto en benchmarks académicos. La licencia MIT facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT (encoder), derivado de `intfloat/multilingual-e5-small` con vocabulario podado a 24k tokens EN+FR |
| Parámetros totales | 30.707.712 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base e5-small admite 512 tokens, pero no se confirma para esta variante) |
| Tipos de cuantización | int8 dinámico per-channel (q8 ONNX, 31,6 MB); fp32 ONNX (123 MB); safetensors fp32 para PyTorch |
| Idiomas soportados | inglés (en) y francés (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch/sentence-transformers), ONNX (fp32 y q8), compatible con transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo BERT con pooling medio y normalización L2, empaquetado con los módulos `1_Pooling`, `2_Dense` y `3_Normalize` de sentence-transformers. La dimensión de salida es 256, proyectada desde las 384 dimensiones del modelo base mediante una capa densa que, en los grafos ONNX, ya está aplicada por token, de forma que basta con mean pooling y normalización L2 estándar para obtener el embedding final.

El entrenamiento combina dos técnicas: poda de vocabulario y destilación. Se parte de `intfloat/multilingual-e5-small` y se reduce el vocabulario a un conjunto conjunto de 24.000 tokens para inglés y francés, lo que explica la caída de parámetros hasta 30,7 millones. Sobre esa base se aplica destilación de conocimiento desde `Snowflake/snowflake-arctic-embed-m-v2.0` como profesor, buscando reproducir su comportamiento en un espacio bilingüe compartido. El modelo usa prefijos asimétricos: las consultas llevan `query: ` y los documentos o memorias se embeben sin prefijo (no se usa `passage: `, a diferencia de e5). No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de embeddings de frases de 256 dimensiones para similitud semántica y recuperación.
- Espacio de embeddings compartido entre inglés y francés: recuperación cruzada EN→FR y FR→EN.
- Búsqueda semántica sobre documentos, memorias, historial de navegación y FAQ.
- Agrupación (clustering) de elementos por similitud coseno, por ejemplo pestañas o notas.
- Clasificación por sonda lineal (linear probe) de intenciones, evaluada en el conjunto MASSIVE.
- Recuperación de bitexto (alineación de frases paralelas FR→EN).
- Ejecución on-device en el navegador mediante transformers.js y ONNX Runtime.
- Compatible con Text Embeddings Inference (TEI) para despliegue en servidor.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un modelo de embeddings.

## Casos de uso

- Memoria de usuario en el navegador: Firefox puede embeber resúmenes de memorias del usuario y recuperar las relevantes para una consulta con `query: `, con 31,6 MB de descarga y ejecución local sin enviar datos a servidores. El modelo logra 0,946 nDCG@5 en el benchmark Memories en en-US y 0,957 en fr-FR.
- Búsqueda en el historial de navegación: indexar títulos y fragmentos de páginas visitadas y recuperar por similitud semántica en lugar de coincidencia exacta. En History (public) alcanza 0,966 en en-US y 0,941 en fr-FR.
- Agrupación automática de pestañas: calcular embeddings de títulos de pestañas y agrupar por clustering de enlace medio con umbral de distancia coseno; obtiene un ARI de 0,463 en en-US y 0,610 en fr-FR.
- Búsqueda bilingüe en documentación o bases de conocimiento: una consulta en inglés recupera pasajes en francés y viceversa, útil en productos con audiencias mixtas o equipos distribuidos (0,800 EN→FR y 0,808 FR→EN en el benchmark de pares).
- FAQ y atención al cliente: indexar preguntas frecuentes nativas por idioma y resolver consultas de usuarios; 0,886 nDCG@5 en WebFAQ en inglés y 0,815 en francés.
- Deduplicación y alineación de textos paralelos: detectar pares de frases equivalentes entre EN y FR en corpus bilingües (0,813 recall@1 en bitexto FR→EN).
- Clasificación ligera de intenciones en asistentes: usar los embeddings como entrada de un clasificador lineal para enrutar consultas en inglés o francés (0,829 en en y 0,824 en fr en MASSIVE).

## Benchmarks y rendimiento

Resultados en q8 ONNX con el pipeline de evaluación del autor, nDCG@5 salvo indicación. En negrita, el mejor entre los modelos distintos de la familia profesora (arctic), que se usa como referencia.

| Modelo | Tamaño q8 | Memory EN | Memory FR | EN→FR | FR→EN | WebFAQ en | WebFAQ fr | MIRACL en | MIRACL fr | MASSIVE en / fr | bitext FR→EN |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Este modelo | 31,6 MB | **0,832** | **0,784** | **0,800** | **0,808** | **0,886** | **0,815** | 0,396 | 0,386 | 0,829 / **0,824** | **0,813** |
| snowflake-arctic-embed-m-v2.0 (profesor) | 310,9 MB | 0,868 | 0,820 | 0,830 | 0,854 | 0,940 | 0,885 | 0,520 | 0,494 | 0,858 / 0,842 | 0,843 |
| multilingual-e5-small | 118,3 MB | 0,779 | 0,612 | 0,615 | 0,654 | 0,882 | 0,750 | **0,422** | **0,404** | 0,803 / 0,769 | 0,774 |
| granite-embedding-97m-multilingual-r2 | 98,2 MB | 0,778 | 0,725 | 0,716 | 0,760 | 0,862 | 0,790 | 0,354 | 0,340 | 0,785 / 0,730 | 0,670 |
| all-MiniLM-L6-v2 | 23,0 MB | 0,804 | 0,565 | 0,631 | 0,610 | 0,883 | 0,447 | 0,258 | 0,100 | **0,850** / 0,724 | 0,229 |

Benchmark de funcionalidades de Firefox (nDCG@5; ARI para agrupación de pestañas):

| Modelo | Locale | Memories | History (matched) | History (public) | Tab grouping ARI (umbral) |
|---|---|---|---|---|---|
| Este modelo | en-US | 0,946 | 0,757 | 0,966 | 0,463 (0,5) |
| snowflake-arctic-embed-m-v2.0 | en-US | 0,978 | 0,881 | 0,980 | 0,695 (0,4) |
| multilingual-e5-small | en-US | **0,985** | **0,854** | 0,944 | 0,634 (0,17) |
| granite-embedding-97m-multilingual-r2 | en-US | 0,937 | 0,812 | **0,980** | 0,628 (0,26) |
| all-MiniLM-L6-v2 | en-US | 0,958 | 0,824 | 0,910 | **0,635** (0,775) |
| Este modelo | fr-FR | **0,957** | 0,723 | **0,941** | 0,610 (0,65) |
| snowflake-arctic-embed-m-v2.0 | fr-FR | 0,965 | 0,888 | 0,980 | 0,724 (0,5) |
| multilingual-e5-small | fr-FR | 0,935 | **0,827** | 0,924 | 0,572 (0,18) |
| granite-embedding-97m-multilingual-r2 | fr-FR | 0,921 | 0,817 | 0,916 | **0,611** (0,25) |

Referencias solo de investigación (licencias no comerciales o no declaradas): SciFact, este modelo 0,540 frente a 0,765 de e5-small y 0,767 de arctic; SyntecRetrieval, este modelo 0,798 frente a 0,713 de e5-small y 0,905 de arctic. Ambas son muestras de 100 consultas. El autor indica que q8 per-channel iguala a fp32 (coseno ≥ 0,999 en textos de prueba).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en fp32 (30,7 M de parámetros), en torno a 35-40 MB en q8 ONNX contando activaciones; el fichero q8 pesa 31,6 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Para lotes grandes en servidor, cualquier GPU moderna (T4, L4, A10, RTX 4090, A100, H100) acelera el proceso, pero el modelo está pensado para CPU y navegador.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles y en el propio navegador mediante WebGPU/WASM.
- Opciones de despliegue: transformers.js y ONNX Runtime (navegador y Node), sentence-transformers (PyTorch), Text Embeddings Inference (TEI) para servidor, y ONNX Runtime nativo.
- Latencia y throughput: no se publican cifras concretas en la información disponible; el tamaño reducido y la cuantización int8 sugieren latencias de milisegundos por embedding en CPU, pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño q8 | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|---|
| Este modelo | 30,7 M | 31,6 MB | EN, FR | no disponible | MIT | Destilado, 256 dimensiones, espacio bilingüe |
| multilingual-e5-small | no disponible | 118,3 MB | Multilingüe | no disponible | MIT | Mejor en MIRACL, peor en recuperación FR y en pares cruzados |
| granite-embedding-97m-multilingual-r2 | no disponible | 98,2 MB | Multilingüe | no disponible | no disponible | Buen equilibrio, por debajo en bitexto FR→EN |
| all-MiniLM-L6-v2 | no disponible | 23,0 MB | Inglés | no disponible | Apache 2.0 (habitual) | Muy pequeño, pero sin capacidad bilingüe real (bitexto 0,229) |

Frente a `multilingual-e5-small`, este modelo mejora claramente en memoria FR (0,784 frente a 0,612), pares EN→FR/FR→EN (0,800/0,808 frente a 0,615/0,654) y bitexto (0,813 frente a 0,774), con casi un cuarto del tamaño, aunque pierde en MIRACL (0,396/0,386 frente a 0,422/0,404). Frente a `all-MiniLM-L6-v2`, es algo mayor pero ofrece un espacio bilingüe real y mucho mejor rendimiento en francés y en recuperación cruzada.

## Limitaciones y advertencias

- Solo cubre inglés y francés; no es un modelo multilingüe general y su vocabulario podado a 24k tokens puede degradar el rendimiento con texto que contenga muchos términos fuera de esos dos idiomas.
- Rendimiento inferior al profesor arctic en todas las métricas y a e5-small en MIRACL; no es la mejor opción si la prioridad es recuperación multilingüe amplia o benchmarks académicos.
- Los conjuntos de evaluación de funcionalidades de Firefox son pequeños (12-44 casos), por lo que diferencias inferiores a 0,05 son ruido según el propio autor.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos en recuperación: la similitud coseno puede devolver documentos semánticamente próximos pero irrelevantes, especialmente con consultas ambiguas.
- El uso de prefijos es asimétrico y obligatorio: las consultas deben llevar `query: ` y los documentos no deben llevar `passage: `; ignorarlo degrada la calidad.
- Licencia MIT, sin restricciones conocidas para uso comercial; conviene verificar los términos de los datasets de evaluación si se redistribuyen (WebFAQ CC BY 4.0, MIRACL CC BY-SA 4.0, MASSIVE CC BY 4.0).
- No se documentan sesgos específicos ni composición del dataset de entrenamiento, lo que limita la auditoría de sesgos lingüísticos o culturales.
- La longitud máxima de contexto no se confirma en la información disponible; para pasajes largos conviene trocear.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mozilla/en-fr-embedding-distilled
- Modelo hermano EN-DE: https://huggingface.co/Mozilla/en-de-embedding-distilled
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo profesor: https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v2.0
- Dataset de evaluación de funcionalidades: https://huggingface.co/datasets/Mozilla/multilingual-embedding-evals
- Dataset WebFAQ: https://huggingface.co/datasets/mteb/WebFAQRetrieval
- Mozilla: https://www.mozilla.org/
