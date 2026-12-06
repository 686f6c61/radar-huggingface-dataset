# mpnikhil/dev-0.4b

## Resumen

Dev-0.4b es un modelo de decisión bidireccional de 396,9 millones de parámetros desarrollado por el usuario mpnikhil y publicado en Hugging Face bajo licencia Apache 2.0. Está construido sobre la arquitectura ModernBERT-large y no es un modelo generativo: no produce texto token a token, sino que resuelve tareas de clasificación, verificación booleana y puntuación ordinal en un único pase hacia delante. Su propósito es convertir entradas no estructuradas (tickets de soporte, pares pregunta-respuesta, reseñas) en salidas estructuradas (categorías, sí/no, escalas de 1 a 5).

La propuesta técnica es un contraste deliberado con los modelos de decisión basados en decodificadores causales, como el kev-0.5b de Jared Palmer. Dev argumenta que una tarea de clasificación no necesita generación autoregresiva y que la atención bidireccional sin máscara triangular permite que las opciones candidatas se condicionen mutuamente dentro del mismo contexto. El modelo declara una ventana de contexto nativa de 8k tokens y una latencia de aproximadamente 27,6 ms en Apple Silicon MPS y unos 10 ms en CUDA FP16 con SDPA.

El modelo está orientado exclusivamente al inglés y su relevancia actual reside en la combinación de tres decisiones: un cabezal dinámico que acepta las opciones como texto en el prompt (mecanismo inspirado en GLiNER), calibración post-hoc mediante temperature scaling por lectura, y una latencia de un solo pase que lo hace apto para enrutamiento en línea de alto volumen. El repositorio ocupa 1,6 GB y acumula 105 descargas y 5 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional ModernBERT-large (28 capas) |
| Parámetros totales | 396.880.897 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8k tokens (ventana nativa declarada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Librería | transformers |
| Tareas | routing categórico, verificación booleana, scoring ordinal |
| Cabezal | 2 capas, opciones dinámicas en el prompt (estilo GLiNER) |
| Calibración | temperature scaling por lectura (Guo et al., 2017) |
| Latencia declarada | ~27,6 ms en MPS (M1 Max), ~10 ms en CUDA FP16 SDPA |
| Tamaño del repositorio | 1,6 GB |

## Arquitectura y entrenamiento

Dev-0.4b emplea un encoder ModernBERT-large con atención bidireccional nativa en las 28 capas, sin máscara causal inferior. Esto permite que, cuando las opciones candidatas se escriben en el contexto, cada una pueda atender a las demás, lo que según el autor elimina el sesgo de posición y de recencia típico de los decodificadores causales. El modelo se ejecuta sobre kernels SDPA fusionados con `mask=None` tanto en CUDA como en Apple Silicon MPS.

Sobre el encoder se sitúa un único cabezal de elección de 2 capas que evalúa dinámicamente las opciones proporcionadas en el prompt, en lugar de fijarlas en los pesos. Las tres tareas se unifican como clasificación: el routing clasifica sobre N categorías, la verificación sobre dos opciones (`No`, `Yes`) y la puntuación sobre niveles ordenados de 1 a 5 tomando el valor esperado. Documento y candidatos se procesan en un solo pase hacia delante.

El ajuste posterior incluye temperature scaling por lectura, ajustado sobre datos de validación minimizando NLL. Las temperaturas publicadas son 1,3575 para la lectura booleana, 4,2542 para la categórica y 3,7097 para la ordinal. Los datasets citados en la model card son PolyAI/banking77, google/boolq, code_search_net y yelp_review_full. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del corpus ni si se emplearon RLHF o DPO.

## Capacidades

- Enrutamiento de intención multiclase: clasificación sobre un conjunto arbitrario de categorías definidas en el prompt.
- Verificación booleana: respuesta sí/no sobre un documento y una afirmación.
- Puntuación ordinal: asignación de una escala de 1 a 5 con cálculo del valor esperado.
- Opciones dinámicas: las categorías no están fijadas en los pesos y pueden cambiarse en tiempo de inferencia.
- Condicionamiento mutuo de candidatos: la atención bidireccional permite que las opciones se comparen entre sí.
- Reranking de recuperación de código: capacidad secundaria evaluada sobre CodeSearchNet con NDCG@10.
- Calibración de probabilidades: temperaturas ajustadas por lectura para reducir la sobreconfianza.
- Inferencia de un solo pase: sin bucle de generación de tokens.
- Contexto de 8k tokens para documentos largos.
- No soporta generación de texto libre, tool calling, agentes multi-paso, visión ni audio según la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica una consulta entrante entre decenas de intenciones definidas en el prompt; con un 91,33% de top-1 y un 98,67% de top-3 en Banking77, es adecuado para derivar a colas especializadas y usar el top-3 como fallback cuando la confianza es baja.
- Verificación de respuestas en pipelines RAG: dado un documento recuperado y una afirmación, el modelo emite una decisión booleana calibrada (ECE de 0,077 en BoolQ tras calibración), lo que permite descartar respuestas no sustentadas antes de mostrarlas al usuario.
- Moderación y triaje de reseñas: la lectura ordinal asigna una puntuación de 1 a 5 con un MAE declarado de 0,4017, útil para priorizar revisiones manuales sobre las valoraciones más extremas.
- Clasificación de alta frecuencia y baja latencia: con aproximadamente 10 ms por pase en CUDA FP16, puede procesar lotes grandes en servicios de ingesta o etiquetado masivo sin coste de generación autoregresiva.
- Reranking en búsqueda de código: el modelo ordena candidatos recuperados por un sistema léxico; el autor reporta 0,8203 frente a 0,7652 de NDCG@10 sobre CodeSearchNet, lo que lo hace apto como segunda etapa de un pipeline de recuperación.
- Etiquetado de datos para entrenamiento: al aceptar categorías arbitrarias en el prompt, puede usarse para preetiquetar corpus con taxonomías que cambian por proyecto sin reentrenar el cabezal.
- Encaminamiento multilingüe: no recomendado de forma directa, ya que el modelo está entrenado solo en inglés; requeriría traducción previa o ajuste adicional.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Tarea | Métrica | Dev-0.4b | Kev-0.5B (referencia del autor) |
|---|---|---|---|---|
| Banking77 | Routing de 77 intenciones | Top-1 accuracy | 0,9133 | 0,860 |
| Banking77 | Routing de 77 intenciones | Top-3 recall | 0,9867 | no disponible |
| Google BoolQ | Verificación de lectura | Accuracy | 0,852 | 0,753 |
| Yelp Review Full | Puntuación de 5 estrellas | Exact accuracy | 0,6267 | 0,553 |
| Yelp Review Full | Puntuación de 5 estrellas | MAE | 0,4017 | no disponible |
| CodeSearchNet (test) | Reranking de código | NDCG@10 | 0,8203 | 0,7652 (BM25) |

Calibración declarada sobre benchmarks externos:

| Benchmark (lectura) | ECE bruto → calibrado | Accuracy |
|---|---|---|
| Google BoolQ (booleana, n=500) | 0,103 → 0,077 | 0,852 → 0,852 |
| Banking77 (categórica, n=300) | 0,075 → 0,055 | 0,913 → 0,913 |
| Yelp (ordinal, n=300) | 0,318 → 0,155 | 0,627 → 0,627 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 0,8 GB solo para pesos (396,9 M de parámetros), más activaciones y buffers; cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU con soporte de SDPA, incluidas RTX 3060/4060/4090, A100 y H100; el modelo es lo bastante pequeño como para no requerir aceleradores de datacenter.
- Apple Silicon: el autor reporta 27,6 ms por pase en M1 Max mediante MPS.
- Latencia declarada: aproximadamente 10 ms por pase en CUDA FP16 con SDPA.
- Despliegue: compatible con transformers y con el ecosistema de endpoints de Hugging Face (tag `endpoints_compatible`); no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, y al no ser un modelo generativo las herramientas orientadas a decodificación no aplican de forma directa.
- Throughput: no disponible de forma agregada; puede estimarse a partir de la latencia por pase y del tamaño de lote soportado por la GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto | Banking77 top-1 | BoolQ | Licencia |
|---|---|---|---|---|---|---|
| Dev-0.4b | 396,9 M | ModernBERT-large bidireccional | 8k | 0,9133 | 0,852 | Apache 2.0 |
| Kev-0.5B | ~0,5 B (Qwen2.5-0.5B congelado + LoRA de 9,3 M) | Decoder causal | no disponible | 0,860 | 0,753 | no disponible |
| Jev (TypeSafe) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| ModernBERT-large base | ~395 M | Encoder bidireccional | 8k | no disponible | no disponible | Apache 2.0 |

La comparación con Kev-0.5B procede de la propia model card del autor y no ha sido verificada de forma independiente. Jev se menciona como trabajo previo en la misma línea, pero no se aportan métricas comparables.

## Limitaciones y advertencias

- Solo inglés: no se declara soporte multilingüe; su uso en otros idiomas requiere traducción previa o ajuste.
- No es un modelo generativo: no puede producir texto libre, mantener conversaciones ni ejecutar tool calling.
- Sesgos: no se documenta ningún análisis de sesgo demográfico, lingüístico o de dominio; al entrenarse sobre datos de atención al cliente, reseñas y código, puede heredar sesgos de esas fuentes.
- Alucinación: el riesgo no se manifiesta como texto inventado, sino como clasificaciones erróneas con alta confianza; la calibración reduce la sobreconfianza, pero el ECE calibrado en Yelp sigue siendo 0,155.
- Benchmarks no verificados: todos los resultados de la model index están marcados como `verified: false` y proceden del autor.
- Contexto: la ventana de 8k es amplia para clasificación, pero las opciones y el documento comparten ese presupuesto.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets citados si se redistribuyen derivados.
- Madurez: 105 descargas y 5 likes indican adopción muy limitada; no hay evidencia de uso en producción a escala.
- Reproducibilidad: no se detallan hiperparámetros de entrenamiento, composición del dataset ni número de tokens, lo que dificulta replicar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mpnikhil/dev-0.4b
- Paper de atención (Attention Is All You Need): https://arxiv.org/abs/1706.03762
- Paper de ModernBERT: https://arxiv.org/abs/2412.13663
- Paper de calibración (On Calibration of Modern Neural Networks, Guo et al. 2017): https://arxiv.org/abs/1706.04599
- Paper de GLiNER (referencia del mecanismo de opciones dinámicas): https://arxiv.org/abs/2311.01079
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Dataset Google BoolQ: https://huggingface.co/datasets/google/boolq
- Dataset Yelp Review Full: https://huggingface.co/datasets/yelp_review_full
- Dataset CodeSearchNet: https://huggingface.co/datasets/code_search_net
