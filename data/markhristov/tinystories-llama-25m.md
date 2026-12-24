# markhristov/tinystories-llama-25m

## Resumen

TinyStories Llama From Scratch es un modelo de lenguaje causal de arquitectura tipo Llama entrenado desde cero por el usuario markhristov, con aproximadamente 25,7 millones de parámetros únicos (25.698.816). Emplea los componentes habituales de la familia Llama: RMSNorm, RoPE, atención con consultas agrupadas (GQA) y SwiGLU, con embeddings BPE ligados de vocabulario 4.096. Está preentrenado en PyTorch sobre el conjunto de datos `roneneldan/TinyStories`, en inglés, y su objetivo es generar historias infantiles cortas y coherentes con un presupuesto computacional mínimo.

El modelo es relevante como referencia educativa y de investigación sobre escalado a muy baja escala: demuestra que una arquitectura transformer moderna puede aprender estructura narrativa básica con 25,7 M de parámetros y menos de 51 MB de pesos en bfloat16. Su mejor pérdida de validación es 1,3573 y su perplejidad de validación es 3,89, métricas que indican una modelización razonable del dominio TinyStories, pero no un modelo de propósito general. Es, por tanto, una pieza útil para experimentos de preentrenamiento, ablaciones de arquitectura y despliegues didácticos en hardware muy limitado.

La información disponible no incluye la longitud de contexto, los datos de entrenamiento en número de tokens ni los hiperparámetros de entrenamiento; la ficha los marca como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (RMSNorm, RoPE, Grouped-Query Attention, SwiGLU) |
| Parametros totales | 25.698.816 (aproximadamente 25,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (safetensors o binario de PyTorch; no especificado en la model card) |

Notas adicionales de la model card: vocabulario BPE de 4.096 tokens con embeddings ligados; tamaño aproximado de los pesos en bfloat16 de unos 51 MB; tamaño total del repositorio 0,1 GB; entrenamiento realizado desde cero en PyTorch.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura decoder-only de la familia Llama: normalización RMSNorm, codificación posicional rotatoria (RoPE), atención con consultas agrupadas (GQA) y capas feed-forward con activación SwiGLU. Los embeddings de tokens y de salida están ligados y usan un vocabulario BPE reducido de 4.096 unidades, lo que permite mantener un total de 25.698.816 parámetros únicos. No se dispone de datos sobre el número de capas, la dimensión oculta, el número exacto de cabezas de atención ni la longitud máxima de secuencia.

El entrenamiento se realizó desde cero (from-scratch) en PyTorch sobre el corpus `roneneldan/TinyStories`. La model card reporta un mejor valor de pérdida de validación de 1,3573 y una perplejidad de validación de 3,89. No se mencionan detalles sobre el número de tokens de entrenamiento, la composición detallada del dataset, el uso de RLHF, DPO o ajuste por instrucciones, ni técnicas de decodificación especulativa o atención lineal. Tampoco se indica si hubo fases de preentrenamiento y ajuste diferenciadas.

## Capacidades

- Generación de texto narrativo en inglés a partir de prefijos, orientada a historias infantiles cortas del dominio TinyStories.
- Continuación de historias con estructura simple de principio, desarrollo y desenlace, como se observa en los ejemplos de la model card.
- Modelización de lenguaje causal básica en un vocabulario reducido de 4.096 tokens BPE.
- Capacidad multilingüe: limitada al inglés declarado en las etiquetas del modelo; no se indican otros idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo de razonamiento explícito ni etiquetas think.
- No se documenta capacidad de visión, audio ni multimodalidad.
- No se documentan capacidades de código, matemáticas ni razonamiento formal más allá de lo que pueda emerger de forma incidental del corpus de entrenamiento.

## Casos de uso

- Investigación sobre preentrenamiento a baja escala: el modelo permite reproducir curvas de entrenamiento y comparar configuraciones de RMSNorm, RoPE, GQA y SwiGLU con un coste computacional mínimo, lo que lo hace adecuado para ablaciones controladas en entornos académicos.
- Educación y docencia en procesamiento del lenguaje natural: sirve para explicar el ciclo completo de un transformer causal (tokenización BPE, embeddings ligados, atención agrupada) con un modelo de menos de 51 MB en bfloat16 que puede ejecutarse en un portátil.
- Generación de cuentos infantiles cortos en inglés: dado su entrenamiento en TinyStories, puede producir historias simples y gramaticalmente mayoritariamente correctas en ese dominio concreto, como ilustra la model card.
- Evaluación de técnicas de tokenización: el vocabulario BPE de 4.096 tokens es un caso extremo de vocabulario reducido, útil para estudiar el compromiso entre tamaño del vocabulario, longitud de secuencia y calidad de generación.
- Pruebas de despliegue en hardware muy restringido: al pesar decenas de megabytes, es viable probar pipelines de inferencia locales (PyTorch, exportaciones a otros formatos) en CPU o en GPU de gama baja.
- Base para experimentos de ajuste fino: su tamaño permite hacer fine-tuning completo en una única GPU de consumo, con fines de investigación sobre adaptación de dominio o sobre sobreajuste en datasets pequeños.
- Comprobación de infraestructura de evaluación: sirve como modelo de prueba para validar métricas de perplejidad y pipelines de evaluación de modelos causales antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card únicamente reporta métricas de validación del preentrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | Valor |
|---|---|
| Parametros unicos | 25.698.816 |
| Mejor perdida de validacion | 1,3573 |
| Mejor perplejidad de validacion | 3,89 |
| Benchmark estandar (MMLU, HumanEval, GSM8K) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 para los pesos (aproximadamente 51 MB) más el estado de la caché KV, cuyo tamaño depende de la longitud de contexto, que no está documentada. En float32 los pesos ocuparían alrededor de 100 MB.
- GPU recomendadas: cualquier GPU moderna con soporte de bfloat16 o float16, incluidas las de gama de consumo; también es viable la ejecución en CPU.
- Cabe en cualquier GPU de consumo actual (por ejemplo, series RTX 20/30/40 de NVIDIA) y en GPUs integradas con memoria compartida suficiente, dada la escasa huella del modelo.
- Opciones de despliegue: inferencia en PyTorch, que es el formato en el que se distribuye. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos en GGUF; sería necesario convertir los pesos para usar esos motores.
- Latencia y throughput estimados: no disponibles. El tamaño del modelo sugiere latencias muy bajas en GPU, pero no hay mediciones publicadas en la información proporcionada.
- El tamaño del repositorio es de 0,1 GB, coherente con un modelo de este tamaño y los archivos auxiliares (gráfica de curvas de entrenamiento, configuración y tokenizador).

## Comparativa con modelos similares

La información disponible no incluye una comparativa directa con otros modelos. Como referencias de la misma categoría (modelos tipo Llama de escala muy reducida entrenados desde cero para investigación), se pueden considerar las variantes TinyLlama y modelos didácticos de menos de 100 M de parámetros, pero no se dispone de datos verificados en la documentación proporcionada para comparar parámetros, contexto, rendimiento, licencia y disponibilidad. Por tanto:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| markhristov/tinystories-llama-25m | 25,7 M | no disponible | MIT | Hugging Face (repo de 0,1 GB) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente sobre TinyStories, su rendimiento fuera de historias infantiles simples en inglés será pobre y no debe usarse como asistente general.
- Idioma: solo inglés declarado; no hay soporte documentado de castellano ni de otros idiomas.
- Longitud de contexto no documentada: no se conoce la ventana máxima efectiva, lo que limita el diseño de aplicaciones que requieran contexto largo.
- Riesgo de alucinación: como modelo causal pequeño, puede generar continuaciones incoherentes o repetitivas, especialmente con prompts fuera de distribución o secuencias largas.
- Sesgos: no se documenta ningún análisis de sesgos; el corpus TinyStories está generado sintéticamente y puede contener patrones estereotipados propios de cuentos infantiles.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y conservación del aviso de copyright; no obstante, el autor no ofrece garantías sobre idoneidad para producción.
- Caveats de producción: descargas y likes registrados en el momento de la consulta son 0, lo que indica que el modelo no ha sido validado por la comunidad. No hay pesos GGUF ni integración documentada con motores de inferencia de alto rendimiento. Conviene verificar el formato exacto de los pesos antes de integrarlo en un pipeline.
- No se documentan hiperparámetros de entrenamiento ni tamaño del dataset en tokens, lo que dificulta auditar el procedimiento de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/markhristov/tinystories-llama-25m
- Dataset de entrenamiento: https://huggingface.co/datasets/roneneldan/TinyStories
