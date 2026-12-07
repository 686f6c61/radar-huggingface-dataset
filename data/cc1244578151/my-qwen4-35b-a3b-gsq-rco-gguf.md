# cc1244578151/my-Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF no uniformes del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) disperso con 35.000 millones de parámetros totales y 3.000 millones activos por token, desarrollado originalmente por el equipo Qwen. La cuantización ha sido producida por el autor del repositorio (cc1244578151) aplicando dos técnicas desarrolladas en el DASLab del Institute of Science and Technology Austria: GSQ (Gumbel-Softmax Quantization) y RCO (Riemannian Constrained Optimization). El resultado son cuatro builds en formato GGUF estándar con anchos de bits entre 2,75 y 3,50 bits por peso.

El modelo base destaca por su arquitectura híbrida de atención: 40 capas que combinan 30 capas de atención lineal Gated DeltaNet y 10 capas de Qwen Sparse Attention, con 256 expertos enrutados por capa (8 activos por token) más un experto compartido. Incorpora además una tabla de embeddings n-gram de 20.000 millones de parámetros y una ventana de contexto de 1 millón de tokens. La relevancia de este repositorio reside en que hace desplegable un modelo de ese tamaño en hardware de consumo gracias a la cuantización agresiva, manteniendo supuestamente la calidad en tareas de razonamiento y código.

El interés técnico está en que, a diferencia de la cuantización uniforme, cada tensor recibe un tipo de cuantización distinto asignado mediante una búsqueda basada en gradientes que reparte precisión según la sensibilidad de cada tensor bajo una restricción de tamaño total. Los archivos resultantes son GGUF estándar, compatibles con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 30 capas de atención lineal Gated DeltaNet + 10 capas de Qwen Sparse Attention (patrón 3:1), 40 capas en total |
| Parametros totales | 35B en el modelo base (20.480.458.752 según safetensors del repo); 34,53B sobre los que se mide el bit-width; 20B adicionales en la tabla de embeddings n-gram |
| Parametros activos | 3B por token (8 de 256 expertos enrutados + 1 experto compartido por capa) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), IQ3_XXS (3,25 bpw), IQ3_S (3,50 bpw); asignación no uniforme por tensor; embedding de tokens en BF16; tabla n-gram en BF16 o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), archivos divididos en dos partes por build más tabla n-gram separada |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE disperso con 40 capas que alternan atención lineal y atención dispersa en un patrón de tres capas Gated DeltaNet seguidas de una capa Qwen Sparse Attention. Cada capa contiene 256 expertos enrutados, de los que se activan 8 por token, más un experto compartido. Los expertos enrutados concentran 32,2B de los 34,5B de pesos sobre los que se mide el bit-width, por lo que dominan también el presupuesto de tamaño de la cuantización. El modelo incorpora además una tabla de embeddings n-gram de 20B parámetros, que en llama.cpp se mantiene en memoria de sistema y no consume VRAM.

Sobre el proceso de cuantización: GSQ es un método de cuantización escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajación Gumbel-Softmax, cerrando buena parte de la brecha entre cuantización escalar y vectorial a 2-3 bits. RCO asigna uno de K tipos de cuantización a cada uno de N tensores bajo una restricción de presupuesto total de tamaño, reformulando la restricción como una variedad riemanniana suave en el espacio de logits que permite optimización basada en gradientes directamente sobre la pérdida de la tarea, imponiendo el presupuesto de forma exacta sin hiperparámetros específicos de la restricción. La asignación se hace por capa (no por experto, algo que GGUF no puede expresar), separadamente para las proyecciones gate y up y para la proyección down. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento de propósito general, con evaluación reportada en AIME25, GPQA-Diamond y LiveCodeBench v6.
- Generación de código, evaluada mediante LiveCodeBench v6.
- Razonamiento matemático, evaluado mediante AIME25.
- Razonamiento científico de nivel avanzado, evaluado mediante GPQA-Diamond.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el contexto de 1M tokens lo hace viable.
- Capacidad especial: ventana de contexto de 1M tokens y atención híbrida lineal + dispersa que reduce el coste computacional en secuencias largas.

## Casos de uso

- Razonamiento matemático y científico asistido: el modelo se evalúa en AIME25 y GPQA-Diamond, por lo que es adecuado para tareas de resolución de problemas de competición y preguntas de nivel posgrado, siempre que se acepte la pérdida de precisión asociada a 2,75-3,50 bits por peso.
- Generación de código en local: con builds de 13,39 GB a 16,61 GB en GPU, puede ejecutarse en una GPU de consumo de 24 GB (RTX 4090) con llama.cpp y servir como asistente de código en entornos sin conexión o con requisitos de privacidad.
- Procesamiento de documentos largos: la ventana de 1M tokens permite ingerir libros completos, expedientes o bases de código extensas en una sola pasada, algo inviable en modelos con contextos de 32K-128K.
- Investigación sobre cuantización: el repositorio sirve como referencia reproducible para estudiar el efecto de GSQ y RCO sobre un MoE de 35B, comparando los cuatro builds entre sí y con el modelo base en BF16.
- Despliegue en estaciones de trabajo con una sola GPU: los tamaños de 13-17 GB permiten servir el modelo en GPUs profesionales de gama media (A5000, L4, RTX 4090) sin necesidad de infraestructura multi-GPU.
- Experimentación con atención lineal y dispersa: la arquitectura híbrida Gated DeltaNet + Qwen Sparse Attention permite estudiar el comportamiento en secuencias muy largas con coste subcuadrático, útil para investigación en eficiencia de atención.
- Prototipado de agentes con contexto largo: aunque no se documenta tool calling explícito, el contexto de 1M tokens y el tamaño reducido en VRAM facilitan prototipos de agentes que mantienen historiales extensos.

## Benchmarks y rendimiento

La model card menciona una figura comparativa ("Base model vs GSQ-RCO quants on AIME25, GPQA-Diamond and LiveCodeBench v6"), pero no se incluyen los valores numéricos en la información proporcionada.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (con `-ngl 99` en llama.cpp, excluyendo embedding de tokens y tabla n-gram, que van a memoria de sistema):
  - IQ2_S (2,75 bpw): 11,88 GB en GPU; 13,39 GB de archivo total.
  - Q2_K_XL (3,00 bpw): 12,96 GB en GPU; 14,46 GB de archivo total.
  - IQ3_XXS (3,25 bpw): 14,03 GB en GPU; 15,54 GB de archivo total.
  - IQ3_S (3,50 bpw): 15,11 GB en GPU; 16,61 GB de archivo total.
- Embedding de tokens: 1,02 GB adicionales (BF16).
- Tabla n-gram: 40,96 GB en BF16 (recomendada) o 21,76 GB en Q8_0; se mantiene en RAM de sistema, no en VRAM.
- GPU recomendadas: RTX 4090 (24 GB) o superior para cualquiera de los cuatro builds; A100, H100 o L40S para despliegues de producción. Los builds de 13-15 GB caben también en GPUs de 16 GB (RTX 4080, A4000) con margen ajustado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cualquiera de los cuatro builds; en RTX 4080 (16 GB) con IQ2_S, Q2_K_XL o IQ3_XXS.
- Opciones de despliegue: llama.cpp (soporte nativo de Qwen4, requerido para la tabla n-gram); GGUF estándar, por lo que otros runners compatibles con GGUF podrían cargar el modelo, aunque la tabla n-gram separada es específica del layout de llama.cpp.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparativa cuantitativa fiable.

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (GSQ-RCO, este repo) | 35B (+20B n-gram) | 3B | 1M | Apache 2.0 | GGUF |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización a 2,75-3,50 bits por peso introduce pérdida de calidad respecto al modelo base en BF16; la model card solo indica que IQ3_XXS e IQ3_S son equivalentes "dentro del ruido", sin cuantificar la degradación de los builds de 2,75 y 3,00 bpw.
- La asignación de tipos de cuantización es por capa, no por experto, porque GGUF no puede expresar granularidad por experto; esto limita la optimalidad del reparto de precisión dentro de cada capa.
- La tabla n-gram (40,96 GB en BF16 o 21,76 GB en Q8_0) debe descargarse aparte y colocarse junto al modelo con el nombre `...-00002-of-00002.gguf`; sin ella el modelo no funciona según el layout esperado por llama.cpp.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que impide validar la reproducibilidad por parte de terceros.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas del modelo base en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar que la licencia del modelo base Qwen4-35B-A3B sea compatible (la model card del repositorio declara Apache 2.0, sin más detalle).
- El tamaño del repositorio es de 123,6 GB, lo que exige espacio en disco considerable para descargar todas las variantes y la tabla n-gram.
- No se proporcionan datos de latencia ni throughput, por lo que el rendimiento en producción debe medirse empíricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cc1244578151/my-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper GSQ (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper RCO (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Código RCO: https://github.com/IST-DASLab/RCO
- DASLab (IST Austria): https://github.com/IST-DASLab
