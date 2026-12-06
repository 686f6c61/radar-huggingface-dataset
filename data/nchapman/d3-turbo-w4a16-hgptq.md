# nchapman/d3-turbo-W4A16-HGPTQ

## Resumen

d3-turbo-W4A16-HGPTQ es una cuantización de 4 bits del modelo vllm-sr/d3-turbo, un modelo de decisión multimodal de aproximadamente 27.000 millones de parámetros desarrollado por el equipo de vLLM Semantic Router. El modelo original está disenado para clasificación sin decodificación (zero-decode), enrutamiento y toma de decisiones estructuradas en un único paso forward, lo que lo aleja del paradigma generativo habitual y lo orienta a tareas de inferencia rápida y determinista.

La versión aquí descrita ha sido cuantizada por nchapman mediante GPTQ con transformada de Hadamard (HGPTQ) en esquema W4A16, reduciendo el peso en VRAM de 48,59 GiB en BF16 a 14,69 GiB en disco, un factor de 3,31×. Esta reducción permite ejecutar el modelo en GPUs de consumo de 24 GB como la RTX 3090 o la RTX 4090, algo inviable con los pesos originales.

El interés actual de esta ficha radica en que combina tres elementos poco frecuentes: cuantización agresiva con preservación exacta de la cabeza de decisión en BF16, compatibilidad con el runtime warp34 para endpoints de decisión, y una arquitectura base etiquetada como qwen3_5 con capacidades multimodales. La model card reporta una coincidencia del 100,00 % en la decisión top-1 y una similitud coseno de logits de 0,9997 frente al modelo base de 16 bits.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta qwen3_5), con cabeza de decisión separada (readout) |
| Parametros totales | 26.085.330.160 (~26,1 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) mediante GPTQ con transformada de Hadamard (HGPTQ) y compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 15,8 GB), con readout.safetensors en BF16 exacto |

## Arquitectura y entrenamiento

El modelo base vllm-sr/d3-turbo se presenta como un modelo de decisión multimodal de 27B perteneciente a la familia "Decision 3.0" de vLLM Semantic Router. La etiqueta de arquitectura qwen3_5 sugiere una base derivada de la familia Qwen 3.5, con un backbone transformer y un codificador de visión, aunque la información proporcionada no detalla la composición exacta de capas, el número de cabezas de atención ni la dimensión oculta.

La innovación principal del modelo no está en el entrenamiento generativo sino en su modo de inferencia: realiza clasificación y enrutamiento en un único paso forward sin decodificación autoregresiva, lo que reduce la latencia de forma drástica en comparación con un LLM que deba generar una respuesta token a token. La cuantización aplicada por nchapman preserva la cabeza de decisión (readout.safetensors) en BF16 exacto mientras cuantiza el backbone y el codificador de visión a 4 bits calibrados, de modo que las probabilidades de salida mantienen su calibración. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación zero-shot y enrutamiento de consultas en un solo paso forward, sin decodificación autoregresiva.
- Toma de decisiones estructuradas mediante endpoints dedicados (`/v1/decisions` y `/v1/systemone`).
- Procesamiento multimodal: incluye codificador de visión, por lo que acepta entradas de imagen además de texto.
- Salida de probabilidades calibradas gracias a la cabeza de decisión preservada en BF16.
- Inferencia de baja latencia orientada a sistemas de enrutamiento semántico (semantic router).
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, agentes ni modo thinking explícito.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Enrutamiento semántico en pasarelas de LLM: el modelo clasifica la consulta entrante y decide a qué modelo o servicio derivarla, aprovechando su clasificación en un solo paso forward para minimizar la latencia añadida al pipeline.
- Clasificación de intenciones en atención al cliente: permite etiquetar tickets o mensajes en categorías predefinidas sin generar texto, lo que reduce coste computacional frente a un LLM generativo.
- Moderación y filtrado de contenido: la salida probabilística calibrada facilita umbrales ajustables para decidir si una entrada requiere revisión o bloqueo.
- Enrutamiento multimodal en aplicaciones con imágenes: al incorporar codificador de visión, puede clasificar consultas que incluyan capturas, diagramas o fotos y dirigirlas al modelo adecuado.
- Despliegue en infraestructura de consumo: con 14,69 GiB en disco y ajuste en GPUs de 24 GB, es viable montar un servicio de clasificación en una sola RTX 4090 o RTX 3090 para entornos de desarrollo o pequeños despliegues.
- Evaluación y experimentación con modelos de decisión: sirve como banco de pruebas para comparar el comportamiento de un modelo de decisión cuantizado frente a su versión BF16, dado el 100 % de acuerdo top-1 reportado.
- Sustitución de clasificadores tradicionales en pipelines de CI/CD: la inferencia determinista y sin decodificación encaja en etapas automatizadas donde se requiere baja latencia y salida estable.

## Benchmarks y rendimiento

La model card reporta únicamente métricas de fidelidad de la cuantización frente al modelo base en BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K u otros).

| Metrica | Resultado |
|---|---|
| Acuerdo top-1 en decisión vs. BF16 | 100,00 % |
| Similitud coseno de logits del readout vs. BF16 | 0,9997 |
| Reducción de VRAM | 3,31× (14,69 GiB en disco vs. 48,59 GiB en BF16) |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,69 GiB para los pesos cuantizados, más overhead de activaciones y contexto; encaja en GPUs de 24 GB.
- GPUs recomendadas: RTX 3090 y RTX 4090 (24 GB) según la model card; para mayor margen de contexto o concurrencia, A100 o H100 de 40/80 GB.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090; no se garantiza en GPUs de 16 GB o menos.
- Opciones de despliegue: runtime warp34 (`warp34 serve nchapman/d3-turbo-W4A16-HGPTQ`), con soporte de endpoints `/v1/decisions` y `/v1/systemone`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada en la información disponible; el formato compressed-tensors y el código personalizado (`custom_code`) sugieren dependencia de herramientas específicas.
- Latencia y throughput: no disponibles de forma numérica; la arquitectura sin decodificación implica latencias muy inferiores a las de un LLM generativo equivalente, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (modelos de decisión sin decodificación) en la documentación proporcionada. La comparación más directa disponible es con su propio modelo base.

| Modelo | Parametros | Contexto | Formato | VRAM | Licencia |
|---|---|---|---|---|---|
| d3-turbo-W4A16-HGPTQ | ~26,1B | no disponible | safetensors W4A16 | ~14,69 GiB | Apache 2.0 |
| vllm-sr/d3-turbo (base) | ~27B | no disponible | BF16 | ~48,59 GiB | Apache 2.0 |

## Limitaciones y advertencias

- La cuantización a 4 bits, aunque reporta un 100 % de acuerdo top-1, puede degradar el rendimiento en entradas fuera de la distribución de calibración; las métricas de fidelidad se refieren a la comparación con el modelo base, no a precisión absoluta en tareas.
- El modelo está orientado a clasificación y decisión, no a generación de texto libre; usarlo como LLM generativo produciría resultados deficientes.
- No se documentan sesgos conocidos, cobertura idiomática ni comportamiento ante entradas adversariales.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas con alta confianza en dominios alejados del entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el código personalizado deben verificarse por separado.
- Dependencia de un runtime específico (warp34) y de código personalizado; la portabilidad a otros motores de inferencia no está garantizada.
- Longitud de contexto no documentada: no se puede asumir una ventana amplia para documentos largos.
- El modelo tiene muy poca tracción (76 descargas, 0 likes) y fue creado en noviembre de 2026, por lo que carece de validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/nchapman/d3-turbo-W4A16-HGPTQ
- Modelo base: https://huggingface.co/vllm-sr/d3-turbo
- Runtime warp34: https://github.com/nchapman/warp34
- Laboratorio de cuantización warp34-quant-lab: https://github.com/nchapman/warp34-quant-lab
- Colección Decision Models (W4A16-HGPTQ): https://huggingface.co/collections/nchapman/decision-models-w4a16-hgptq-6b05056dfe6ebb9a6d419809
- Informe técnico: TECHNICAL.md (referenciado en la model card, sin URL directa disponible)
