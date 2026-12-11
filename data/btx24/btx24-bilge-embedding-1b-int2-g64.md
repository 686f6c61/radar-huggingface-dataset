# BTX24/BTX24-Bilge-Embedding-1B-INT2-G64

## Resumen

BTX24-Bilge-Embedding-1B-INT2-G64 es una cuantización experimental a 2 bits del modelo de embeddings turco Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM. Lo publica el usuario BTX24 como parte de una serie de compresiones (INT8, INT4-G64 e INT2-G64) destinadas a estudiar el impacto de la cuantización agresiva sobre la calidad del retrieval semántico en turco. El modelo base es un transformer tipo Llama adaptado a generación de embeddings de 2.048 dimensiones, L2-normalizados.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de estudio reproducible sobre hasta qué punto se puede comprimir un modelo de embeddings sin destruir su utilidad. Por otro, y esto es lo más importante, el propio autor advierte que la versión INT2-G64 falla: en su prueba de retrieval solo acertó 2 de 4 consultas, frente al 4/4 de las versiones BF16, INT8 e INT4-G64. La similitud coseno media con los vectores originales cae a 0,307 en consultas y 0,436 en documentos, lo que indica una degradación severa del espacio de representación.

El resultado es un artefacto de investigación, no un modelo para producción. Su interés reside en que cuantifica con datos concretos el umbral práctico de compresión para este tipo de modelos: INT4-G64 conserva la calidad con un 73 % del tamaño original, mientras que INT2-G64 la pierde con un 14 % del tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (encoder de embeddings), derivada de BILGEM-AI/Bilge-embedding-1B |
| Parámetros totales | 1.267.990.528 pesos cuantizados (aprox. 1,27 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT2 con grupos de 64 pesos (G64), escala FP16 compartida por grupo; descompresión a coma flotante en tiempo de inferencia |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (licencia "other", con condiciones de marca adicionales) |
| Formato de pesos | safetensors con código personalizado (`custom_code`, módulo `bilge_int2_g64`) |
| Dimensión de embedding | 2.048, L2-normalizado |
| Tamaño del archivo de pesos | 340,26 MiB |
| Tamaño del repositorio | 0,4 GB |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo es una cuantización directa BF16 → INT2 del Bilge-embedding-1B original, sin reentrenamiento ni ajuste fino posterior. La arquitectura subyacente es un transformer tipo Llama configurado como encoder de embeddings que produce vectores de 2.048 dimensiones. El proceso de cuantización almacena cada peso en 2 bits (cuatro pesos por byte) y comparte una única escala FP16 entre cada bloque de 64 pesos consecutivos de la misma fila de matriz. Así, un grupo completo ocupa 16 bytes de códigos más 2 bytes de escala, 18 bytes en total; una fila de 2.048 pesos contiene 32 grupos y 32 escalas.

Cada grupo se representa mediante cuatro niveles simétricos: −3, −1, +1 y +3 veces la escala del grupo, calculada con cuatro pasos de actualización. Los pesos de las capas lineales se descomprimen a coma flotante bajo demanda durante la inferencia, lo que añade coste computacional en cada forward pass. No se documenta en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de embeddings de texto para retrieval semántico y búsqueda por similitud coseno.
- Soporte de instrucciones de tarea mediante los prefijos `query` y `document` en la codificación, que diferencian el rol del texto en el pipeline de búsqueda.
- Codificación monolingüe en turco; no se declaran capacidades multilingües.
- No es un modelo generativo: no produce texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta flujos de agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- El paquete incluye un módulo de código personalizado (`bilge_int2_g64.TextEncoder`) necesario para cargar y ejecutar el modelo.

## Casos de uso

- Estudio del impacto de la cuantización extrema: el modelo sirve como referencia experimental para medir cómo se degrada un espacio de embeddings al pasar de BF16 a INT2, con matrices de similitud y rankings publicados en `retrieval_results.json`.
- Reproducción de experimentos de compresión: el autor documenta el procedimiento completo (versión de transformers, script de ejemplo) para que otros investigadores repliquen la prueba con sus propios corpus.
- Comparación de esquemas de cuantización: junto con las variantes INT8 e INT4-G64 del mismo repositorio, permite trazar una curva de calidad frente a tamaño de archivo en un modelo de embeddings real.
- Docencia sobre cuantización de modelos: el caso ilustra de forma concreta por qué 2 bits por peso resultan insuficientes para preservar la geometría del espacio latente, con cifras de coseno medio (0,307 en consultas).
- Pruebas de robustez de pipelines de búsqueda: útil para verificar cómo se comporta un sistema de retrieval cuando el encoder devuelve representaciones degradadas, por ejemplo para diseñar mecanismos de detección de fallos.
- Validación de infraestructura de inferencia con código personalizado: sirve para probar el despliegue de modelos con `custom_code` y descompresión bajo demanda en entornos controlados.
- No se recomienda su uso en producción para búsqueda semántica en turco, según la propia model card.

## Benchmarks y rendimiento

El autor publica una prueba de retrieval con 4 consultas y 5 documentos, usando instrucciones `query` y `document` y ordenación por similitud coseno. Los resultados comparan las cuatro versiones del modelo:

| Versión | Archivo de pesos | Documento esperado en primera posición | Mismo primer resultado que BF16 | Coseno medio de consultas | Coseno medio de documentos |
|---|---:|---:|---:|---:|---:|
| BF16 (original) | 2.418,6 MiB | 4/4 | Referencia | Referencia | Referencia |
| INT8 | 1.211,4 MiB | 4/4 | 4/4 | 0,999782 | 0,999809 |
| INT4-G64 | 642,6 MiB | 4/4 | 4/4 | 0,976686 | 0,979425 |
| INT2-G64 | 340,26 MiB | 2/4 | 2/4 | 0,307231 | 0,435654 |

Detalle de los fallos de INT2-G64 por consulta:

| Consulta | Primer resultado de INT2 | Puntuación | Posición del documento esperado | Puntuación del esperado |
|---|---|---:|---:|---:|
| «Kargom hâlâ gelmedi, nerede?» | Kargo takibi | 0,8033 | 1 | 0,8033 |
| «Hesabıma giremiyorum, şifremi nasıl yenilerim?» | Kargo takibi | 0,8119 | 3 | 0,7188 |
| «Toplantı yarına mı alındı?» | Toplantı erteleme | 0,7962 | 1 | 0,7962 |
| «Satın aldığım ürünü geri göndermek istiyorum.» | Kargo takibi | 0,8131 | 2 | 0,7576 |

El documento de seguimiento de envíos aparece en primera posición en tres de las cuatro consultas, incluidas dos que no tienen relación con logística. La coseno media de los 16 pares consulta-documento no esperados sube de 0,207 en BF16 a 0,709 en INT2, lo que indica que el modelo comprimido comprime el espacio de representación y pierde capacidad discriminativa. No se midieron en este experimento la tasa de acierto sobre una colección turca más amplia, la velocidad de inferencia ni el pico de memoria.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 340,26 MiB; con descompresión bajo demanda y overhead de runtime, cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior resulta adecuada.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: el modelo requiere el módulo de código personalizado `bilge_int2_g64` y `transformers==4.57.1`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos en el experimento publicado. La descompresión a coma flotante en cada forward pass introduce un coste adicional no cuantificado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño de pesos | Retrieval (4 consultas) | Licencia |
|---|---|---:|---:|---:|---|
| BTX24-Bilge-Embedding-1B-INT2-G64 | ~1,27 B | no disponible | 340,26 MiB | 2/4 | bilge-community-1.0 |
| BTX24-Bilge-Embedding-1B-INT4-G64 | ~1,27 B | no disponible | 642,6 MiB | 4/4 | bilge-community-1.0 |
| BTX24-Bilge-Embedding-1B-INT8 | ~1,27 B | no disponible | 1.211,4 MiB | 4/4 | bilge-community-1.0 |
| BILGEM-AI/Bilge-embedding-1B (BF16) | ~1,27 B | no disponible | 2.418,6 MiB | 4/4 | bilge-community-1.0 |

No se dispone de comparación con modelos de embeddings turcos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Degradación severa de la calidad: solo acierta 2 de 4 consultas en la prueba del autor y devuelve el documento de logística como primer resultado en consultas de contraseña y devoluciones.
- Colapso del espacio de representación: la coseno media entre pares no relacionados sube de 0,207 a 0,709, lo que reduce la capacidad de discriminar documentos relevantes.
- El autor desaconseja explícitamente su uso en producción para búsqueda semántica en turco.
- Muestra de evaluación muy pequeña (4 consultas, 5 documentos); las cifras no son extrapolables a un corpus real.
- No se han medido latencia, throughput ni pico de memoria, por lo que se desconoce el coste real de la descompresión bajo demanda.
- Modelo monolingüe en turco; no apto para otros idiomas.
- Licencia `bilge-community-1.0` con condiciones de marca adicionales en `TRADEMARK.md`; es necesario revisar `LICENSE` y `NOTICE` antes de cualquier uso, incluido el comercial.
- Requiere código personalizado y una versión concreta de transformers, lo que complica la integración en stacks estándar.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos en retrieval por la compresión del espacio latente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT2-G64
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Variante INT8 de BTX24: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT8
- Variante INT4-G64 de BTX24: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT4-G64
- Licencia Bilge: https://bilge.gov.tr/license/
- Resultados de retrieval del experimento: `retrieval_results.json` (incluido en el repositorio)
- Licencia del modelo: `LICENSE` (incluido en el repositorio)
- Avisos legales: `NOTICE` (incluido en el repositorio)
- Condiciones de marca: `TRADEMARK.md` (incluido en el repositorio)
