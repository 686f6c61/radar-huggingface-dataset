# lna-ecir2026/monot5-base.lna-trecragtime25-collections

## Resumen

`monot5-base.lna-trecragtime25-collections` es una coleccion de clasificadores de nuggets (unidades atomicas de informacion) desarrollada por el grupo lna-ecir2026 para la evaluacion de sistemas RAG en el benchmark TREC RAGTIME 2025 (pista `ragtime-na`). Dado un nugget formulado como pregunta y una frase de una respuesta generada, el modelo devuelve la probabilidad de que esa frase soporte o este alineada con el nugget. Se construye sobre `castorini/monot5-base-msmarco-10k`, un T5-base afinado para reranking.

La coleccion organiza los modelos en tres niveles: un modelo de nivel de dataset (D), 33 modelos afinados por topic (DT) y 529 adaptadores LoRA especificos de nugget (DTN) que se aplican sobre el backbone del topic correspondiente. Esta jerarquia permite evaluar tanto a nivel de topic (cualquier nugget de un topic) como a nivel de nugget individual, con un coste de almacenamiento y entrenamiento mucho menor que afinar un modelo completo por nugget.

El modelo es relevante en el contexto de la evaluacion automatica de sistemas RAG, donde medir la cobertura de nuggets de una respuesta generada requiere un juez fiable y ligero. Al estar basado en T5-base y usar LoRA, es desplegable en hardware modesto y su licencia Apache 2.0 facilita su integracion en pipelines de investigacion y produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5-base, MonoT5) |
| Parametros totales | No disponible (base T5-base, ~220M; el repo contiene 33 backbones DT + 529 adaptadores LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado manteniendo la cola ` Relevant:</s>`) |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32/fp16 segun el repo base; cuantizacion no documentada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (backbones DT) + safetensors LoRA (adaptadores DTN); tokenizer compartido en la raiz del repo |

## Arquitectura y entrenamiento

El modelo parte de `castorini/monot5-base-msmarco-10k`, un T5-base entrenado como reranker de pasajes sobre MS MARCO. Sobre esa base se aplica un ajuste fino completo a nivel de dataset (modelo D), y a partir de el se derivan dos niveles adicionales: un ajuste fino completo por topic (33 topics, modelos DT) y, sobre cada DT, un adaptador LoRA especifico por nugget (529 nuggets, modelos DTN). Cada ejemplo de entrenamiento es un par (nugget, frase de respuesta) con etiqueta binaria de alineacion; los negativos se submuestrearon para equilibrar clases.

El formato de entrada sigue la convencion MonoT5: `Query: {nugget} Document: {answer} Relevant:</s>`, con la variante `ragtime` que anade `(Reference answers) {a1}; {a2}` al lado del nugget. La puntuacion es la probabilidad `P(true)` obtenida del softmax sobre los logits de los tokens `▁false` y `▁true` en el primer paso del decodificador. No se documentan datos de RLHF/DPO ni innovaciones tecnicas adicionales mas alla del esquema jerarquico D/DT/DTN con LoRA.

## Capacidades

- Clasificacion binaria de soporte de nuggets: dada una pregunta-nugget y una frase, devuelve `P(supports)` con umbral 0.5 para etiqueta binaria.
- Evaluacion a nivel de topic (DT) y a nivel de nugget individual (DTN) mediante adaptadores LoRA.
- Manejo de respuestas de referencia opcionales en el lado del nugget (variante `ragtime`).
- Evaluacion de sistemas RAG y de reportes generados (tags `rag-evaluation`, `nugget-evaluation`).
- Reranking de frases frente a nuggets (herencia de MonoT5).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Evaluacion automatica de sistemas RAG: para cada nugget de un topic, se puntuan las frases del reporte generado y se mide la cobertura de nuggets soportados, sustituyendo anotacion humana en iteraciones de desarrollo.
- Benchmarking de TREC RAGTIME 2025: uso directo de los modelos DT y DTN para reproducir las metricas oficiales de la pista `ragtime-na`.
- Filtrado de frases irrelevantes en reportes largos: aplicar el juez DT del topic para descartar frases con `P(supports) < 0.5` antes de agregar la respuesta final.
- Analisis de atribucion de fuentes: comprobar si una frase concreta de una respuesta generada esta respaldada por un nugget y, por extension, por las respuestas de referencia asociadas.
- Investigacion en metricas de evaluacion: usar los 529 adaptadores LoRA para estudiar sensibilidad de la evaluacion a nivel de nugget frente a nivel de topic.
- Pipeline de control de calidad en generacion de informes: integrar el juez en un sistema de post-procesado que marque frases no soportadas para revision humana.
- Entrenamiento y distillation de evaluadores mas ligeros: emplear las puntuaciones del DTN como pseudoetiquetas para entrenar clasificadores mas pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone DT es un T5-base (~220M parametros); en fp32 ocupa aproximadamente 0.9 GB de pesos, y en fp16 alrededor de 0.45 GB. Los adaptadores LoRA anaden decenas de MB por nugget.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en fp16; A100, H100, RTX 4090 o RTX 3090 sobran para este modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` + `peft` (procedimiento documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El modelo requiere un unico paso de decodificador por par (nugget, frase), lo que reduce coste frente a generacion completa.
- Nota de almacenamiento: el repositorio ocupa 43.2 GB por contener 33 backbones DT completos y 529 adaptadores LoRA; para desplegar un topic concreto basta descargar `topics/<qid>/` y los adaptadores de nuggets necesarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| monot5-base.lna-trecragtime25-collections | T5-base (~220M) + LoRA | 512 tokens | Clasificacion de nuggets RAG | Apache 2.0 | Hugging Face |
| castorini/monot5-base-msmarco-10k | T5-base (~220M) | 512 tokens | Reranking de pasajes | Apache 2.0 | Hugging Face |
| lna-ecir2026/monot5-base.lna-trecragtime25-D | T5-base (~220M) | 512 tokens | Clasificacion de nuggets (nivel dataset) | Apache 2.0 | Hugging Face |
| Jueces LLM genericos (p. ej. basados en modelos 7B+) | 7B+ | 4K-128K | Evaluacion de respuestas RAG | Variable | Hugging Face / APIs |

Comparado con un juez LLM generico, este modelo es ordenes de magnitud mas pequeno y rapido, pero su alcance se limita a la tarea binaria de soporte de nuggets en ingles y al dominio de TREC RAGTIME 2025. Frente a `monot5-base-msmarco-10k`, anade el ajuste especifico para evaluacion de nuggets y la jerarquia D/DT/DTN.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza rendimiento en otros idiomas.
- Dominio restringido a los 33 topics y 529 nuggets de TREC RAGTIME 2025 (`ragtime-na`); su generalizacion a otros dominios o benchmarks no esta documentada.
- Riesgo de alucinacion no aplica como generador, pero si de falsos positivos/negativos en la clasificacion de soporte; el umbral 0.5 es el valor por defecto y no se han publicado curvas de calibracion.
- Los negativos se submuestrearon para equilibrar clases, lo que puede sesgar la distribucion de probabilidades hacia el 0.5 en datos reales desbalanceados.
- La truncacion a 512 tokens corta el cuerpo de `Query: ... Document: ...` manteniendo la cola ` Relevant:</s>`, por lo que frases o nuggets largos pueden perder informacion relevante.
- El repositorio ocupa 43.2 GB; es necesario descargar solo los subdirectorios relevantes para evitar costes de almacenamiento.
- No se documentan datos de evaluacion comparativa publicados; la fiabilidad del juez debe validarse en el caso de uso concreto.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener sus propias condiciones que conviene revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lna-ecir2026/monot5-base.lna-trecragtime25-collections
- Modelo de nivel dataset (D): https://huggingface.co/lna-ecir2026/monot5-base.lna-trecragtime25-D
- Coleccion LNA: https://huggingface.co/collections/lna-ecir2026/lna-6aff27c627a3d3478f245a88
- Modelo base: https://huggingface.co/castorini/monot5-base-msmarco-10k
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
