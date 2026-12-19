# merge-pt/Muse-Glimmer-1.5-30B-oQ8e

## Resumen

Muse-Glimmer-1.5-30B-oQ8e es una cuantización mixta del modelo Muse-Glimmer-1.5-30B, publicada por el usuario merge-pt en Hugging Face. La cuantización se ha realizado con oQ (oMLX v0.8.7), una herramienta de cuantización de precisión mixta orientada al ecosistema MLX de Apple, y produce un checkpoint con un promedio efectivo de 8,984 bits por peso.

El modelo combina un componente de lenguaje de 27.855B parámetros lógicos con un componente de visión de 1.922B parámetros, lo que da un total de 29.777B parámetros lógicos almacenados en 31,144 GiB (33,441 GB). La mayor parte de los pesos (93,541%) se almacena en formato afín de 8 bits con grupo de 64, mientras que el 6,459% restante se mantiene en BF16, presumiblemente para preservar la precisión de capas sensibles.

La relevancia de esta ficha radica en que se trata de una cuantización de un modelo multimodal de ~30B pensada para ejecutarse en hardware Apple Silicon mediante MLX, lo que permite desplegar un modelo de visión-lenguaje en equipos de sobremesa y portátiles con memoria unificada. No obstante, la información pública disponible es muy limitada: no se especifican licencia, idiomas, ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con componente de lenguaje y componente de visión) |
| Parametros totales | 29.777B (lógicos, según la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afín 8-bit con grupo 64 (93,541% de los pesos) y BF16 (6,459%); promedio efectivo de 8,984 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B. La model card únicamente desglosa la composición del checkpoint cuantizado: un componente de lenguaje con 27.855B parámetros lógicos (27,564 GiB de almacenamiento) y un componente de visión con 1.922B parámetros lógicos (3,580 GiB de almacenamiento). El componente de lenguaje se almacena mayoritariamente en cuantización afín de 8 bits con grupo de 64, mientras que el componente de visión se mantiene en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. La cuantización se realizó con oMLX v0.8.7, y la model card indica que el checkpoint fue re-cuantizado el 2026-12-18, por lo que se recomienda volver a descargarlo si se posee una copia anterior.

## Capacidades

- Generación de texto y procesamiento de lenguaje natural (inferido de la presencia de un componente de lenguaje).
- Procesamiento de imágenes y visión por computador (inferido de la presencia de un componente de visión de 1.922B parámetros).
- Ejecución en hardware Apple Silicon mediante la librería MLX.
- Capacidades de tool calling, agentes, razonamiento multi-paso, modo de pensamiento o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo está empaquetado en formato MLX con cuantización de 8 bits, lo que permite ejecutarlo en equipos con memoria unificada suficiente (el checkpoint ocupa 31,144 GiB), sin necesidad de GPU dedicada.
- Aplicaciones de visión-lenguaje en local: el componente de visión permite tareas de descripción de imágenes, respuesta a preguntas visuales o extracción de información de documentos, siempre que el hardware disponga de la memoria necesaria.
- Prototipado de asistentes multimodales en estaciones de trabajo Apple: al ser una cuantización de ~8,98 bits/peso, ofrece un equilibrio entre calidad y huella de memoria para desarrollo y pruebas.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran medir el impacto de la cuantización mixta oQ frente al modelo original en BF16.
- Despliegue en entornos con memoria unificada limitada: la reducción frente a BF16 (que requeriría aproximadamente el doble de almacenamiento) facilita la carga del modelo en equipos con 32-64 GB de memoria unificada.
- Investigación sobre cuantización de precisión mixta: el desglose detallado de bits por componente permite estudiar qué capas se mantienen en BF16 y su efecto en el rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 31,144 GiB (33,441 GB) en disco; para inferencia se necesita al menos esa cantidad de memoria más overhead del runtime MLX, por lo que se recomienda un equipo con 48-64 GB de memoria unificada o superior.
- GPU recomendadas: hardware Apple Silicon (series M1/M2/M3/M4 con memoria unificada amplia); no está pensado para GPUs NVIDIA/AMD convencionales al estar en formato MLX.
- Cabe en GPU consumer: sí, en equipos Apple Silicon de gama alta con memoria unificada suficiente; no en GPUs consumer NVIDIA de 24 GB.
- Opciones de despliegue: MLX (librería nativa indicada en la model card); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base Muse-Glimmer-1.5-30B antes de cualquier despliegue en producción.
- Idiomas no disponibles: se desconoce el soporte multilingüe real del modelo.
- Contexto no disponible: no se conoce la longitud máxima de contexto, lo que limita el diseño de aplicaciones que dependan de ventanas largas.
- Riesgo de alucinación: no cuantificado; al tratarse de un modelo de lenguaje de ~28B, es esperable un riesgo no despreciable, pero no hay datos publicados.
- Cuantización de 8 bits: aunque el promedio efectivo es de 8,984 bits/peso, la cuantización afín de 8 bits puede introducir degradación respecto al modelo original en BF16; no se han publicado evaluaciones comparativas.
- Restricción de plataforma: el formato MLX limita su uso a hardware Apple Silicon; no es directamente portable a GPUs NVIDIA/AMD sin conversión.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación comunitaria del checkpoint.
- La model card advierte de que el checkpoint fue re-cuantizado el 2026-12-18; copias anteriores pueden diferir.
- El recuento de parámetros no está verificado por Hugging Face; el tamaño de pesos y los requisitos de memoria deben tratarse como estimaciones del autor.

## Enlaces

- Hugging Face: https://huggingface.co/merge-pt/Muse-Glimmer-1.5-30B-oQ8e
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
