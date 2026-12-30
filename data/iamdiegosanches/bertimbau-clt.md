# iamdiegosanches/bertimbau-clt

## Resumen

`iamdiegosanches/bertimbau-clt` es un cross-layer transcoder (CLT) entrenado sobre las 12 capas MLP de BERTimbau base (`neuralmind/bert-base-portuguese-cased`), el modelo BERT en portugués brasileño de Neuralmind. No es un modelo generativo: es una herramienta de interpretabilidad mecanística que permite construir grafos de atribución de circuitos sobre el modelo original sin modificar sus pesos.

El transcoder aprende a sustituir cada MLP del transformer por un conjunto de features dispersas (6144 features por capa seleccionadas con TopK k = 32) que leen la salida de la atención tras LayerNorm y escriben en la salida de la MLP de su capa y de todas las sucesivas. Con 425 millones de parámetros y 78 decoders, está pensado para alimentar la librería `bertimbau-circuit-tracer` y trazar qué features explican una predicción de `[MASK]`.

Su relevancia actual radica en que aplica el método de cross-layer transcoders popularizado por Anthropic en 2025 al primer BERT en portugués, con métricas de fidelidad publicadas (FVU medio 0.139, KL 0.247, concordancia top-1 del 76.7 %) y una validación por intervención causal en el modelo original. El repositorio ocupa 2.2 GB y se distribuye con licencia MIT.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-layer transcoder sobre BERTimbau base (transformer encoder de 12 capas); no es un LM |
| Parametros totales | 425 millones (transcoder); el modelo base BERTimbau no se incluye en el repo |
| Parametros activos | No aplica (no es MoE; TopK activa 32 features por capa sobre 6144 disponibles) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de BERTimbau base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugués (pt) |
| Licencia | MIT |
| Formato de pesos | No disponible explícitamente; el repo pesa 2.2 GB y se carga con `CircuitTracer.from_pretrained` |

Detalles adicionales del transcoder:

| Parametro | Valor |
|---|---|
| Features por capa | 6144 |
| TopK | k = 32 |
| Decoders | 78 |
| MLPs cubiertas | 12 |
| Escalares por capa | Guardados junto con los pesos (entrada y alvo divididos por un escalar por capa) |
| Repositorio | 2.2 GB |

## Arquitectura y entrenamiento

El CLT sigue el esquema de cross-layer transcoders: cada feature lee la entrada de la MLP de una capa (salida de `layer.attention` después de LayerNorm) y escribe en la salida de `layer.output.dense` de esa capa y de todas las siguientes. Con 6144 features por capa y TopK k = 32 se obtiene una representación dispersa que puede componerse en grafos de atribución, frente a los transcoders por capa (PLT, también incluido en `plt/` con 113 M de parámetros) que solo escriben en su propia capa.

El entrenamiento usó 100 millones de tokens de la Wikipedia en portugués (`wikimedia/wikipedia`, snapshot `20231101.pt`, con licencia CC BY-SA 3.0 y GFDL), con aproximadamente un 15 % de los tokens sustituidos por `[MASK]`. No se menciona uso de RLHF ni DPO, lo cual es coherente con un modelo de interpretabilidad y no de generación. El método de grafos de atribución con cross-layer transcoders procede de Anthropic (2025) y la implementación de referencia es la librería `circuit-tracer` de Decoder Research (MIT).

Los pesos de BERTimbau originales no se han modificado y no están incluidos en este repositorio; el transcoder se usa junto con el modelo base.

## Capacidades

- Construcción de grafos de atribución de circuitos sobre BERTimbau base para tareas de predicción de `[MASK]`.
- Aislamiento de features interpretables (6144 por capa) que mediatizan la escritura de las MLPs.
- Trazado de circuitos entre capas mediante escritura de cada feature en su capa y en las posteriores.
- Exportación de grafos a HTML (`graph.save_html`), útil para inspección visual.
- Evaluación de fidelidad del transcoder frente al modelo original (FVU, KL, concordancia top-1).
- Soporte indirecto para experimentos de intervención causal: permite identificar las features más influyentes y desactivarlas en el BERTimbau original.
- No es un modelo generativo: no hace chat, tool calling, razonamiento multi-paso ni generación de texto libre.

## Casos de uso

- Investigación de interpretabilidad mecanística en portugués: usar el CLT para construir grafos de atribución sobre BERTimbau y estudiar qué features explican predicciones concretas de `[MASK]` en frases de evaluación.
- Análisis de circuitos en tareas de clasificación derivadas de MLM: aplicar el tracer sobre prompts de tipo "A capital da França é [MASK]" y visualizar qué features activan la predicción "Paris".
- Validación de features con intervenciones causales: identificar las 10 features de mayor influencia en un grafo y desactivarlas en el BERTimbau original para medir la caída de logit (el autor reporta -2.51 de media frente a -0.01 con features aleatorias).
- Comparación de métodos de transcodificación: usar el CLT junto con el PLT incluido en `plt/` para contrastar fidelidad (FVU 0.139 frente a 0.176) y coste de parámetros (425 M frente a 113 M).
- Auditoría de modelos en producción: analizar qué componentes internos de un BERTimbau ajustado a una tarea concreta contribuyen a una clasificación, como paso previo a explicaciones para usuarios o revisores.
- Docencia y formación en interpretabilidad: emplear el ejemplo reproducible del tracer (cargar el modelo, lanzar `attribute` y exportar HTML) para enseñar cómo se construye un grafo de atribución sobre un transformer real.
- Búsqueda de features muertas como señal de calidad: monitorizar el porcentaje de features muertas por capa (del 2.9 % en la capa 0 al 41.1 % en la capa 11) para decidir si conviene reentrenar el transcoder.

## Benchmarks y rendimiento

Métricas de fidelidad publicadas por el autor en 300 documentos de validación (16697 posiciones de `[MASK]`), generadas con `scripts/evaluate.py`:

| Modelo | FVU medio | KL | Concordancia top-1 | Parámetros |
|---|---|---|---|---|
| CLT (este) | 0.139 | 0.247 | 76.7 % | 425 M |
| PLT (en `plt/`) | 0.176 | 0.379 | 71.5 % | 113 M |
| Cada MLP sustituida por su media | no disponible | 5.708 | 6.9 % | 0 |

Desglose por capa del CLT:

| Camada | FVU | FVU con `[CLS]` y `[SEP]` | L0 | Features muertas |
|---|---|---|---|---|
| 0 | 0.054 | 0.016 | 31.9 | 2.9 % |
| 1 | 0.082 | 0.045 | 32.0 | 4.8 % |
| 2 | 0.120 | 0.074 | 32.0 | 4.6 % |
| 3 | 0.133 | 0.056 | 32.0 | 8.9 % |
| 4 | 0.145 | 0.026 | 32.0 | 11.4 % |
| 5 | 0.157 | 0.022 | 32.0 | 10.1 % |
| 6 | 0.178 | 0.075 | 32.0 | 10.1 % |
| 7 | 0.188 | 0.181 | 32.0 | 14.6 % |
| 8 | 0.184 | 0.026 | 32.0 | 20.9 % |
| 9 | 0.146 | 0.001 | 32.0 | 34.9 % |
| 10 | 0.147 | 0.002 | 32.0 | 32.6 % |
| 11 | 0.138 | 0.131 | 32.0 | 41.1 % |

Resultados de intervención causal en 26 frases: desactivar las 10 features de mayor influencia en el grafo provoca una caída media del logit de la palabra predicha de -2.51, frente a -0.01 al desactivar 10 features activas aleatorias; en 16 de las 26 frases la caída supera la de los 20 sorteos realizados.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 2.2 GB, por lo que conviene reservar al menos 3 GB de disco para pesos y ficheros temporales.
- VRAM para el transcoder: 425 M de parámetros; en fp32 ocupa en torno a 1.7 GB y en fp16/bf16 en torno a 0.85 GB, sin contabilizar buffers del grafo de atribución.
- Modelo base: el CLT se ejecuta junto con BERTimbau base (aproximadamente 110 M de parámetros); se recomienda cargar también el modelo original para conservar los nodos de error y realizar intervenciones causales.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3070/4060 Ti, RTX 4080, A10, L4). Es una carga lo suficientemente pequeña como para ejecutarse en GPU de consumo, pero los grafos de atribución de frases largas pueden aumentar la memoria por encima de los pesos.
- Despliegue: no aplica llama.cpp, vLLM, Ollama ni TGI por ser un modelo de análisis y no un modelo causal de generación; el uso previsto es mediante la librería `bertimbau-circuit-tracer` (Python).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `iamdiegosanches/bertimbau-clt` | Cross-layer transcoder sobre BERTimbau | 425 M | no disponible | FVU 0.139; KL 0.247; concordancia top-1 76.7 % | MIT | Hugging Face (`iamdiegosanches/bertimbau-clt`) |
| PLT (incluido en `plt/`) | Per-layer transcoder sobre BERTimbau | 113 M | no disponible | FVU 0.176; KL 0.379; concordancia top-1 71.5 % | MIT | Incluido en el mismo repo |
| BERTimbau base (`neuralmind/bert-base-portuguese-cased`) | Modelo base BERT en portugués | no disponible en la información | no disponible | No disponible | MIT | Hugging Face |
| `decoderesearch/circuit-tracer` | Librería de trazado de circuitos (referencia del algoritmo) | no aplica | no aplica | no aplica | MIT | GitHub |

## Limitaciones y advertencias

- Los CLT pueden aprender circuitos infieles al modelo original: una feature puede escribir en capas lejanas de una forma que el BERTimbau real no implementa. Por eso el autor incluye un PLT para comparar e intervenciones sobre el modelo original.
- El grafo describe un modelo sustituto local (atención y LayerNorms congelados para la frase analizada), no al BERTimbau completo.
- La parte de la predicción que pasa por nodos de error no está explicada por features.
- Las features no tienen rótulo automático: cualquier interpretación semántica debe validarse manualmente.
- Riesgo de features muertas elevado en las capas altas: 34.9 % en la capa 9, 32.6 % en la capa 10 y 41.1 % en la capa 11.
- El modelo base no está incluido; si se carga solo el transcoder sin el BERTimbau original no se pueden ejecutar las intervenciones causales.
- Licencia MIT de los pesos, pero el modelo base se distribuye también con MIT; el dataset de entrenamiento (Wikipedia en portugués) es CC BY-SA 3.0 y GFDL, por lo que conviene conservar atribución si se redistribuye.
- No es un modelo de generación de texto, así que no debe usarse en tareas de IA generativa, agentes ni tool calling.
- El idioma es exclusivamente portugués: no se garantiza comportamiento con otros idiomas.
- Descargas y likes registrados en el momento de la consulta: 0 y 0; el repositorio es reciente (creado el 2026-12-30).

## Enlaces

- Hugging Face: https://huggingface.co/iamdiegosanches/bertimbau-clt
- Modelo base: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Repositorio de trazado de circuitos para BERTimbau: https://github.com/iamdiegosanches/bertimbau-circuit-tracer
- Librería de referencia del algoritmo: https://github.com/decoderesearch/circuit-tracer
- Dataset de entrenamiento: `wikimedia/wikipedia`, configuración `20231101.pt`
- Referencia del método: grafos de atribución con cross-layer transcoders (Anthropic, 2025)
- Referencia de BERTimbau: Souza, Nogueira y Lotufo, "BERTimbau: pretrained BERT models for Brazilian Portuguese", BRACIS 2020
