# nchapman/GLiDE-2B-W4A16-HGPTQ

## Resumen

GLiDE-2B-W4A16-HGPTQ es una versión cuantizada a 4 bits del modelo fastino/GLiDE-2B, un modelo de decisión (decision model) de 2B parámetros desarrollado por Fastino Labs. No es un modelo generativo de texto al uso: está diseñado para realizar clasificación calibrada y enrutamiento (routing) en un único paso forward, sin decodificación autoregresiva, lo que lo orienta a tareas de latencia muy baja como la clasificación zero-shot y la toma de decisiones estructuradas.

La cuantización la firma nchapman y emplea GPTQ con transformada de Hadamard (HGPTQ) en formato W4A16 (pesos de 4 bits, activaciones de 16 bits) bajo el ecosistema compressed-tensors. El resultado reduce el peso en VRAM de 3,51 GiB en BF16 a 1,63 GiB en disco (factor 2,15×), lo que permite ejecutarlo en GPUs de 4 GB o más. La cabeza de decisión (`readout.safetensors`) se mantiene en BF16 exacto para preservar probabilidades calibradas, y el autor reporta un 100,00% de acuerdo top-1 en decisiones y una similitud coseno de logits de 0,9991 frente al modelo base de 16 bits.

El modelo está optimizado para el servidor warp34, que expone endpoints sin decodificación (`/v1/decisions` y `/v1/systemone`). Su relevancia actual radica en ofrecer inferencia de clasificación calibrada de bajo coste en hardware de consumo, un nicho distinto al de los LLM generativos y útil para pipelines de enrutamiento y filtrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5) con cabeza de decisión; cuantización GPTQ con Hadamard |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), GPTQ + Hadamard, compressed-tensors; cabeza readout en BF16 exacto |
| Idiomas soportados | no disponible |
| Licencia | fastino-community (licencia "other" con nombre fastino-community) |
| Formato de pesos | safetensors (transformers, compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia qwen3_5 con unos 1,88B parámetros, adaptado por Fastino Labs como modelo de decisión: en lugar de generar texto token a token, produce una salida de clasificación calibrada en un único paso forward. La variante aquí descrita no reentrena el modelo, sino que cuantiza el backbone a 4 bits mediante GPTQ con transformada de Hadamard (HGPTQ) y formato W4A16, manteniendo la cabeza de decisión (`readout.safetensors`) en BF16 exacto para conservar la calibración de las probabilidades.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación técnica de esta versión concreta es la cuantización W4A16 con Hadamard, que según el autor preserva el 100,00% de acuerdo top-1 en decisiones y una similitud coseno de logits de 0,9991 respecto al modelo de 16 bits, además de estar optimizada para el servidor warp34 con endpoints sin decodificación.

## Capacidades

- Clasificación zero-shot calibrada en un único paso forward, sin decodificación autoregresiva.
- Enrutamiento (routing) de consultas y toma de decisiones estructuradas mediante los endpoints `/v1/decisions` y `/v1/systemone` de warp34.
- Producción de probabilidades calibradas gracias a la cabeza readout en BF16 exacto.
- Procesamiento image-text-to-text según los tags del repositorio (capacidad multimodal declarada en metadatos).
- Inferencia de baja latencia orientada a clasificación, no a generación de texto libre.
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas o generación de código en la información disponible.

## Casos de uso

- Enrutamiento de consultas en pipelines de atención al cliente: el modelo clasifica cada mensaje entrante en una categoría (facturación, soporte técnico, reclamación) en un solo paso forward, lo que permite derivar al agente o cola adecuada con latencia mínima.
- Filtrado y moderación de contenido: clasificación zero-shot calibrada de textos o pares imagen-texto en categorías de riesgo, aprovechando las probabilidades calibradas para fijar umbrales de decisión.
- Clasificación de tickets y correos en sistemas de gestión: asignación automática de etiquetas y prioridad en un único forward, adecuado para volúmenes altos donde la latencia importa.
- Detección de intención en asistentes conversacionales: determinar la intención del usuario antes de invocar un LLM generativo, reduciendo coste y latencia del sistema global.
- Enrutamiento de modelos (model routing): decidir qué modelo o endpoint debe atender una petición según su dificultad o dominio, usando la salida calibrada como señal de confianza.
- Despliegue en hardware de consumo o edge: al ocupar 1,63 GiB en disco y caber en GPUs de 4 GB, permite clasificación calibrada en estaciones de trabajo modestas o dispositivos con recursos limitados mediante warp34.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de fidelidad de la cuantización frente al modelo base BF16:

| Metrica | Valor |
|---|---|
| Acuerdo top-1 en decisiones vs. BF16 | 100,00% |
| Similitud coseno de logits de readout vs. BF16 | 0,9991 |
| Tamano en disco (W4A16) | 1,63 GiB |
| Tamano en disco (BF16) | 3,51 GiB |
| Reduccion de VRAM | 2,15× |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,63 GiB de pesos en W4A16, más overhead de activaciones y runtime; encaja en GPUs de 4 GB o más según el autor.
- GPU recomendadas: cualquier GPU con 4 GB o más; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: servidor warp34 (`warp34 serve nchapman/GLiDE-2B-W4A16-HGPTQ`); compatible con transformers y compressed-tensors. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el modelo está diseñado para inferencia sin decodificación (zero-decode), lo que reduce la latencia frente a modelos generativos, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. Como referencia estructural, se compara con su propio modelo base:

| Modelo | Parametros | Cuantizacion | Tamano en disco | Licencia |
|---|---|---|---|---|
| GLiDE-2B-W4A16-HGPTQ (este) | ~1,88B | W4A16 GPTQ+Hadamard | 1,63 GiB | fastino-community |
| fastino/GLiDE-2B (base) | ~1,88B | BF16 | 3,51 GiB | fastino-community |

No se conocen alternativas de la misma categoría (modelos de decisión de 2B) con datos verificables en la información disponible.

## Limitaciones y advertencias

- Modelo de decisión, no generativo: no está pensado para generar texto libre, código o razonamiento multi-paso; su uso fuera de clasificación y enrutamiento puede dar resultados pobres.
- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo base sin datos de entrenamiento publicados, los sesgos del base se heredan.
- Riesgo de alucinación: menor que en modelos generativos al no producir texto, pero las probabilidades calibradas pueden ser erróneas en dominios fuera de distribución.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles; no se debe asumir cobertura multilingüe.
- Licencia fastino-community: es una licencia "other" con condiciones específicas; es imprescindible revisar el enlace de licencia antes de cualquier uso comercial.
- Dependencia de warp34: las ventajas de despliegue (endpoints sin decodificación) están ligadas a ese servidor; el soporte en otros runtimes no está garantizado.
- Fidelidad de la cuantización: aunque el autor reporta 100,00% de acuerdo top-1, esta métrica procede de su propia evaluación y no de un benchmark independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nchapman/GLiDE-2B-W4A16-HGPTQ
- Modelo base: https://huggingface.co/fastino/GLiDE-2B
- Licencia: https://huggingface.co/fastino/GLiDE-2B/blob/main/LICENSE
- Servidor warp34: https://github.com/nchapman/warp34
- Laboratorio de cuantización: https://github.com/nchapman/warp34-quant-lab
- Colección de modelos de decisión W4A16-HGPTQ: https://huggingface.co/collections/nchapman/decision-models-w4a16-hgptq-6b05056dfe6ebb9a6d419809
- Informe técnico: TECHNICAL.md (referenciado en la model card, dentro del repositorio)
