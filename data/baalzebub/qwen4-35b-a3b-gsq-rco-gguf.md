# Baalzebub/Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-GGUF es una colección de cuantizaciones GGUF no uniformes del modelo Qwen4-35B-A3B, un mixture-of-experts disperso de 35B parámetros (3B activos por token) con 256 expertos enrutados por capa y una ventana de contexto de 1M tokens. La cuantización la produce Baalzebub aplicando GSQ (Gumbel-Softmax Quantization) y RCO (Riemannian Constrained Optimization), dos métodos desarrollados en el IST-DASLab (Institute of Science and Technology Austria) que asignan un tipo de cuantización distinto a cada tensor en función de su sensibilidad, bajo una restricción de tamaño global.

El repositorio ofrece ocho builds en dos familias: cuatro con tipos IQ para los expertos enrutados (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S, de 2,75 a 3,50 bits por peso) y cuatro con tipos escalares (Q3_K_XXS, Q3_K, Q3_K_XL, Q4_K_S, de 3,00 a 4,50 bits por peso). El autor recomienda Q3_K como equilibrio entre velocidad y calidad, y los builds escalares para cargas con alta concurrencia con el motor Strata.

Es relevante porque permite desplegar un modelo MoE de 35B con contexto de 1M en hardware de consumo: los expertos enrutados (32,2B de los 34,5B pesos medidos) se comprimen a 2,75-4,50 bits, mientras que el embedding de tokens (BF16) y la tabla n-gram (archivo separado, BF16 o Q8_0) se mantienen fuera de VRAM en llama.cpp.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida transformer: 40 capas (30 de Gated DeltaNet linear attention y 10 de Qwen Sparse Attention, en patrón 3+1), 256 expertos enrutados por capa (8 activos) más 1 experto compartido, embedding n-gram de 20B parámetros |
| Parametros totales | 35B (metadato Hub: 20.480.458.752 pesos contados; 34,53B medidos para el bpw, 32,2B en expertos enrutados) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00), IQ3_XXS (3,25), IQ3_S (3,50), Q3_K_XXS (3,00), Q3_K (3,50), Q3_K_XL (4,00), Q4_K_S (4,50); tipos usados: Q2_0, Q2_K, Q3_K, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0; asignados por tensor (por capa en los expertos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); dos archivos por build más tabla n-gram separada en BF16 o Q8_0 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un mixture-of-experts con 40 capas que alternan dos mecanismos de atención: 30 capas de Gated DeltaNet (atención lineal) y 10 de Qwen Sparse Attention, en un patrón repetido de tres capas lineales seguidas de una dispersa. Cada capa contiene 256 expertos enrutados (8 activos por token) más un experto compartido, y el modelo incorpora además un embedding n-gram de 20B parámetros y una capa MTP. La ventana de contexto alcanza 1M tokens. Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

La cuantización combina dos métodos del IST-DASLab. GSQ es una cuantización escalar post-entrenamiento que aprende conjuntamente la asignación de rejilla por coordenada y las escalas por grupo mediante una relajación de Gumbel-Softmax, cerrando buena parte de la brecha entre cuantización escalar y vectorial a 2-3 bits con formatos escalares estándar como GGUF. RCO reformula la restricción de presupuesto de tamaño como una variedad riemanniana suave en espacio logit, lo que permite optimizar directamente la loss con descenso de gradiente sin hiperparámetros específicos de la restricción. Los expertos enrutados concentran 32,2B de los 34,5B pesos sobre los que se mide el bpw, por lo que el reparto de precisión se hace por capa (no por experto, algo que GGUF no puede expresar), separando mitad gate/up y proyección down. El embedding de tokens se mantiene en BF16 en todos los builds.

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Procesamiento multimodal de imagen y texto (`pipeline_tag: image-text-to-text` en el Hub).
- Capacidades de programación y matemáticas (evaluadas en AIME25, LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE 1.1 según los gráficos de la model card).
- Uso de contexto largo: ventana de 1M tokens, útil para documentos extensos y agentes.
- Despliegue en llama.cpp con soporte nativo de Qwen4, con capa MTP y tabla n-gram fuera de VRAM.
- Alto rendimiento con concurrencia mediante los builds escalares y el motor Strata.
- Soporte de tool calling, capacidad de agentes, multilingüismo y soporte de audio: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con historial de hasta 1M tokens, donde el modelo mantiene contexto de tickets, correos y documentación sin truncar.
- Generación de código en producción: los benchmarks de LiveCodeBench v6 y Terminal-Bench 2.1 indican capacidad de resolver tareas de código y terminal; el build Q3_K de ~3,5 bpw permite ejecutarlo en un entorno de desarrollo con GPUs de gama alta de consumo.
- Agentes autónomos con herramientas: la combinación de contexto de 1M y el patrón híbrido de atención (30 capas lineales) reduce el coste de las ventanas largas típicas de bucles de agente con muchas llamadas a herramientas.
- Análisis de documentos e imágenes: el pipeline `image-text-to-text` y el contexto largo permiten procesar informes, capturas o páginas escaneadas con instrucciones sobre múltiples archivos.
- Inferencia con alta concurrencia: el autor recomienda los builds escalares (Q3_K, Q3_K_XL, Q4_K_S) con el motor Strata para cargas de servidor, donde la asignación por tensor mantiene calidad a tamaños reducidos.
- Despliegue en estación de trabajo con VRAM limitada: los builds IQ (hasta IQ2_S, 2,75 bpw) reducen el peso de los expertos y el embedding de tokens queda en RAM del sistema, no en VRAM.
- Razonamiento matemático asistido: evaluación en AIME25 y GPQA-Diamond en la model card, adecuado para resolución de problemas de competición y preguntas de dominio científico.

## Benchmarks y rendimiento

La model card incluye gráficos comparativos entre el modelo base y los builds GSQ-RCO en AIME25, GPQA-Diamond, LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE 1.1 (los builds IQ en los cinco; los escalares en los cuatro primeros), pero los valores numéricos no están disponibles en el texto proporcionado.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 194,9 GB en total, repartido en ocho builds; el peso de cada build depende del bpw (de 2,75 a 4,50 bits sobre 34,53B pesos, aproximadamente 12-20 GB por build) más la tabla n-gram, que puede quedar fuera de VRAM.
- El embedding de tokens (BF16) permanece en memoria del sistema y la tabla n-gram se lee desde SSD en llama.cpp, por lo que ninguno de los dos consume VRAM.
- GPUs recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumidor: no disponible; el tamaño de cada build (12-20 GB en los extremos) es compatible con GPUs de 24 GB en los builds IQ y Q3_K, pero no hay confirmación en la información.
- Opciones de despliegue: llama.cpp; el motor Strata para los builds escalares con alta concurrencia; vLLM, Ollama y TGI no están mencionados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B (3B activos) | 1M | Referencia de los gráficos de la model card (valores no disponibles) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-GSQ-RCO-Q3_K | 35B (3B activos) | 1M | El autor indica que no hay diferencia significativa frente a Q3_K_XL y Q4_K_S | Apache 2.0 | Hugging Face (este repo) |
| Qwen4-35B-A3B-GSQ-RCO-IQ2_S | 35B (3B activos) | 1M | El build más pequeño de la serie, 2,75 bpw | Apache 2.0 | Hugging Face (este repo) |

Otras alternativas de la misma categoría (otros MoE de ~35B o cuantizaciones GGUF de Qwen4) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Alucinación: el texto de la model card no describe tasas ni mitigaciones específicas para este modelo; el riesgo es el habitual en modelos de lenguaje de este tamaño y familia.
- Precisión reducida: RCO lo compensa con la asignación por tensor, pero los builds IQ, una capa MTP y el BPW se miden sin el embedding de tokens; el build IQ2_S (2,75 bpw) es el más agresivo.
- El reparto de cuantización es por capa, no por experto, porque GGUF no puede expresar precisión por experto; dentro de cada capa todos los expertos comparten tipo.
- La tabla n-gram debe colocarse como segundo archivo con el nombre exacto `Qwen4-35B-A3B-GSQ-RCO-<ID>-00002-of-00002.gguf`; omitirla o renombrarla incorrectamente puede impedir la carga.
- Idiomas soportados no disponibles: no se puede verificar cobertura multilingüe en la información proporcionada.
- Licencia Apache 2.0 en el repositorio, pero la licencia del modelo base y las condiciones de uso comercial de Qwen4 no están detalladas en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes a fecha de creación: no hay evidencia de uso en producción ni de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Baalzebub/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Código RCO: https://github.com/IST-DASLab/RCO
- Laboratorio DASLab: https://github.com/IST-DASLab
