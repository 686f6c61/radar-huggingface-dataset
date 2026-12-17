# kimrinking/clef-2-nvfp4-local-hessian

## Resumen

Clef-2 NVFP4 Local Hessian es una cuantización independiente de Cloudflare/Clef-2, un modelo de decisión estructurada sobre texto e imágenes que devuelve elecciones y puntuaciones a través del endpoint `/v1/systemone`. Lo publica el usuario kimrinking y no guarda relación con Cloudflare. El modelo base está pensado para tareas de reranking y selección entre candidatos, no para generación de texto libre.

La cuantización emplea la receta `NVFP4_W4A4_WEIGHT_LOCAL_HESSIAN_CFG` de NVIDIA ModelOpt 0.48.0, que usa estadísticas de activación para ponderar los errores que afectan a las entradas observadas. Las 40 capas de expertos usan W4A4 en el runtime suministrado, mientras que 110 proyecciones de atención conservan pesos FP8, y la tabla de embeddings FP8 (PLE) se lee desde disco (19,07 GiB). El repositorio ocupa 48,4 GB.

Su relevancia es acotada pero técnica: demuestra que la calibración local por Hessiano iguala en precisión a la exportación MSE (misma puntuación media de 0,6454) con mayor acuerdo con BF16 (237/260 frente a 228/260) y latencia inferior (1,249 s frente a 1,849 s de BF16), todo ello en un único DGX Spark GB10.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (40 capas de expertos, 144 expertos sin datos de calibración) y cabeza de decisión conjunta; detalles completos del modelo base no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (se probó con una entrada de 3.474 tokens) |
| Tipos de cuantización | NVFP4 W4A4 en capas de expertos, FP8 en 110 proyecciones de atención, tabla de embeddings FP8 (PLE) en disco, proyecciones BF16 fusionadas para entradas cortas |
| Idiomas soportados | no disponible (la calibración incluyó 128 ejemplos en coreano; pruebas con coreano e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código personalizado y adaptador de runtime) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/Clef-2 es una arquitectura de mezcla de expertos orientada a decisiones estructuradas sobre texto e imágenes, con una cabeza de decisión conjunta que devuelve opciones y puntuaciones mediante el endpoint `/v1/systemone`. Esta exportación cuantizada se generó con NVIDIA ModelOpt 0.48.0 sobre la revisión `0fe0dd34811ce7402715d7f37ea48ae3147394df`, aplicando la receta `NVFP4_W4A4_WEIGHT_LOCAL_HESSIAN_CFG`. La innovación técnica principal es la calibración Local Hessian: se usan estadísticas de activación para dar más peso a los errores que afectan a las entradas observadas, en lugar de una métrica MSE uniforme.

La calibración se realizó con 512 ejemplos de reranking derivados de los splits de entrenamiento de KorQuAD 1.0 y SQuAD 1.1 (128 en coreano), con una longitud total de entrada de 3.452.804 tokens. Los 144 expertos que no recibieron entradas de calibración coincidieron con la exportación MSE. No se dispone de información sobre el número total de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Decisión estructurada sobre texto: devuelve elecciones y puntuaciones para preguntas de tipo `noul` (sí/no) y otras, a través de `/v1/systemone`.
- Reranking de candidatos: en la evaluación se clasificaron 24 candidatos por consulta.
- Procesamiento de imágenes: se probó con dos imágenes PNG en las comprobaciones de reproducibilidad.
- Soporte multilingüe limitado: pruebas con coreano (incluidas revisiones) e inglés.
- Contexto largo: se validó una entrada de 3.474 tokens.
- No se documentan capacidades de generación de texto libre, tool calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Reranking en motores de búsqueda: el modelo puntúa y ordena 24 candidatos por consulta con una latencia mediana de 1,249 s en DGX Spark, lo que lo hace adecuado para segundas fases de recuperación donde la precisión del top-1 importa más que el throughput.
- Sistemas de preguntas y respuestas extractivas: dado un contexto y una pregunta sí/no, devuelve una decisión estructurada; se validó con ejemplos de KorQuAD y SQuAD.
- Filtrado de documentos en pipelines de RAG: puede decidir si un fragmento responde a una consulta antes de pasarlo a un modelo generativo, reduciendo coste y alucinaciones aguas abajo.
- Clasificación de contenido con imágenes: al aceptar PNG junto con texto, sirve para decidir si una imagen cumple un criterio descrito en lenguaje natural.
- Evaluación de revisiones en coreano: las pruebas de reproducibilidad cubrieron revisiones en coreano con respuestas consistentes en cinco ejecuciones, útil para moderación o control de calidad.
- Despliegue en hardware compacto: al caber en una única GPU DGX Spark GB10 con 48,4 GB de descarga, es una opción para inferencia local de decisión en entornos con restricciones de espacio.

## Benchmarks y rendimiento

Evaluación privada sobre 260 consultas de recuperación retenidas, cinco ejecuciones por consulta, 24 candidatos por petición y un juez de IA puntuando el documento top de 0 a 2. No es reproducible con los archivos públicos.

| Variante | Puntuación media | Coincidencia top con BF16 | Misma elección en 5 ejecuciones | Latencia mediana |
|---|---:|---:|---:|---:|
| BF16 | 0,6608 | Referencia | 199/260 | 1,849 s |
| MSE | 0,6454 | 228/260 | 170/260 | 1,260 s |
| Local Hessian | 0,6454 | 237/260 | 179/260 | 1,249 s |

La diferencia de relevancia media entre las variantes cuantizadas fue 0,0000 con intervalo del 95 % de −0,0131 a +0,0131. La exportación Local Hessian superó 16 comprobaciones en ocho peticiones sintéticas (revisiones en coreano, contexto largo, inglés y dos PNG); tres casos en coreano se probaron cinco veces cada uno con respuestas consistentes y puntuaciones con variación leve.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 48,4 GB y la tabla de embeddings FP8 en disco son 19,07 GiB, por lo que se necesita espacio en NVMe local además de la memoria de GPU.
- GPU probada: NVIDIA DGX Spark GB10 con una sola GPU.
- Otras GPU, otras versiones de SGLang y la carga genérica con Transformers no están verificadas.
- Despliegue: runtime SGLang incluido con un adaptador que modifica la imagen fijada dentro de un contenedor temporal y requiere una ruta NVMe local. El ejemplo se enlaza a localhost en el puerto 18957.
- Latencia: 1,249 s mediana por petición de 24 candidatos en el benchmark privado.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2 NVFP4 Local Hessian | no disponible | no disponible | 0,6454 medio; 237/260 top igual a BF16 | Apache 2.0 | Hugging Face (0 descargas) |
| Clef-2 NVFP4 MSE | no disponible | no disponible | 0,6454 medio; 228/260 top igual a BF16 | Apache 2.0 | Exportación referenciada por el autor |
| Cloudflare/Clef-2 BF16 | no disponible | no disponible | 0,6608 medio (referencia) | Apache 2.0 | Hugging Face (modelo base) |

No se dispone de comparativas con otros modelos de decisión de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La evaluación es privada y no reproducible con los archivos públicos; los números deben interpretarse como descriptivos.
- Solo está verificado en DGX Spark GB10 con una GPU y la versión concreta de SGLang incluida; el resto de configuraciones queda sin validar.
- El runtime incluido modifica SGLang dentro de un contenedor temporal y requiere revisar los archivos Python antes de ejecutarlos.
- TileLang reportó una posible escritura concurrente en la atención dispersa; la advertencia sigue sin resolver.
- La imagen SGLang sin modificar rechazaba peticiones de decisión con HTTP 400, por lo que es obligatorio usar el adaptador incluido.
- La exportación comunitaria no está afiliada a Cloudflare y modifica los pesos de expertos, añade archivos calibrados de atención y embeddings e incluye un adaptador de runtime.
- No hay información sobre sesgos, riesgo de alucinación en tareas fuera de la decisión estructurada ni cobertura de idiomas más allá de las pruebas en coreano e inglés.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador deben revisarse por separado.

## Enlaces

- https://huggingface.co/kimrinking/clef-2-nvfp4-local-hessian
- https://huggingface.co/Cloudflare/clef-2
- https://korquad.github.io/
- https://rajpurkar.github.io/SQuAD-explorer/
