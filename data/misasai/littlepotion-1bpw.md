# MisasAI/LittlePotion-1BPW

## Resumen

LittlePotion-1BPW es una versión comprimida a 1 bit por peso del modelo de embeddings estáticos potion-base-8M, desarrollado originalmente por MinishLab. La compresión la firma MisasAI como versión no oficial, aplicando la técnica LittleBit de Samsung Research (NeurIPS 2025) para reducir el modelo de 15 MB a 931 KB, es decir, un factor de 16x. No es un modelo generativo: es un modelo de embeddings estáticos que produce vectores de frase mediante una simple tabla de búsqueda, sin transformer ni atención.

El modelo resuelve el problema de desplegar búsqueda semántica y similitud de frases en entornos con restricciones extremas de memoria, como dispositivos embebidos, navegadores o funciones serverless con arranque en frío. Su relevancia actual radica en que demuestra que la cuantización a 1 bit por peso es viable en modelos de embeddings, manteniendo entre el 90% y el 98% del rendimiento del original según la tarea.

La arquitectura subyacente es Model2Vec, que destila un transformer en una tabla estática de embeddings por token. LittlePotion-1BPW conserva el tokenizador de potion y requiere un cargador específico (`littlepotion.py`) incluido en el repositorio. Está pensado como prueba de concepto y el propio autor recomienda la versión de 4 bits (unos 4 MB) si no se necesita un tamaño tan reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Model2Vec (embeddings estaticos, tabla de busqueda por token, sin transformer) |
| Parametros totales | no disponible (modelo base potion-base-8M; el autor no publica el recuento exacto de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los embeddings estaticos no tienen ventana de contexto; se codifica cada texto de forma independiente) |
| Tipos de cuantizacion | 1 bit por peso (LittleBit, factorizacion latente en dos tablas de +1/-1 con escalares); el modelo base admite cuantizacion a 4 bits (~4 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `.lbit` (formato propio de LittleBit), tokenizer en `tokenizer.json`; requiere torch, safetensors y tokenizers |

## Arquitectura y entrenamiento

El modelo base potion-base-8M pertenece a la familia Model2Vec, que sustituye el transformer por una tabla estática: cada token del vocabulario tiene asociado un vector y el embedding de una frase se obtiene promediando (o combinando) los vectores de sus tokens. Esto elimina el coste de atención y hace que la inferencia sea prácticamente una operación de búsqueda en memoria, con latencia muy baja y sin necesidad de GPU.

LittleBit, la técnica aplicada, reescribe esa tabla grande como dos tablas mucho más pequeñas compuestas únicamente por +1 y -1 (un bit por peso) más un conjunto reducido de escalares de escalado, de forma análoga a la compresión JPEG. La cuantización rompe inicialmente el modelo, por lo que se reentrena después sobre texto de Wikipedia (dataset Salesforce/wikitext) optimizando la similitud entre frases hasta recuperar casi las mismas respuestas que el original. El autor indica que el reentrenamiento se centró en similitud de frases, no en recuperación, lo que explica la mayor caída en tareas de búsqueda. No se documentan fases de RLHF ni DPO, ya que no es un modelo generativo.

## Capacidades

- Generación de embeddings de frase y de texto para similitud semántica (pipeline sentence-similarity).
- Extracción de características (feature-extraction) para pipelines de búsqueda vectorial y clustering.
- Codificación estática sin atención: cada texto se procesa de forma independiente y determinista.
- Similitud entre frases mediante producto escalar de los vectores resultantes.
- Uso en recuperación de información y búsqueda semántica, con rendimiento inferior al original en esta tarea (nDCG@10 de 0.453 frente a 0.505 en SciFact).
- Capacidades multilingües: no disponibles; solo inglés.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking, al no ser un modelo generativo.
- No soporta visión ni audio.

## Casos de uso

- Búsqueda semántica en dispositivos embebidos: con 931 KB, el modelo cabe en microcontroladores con memoria limitada o en firmware, permitiendo similitud de frases local sin conexión.
- Funciones serverless con arranque en frío: el tamaño reducido minimiza el tiempo de carga y el consumo de memoria en AWS Lambda, Cloudflare Workers o similares, donde cargar un modelo de 15 MB sería costoso.
- Deduplicación de textos en pipelines de datos: calcular similitud entre registros para eliminar duplicados o near-duplicates en lotes grandes, aprovechando el bajo coste de cómputo de los embeddings estáticos.
- Clasificación y clustering de documentos: agrupar tickets, reseñas o artículos por temática usando los vectores como características de entrada a un clasificador ligero.
- Filtrado previo en un sistema RAG de dos etapas: usar LittlePotion como recuperador rápido de candidatos y refinar después con un cross-encoder más pesado, reduciendo el coste total.
- Aplicaciones de navegador o extensiones: ejecutar similitud semántica en el cliente mediante WebAssembly o JavaScript, sin enviar datos a un servidor.
- Prototipado y docencia: demostrar cuantización extrema a 1 bit con un modelo de menos de 1 MB y scripts reproducibles incluidos en el repositorio.

## Benchmarks y rendimiento

| Modelo | Tamano | STS-B (Spearman) | SICK-R (Spearman) | SciFact (nDCG@10) |
|---|---|---|---|---|
| potion-base-8M original | 15 MB | 0.754 | 0.647 | 0.505 |
| LittlePotion-1BPW | 931 KB | 0.737 | 0.625 | 0.453 |
| Rendimiento conservado | 16x mas pequeno | 98% | 97% | 90% |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (931 KB), más el tokenizador y el runtime de torch; en la práctica, unos pocos cientos de MB de RAM por el intérprete de Python y las dependencias.
- GPU recomendadas: no necesita GPU; funciona en CPU. Cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en dispositivos de muy baja memoria.
- Opciones de despliegue: carga mediante el script `littlepotion.py` incluido; devuelve un `StaticModel` de model2vec si la librería está instalada, o un sustituto con el mismo método `encode()`. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo ni usar formato GGUF.
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza estática del modelo, la codificación es una operación de búsqueda en tabla y el coste dominante suele ser el tokenizador.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LittlePotion-1BPW | 931 KB (1 bit por peso) | no aplica | STS-B 0.737, SICK-R 0.625, SciFact 0.453 | MIT | Hugging Face |
| potion-base-8M (original) | 15 MB | no aplica | STS-B 0.754, SICK-R 0.647, SciFact 0.505 | MIT | Hugging Face |
| LittleLittlePotion-164kb | 164 KB | no aplica | no disponible | MIT | Hugging Face |
| potion-base-8M en 4 bits | ~4 MB | no aplica | practicamente sin perdida segun el autor | MIT | no disponible como artefacto publicado |

## Limitaciones y advertencias

- Es una prueba de concepto: el propio autor recomienda la versión de 4 bits si no se necesita un tamaño tan extremo, por ser prácticamente sin pérdida y más sencilla.
- Solo inglés; no hay soporte multilingüe.
- La recuperación de información se degrada más que la similitud de frases (90% conservado en SciFact frente a 97-98% en STS-B y SICK-R), porque el reentrenamiento se centró en similitud.
- Los embeddings estáticos no modelan el orden de las palabras ni el contexto de la frase; son adecuados para similitud aproximada, no para tareas que requieran comprensión sintáctica.
- Riesgo de alucinación no aplica directamente al no generar texto, pero los vectores pueden producir similitudes engañosas en dominios alejados de Wikipedia.
- No es un modelo de Samsung ni de MinishLab: es una implementación independiente de LittleBit y una versión no oficial de potion; el crédito del modelo base es de MinishLab.
- El formato `.lbit` es propio y requiere el cargador incluido; no hay soporte nativo en las librerías estándar de embeddings.
- Licencia MIT, que permite uso comercial, pero conviene verificar la licencia del modelo base y citar tanto a MinishLab como a los autores de LittleBit.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MisasAI/LittlePotion-1BPW
- Modelo base: https://huggingface.co/minishlab/potion-base-8M
- Version aun mas pequena: https://huggingface.co/MisasAI/LittleLittlePotion-164kb
- Explicacion del proceso: https://discuss.huggingface.co/t/littlebit-miniturising-models-past-known-limits-the-steps-involved-in-getting-an-embedding-tool-30x-and-200x-smaller-than-the-base-a-better-way-to-compress-llms-slms-and-embedding-tools/192239
- Paper de LittleBit: https://arxiv.org/abs/2506.13771
- Repositorio de Model2Vec: https://github.com/MinishLab/model2vec
