# ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-GGUF es un conjunto de cuantizaciones GGUF no uniformes del modelo Qwen4-35B-A3B, publicadas por el Deep Algorithms and Systems Lab (DASLab) del Institute of Science and Technology Austria (ISTA). El modelo base es un Mixture-of-Experts disperso de 35B parámetros totales con 3B activos por token, que combina atención linear Gated DeltaNet y atención dispersa Qwen Sparse Attention, y que además incorpora una tabla de embeddings n-gram de 20B parámetros y una ventana de contexto de 1M tokens. El repositorio ofrece cuatro builds de 2,75 a 3,50 bits por peso generados con dos técnicas propias del laboratorio: GSQ (Gumbel-Softmax Quantization) y RCO (Riemannian Constrained Optimization).

La relevancia de esta ficha es doble. Por un lado, permite ejecutar un modelo MoE de 35B con capacidades multimodales (image-text-to-text) en GPUs de consumo, ya que el build más pequeño ocupa 11,88 GB en VRAM. Por otro, documenta un método de cuantización mixta por tensor que asigna precisión según la sensibilidad de cada peso bajo una restricción global de tamaño, en lugar de aplicar un único tipo de cuantización a toda la red.

El modelo está publicado bajo licencia Apache 2.0 y acumula cerca de 952.000 descargas y más de 1.100 likes en Hugging Face, lo que lo sitúa entre las cuantizaciones de referencia para el ecosistema llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso híbrido: 40 capas (30 con Gated DeltaNet linear attention y 10 con Qwen Sparse Attention, en patrón 3:1), 256 expertos enrutados por capa (8 activos por token) más un experto compartido; incluye tabla de embeddings n-gram de 20B y capa MTP |
| Parametros totales | 20.480.458.752 (safetensors del repo); el modelo base declara 35B totales, de los cuales 34,5B son pesos medidos por bit-width y 3B activos por token |
| Parametros activos | 3B por token (8 de 256 expertos enrutados + experto compartido) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), IQ3_XXS (3,25 bpw), IQ3_S (3,50 bpw); asignación por tensor, no uniforme; embedding de tokens en BF16; tabla n-gram en BF16 o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos archivos por build; tabla n-gram en archivo separado compartido |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas que alterna dos mecanismos de atención en un patrón repetido de tres capas de Gated DeltaNet linear attention seguidas de una capa de Qwen Sparse Attention. Cada capa contiene 256 expertos enrutados, de los que se activan 8 por token, más un experto compartido. Los expertos enrutados concentran 32,2B de los 34,5B pesos sobre los que se mide el bit-width, por lo que dominan también el presupuesto de tamaño de la cuantización. El modelo incorpora además una tabla de embeddings n-gram de 20B parámetros, que en llama.cpp se lee desde SSD y no consume VRAM, y una capa MTP (multi-token prediction).

La cuantización se realiza en dos fases. GSQ (Gumbel-Softmax Quantization, arXiv:2604.18556) es un método de cuantización escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajación Gumbel-Softmax, cerrando buena parte de la brecha entre cuantización escalar y vectorial a 2-3 bits manteniendo compatibilidad con formatos escalares estándar como GGUF. RCO (Riemannian Constrained Optimization, arXiv:2605.00649) asigna uno de K tipos de cuantización a cada uno de N tensores bajo una restricción global de tamaño, reformulando la restricción como una variedad riemanniana suave en el espacio de logits para optimizar directamente sobre la pérdida de la tarea sin hiperparámetros específicos de la restricción. La asignación se hace por capa (no por experto, que GGUF no puede expresar), separando las proyecciones gate y up de la proyección down. No se dispone de información sobre el dataset de entrenamiento del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento extendido (etiquetas think) según los benchmarks reportados sobre AIME25, GPQA-Diamond y LiveCodeBench v6.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text), lo que permite entrada de imágenes junto con texto.
- Generación y razonamiento de código, evaluado en LiveCodeBench v6.
- Razonamiento matemático y científico, evaluado en AIME25 y GPQA-Diamond.
- Ventana de contexto de 1M tokens, adecuada para documentos largos, repositorios de código completos o conversaciones extensas.
- Arquitectura MoE con 3B parámetros activos por token, lo que reduce el coste computacional por token frente a un modelo denso de 35B.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada, aunque el modo de pensamiento y la capa MTP sugieren capacidades de razonamiento extendido.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue local en GPU de consumo: el build IQ2_S ocupa 11,88 GB en VRAM con `-ngl 99`, por lo que cabe en tarjetas de 12-16 GB y permite ejecutar un MoE de 35B con contexto de 1M tokens en hardware asequible.
- Análisis de documentos largos: la ventana de 1M tokens permite procesar informes, contratos o bases de código completas en una sola pasada sin truncado, con la tabla n-gram leída desde SSD para no consumir VRAM.
- Asistencia de código en producción: el modelo se evalúa en LiveCodeBench v6 y puede integrarse en pipelines de revisión o generación de código, eligiendo el build IQ3_S cuando se prioriza calidad y el IQ2_S cuando el límite es de VRAM.
- Razonamiento matemático y científico asistido: los benchmarks AIME25 y GPQA-Diamond indican uso en resolución de problemas de competición y preguntas de nivel posgrado, con el modo de pensamiento activado para cadenas de razonamiento largas.
- Procesamiento multimodal de imágenes y texto: al ser un modelo image-text-to-text, sirve para tareas de descripción, extracción de información o respuesta a preguntas sobre imágenes en entornos con recursos limitados.
- Servicio de inferencia con llama.cpp: al ser GGUF estándar, se puede desplegar con llama.cpp en servidores con o sin GPU, compartiendo la tabla n-gram entre múltiples builds para ahorrar disco.
- Investigación en cuantización: los cuatro builds permiten comparar el efecto de distintos bit-widths (2,75 a 3,50 bpw) sobre las mismas tareas, útil para estudiar el compromiso tamaño-calidad en modelos MoE.

## Benchmarks y rendimiento

La model card incluye una figura comparativa del modelo base frente a las cuantizaciones GSQ-RCO en AIME25, GPQA-Diamond y LiveCodeBench v6, pero no se proporcionan los valores numéricos en la información disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (con `-ngl 99`): 11,88 GB (IQ2_S), 12,96 GB (Q2_K_XL), 14,03 GB (IQ3_XXS) y 15,11 GB (IQ3_S). El embedding de tokens (1,02 GB) se mantiene en memoria del sistema, no en VRAM.
- La tabla n-gram (40,96 GB en BF16 o 21,76 GB en Q8_0) se lee desde SSD y no consume VRAM, pero requiere espacio en disco y almacenamiento rápido para evitar cuellos de botella.
- GPU recomendadas: RTX 4090 (24 GB) ejecuta cualquiera de los cuatro builds con holgura; RTX 4080/4070 Ti Super (16 GB) ejecutan IQ3_S al límite; RTX 4070/4060 Ti (12-16 GB) ejecutan IQ2_S y Q2_K_XL. Para mayor throughput, A100 o H100.
- Cabe en GPU de consumo: sí, todos los builds caben en tarjetas de 12 GB o más, siendo IQ2_S el más ajustado.
- Opciones de despliegue: llama.cpp (soporte nativo de Qwen4 y de la tabla n-gram); otros motores como vLLM, TGI u Ollama no están confirmados en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO (este) | 35B (34,5B medidos) | 3B | 1M | Apache 2.0 | GGUF (2,75-3,50 bpw) | Cuantización mixta por tensor con GSQ+RCO; multimodal |
| Qwen4-35B-A3B (base) | 35B | 3B | 1M | Apache 2.0 | safetensors (BF16) | Referencia de calidad; requiere mucha más VRAM |
| Otras cuantizaciones GGUF uniformes de Qwen4-35B-A3B | 35B | 3B | 1M | Apache 2.0 | GGUF | Aplican un único tipo de cuantización a todos los tensores; menor calidad a igual tamaño según los autores |

No se dispone de datos numéricos de rendimiento de modelos alternativos en la información proporcionada para completar una comparativa cuantitativa.

## Limitaciones y advertencias

- Las cuantizaciones a 2,75-3,50 bpw degradan la calidad respecto al modelo base en BF16; los propios autores indican que IQ3_XXS e IQ3_S son equivalentes dentro del ruido, lo que sugiere que por debajo de 3,25 bpw la pérdida es más perceptible.
- La asignación de cuantización es por capa, no por experto, porque GGUF no puede expresar precisión por experto; esto limita la granularidad del método.
- La tabla n-gram requiere 21,76-40,96 GB adicionales en disco y almacenamiento rápido; sin SSD el rendimiento puede degradarse.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos en la documentación proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los métodos GSQ/RCO en sus respectivos repositorios.
- El soporte de tool calling, agentes y multilingüismo no está confirmado en la información disponible; validar antes de usarlo en producción para esos fines.
- El repositorio ocupa 184,1 GB en total, por lo que la descarga y el almacenamiento son considerables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Código RCO: https://github.com/IST-DASLab/RCO
- GitHub del laboratorio: https://github.com/IST-DASLab
