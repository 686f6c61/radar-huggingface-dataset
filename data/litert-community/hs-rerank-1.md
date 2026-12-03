# litert-community/hs-rerank-1

## Resumen

hs-rerank-1 es un modelo de reranking multilingüe desarrollado originalmente por hindsight-ai y distribuido en formato LiteRT (TFLite) por la comunidad litert-community para su ejecución en dispositivos Android. Su función es puntuar la relevancia de un par consulta-documento, devolviendo una probabilidad entre 0 y 1 que permite reordenar resultados de búsqueda o recuperación de información. Se trata de la conversión cuantizada del modelo base `hindsight-ai/hs-rerank-1` a un formato optimizado para aceleradores de hardware móvil (NPU, GPU y CPU).

El modelo está pensado para integrarse en pipelines de búsqueda semántica o RAG (retrieval-augmented generation) que deban ejecutarse en el propio dispositivo, sin depender de la nube. La versión LiteRT incluye ventanas de contexto fijas (L128, L256, L512 y L1024), lo que permite elegir el tamaño según la longitud del par a puntuar. Soporta ocho idiomas (inglés, español, francés, alemán, portugués, japonés, coreano y chino) y se distribuye bajo licencia MIT.

La relevancia actual del modelo reside en su enfoque de despliegue en el borde: con latencias de 3,3 ms en NPU y 3,6 ms en GPU FP16 para pares de hasta 128 tokens en un Snapdragon Galaxy S26, demuestra que el reranking de calidad puede ejecutarse localmente en un teléfono. El repositorio ocupa 1,0 GB e incluye los archivos `.tflite`, la tabla de embeddings y el tokenizador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (reranker cross-encoder, según modelo base); convertido a LiteRT/TFLite |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas fijas de 128, 256, 512 y 1024 tokens (incluyendo 3 tokens especiales del tokenizador) |
| Tipos de cuantización | FP16 con embeddings int8 (`_fp16_int8emb`), FP16 con embeddings FP16 (`_embeds_fp16`); modelo base cuantizado |
| Idiomas soportados | en, es, fr, de, pt, ja, ko, zh |
| Licencia | MIT |
| Formato de pesos | TFLite (`.tflite`), tabla de embeddings binaria (`tok_embeddings_fp16.bin`), tokenizador (`tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo base `hindsight-ai/hs-rerank-1` es un reranker multilingüe del que no se dispone de detalles de entrenamiento en la información proporcionada (número de tokens, composición del dataset, uso de RLHF/DPO, etc.). La versión distribuida por litert-community es una conversión cuantizada del modelo base a formato LiteRT, con dos variantes de pesos: una que recibe `input_ids` y resuelve los embeddings mediante una tabla externa en int8 (`_fp16_int8emb`), y otra que recibe `inputs_embeds` directamente en FP16 (`_embeds_fp16`).

La innovación técnica principal es la optimización para aceleradores móviles: los archivos están compilados para ejecutarse en NPU, GPU (FP16 y FP32) y CPU de teléfonos Android. La tabla de embeddings se almacena como un array de 256.000 × 384 en FP16, lo que sugiere una dimensión de embedding de 384. El modelo aplica una activación sigmoide sobre el logit de salida para obtener la probabilidad de relevancia, coincidiendo con el `predict()` por defecto del publicador.

## Capacidades

- Puntuación de relevancia de pares consulta-documento, devolviendo una probabilidad entre 0 y 1.
- Reranking multilingüe en ocho idiomas: inglés, español, francés, alemán, portugués, japonés, coreano y chino.
- Ejecución en dispositivo (on-device) en Android mediante LiteRT, con aceleración por NPU, GPU y CPU.
- Dos modos de entrada: por IDs de tokens (con tabla de embeddings externa) o por embeddings precalculados.
- Ventanas de contexto configurables (128, 256, 512, 1024 tokens) para adaptar el coste computacional a la longitud del par.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso; es exclusivamente un modelo de ranking.

## Casos de uso

- Búsqueda semántica en aplicaciones móviles: el modelo reordena los resultados de un motor de recuperación vectorial directamente en el teléfono, eliminando la necesidad de enviar consultas y documentos a un servidor y reduciendo la latencia percibida por el usuario.
- RAG en el borde: en asistentes o aplicaciones de notas que recuperan fragmentos de documentos locales, el reranker filtra y ordena los pasajes candidatos antes de pasarlos a un LLM, mejorando la calidad de las respuestas sin coste de red.
- Atención al cliente en dispositivos: para bases de conocimiento embebidas en apps de soporte, el modelo puntúa artículos de ayuda frente a la consulta del usuario con latencias de milisegundos en NPU.
- Filtrado de resultados en apps de productividad: en aplicaciones de gestión de tareas o correo, el reranker ordena elementos por relevancia respecto a una búsqueda escrita por el usuario, aprovechando su soporte multilingüe.
- Moderación y clasificación de contenido textual: la puntuación de relevancia puede adaptarse para priorizar mensajes o comentarios según su afinidad con un tema, ejecutándose localmente para preservar la privacidad.
- Sistemas de recomendación de contenido textual: en lectores de noticias o apps de documentación, el modelo ordena artículos o páginas según su relevancia para el contexto del usuario, con ventanas de hasta 1024 tokens para pasajes largos.
- Procesamiento por lotes en el dispositivo: gracias a los 3,3 ms por par en NPU, puede puntuar cientos de pares en segundo plano sin agotar la batería ni requerir conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible. Los datos de rendimiento disponibles son mediciones de latencia y fidelidad numérica:

| Métrica | Valor |
|---|---|
| Latencia par de 128 tokens en NPU (Snapdragon Galaxy S26) | 3,3 ms |
| Latencia par de 128 tokens en GPU FP16 (mismo dispositivo) | 3,6 ms |
| Latencia par de 128 tokens en CPU (mismo dispositivo) | 7,1 ms |
| Desviación de probabilidad vs. float32 del publicador (`_fp16_int8emb`, CPU y GPU FP32) | ≤ 0,016 en 8.002 pares de test |
| Desviación de probabilidad vs. float32 del publicador (`_embeds_fp16`, Galaxy S26) | ≤ 0,008 en 1.002 pares |

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 1,0 GB; la tabla de embeddings FP16 es de 256.000 × 384 × 2 bytes ≈ 196 MB. La memoria necesaria en ejecución depende de la ventana elegida (L128 a L1024).
- GPU recomendadas: no aplica para servidores; el modelo está optimizado para NPU, GPU y CPU de teléfonos Android (probado en Snapdragon Galaxy S26 y Pixel 11 Pro).
- Cabe en GPU de consumo: no es el objetivo del formato; en un ordenador se ejecuta en CPU mediante `ai-edge-litert` (probado en un Mac arm64).
- Opciones de despliegue: `ai-edge-litert` 2.3.0 (Python), integración en apps Android mediante LiteRT; requiere `tokenizers` 0.23.3 y `numpy` 2.5.4.
- Latencia: 3,3 ms (NPU), 3,6 ms (GPU FP16) y 7,1 ms (CPU) por par de 128 tokens en el dispositivo de referencia. El autor indica que la velocidad sigue en optimización.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base `hindsight-ai/hs-rerank-1` sería el comparable más directo (misma funcionalidad en formato float32, sin optimización móvil), pero no se han proporcionado sus especificaciones completas.

| Modelo | Parámetros | Contexto | Licencia | Formato | Despliegue |
|---|---|---|---|---|---|
| litert-community/hs-rerank-1 | no disponible | 128–1024 tokens | MIT | TFLite | Android (NPU/GPU/CPU) |
| hindsight-ai/hs-rerank-1 (base) | no disponible | no disponible | MIT | no disponible | float32 |
| Otros rerankers multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo puntúa pares consulta-documento; no genera texto ni realiza otras tareas.
- Los pares que superan la ventana del archivo elegido provocan un error; por debajo de L1024 se sugiere el archivo con el doble de ventana, y en L1024 se indica acortar el par.
- La fidelidad numérica frente al modelo float32 del publicador tiene una desviación de hasta 0,016, lo que puede alterar rankings en casos muy ajustados.
- El rendimiento está medido en dispositivos concretos (Snapdragon Galaxy S26, Pixel 11 Pro); en otros hardware las latencias pueden diferir.
- No se dispone de información sobre sesgos, tasas de alucinación o calidad del modelo base más allá de las pruebas de fidelidad numérica.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base `hindsight-ai/hs-rerank-1` para uso comercial en producción.
- El modelo está pensado para despliegue en el borde; su uso en servidores requeriría el formato original del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/hs-rerank-1
- Modelo base: https://huggingface.co/hindsight-ai/hs-rerank-1
- Revisión concreta del modelo base referenciada: https://huggingface.co/hindsight-ai/hs-rerank-1/tree/851aa68bc7bf7504ec6325d726093617d6056435
- Documentación de LiteRT: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
