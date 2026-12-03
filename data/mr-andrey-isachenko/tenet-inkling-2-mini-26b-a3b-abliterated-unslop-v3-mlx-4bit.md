# mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit

## Resumen

Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del fine-tune Tenet-26B-A3B-Inkling2-Unslop-v3, elaborado por el laboratorio independiente de un solo investigador mr-andrey-isachenko sobre el modelo base thinkingmachines/Inkling-2-Mini. El resultado es un modelo de arquitectura MoE (mezcla de expertos) con 26.388.641.280 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (según la nomenclatura A3B del nombre), orientado a generación de texto e imagen-texto en Apple Silicon.

La propuesta del modelo es doble. Por un lado, aplica la técnica que el autor denomina Lancet, una cirugía de pesos destinada a eliminar los comportamientos de rechazo (de-refusal) y a reducir el estilo redundante o "slop" del modelo base, dando lugar a una variante "abliterated" y "uncensored". Por otro, emplea la receta de cuantización mixta Strata-MLX en lugar de una conversión uniforme a 4 bits de mlx_lm.convert, manteniendo en BF16 o 8 bits los routers MoE, el proyector multimodal y ciertas capas críticas, y comprimiendo solo los expertos "fríos" a 4 bits.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y librería MLX, y está pensado para ejecutarse de forma nativa en Apple Silicon mediante mlx, mlx-lm y mlx-vlm, o cargarse en LM Studio. Para CUDA, Linux o Windows el autor remite a una escalera GGUF independiente publicada en otro repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal, con torre de visión; familia inkling2_loop |
| Parametros totales | 26.388.641.280 |
| Parametros activos | Aproximadamente 3.000 millones (según nomenclatura A3B; no se detalla el reparto exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits mixta (Strata-MLX): routers MoE en BF16/8 bits, torre de visión en BF16, capas quirúrgicas CKA en 6 bits, expertos fríos en 4 bits |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 19,6 GB (pesos convertidos: 19,526 GB) |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Pipeline | image-text-to-text |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de tipo transformer con capacidad multimodal de visión, etiquetada con la arquitectura inkling2_loop en Hugging Face. Los pesos originales provienen de thinkingmachines/Inkling-2-Mini y sobre ellos se aplicó un fine-tune de "cirugía" denominado Lancet, cuyo objetivo declarado es eliminar las respuestas de rechazo y reducir el estilo redundante. El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; únicamente se citan tres datasets propios asociados al proceso: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

La innovación técnica principal de esta ficha es la receta de cuantización Strata-MLX. En lugar de aplicar 4 bits uniformes, mantiene sin cuantizar los pesos de los routers MoE (ffn_gate_inp y shared_expert) para que los logits de enrutamiento entre expertos sean idénticos a los de la cirugía, conserva la torre de visión y el proyector multimodal en BF16 para preservar la alineación con el modelo de lenguaje, y mantiene en 6 bits las capas cuyas activaciones portan el subespacio de de-refusal y de-slop. Solo los expertos y MLP restantes se comprimen a 4 bits, que es donde se obtiene el ahorro de memoria. El resultado son 19,526 GB de pesos convertidos.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento y matemáticas: resolución de problemas aritméticos y de competición (GSM8K, MATH-500) con cadena de pensamiento.
- Comprensión de imágenes y respuesta imagen-texto: el pipeline es image-text-to-text e incluye torre de visión y proyector multimodal.
- Instrucciones estructuradas: sigue formatos y restricciones de formato verificables (IFEval).
- Comportamiento "abliterated": el fine-tune elimina los rechazos por defecto del modelo base, lo que permite respuestas sin filtros de seguridad heredados.
- Reducción de estilo redundante ("unslop"): respuestas menos verbosas y con menor relleno según el objetivo declarado del autor.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documenta soporte de audio ni modo "thinking" explícito.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta de forma nativa con mlx-vlm y mlx-lm sobre Apple Silicon, por lo que puede integrarse en una aplicación de escritorio o CLI que mantenga conversaciones multi-turno sin depender de la nube, aprovechando que los pesos caben en 19,5 GB.
- Análisis de gráficos e imágenes en local: al ser un modelo image-text-to-text, puede recibir una imagen y un prompt como "Describe this chart" y devolver una descripción; útil para prototipos de accesibilidad o extracción de información visual en un portátil con chip M-series.
- Evaluación de instrucciones y formatos: con un 62,29 % de precisión estricta a nivel de prompt en IFEval, es adecuado para tareas donde se exige cumplir restricciones de formato (JSON, listas, longitud) en un entorno controlado, siempre verificando la salida.
- Razonamiento aritmético de apoyo: con un 89,92 % de precisión en GSM8K, puede emplearse como componente de resolución de problemas matemáticos de nivel escolar en pipelines educativos, con revisión humana de los resultados.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve como objeto de estudio para comparar el comportamiento de un modelo con y sin rechazos, midiendo diferencias en IFEval, MMLU-Pro o GPQA Diamond.
- Ajuste fino posterior y experimentación: al estar bajo Apache 2.0 y en formato MLX, puede usarse como punto de partida para fine-tunes locales en Apple Silicon, o como referencia para estudiar el efecto de la cuantización mixta Strata-MLX frente a la uniforme.
- Despliegue en LM Studio: el autor indica que el modelo se puede buscar y cargar directamente en LM Studio, lo que facilita su uso en flujos de trabajo de escritorio sin escribir código.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, medidos sobre el checkpoint FP8 padre con Tenet OpenEvals en vLLM; el autor afirma que la conversión 4 bits los mantiene dentro del ruido de medición). No están verificados de forma independiente.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,6229 |
| IFEval | Instruction-level Strict Accuracy | 0,6151 |
| MATH-500 | Accuracy | 0,3260 |
| GSM8K | Strict Match | 0,7976 |
| GSM8K | Accuracy | 0,8992 |
| GSM8K | Flexible Extract | 0,8992 |
| GPQA Diamond | Accuracy (zero-shot) | 0,4192 |
| MMLU-Pro | Accuracy | 0,6190 |

## Requisitos de hardware

- VRAM/ memoria unificada estimada: los pesos convertidos ocupan 19,526 GB, por lo que se necesita al menos esa cantidad de memoria unificada más el espacio para el contexto y el estado de inferencia.
- Plataforma objetivo: Apple Silicon (chips M-series) mediante mlx, mlx-lm y mlx-vlm; el autor no documenta ejecución nativa en CUDA para este repositorio.
- GPU consumer: en Apple Silicon, un Mac con 24 GB o más de memoria unificada es el mínimo razonable; con 32 GB o más se dispone de margen para contexto. No se especifican modelos concretos de GPU NVIDIA para esta conversión MLX.
- Para CUDA, Linux o Windows, el autor remite a la escalera GGUF independiente en el repositorio Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF, que sería la vía para llama.cpp u Ollama.
- Opciones de despliegue: mlx-vlm (Python y CLI), mlx-lm, LM Studio; vLLM solo se cita como herramienta de evaluación del checkpoint padre FP8, no como runtime de esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit | 26,39 B (MoE, ~3 B activos) | no disponible | Apache 2.0 | safetensors MLX 4 bits, Apple Silicon | Fine-tune abliterated/unslop con cuantización mixta Strata-MLX |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | Modelo original sin cirugía de rechazo ni cuantización MLX |
| Tenet-26B-A3B-Inkling2-Unslop-v3 (padre FP8) | 26,39 B (MoE) | no disponible | Apache 2.0 | FP8 | Checkpoint del que deriva esta conversión; mismas puntuaciones OpenEvals |
| Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF | 26,39 B (MoE) | no disponible | Apache 2.0 | GGUF (escalera CKA) | Variante para llama.cpp/Ollama en CUDA, Linux y Windows |

No se dispone en la información proporcionada de datos de benchmarks de los modelos comparables para establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El modelo es una variante "abliterated" y "uncensored": se ha eliminado deliberadamente el comportamiento de rechazo del modelo base, por lo que puede generar contenido que el modelo original rechazaría. No es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Los benchmarks están declarados por el autor y no verificados de forma independiente (verified: false en el model-index); además, se midieron sobre el checkpoint FP8 padre, no sobre esta conversión 4 bits.
- MATH-500 con un 32,6 % de precisión indica una capacidad matemática avanzada limitada; no es fiable para matemáticas de competición sin verificación.
- Solo se declaran los idiomas en, zh y ru; no hay soporte documentado de castellano.
- No se documenta la longitud de contexto, lo que impide planificar aplicaciones con ventanas largas.
- Riesgo de alucinación inherente a los modelos de lenguaje; el fine-tune no incluye mecanismos de verificación de hechos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo tras la cirugía de pesos; conviene auditar las salidas en producción.
- Esta conversión está pensada para Apple Silicon; en otras plataformas hay que recurrir al repositorio GGUF del mismo autor, cuya disponibilidad y estado no se detallan aquí.
- El modelo tiene 616 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Variante GGUF para llama.cpp/Ollama: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del proyecto: https://doi.org/10.5281/zenodo.24705758
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
