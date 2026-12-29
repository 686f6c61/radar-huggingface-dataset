# Cyronius/planb-slotrag-preview1

## Resumen

PlanB Slot-RAG (`planb-slotrag-preview1`) es un modelo de 595,8 millones de parmetros desarrollado por Cyronius, publicado como vista previa (`preview1`) de la coleccin PlanB, orientada a pipelines RAG ejecutables ntegramente en CPU. Parte del modelo base `Qwen/Qwen3-Reranker-0.6B` y combina en un nico modelo dos funciones que tradicionalmente requieren dos sistemas separados: un reranker paralelo sobre fragmentos candidatos y un sintetizador de respuestas fundamentadas ("grounded QA") de una a tres frases.

La propuesta tcnica consiste en "atornillar" dos mitades en la capa 20: las capas 0 a 19 permanecen congeladas y pre-codifican cada fragmento una sola vez en ingesta (en un blob int8 de 75-110 KB), mientras que las capas 20 a 27, entrenadas conjuntamente, puntan en paralelo hasta 16-20 fragmentos y generan la respuesta final. El autor declara latencias de 64-219 ms en reranking paralelo, 209 ms hasta el primer token y respuestas de extremo a extremo por debajo de un segundo en CPU, sin GPU.

Es relevante ahora porque reduce el coste de la segunda etapa de RAG en entornos sin acelerador grfico o con requisitos estrictos de latencia (cajas de respuesta instantnea, buscadores internos, manuales de ayuda). No obstante, se trata de una publicacin con 0 descargas y 0 "likes" en el momento de la consulta, de autora independiente y etiquetada como vista previa, por lo que debe tratarse como experimental hasta validacin propia.

## Especificaciones tcnicas

| Parmetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), hbrido en dos mitades: codificador congelado L0-L19 ms cabeza dual entrenada L20-L27 |
| Parmetros totales | 595.778.561 (596M); repo de 1,2 GB |
| Parmetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en los metadatos; lmite documentado de 512 tokens por fragmento |
| Tipos de cuantizacin | Blob int8 para estados ocultos de capa 20 (75-110 KB por fragmento); pesos en bf16 en el repo; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingls (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1,19 GB en bf16) |

## Arquitectura y entrenamiento

El modelo hereda la columna vertebral de `Qwen/Qwen3-Reranker-0.6B` y la divide en la capa 20. La mitad inferior (capas 0-19, 314,6M parmetros) est completamente congelada y mantiene los pesos originales; invierte el orden habitual de cross-encoder de `[Query, Document]` a `[Document, Query]` para poder codificar cada fragmento sin conocer la consulta, generando un estado oculto de capa 20 comprimido en int8. En tiempo de consulta esta mitad se ejecuta una nica vez sobre la pregunta (unos 60 ms en CPU). La mitad superior (capas 20-27, ms `norm`, un token `SCORE` aprendido y una `score_head`, 125,8M parmetros) se entrena de forma conjunta para dos cometidos: puntuar en paralelo los estados latentes de los fragmentos candidatos y sintetizar la respuesta concatenando hasta 5 fragmentos en el espacio de la capa 20 con atencin entre fragmentos.

No se detallan en la informacin disponible el volumen de tokens de entrenamiento, la composicin del dataset ni si se emplearon RLHF o DPO. S la aceleracin de decodificacin: el autor indica decodificacin especulativa "prompt-lookup" sin coste, con `spec_k=6`, que acelera la generacin entre 1,55 y 2,79 veces manteniendo salida greedy bit-exacta. Como extra, el autor menciona un motor C++ con AVX-512 para el despliegue en CPU.

## Capacidades

- Reranking paralelo de hasta 16-20 fragmentos candidatos en una sola pasada, con una puntuacin de capa 20 precalculada por fragmento.
- Respuesta fundamentada corta (1-3 frases) a partir de hasta 5 fragmentos supervivientes, con abstencin explcita mediante la cadena "Insufficient evidence.".
- Generacin de texto mediante `lm_head` compartido, con decodificacin especulativa por prompt-lookup activable.
- Pre-codificacin de fragmentos desacoplada del momento de la consulta, reutilizable entre versiones futuras mientras las capas 0-19 permanezcan congeladas.
- Diseado para ejecucin en CPU, con y sin motor AVX-512.
- No se documentan capacidades de tool calling, agentes, visin, audio ni razonamiento multi-paso extenso.
- nico idioma declarado: ingls.
- Etiquetado en el Hub como compatible con text-generation-inference y endpoints.

## Casos de uso

- Cajas de respuesta instantnea en buscadores internos: el modelo recibe los 16-20 fragmentos preseleccionados por bsqueda vectorial y BM25 y devuelve una respuesta de una a tres frases en menos de un segundo en CPU, lo que permite incrustarlo en interfaces de bsqueda sin infraestructura de GPU.
- Consulta rpida de manuales y bases de conocimiento corporativas: la pre-codificacin de los fragmentos en ingesta (blob int8 de 75-110 KB) elimina el coste de re-codificarlos en cada consulta, de modo que las actualizaciones documentales slo requieren procesar los fragmentos nuevos.
- Atencin en mesas de ayuda y soporte de primer nivel: respuestas breves fundamentadas en artculos de ayuda, con abstención explcita cuando la evidencia es insuficiente, apto para entornos sin GPU como servidores pequeos o aplicaciones en proceso.
- Bsquedas de tipo "factoid" y de dos saltos: el autor contempla expresamente consultas rpidas de 2 hops, adecuadas cuando se necesita una respuesta concreta y no un anlisis extenso.
- Aplicaciones de escritorio o locales con requisitos de privacidad: al ejecutarse en CPU y con un repo de 1,2 GB, cabe en equipos sin GPU y permite mantener los datos en el dispositivo.
- Segunda etapa de pipelines RAG existentes con presupuesto de latencia estricto: sustitucin conjunta de un cross-encoder de 28 capas y de un LLM generador independiente por un nico modelo de 596M en el camino crtico.

## Benchmarks y rendimiento

El autor publica una nica comparativa interna entre su cabeza de 8 capas pre-codificada y el `Qwen3-Reranker-0.6B` completo de 28 capas en un conjunto de test reservado:

| Metrica | PlanB Slot-RAG (8 capas sobre capa 20) | Qwen3-Reranker-0.6B (28 capas) |
|---|---|---|
| Top-1 en ranking | 78,7 % | 75,8 % |
| Retencin de soporte requerido | 99,94 % | No disponible |

No se han publicado resultados de benchmarks estndar (MMLU, HumanEval, GSM8K u otros) en la informacin disponible. Las cifras de latencia declaradas (reranking paralelo de 64-219 ms, primer token en 209 ms, decodificacin especulativa con factor 1,55x-2,79x) proceden ntegramente de la model card y no han sido verificadas de forma independiente.

## Requisitos de hardware

- Memoria: el repo ocupa 1,2 GB y los pesos suman 596M parmetros en bf16 (1,19 GB); se ejecuta en CPU sin GPU segn el autor.
- GPU recomendadas: no se documentan requisitos de GPU; el modelo est diseado para CPU. Cualquier GPU con al menos 2 GB de VRAM permitira cargar los pesos en bf16.
- Cabida en GPU de consumo: s, cabe en cualquier GPU de consumo moderna por tamao; el caso de uso declarado es CPU.
- Opciones de despliegue: `transformers` (biblioteca declarada), text-generation-inference (etiqueta del Hub), motor C++ con AVX-512 proporcionado por el autor; llama.cpp, Ollama y vLLM no aparecen documentados.
- Latencia y throughput declarados: codificacin de consulta unos 60 ms; reranking paralelo 64-219 ms; primer token 209 ms; extremo a extremo por debajo de 1 s en CPU.

## Comparativa con modelos similares

| Modelo | Parmetros | Contexto | Funcin | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlanB Slot-RAG (`planb-slotrag-preview1`) | 596M | No disponible (512 tokens por fragmento) | Reranker + sintetizador fundamentado | Apache 2.0 | Vista previa en HF, 0 descargas |
| Qwen/Qwen3-Reranker-0.6B | ~600M | No disponible | Reranker cross-encoder | Apache 2.0 | Pblico en HF; modelo base del anterior |
| planb-embed-20l-preview1 | 485M | No disponible | Embedder multilingue | No disponible | Vista previa en HF; compaero de coleccin |

En la comparativa de ranking interno publicada por el autor, PlanB Slot-RAG supera a su propio modelo base en Top-1 (78,7 % frente a 75,8 %), con la ventaja adicional de pre-codificar fragmentos. No se dispone de comparaciones con otros rerankers o generadores independientes.

## Limitaciones y advertencias

- Vista previa experimental (`preview1`) con 0 descargas y 0 "likes" en el momento de la consulta; no hay evidencia externa de calidad.
- Slo ingls; no se declaran capacidades multilingues.
- Alcance deliberadamente limitado: el autor lo descarta para RAG analtico profundo, informes largos, resmenes multi-documento o razonamiento sobre decenas de pginas.
- Diseado para listas cortas de 16-20 fragmentos (entrenado con 1-15) y un mximo de 512 tokens por fragmento; exige una etapa previa de bsqueda vectorial y BM25.
- La model card advierte de un problema conocido de "sobre-abstencin" y sesgo en las versiones previas, con una correccin de sesgo descrita en la propia card; conviene revisarla antes de probar.
- Riesgo de alucinacin en las respuestas generadas: el modelo no se acompaa de evidencia verificable por enlace y, con 596M parmetros, la sntesis no supera lmites de fiabilidad tpicos de ese tamao.
- Licencia Apache 2.0, permisiva para uso comercial segn los trminos estndar; el autor no impone restricciones adicionales en la informacin disponible.
- Todas las cifras de rendimiento y latencia proceden del propio autor; recomiendan evaluacin independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cyronius/planb-slotrag-preview1
- Coleccin PlanB: https://huggingface.co/collections/Cyronius/planb-6b3310d9c3ba1867c9614817
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Embedder compaero: https://huggingface.co/Cyronius/planb-embed-20l-preview1
- Embedder "coming soon" (sin enlace pblico): `Cyronius/planb-embed-fast-preview1`
