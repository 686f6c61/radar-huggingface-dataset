# ikimyaii/Mamba-1.3B-semi-structured-EHWS-30pct

## Resumen

Mamba-1.3B-semi-structured-EHWS-30pct es una variante podada del modelo de espacio de estados Mamba-1.3B-100B, publicado por el usuario ikimyaii en Hugging Face. Se trata de un checkpoint de investigación que aplica poda semi-estructurada al 30% sobre las capas lineales del modelo base, manteniendo exactamente el mismo número de pesos no nulos en cada fila de cada capa podada. El objetivo es reducir el coste computacional y de memoria en inferencia sin degradar de forma apreciable la calidad del modelo original.

El modelo parte de fla-hub/mamba-1.3B-100B, un Mamba de 1.334 millones de parámetros entrenado sobre 100.000 millones de tokens, y le aplica una metodología de poda en dos fases: una fase local tipo ALPS que minimiza el error de reconstrucción por capa, y una fase global basada en ADMM sobre la pérdida de entropía cruzada y destilación de conocimiento. El resultado es un modelo con una esparsidad medida de 0,2999 y un rendimiento en tareas zero-shot prácticamente idéntico al denso (media de 0,4356 frente a 0,4350).

La relevancia de esta ficha es doble: por un lado, documenta una técnica de compresión aplicable a arquitecturas SSM (state space models) más allá de los transformers; por otro, sirve como referencia para evaluar si la poda semi-estructurada es una vía viable para desplegar modelos Mamba en hardware con restricciones de memoria. El checkpoint es de uso experimental: no declara licencia, idiomas ni pipeline, y su autor no ofrece garantías de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (state space model, SSM selectivo) |
| Parametros totales | 1.334.740.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | fla-hub/mamba-1.3B-100B |
| Esparsidad | 30% semi-estructurada (0,2999 medida) |
| Tamano del repo | 5,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mamba del checkpoint base: un SSM selectivo con parámetros dependientes de la entrada (A, B, C, Δ) y bloques que combinan proyecciones lineales (`in_proj`, `x_proj`, `out_proj`) con una convolución 1D y una proyección `dt_proj`. Sobre esa estructura, el autor aplica poda semi-estructurada al 30% en todas las capas lineales de los bloques, manteniendo densos `dt_proj` (aproximadamente el 2% de los pesos lineales de cada bloque), `conv1d`, `A_log`, `D`, los embeddings y la `lm_head`. La poda es por filas: cada fila conserva el mismo número de pesos no nulos (el 70% superior), lo que garantiza equilibrio de trabajo por fila en hardware que explote esparsidad estructurada.

El entrenamiento de poda sigue dos fases. La primera es local, al estilo ALPS: cada capa se poda directamente al 30% minimizando el error de reconstrucción `||(W - W0) X||^2`, con matrices de Hessian calculadas a partir de secuencias de calibración de C4. La segunda es global: ADMM sobre la pérdida de entropía cruzada más destilación de conocimiento del modelo denso, con paso Z basado en Diag(H), 128 rondas de 32 pasos, learning rate 0,0006, lambda constante de 0,01, Adam con beta2 0,95 y semilla 0. Los datos son las 32.768 secuencias de C4 de 2.048 tokens que usa el código oficial de ELSA, tokenizadas con el tokenizador del modelo (`fla-hub_hgrn-1.3B-100B`), cada una vista una sola vez. El run completo, incluida la evaluación, tardó 4,19 horas en una A100 de 40 GB.

## Capacidades

- Generación de texto autoregresiva: el modelo es un LM causal entrenado sobre 100.000 millones de tokens en su versión densa.
- Razonamiento y conocimiento general: mantiene las capacidades del denso, con una media zero-shot de 0,4356 en el conjunto de tareas evaluado.
- Capacidades multilingües: no disponibles; el modelo base se entrenó presumiblemente sobre C4 en inglés y no se declaran idiomas.
- Tool calling y function calling: no disponible; no hay evidencia de entrenamiento específico para ello.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.
- Visión y audio: no soportados.
- Eficiencia de inferencia: la esparsidad semi-estructurada por filas permite, en principio, kernels con equilibrio de carga por fila, aunque el repo no incluye kernels específicos.

## Casos de uso

- Investigación en compresión de modelos SSM: este checkpoint sirve como referencia para reproducir y comparar técnicas de poda semi-estructurada sobre Mamba, ya que el autor documenta la metodología y los resultados con detalle.
- Evaluación de esparsidad en hardware: al mantener el mismo número de no nulos por fila, el modelo es adecuado para probar kernels que exploten esparsidad estructurada y medir el equilibrio de carga real en GPU.
- Generación de texto de bajo coste en entornos con memoria limitada: la reducción del 30% en pesos lineales podados permite, en teoría, ajustar el modelo en GPUs con menos VRAM que el denso, aunque el repo no ofrece cifras de memoria.
- Baseline para destilación de conocimiento: el proceso ADMM con KD puede reutilizarse como referencia para entrenar variantes más pequeñas de Mamba.
- Estudio de degradación por poda: la comparación de perplejidad y zero-shot entre denso y podado permite analizar qué tareas son más sensibles a la compresión.
- Prototipado de pipelines de evaluación con lm-evaluation-harness: el autor publica el `results.json` completo, lo que facilita la reproducibilidad en entornos de investigación.

## Benchmarks y rendimiento

Perplejidad con el protocolo de evaluación de ELSA, en bf16 (Mamba desborda en fp16), ejecución única:

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (base) | 10,03 | 14,12 |
| Este modelo (30% podado) | 11,80 | 14,30 |

Precisión zero-shot con lm-evaluation-harness:

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2329 | 0,2449 |
| arc_easy | 0,5644 | 0,5450 |
| boolq | 0,6040 | 0,6006 |
| hellaswag | 0,3898 | 0,3842 |
| openbookqa | 0,1980 | 0,2020 |
| rte | 0,5343 | 0,5379 |
| winogrande | 0,5217 | 0,5343 |
| Media | 0,4350 | 0,4356 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repo; el modelo base de 1,3B en bf16 requiere aproximadamente 2,7 GB de pesos, y este checkpoint, al mantener la misma estructura de tensores, ocupa un espacio similar en almacenamiento (repo de 5,3 GB, probablemente por incluir checkpoints intermedios).
- GPU recomendadas: una A100 de 40 GB fue suficiente para el run de poda completo; para inferencia, cualquier GPU con al menos 4-6 GB de VRAM libre debería poder cargar los pesos en bf16, aunque no se han publicado mediciones.
- Cabe en GPU de consumo: probablemente sí en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, pero no hay cifras oficiales.
- Opciones de despliegue: el autor indica cargar con `flash-linear-attention` instalado (`import fla`) y `AutoModelForCausalLM.from_pretrained(...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y es poco probable que estos últimos soporten Mamba con esparsidad sin kernels específicos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Esparsidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mamba-1.3B-semi-structured-EHWS-30pct | 1.334 M | no disponible | 30% semi-estructurada | no disponible | Hugging Face |
| fla-hub/mamba-1.3B-100B (denso) | 1.334 M | no disponible | 0% | no disponible | Hugging Face |
| Mamba-2.8B (original) | 2.800 M | no disponible | 0% | Apache 2.0 (original) | Hugging Face |

La comparación con alternativas densas de la misma familia muestra que este checkpoint es el único de la comparativa con poda semi-estructurada documentada. No se dispone de datos de otros modelos podados de Mamba para comparar rendimiento bajo la misma metodología.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si el uso comercial está permitido; hay que contactar con el autor o asumir riesgo.
- Idiomas no declarados: el modelo base se entrenó presumiblemente en inglés (C4), y no hay evidencia de capacidades multilingües.
- Contexto no documentado: se desconoce la longitud máxima de contexto soportada; el entrenamiento usó secuencias de 2.048 tokens, pero no se confirma el límite en inferencia.
- Riesgo de alucinación: inherente a los LM causales; no se han publicado evaluaciones de factualidad.
- Sesgos: no se han documentado análisis de sesgo; el modelo hereda los del corpus C4.
- Dependencia de `flash-linear-attention`: sin esa librería, la carga puede fallar o requerir adaptaciones.
- Esparsidad no explotada por defecto: aunque la estructura es equilibrada por filas, el repo no incluye kernels que aprovechen la esparsidad; sin ellos, el ahorro real en cómputo es nulo y solo se reduce el almacenamiento.
- Ejecución única: los resultados de benchmarks provienen de una sola ejecución, sin intervalos de confianza ni múltiples semillas.
- Modelo de investigación: sin pipeline declarado, sin descargas ni likes, y sin garantías de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/Mamba-1.3B-semi-structured-EHWS-30pct
- Modelo base: https://huggingface.co/fla-hub/mamba-1.3B-100B
- Librería flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- Paper de Mamba: https://arxiv.org/abs/2312.00752
- Repositorio de ELSA (referencia metodológica citada por el autor): no disponible en la información proporcionada
- Paper de ALPS (referencia metodológica citada por el autor): no disponible en la información proporcionada
