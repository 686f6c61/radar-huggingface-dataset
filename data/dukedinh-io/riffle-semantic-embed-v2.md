# dukedinh-io/riffle-semantic-embed-v2

## Resumen

Riffle Semantic Embed v2 (Multilingual) es un modelo de embeddings de frases multilingüe cuantizado a INT8 y exportado a ONNX, desarrollado por `dukedinh-io` (Dinh Viet Viet Duc) a partir del modelo base `sentence-transformers/distiluse-base-multilingual-cased-v2` de UKP Lab. Su propósito es generar vectores densos para búsqueda semántica y recuperación de pasajes completamente en local, dentro de la aplicación Riffle: Tactile Book Reader (`app.riffle.reader`), una app de lectura para Android e iOS.

El modelo resuelve un problema concreto: permitir búsqueda semántica "spoiler-safe" sobre capítulos de libros que el usuario ya ha leído, sin enviar texto ni embeddings a servidores externos. Está empaquetado como artefacto ONNX de aproximadamente 62,1 MiB (65.115.416 bytes) junto con un `vocab.txt` de 187.175 bytes, y requiere un mínimo de 3 GB de RAM en el dispositivo.

Su relevancia radica en el enfoque: un embedding multilingüe (inglés y vietnamita declarados, con soporte multilingüe heredado del modelo base) optimizado para inferencia en dispositivo con dimensiones adaptativas (128d, 256d o 384d según la RAM disponible del dispositivo), lo que lo hace adecuado para entornos móviles con recursos limitados y requisitos estrictos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder destilado (basado en `distiluse-base-multilingual-cased-v2`), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (artefacto ONNX cuantizado) |
| Idiomas soportados | Multilingüe (etiquetas: `multilingual`, `en`, `vi`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`riffle_semantic_embed_v2_int8.onnx`) + `vocab.txt` como sidecar |

## Arquitectura y entrenamiento

El modelo deriva de `sentence-transformers/distiluse-base-multilingual-cased-v2`, un modelo de embeddings de frases basado en la técnica de destilación de conocimiento descrita en Reimers y Gurevych (2020), *Making Monolingual Sentence Embeddings Multilingual using Knowledge Distillation* (EMNLP 2020). El modelo base es un transformer encoder destilado que produce embeddings de 512 dimensiones; la adaptación de Riffle lo exporta a ONNX y lo cuantiza a INT8 para reducir el tamaño del artefacto a aproximadamente 62,1 MiB y permitir inferencia en dispositivo con ONNX Runtime.

La model card menciona dimensiones de embedding adaptativas en Riffle: 128d cuando la RAM disponible es menor o igual a 4,5 GiB, 256d entre 4,5 y 7,5 GiB, y 384d cuando hay 7,5 GiB o más. No se detalla si esta truncación se implementa mediante Matryoshka Representation Learning o mediante otro mecanismo; la propia model card lo deja como punto a verificar en su checklist de publicación. No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo ajuste fino adicional más allá de la cuantización y exportación.

## Capacidades

- Generación de embeddings de frases densos para búsqueda semántica y recuperación de pasajes.
- Extracción de características (`feature-extraction`) mediante pipeline de sentence-transformers.
- Búsqueda semántica multilingüe (inglés y vietnamita declarados explícitamente; capacidades multilingües heredadas del modelo base).
- Inferencia 100% offline en dispositivo mediante ONNX Runtime, sin llamadas a red.
- Dimensiones de embedding adaptativas (128d, 256d, 384d) según la memoria RAM del dispositivo.
- No soporta generación de texto, tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de embeddings.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión o audio.

## Casos de uso

- Búsqueda semántica dentro de libros en la app Riffle: el modelo indexa pasajes de capítulos ya leídos y permite recuperar citas o conceptos relacionados sin revelar contenido de capítulos no leídos (índice spoiler-safe), gracias a que la inferencia ocurre en el dispositivo con el artefacto ONNX de 62,1 MiB.
- Privacidad en lectura: al mantener texto y embeddings estrictamente en el dispositivo del usuario y no enviarlos a servidores, el modelo es adecuado para aplicaciones donde el contenido del libro es sensible o el usuario exige procesamiento local.
- Búsqueda de citas y pasajes en dispositivos móviles de gama media: con un mínimo de 3 GB de RAM y dimensiones adaptativas (128d en dispositivos con menos de 4,5 GiB), el modelo puede ejecutarse en Android e iOS sin GPU dedicada.
- Recuperación de conceptos en bibliotecas personales multilingües: al heredar el soporte multilingüe del modelo base, permite buscar en inglés y vietnamita dentro de la misma colección.
- Clasificación y agrupación de pasajes por similitud semántica: los embeddings generados pueden alimentar tareas de clustering o deduplicación de fragmentos de texto en local.
- Integración en pipelines de sentence-transformers: al seguir el formato de `feature-extraction` y `sentence-transformers`, puede sustituir al modelo base en flujos existentes cuando se prioriza el tamaño reducido y la ejecución en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM mínima: 3 GB en Android e iOS según la model card.
- Dimensiones adaptativas según RAM: 128d con 4,5 GiB o menos, 256d entre 4,5 y 7,5 GiB, 384d con 7,5 GiB o más.
- Tamaño del artefacto: aproximadamente 62,1 MiB (ONNX INT8) más 183 KiB de vocabulario.
- GPU recomendadas: no disponible; el modelo está diseñado para inferencia en CPU mediante ONNX Runtime en dispositivos móviles.
- Cabe en GPU consumer: no aplica como requisito; el despliegue previsto es en dispositivo (móvil), no en GPU de servidor.
- Opciones de despliegue: ONNX Runtime (Android e iOS); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Riffle Semantic Embed v2 | no disponible | no disponible | Multilingüe (en, vi) | Apache-2.0 | ONNX INT8 | Hugging Face (repo de 0,1 GB) |
| `sentence-transformers/distiluse-base-multilingual-cased-v2` (modelo base) | no disponible | no disponible | Multilingüe | Apache-2.0 | PyTorch / sentence-transformers | Hugging Face |
| `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` | no disponible | no disponible | Multilingüe | Apache-2.0 | PyTorch / sentence-transformers | Hugging Face |

El modelo de Riffle se diferencia del base principalmente por la cuantización INT8, la exportación a ONNX y las dimensiones adaptativas para móvil; el modelo base y la alternativa MiniLM multilingüe no están empaquetados específicamente para inferencia en dispositivo con ONNX Runtime. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- La model card contiene un aviso de borrador (`GATE-LAUNCH-C6`) que indica que el repositorio no debe publicarse sin aprobación del CEO y sin subir el archivo `LICENSE` completo de Apache-2.0; en el momento de la consulta el repositorio tiene 0 descargas y 0 likes, lo que sugiere que puede no estar publicado oficialmente.
- La model card incluye una checklist pendiente que menciona verificar si hubo ajuste fino (por ejemplo, para truncación Matryoshka 128/256/384d) y si el dataset de ajuste permite redistribución comercial bajo Apache-2.0; este punto no está resuelto en la información disponible.
- No se especifican parámetros totales, longitud de contexto ni datos de entrenamiento, lo que limita la evaluación técnica rigurosa.
- Al ser un modelo de embeddings, no genera texto ni razona; no debe usarse para tareas generativas.
- El soporte de idiomas declarado se limita a multilingüe, inglés y vietnamita; el rendimiento en otros idiomas no está verificado.
- Riesgo de alucinación no aplica en el sentido generativo, pero la calidad de la recuperación semántica depende del modelo base y de la cuantización INT8, cuyo impacto en precisión no está documentado.
- Uso comercial: la licencia Apache-2.0 lo permite en principio, pero la ausencia del archivo `LICENSE` en el repositorio y las advertencias de la checklist introducen incertidumbre sobre el estado legal del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/dukedinh-io/riffle-semantic-embed-v2
- Modelo base: https://huggingface.co/sentence-transformers/distiluse-base-multilingual-cased-v2
- Política de privacidad de Riffle: https://riffle-reader-prod.web.app/privacy
- Paper de referencia (Reimers y Gurevych, 2020, EMNLP): *Making Monolingual Sentence Embeddings Multilingual using Knowledge Distillation*
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
- Contacto de soporte: ducdinh08239@gmail.com
