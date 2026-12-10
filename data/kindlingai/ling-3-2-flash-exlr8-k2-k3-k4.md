# kindlingai/ling-3.2-flash-exlr8-k2-k3-k4

## Resumen

Ling-3.2-Flash EXLR8 v4 (K2/K3/K4, mul1) es una cuantización multi-ancho del modelo multimodal inclusionAI/Ling-3.2-flash, publicada por kindlingai en formato trellis EXLR8 v4 con codebook mul1. El modelo base es un Mixture-of-Experts híbrido de atención con 572,6 mil millones de parámetros totales y 24,9 mil millones activos por token, orientado a tareas de imagen-texto-a-texto. Esta versión no reentrena ni modifica el modelo original: comprime exclusivamente los expertos enrutados, manteniendo el resto de pesos en FP8 block-128 o BF16.

La particularidad del artefacto es que cada uno de los 35.328 slots de experto (69 capas MoE x 512 expertos) se almacena en tres anchos trellis simultáneos —K2, K3 y K4—, de modo que el servidor puede seleccionar el ancho en tiempo de carga mediante un manifiesto. Esto permite intercambiar tamaño en disco y fidelidad de pesos sin recompilar ni reconvertir el modelo, algo poco habitual en cuantizaciones publicadas.

Es relevante ahora porque reduce el coste de almacenamiento y despliegue de un MoE de más de medio billón de parámetros con capacidades de visión, manteniendo licencia MIT y compatibilidad con tensor parallelism de 1 a 8 ranks. El repositorio ocupa 650,9 GB y requiere un cargador específico que decodifique trellis con el codebook mul1 y redondee a FP8 E4M3 antes de aplicar la transformada de Hadamard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención 7:1 KDA/MLA, capa MTP y torre de visión qwen3_moe_vit (BailingMoeV3VLForConditionalGeneration) |
| Parametros totales | 572,6 mil millones |
| Parametros activos | 24,9 mil millones por token (top-8 de 512 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis EXLR8 v4 multi-ancho K2/K3/K4 con codebook mul1; expertos enrutados cuantizados, resto en FP8 block-128 y BF16 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors con estructura trellis exlr8-v4 (expertos), FP8 b128 y BF16 (densos, visión, embeddings) |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-flash consta de 72 capas con atención híbrida: 63 capas de atención lineal KDA y 9 capas MLA con gating, más una capa MLA adicional en la capa MTP L72. Las cuatro primeras capas (L0-L3) son MLP densas con intermediate_size de 10240. A partir de L4 y hasta L71, más la capa MTP L72, hay 69 capas MoE con hidden_size de 4096, moe_intermediate_size de 1280, 512 expertos enrutados por capa y enrutamiento top-8, además de expertos compartidos en cada una de esas capas. La torre de visión es qwen3_moe_vit con 27 bloques y 333 tensores, acoplada mediante un proyector lineal.

Esta publicación no aporta información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la model card de inclusionAI/Ling-3.2-flash. La innovación técnica del artefacto es la cuantización: los 35.328 slots de experto se codificaron con exlr8enc usando codebook mul1, rotación Hadamard por bloques de 128, contracción Hessiana tau=8000 y redondeo a FP8 E4M3 round-to-nearest-even saturante antes de aplicar la transformada y los vectores laterales. Cada tensor trellis lleva el sufijo .mul1 y los signos de capa se guardan como I8 [4096] en signs.in y signs.out. Las capas L64-L71 registran swiglu_limit = 10 en metadatos. Se realizó una auditoría matemática de los 35.328 pares (capa, experto) con cero fallos duros, cero inversiones de monotonicidad K4 < K3 < K2 y verificación de decodificación independiente contra los pesos FP8 originales.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Comprensión de imágenes y respuesta en texto (pipeline image-text-to-text) mediante torre de visión qwen3_moe_vit de 27 bloques.
- Razonamiento y matemáticas heredados del modelo base, con 24,9 mil millones de parámetros activos por token.
- Capacidad de predicción multi-token mediante la capa MTP L72, útil para decodificación especulativa.
- Atención lineal KDA en 63 capas, que reduce el coste de contexto largo frente a atención cuadrática pura.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Despliegue de un MoE multimodal de gran escala en clústeres con tensor parallelism: los índices pre-sliced para TP 1, 2, 3, 4, 6 y 8 permiten repartir los 572,6 mil millones de parámetros entre GPUs sin reindexar manualmente, usando el manifiesto K2, K3 o K4 según la VRAM disponible.
- Servicio de asistencia visual en inglés y chino: el modelo puede recibir una imagen y una consulta de texto y generar una respuesta conversacional, adecuado para soporte técnico con capturas de pantalla o documentos escaneados.
- Ajuste del equilibrio fidelidad/tamaño en producción: con tres anchos trellis, un equipo puede cargar K2 en entornos con almacenamiento limitado y K4 en entornos donde la fidelidad de pesos es prioritaria, sin cambiar de repositorio ni de código de carga.
- Investigación en cuantización de MoE: la auditoría publicada de 35.328 expertos con errores de Frobenius relativos por ancho (K2 p50 0,2838; K3 p50 0,1434; K4 p50 0,0728) sirve como referencia reproducible para estudiar el impacto del ancho trellis en modelos de atención híbrida.
- Pipeline de generación aumentada por recuperación multimodal: la ventana de contexto no está documentada, pero la combinación de atención lineal KDA y 24,9 mil millones de activos permite procesar documentos largos con imágenes intercaladas en entornos con GPUs de 80 GB o superiores.
- Evaluación comparativa de cargadores EXLR8: el repositorio incluye hashes SHA256 por fichero y checksums xxhash64 por unidad, lo que facilita validar implementaciones de decodificación trellis en pipelines de CI antes de desplegar en producción.
- Prototipado de decodificación especulativa: la capa MTP L72 cuantizada en el mismo formato permite experimentar con predicción multi-token sobre el modelo cuantizado sin recurrir al checkpoint original en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de fidelidad de pesos de la cuantización:

| Ancho | Error de Frobenius relativo en spot-check (min / p50 / p95 / max) | herr mediana por capa (mediana / max-p95 / max global) |
|---|---|---|
| K2 | 0,2668 / 0,2838 / 0,2916 / 0,3060 | 0,04362 / 0,05095 / 0,05363 |
| K3 | 0,1348 / 0,1434 / 0,1474 / 0,1553 | 0,01095 / 0,01282 / 0,01355 |
| K4 | 0,0684 / 0,0728 / 0,0748 / 0,0789 | 0,00281 / 0,00329 / 0,00348 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, el modelo base tiene 572,6 mil millones de parámetros; en FP8 son aproximadamente 573 GB solo de pesos, y los expertos cuantizados en trellis reducen esa cifra según el ancho elegido, pero el repositorio completo ocupa 650,9 GB.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el despliegue requiere múltiples aceleradores de 80 GB o superiores (A100, H100, H200) repartidos con tensor parallelism.
- Cabe en GPU de consumo: no. Un modelo de 572,6 mil millones de parámetros no cabe en una RTX 4090 (24 GB) ni en configuraciones multi-GPU de consumo típicas, incluso con el ancho K2.
- Opciones de despliegue: cargador específico compatible con el formato EXLR8 v4 (librería trellis y repositorio kindlingai/exlr8); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ling-3.2-Flash EXLR8 v4 (este) | 572,6 B / 24,9 B | no disponible | MIT | Hugging Face, formato trellis EXLR8 v4 | Cuantización multi-ancho K2/K3/K4, requiere cargador específico |
| inclusionAI/Ling-3.2-flash (base) | 572,6 B / 24,9 B | no disponible | MIT | Hugging Face | Pesos originales en FP8/BF16, sin cuantización trellis |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Los pesos requieren un cargador que decodifique trellis con el codebook mul1 (0x83DCD12D) y redondee a FP8 E4M3 antes de la transformada de Hadamard y los vectores laterales; un cargador estándar de safetensors no puede interpretarlos.
- La cuantización introduce error de pesos medible incluso en K4 (error de Frobenius p50 de 0,0728), por lo que la calidad de generación puede diferir del modelo base; no se documentan evaluaciones de tareas que cuantifiquen esa degradación.
- Idiomas soportados limitados a inglés y chino; no se declara soporte de castellano.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con ventanas largas.
- Sesgos conocidos: no disponible en la información proporcionada; deben evaluarse sobre el modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible; es esperable en un modelo de este tamaño y debe mitigarse con verificación externa en producción.
- Restricciones de licencia: MIT heredada del modelo base, lo que permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio y las condiciones del modelo original.
- Tamaño de repositorio de 650,9 GB, lo que exige almacenamiento rápido y planificación de descarga; los índices pre-sliced por TP añaden ficheros adicionales.
- Solo 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validación comunitaria del artefacto.
- El pipeline declarado es image-text-to-text, pero no se documentan capacidades de tool calling ni de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/ling-3.2-flash-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Especificación del formato EXLR8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Repositorio EXLR8: https://github.com/kindlingai/exlr8
- Paper, blog o demo del modelo base: no disponible en la información proporcionada.
