# cc1244578151/my-Qwen4-35B-A3B-GSQ-RCO-NGRAM-GGUF

## Resumen

Esta ficha describe una familia de cuantizaciones GGUF no uniformes del modelo Qwen4-35B-A3B, publicadas por el usuario cc1244578151 a partir de los métodos GSQ (Gumbel-Softmax Quantization) y RCO (Riemannian Constrained Optimization) desarrollados en el DASLab del Institute of Science and Technology Austria. No se trata de un modelo original, sino de una redistribución cuantizada del checkpoint oficial Qwen/Qwen4-35B-A3B, un MoE disperso de 35B parámetros totales con 3B activos por token, atención híbrida y una ventana de contexto de 1M tokens.

El interés de esta publicación reside en la estrategia de cuantización: en lugar de aplicar un único tipo de cuantización a todos los tensores, cada tensor recibe un tipo distinto asignado mediante una búsqueda basada en gradientes que respeta un presupuesto de tamaño total. Se ofrecen cuatro builds (IQ2_S a 2,75 bpw, Q2_K_XL a 3,00, IQ3_XXS a 3,25 e IQ3_S a 3,50), todos en formato GGUF estándar y pensados para su uso con llama.cpp.

La relevancia es doble: por un lado, permite ejecutar un MoE de 35B con contexto de un millón de tokens en GPUs de consumo o en configuraciones con poca VRAM (el build más pequeño ocupa 11,88 GB en GPU); por otro, el modelo base incorpora una tabla de n-gramas de 20B parámetros que se mantiene fuera de VRAM y se lee desde SSD, lo que reduce aún más la huella de memoria durante la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atención híbrida (Gated DeltaNet lineal + Qwen Sparse Attention) y embedding de n-gramas |
| Parametros totales | 35B (34,5B medidos para la cuantización, más 20B de embedding n-gram) |
| Parametros activos | 3B por token (8 de 256 expertos enrutados + 1 experto compartido por capa) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), IQ3_XXS (3,25 bpw), IQ3_S (3,50 bpw); embedding de tokens en BF16; tabla n-gram en BF16 o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE disperso de 40 capas que combina dos mecanismos de atención en un patrón repetido de tres capas de atención lineal Gated DeltaNet seguidas de una capa de Qwen Sparse Attention (30 capas lineales y 10 sparse). Cada capa contiene 256 expertos enrutados, de los cuales 8 se activan por token, más un experto compartido. Los expertos enrutados concentran 32,2B de los 34,5B parámetros sobre los que se mide el bit-width. El modelo incluye además un embedding de n-gramas de 20B parámetros y una capa MTP (multi-token prediction), que no se contabilizan en el bpw.

Sobre el proceso de cuantización: GSQ es un método de cuantización escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajación Gumbel-Softmax, cerrando buena parte de la brecha entre cuantización escalar y vectorial a 2-3 bits. RCO asigna uno de K tipos de cuantización a cada uno de N tensores bajo un presupuesto de tamaño total, reformulando la restricción como una variedad riemanniana suave en espacio logit para permitir optimización basada en gradientes directamente sobre la pérdida de la tarea, sin hiperparámetros específicos de la restricción. La asignación se hace por capa (no por experto, algo que GGUF no puede expresar), por separado para las proyecciones gate/up y down. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) heredado del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que sugiere capacidades de visión.
- Generación de código y razonamiento matemático, con benchmarks reportados en AIME25, GPQA-Diamond y LiveCodeBench v6.
- Ventana de contexto de 1M tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Decodificación con tabla de n-gramas externa (leída desde SSD) que acelera la generación sin consumir VRAM.

## Casos de uso

- Despliegue de un MoE de 35B en GPU de consumo: el build IQ2_S ocupa 11,88 GB en VRAM con `-ngl 99`, lo que permite ejecutarlo en tarjetas de 12-16 GB manteniendo la calidad de un modelo de 35B con 3B activos.
- Análisis de documentos muy largos: la ventana de 1M tokens permite procesar libros completos, expedientes o bases de código extensas en una sola pasada sin truncamiento.
- Asistentes con memoria de contexto amplia: conversaciones multi-turno de larga duración donde el historial completo cabe en el contexto, útil para soporte técnico especializado.
- Generación de código en pipelines de CI/CD: el modelo base reporta resultados en LiveCodeBench v6, lo que lo hace apto para revisión automática de parches y generación de tests en entornos con recursos limitados.
- Razonamiento matemático y científico: los benchmarks AIME25 y GPQA-Diamond indican utilidad en tareas de resolución de problemas y preguntas de nivel graduado, desplegable en estaciones de trabajo con una sola GPU.
- Procesamiento de imagen y texto: al heredar el pipeline image-text-to-text, puede emplearse en tareas de descripción de imágenes, extracción de información de documentos escaneados o respuesta a preguntas sobre capturas.
- Evaluación de métodos de cuantización: los cuatro builds permiten comparar el impacto de distintos bpw sobre la calidad en un mismo modelo, útil para investigación en compresión de modelos.

## Benchmarks y rendimiento

La model card incluye una figura comparativa del modelo base frente a las cuantizaciones GSQ-RCO en AIME25, GPQA-Diamond y LiveCodeBench v6, pero no se proporcionan los valores numéricos en el texto disponible. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (con `-ngl 99`): 11,88 GB (IQ2_S), 12,96 GB (Q2_K_XL), 14,03 GB (IQ3_XXS), 15,11 GB (IQ3_S). El embedding de tokens (1,02 GB) se mantiene en memoria del sistema y la tabla n-gram se lee desde SSD, por lo que ninguno de los dos consume VRAM.
- Tamaño total en disco: 13,39 GB (IQ2_S), 14,46 GB (Q2_K_XL), 15,54 GB (IQ3_XXS), 16,61 GB (IQ3_S), más la tabla n-gram (40,96 GB en BF16 o 21,76 GB en Q8_0).
- GPU recomendadas: tarjetas de 16 GB o más (RTX 4080/4090, RTX 5080/5090, A100, H100, L40S) para los builds IQ3; tarjetas de 12 GB (RTX 3060 12GB, RTX 4070) para IQ2_S.
- Cabe en GPU de consumo: sí, en RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090 y equivalentes, siempre que se use el build adecuado al tamaño de VRAM.
- Opciones de despliegue: llama.cpp (soporte nativo de Qwen4 y de la tabla n-gram); no se mencionan vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B + 20B n-gram | 3B | 1M | Apache 2.0 | safetensors |
| Este repo (GSQ-RCO) | 35B + 20B n-gram | 3B | 1M | Apache 2.0 | GGUF (2,75-3,50 bpw) |
| Cuantizaciones GGUF uniformes de Qwen4-35B-A3B | 35B + 20B n-gram | 3B | 1M | Apache 2.0 | GGUF |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Es una cuantización de terceros (usuario cc1244578151) sobre el modelo oficial Qwen; no es una publicación del equipo de Qwen ni del DASLab, aunque los métodos GSQ y RCO sí provienen del DASLab.
- Los builds de 2,75-3,50 bpw implican pérdida de calidad respecto al modelo base en BF16; la magnitud exacta no se cuantifica en el texto disponible.
- La asignación de tipos de cuantización es por capa, no por experto, lo que limita la granularidad de la compresión en los expertos enrutados.
- La tabla n-gram debe descargarse por separado (40,96 GB en BF16 o 21,76 GB en Q8_0) y colocarse junto al modelo con el nombre esperado; sin ella el modelo no funciona correctamente.
- La lectura de la tabla n-gram desde SSD introduce dependencia del almacenamiento y puede afectar a la latencia en discos lentos.
- El modelo base puede presentar sesgos y alucinaciones; no se documentan mitigaciones específicas en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B por si impone restricciones adicionales.
- No se dispone de información sobre idiomas soportados ni sobre evaluación de sesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cc1244578151/my-Qwen4-35B-A3B-GSQ-RCO-NGRAM-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Código RCO: https://github.com/IST-DASLab/RCO
- Organización DASLab: https://github.com/IST-DASLab
