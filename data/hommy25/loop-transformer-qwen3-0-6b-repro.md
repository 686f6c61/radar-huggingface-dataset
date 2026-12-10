# hommy25/loop-transformer-qwen3-0.6B-repro

## Resumen

LoopRes Qwen3-0.6B es un checkpoint de investigación publicado por el usuario independiente hommy25 que aplica la técnica LoopRes (looped transformers con residuales de atención) sobre el modelo base Qwen/Qwen3-0.6B-Base. El modelo no es un checkpoint oficial: reproduce a escala 0.6B un método descrito en el paper LoopRes (arXiv 2611.31094), cuyo backbone más pequeño reportado es Qwen3-1.7B, y lo compara contra una línea base SFT entrenada con los mismos datos y el mismo presupuesto de pasos.

La propuesta central es que reejecutar un subconjunto de capas (el "core") varias veces añade capacidad de razonamiento sin añadir parámetros. El checkpoint conserva 596.267.008 parámetros (los mismos que el base) y logra, según la model card, una mejora media de +7,71 puntos (+36,5 % relativo) sobre la línea base SFT en una suite de siete benchmarks de matemáticas y código.

Es relevante ahora porque documenta un resultado reproducible a escala pequeña con código y datos publicados, lo que permite a desarrolladores e investigadores experimentar con arquitecturas looped en hardware de consumo. La model card advierte que las puntuaciones absolutas son bajas (0,6B está muy por debajo del backbone más pequeño del paper) y que dos de los siete benchmarks (AIME 2025 y AIME 2026) no alcanzan significación estadística individual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoopResForCausalLM (transformer looped con residuales de atención), 28 capas |
| Parámetros totales | 596.267.008 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; el empaquetado de datos usa 16.384 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-0.6B-Base |
| Split prelude / core / coda | 7 / 14 / 7 capas |
| Bucles | steps=3, loop_layers=[7, 21] |
| Residuales de atención | attn_res_blocks=2, previous_step=1 |
| Hidden size | 1024 |
| Cabezas de atención | 16 cabezas / 8 KV heads |
| Dataset de entrenamiento | oahzxl/LoopRes-Qwen3-SFT (split Qwen3-235B-A22B, 572.442 preguntas) |
| Tamaño del repo | 2,4 GB |
| Descargas | 119 |
| Likes | 3 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B-Base y reorganiza sus 28 capas en tres tramos: prelude (7 capas), core (14 capas) y coda (7 capas). Las 14 capas del core se ejecutan tres veces (steps=3), de modo que el cómputo efectivo equivale a 56 pasadas de capa sin añadir un solo parámetro. Cada par (capa, paso) mantiene su propia capa de KV-cache (28 + 2×14 = 56 en total), por lo que el coste extra es de caché, no de pesos.

La innovación técnica son los residuales de atención. Con attn_res_blocks=2, las 14 capas del core forman dos bloques de 7, y con previous_step=1 una lectura ve el prelude, los dos bloques del paso inmediatamente anterior y los bloques ya completados del paso actual. Cada subcapa lee dos veces: sobre la ventana antes de la atención y sobre la ventana más la suma de actualizaciones en curso del bloque antes del MLP. Cada fuente lleva una clave estática, de forma que la lectura se calcula como αₛ = softmaxₛ(q · RMSNorm(vₛ) + q_loop,step · k(s)) y x = Σₛ αₛ vₛ. Según la model card, se usa `loopres/model.py` del repositorio oficial sin cambios en las matemáticas del bucle, el kernel de lectura ni la función de pérdida.

El entrenamiento emplea el dataset oahzxl/LoopRes-Qwen3-SFT, en concreto el split generado por Qwen3-235B-A22B: 572.442 preguntas de matemáticas y código respondidas con thinking activado. El preprocesado usa los scripts oficiales `scripts.download_data` y `scripts.prepare_data`, que empaquetan cada documento en secuencias de 16.384 tokens. La línea base SFT de comparación se entrenó con los mismos datos empaquetados y el mismo schedule; solo difiere el bucle.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático: resolución de problemas de competición (AIME, AMC, OlympiadBench, MATH-500).
- Generación de código: resolución de problemas de programación evaluados con HumanEval+ y MBPP+.
- Modo thinking: el dataset de entrenamiento se generó con thinking activado, por lo que el modelo está expuesto a ese formato de respuesta.
- Razonamiento multi-paso: el bucle de tres pasos sobre el core está diseñado para iterar representaciones internas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Visión y audio: no soportados.

## Casos de uso

- Investigación en arquitecturas looped: el repositorio incluye tanto el checkpoint looped como la línea base SFT en `sft/`, lo que permite reproducir la comparación con el mismo código y datos y estudiar el efecto del bucle de forma aislada.
- Experimentación en hardware de consumo: con 596 millones de parámetros y pesos safetensors, el modelo cabe en GPUs consumer y sirve como banco de pruebas de bajo coste para técnicas de razonamiento iterativo antes de escalar a 1.7B o 2B.
- Evaluación de técnicas de ahorro de parámetros: útil para comparar el coste en KV-cache frente al coste en pesos en despliegues con presupuesto de memoria ajustado.
- Generación de código asistida en entornos de investigación: puede integrarse en pipelines de evaluación tipo EvalPlus para medir regresiones en HumanEval+ y MBPP+ al cambiar la configuración del bucle.
- Docencia y formación: ejemplo práctico de modificación arquitectónica sobre un transformer estándar con código oficial reutilizado, adecuado para cursos de arquitecturas eficientes.
- Reproducción de resultados académicos: el checkpoint complementario de 2B reproduce el backbone del paper con 63,9 frente a 64,1 reportado, y este de 0.6B permite estudiar el comportamiento del método por debajo de la escala mínima del paper.
- Prototipado de razonamiento matemático de bajo coste: para problemas de nivel AMC o MATH-500 donde no se requiere precisión de frontera, con la advertencia de que las tasas absolutas son bajas.

## Benchmarks y rendimiento

Resultados reportados en la model card. La línea base SFT usa los mismos datos, el mismo presupuesto de pasos y el mismo protocolo de evaluación; solo difiere el bucle.

| Benchmark | Muestras | SFT (0.6B) | LoopRes (0.6B) | Δ |
|---|---|---|---|---|
| AIME 2025 | 16 | 1,46 | 3,96 | +2,50 |
| AIME 2026 | 16 | 0,42 | 2,71 | +2,29 |
| AMC 2023 | 16 | 21,72 | 30,78 | +9,06 |
| OlympiadBench | 1 | 16,30 | 26,22 | +9,93 |
| MATH-500 | 1 | 46,00 | 58,40 | +12,40 |
| HumanEval+ | 4 | 29,12 | 38,41 | +9,30 |
| MBPP+ | 2 | 32,80 | 41,27 | +8,47 |
| Media de siete benchmarks | — | 21,12 | 28,82 | +7,71 (+36,5 % relativo) |

El bootstrap pareado sobre preguntas (4.000 remuestreos) da intervalos de confianza al 95 % estrictamente por encima de cero para AMC 2023, OlympiadBench, MATH-500, HumanEval+ y MBPP+. Los dos intervalos de AIME tocan cero (30 problemas cada uno y ambos modelos cerca del suelo), por lo que son direccionalmente positivos pero no significativos individualmente. La model card atribuye las puntuaciones absolutas bajas a que 0.6B está muy por debajo del backbone más pequeño del paper y señala que, en los problemas más difíciles, ambos modelos consumen la mayor parte del presupuesto de 32k tokens sin converger.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,2 GB en fp16 para los pesos (596M parámetros); en cuantización de 8 bits aproximadamente 0,6 GB y en 4 bits alrededor de 0,3 GB, más el coste de KV-cache.
- Coste de KV-cache: el bucle triplica las capas de caché del core (56 capas de caché frente a 28), por lo que la memoria de caché por token es mayor que la de un transformer de 28 capas equivalente.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente para los pesos; para lotes grandes o contextos largos conviene 8-16 GB (RTX 3060, RTX 4060 Ti, RTX 4090). En数据中心, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs consumer modernas, incluso en cuantización de 4 bits en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con `LoopResForCausalLM` (carga en el directorio raíz) y `Qwen3ForCausalLM` para la línea base en `sft/`; el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento reportado | Disponibilidad |
|---|---|---|---|---|---|
| LoopRes Qwen3-0.6B (este) | 596M | no disponible (datos a 16k) | Apache 2.0 | Media de siete benchmarks: 28,82 | Hugging Face, 119 descargas |
| LoopRes Qwen3-1.7B repro (hommy98) | no disponible | no disponible | no disponible | Media de siete benchmarks: 55,4 (paper: 55,8) | Hugging Face |
| LoopRes Qwen3.5-2B repro (hommy98) | no disponible | no disponible | no disponible | 63,9 (paper: 64,1) | Hugging Face |
| Qwen3-0.6B-Base (modelo base) | 596M | no disponible | Apache 2.0 | Sin datos en esta ficha | Hugging Face oficial |

La comparación más directa es con los dos checkpoints complementarios del mismo autor: el de 1.7B reproduce el backbone más pequeño del paper y el de 2B reproduce uno de los backbones originales. Este de 0.6B queda por debajo de la escala mínima del paper y sus puntuaciones absolutas son considerablemente inferiores, aunque la mejora relativa frente a su línea base SFT es consistente. No se dispone de datos de benchmarks del Qwen3-0.6B-Base original en la información proporcionada.

## Limitaciones y advertencias

- No es un checkpoint oficial: el paper no reporta resultados a 0.6B y el autor declara explícitamente que no hace afirmaciones más allá de lo medido.
- Puntuaciones absolutas bajas: la media de 28,82 en siete benchmarks refleja un modelo de 0,6B; no es adecuado para producción que requiera precisión matemática o de código alta.
- Significación estadística parcial: las mejoras en AIME 2025 y AIME 2026 no son individualmente significativas (intervalos que tocan cero con 30 problemas por benchmark).
- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Qwen3-0.6B-Base y de un dataset generado por Qwen3-235B-A22B, puede heredar sesgos de ambos.
- Riesgo de alucinación: no cuantificado en la información proporcionada; esperable en un modelo de este tamaño, especialmente en problemas de competición donde el presupuesto de tokens se agota sin converger.
- Limitación de idioma: solo inglés según el campo language de la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser una reproducción no oficial conviene verificar la licencia del modelo base Qwen3-0.6B-Base y del dataset oahzxl/LoopRes-Qwen3-SFT antes de un despliegue comercial.
- Coste de caché: el bucle duplica las capas de KV-cache del core, lo que incrementa la memoria por token en contextos largos respecto a un transformer de 28 capas.
- Compatibilidad de despliegue: requiere la clase `LoopResForCausalLM`; el soporte en motores de inferencia de alto rendimiento (vLLM, llama.cpp, TGI) no está confirmado en la información disponible.
- Madurez: 119 descargas y 3 likes indican un uso muy limitado; no hay evidencia de validación independiente fuera del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hommy25/loop-transformer-qwen3-0.6B-repro
- Paper LoopRes: https://arxiv.org/abs/2611.31094
- Código oficial LoopRes: https://github.com/NUS-HPC-AI-Lab/LoopRes
- Dataset de entrenamiento: https://huggingface.co/datasets/oahzxl/LoopRes-Qwen3-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Reproducción complementaria Qwen3-1.7B: https://huggingface.co/hommy98/loop-transformer-qwen3-1.7B-repro
- Reproducción complementaria Qwen3.5-2B: https://huggingface.co/hommy98/loop-transformer-qwen3.5-2B-repro
