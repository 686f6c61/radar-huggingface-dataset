# cryptonaut/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced

## Resumen

Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced es una cuantización GGUF de la familia Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal (texto e imagen) desarrollado originalmente por Alibaba Qwen y adaptado por el usuario HauhauCS (republicado en el Hub bajo la cuenta cryptonaut). El modelo base tiene 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, una ventana de contexto nativa de 1.048.576 tokens y una arquitectura híbrida de 40 capas que combina Gated DeltaNet con atención dispersa (Qwen Sparse Attention).

La adaptación aplica el perfil de "desensurado" Balanced de HauhauCS, que según el autor elimina el comportamiento de rechazo (0/465 rechazos en su evaluación) sin modificar los datasets ni las capacidades previstas del modelo base: razonamiento, agentic coding, visión y conversación multilingüe. Se distribuye exclusivamente en formato GGUF con cuantizaciones personalizadas K_P ("Perfect") e incluye la cabeza MTP (Multi-Token Prediction) nativa para decodificación especulativa en llama.cpp, con una mejora declarada de hasta el 13 % de velocidad frente al MTP estándar.

Es relevante ahora porque combina tres tendencias recientes: modelos MoE de gran contexto, multimodalidad integrada y decodificación especulativa nativa, todo empaquetado para inferencia local con llama.cpp. La licencia Apache 2.0 facilita su uso comercial, aunque el perfil de desensurado introduce riesgos que deben evaluarse antes de desplegarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Gated DeltaNet y Qwen Sparse Attention (40 capas: 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE))) |
| Parametros totales | 35B (aproximadamente 35.000 millones; 56.376.690.560 parámetros de pesos completos según metadatos del Hub, incluyendo tabla de embeddings n-gram de 20B y cabeza MTP de 2B) |
| Parametros activos | Aproximadamente 3B por token (MoE con 256 expertos, 8 enrutados + 1 compartido activos, tamaño intermedio de experto 512) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF: Q8_K_P, Q6_K_P, Q5_K_P, Q4_K_P, IQ4_XS, Q3_K_P, IQ3_M, IQ3_XS, Q2_K_P, IQ2_M; proyector de visión en F16 |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tabla de embeddings n-gram en Q8_0 y cabeza MTP incluida); proyector de visión GGUF F16 separado (899 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida de 40 capas con un patrón repetido de 10 bloques compuestos por tres capas Gated DeltaNet seguidas de una capa de Qwen Sparse Attention, cada una acompañada de su capa MoE. El MoE cuenta con 256 expertos, de los cuales 8 están enrutados y 1 es compartido por token, con un tamaño intermedio de experto de 512. El tamaño oculto es de 2.048 y el vocabulario tiene 248.320 tokens (con padding). Incluye una capa MTP nativa entrenada para borrador multi-paso, lo que habilita decodificación especulativa estándar.

La adaptación de HauhauCS no modifica los datasets de entrenamiento ni las capacidades previstas del modelo base; aplica un perfil de desensurado ("Balanced") sobre los pesos. Las cuantizaciones K_P ("Perfect") son cuantizaciones personalizadas que, según el autor, preservan selectivamente la calidad en las capas más sensibles, ofreciendo una calidad equivalente a uno o dos niveles de cuantización superior con solo un 5-15 % más de tamaño. Todas las cuantizaciones de texto incluyen la tabla de embeddings n-gram en Q8_0 (21,76 GB) y la cabeza MTP actualizada de diciembre de Qwen para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo modo de pensamiento (etiquetas think) según las capacidades heredadas del modelo base.
- Comprensión de imágenes mediante un proyector de visión F16 separado (pipeline image-text-to-text).
- Generación de código y tareas agentic coding, con soporte para tool calling y function calling.
- Razonamiento matemático y resolución de problemas complejos.
- Conversaciones multi-turno con contexto muy largo (hasta 1.048.576 tokens), adecuado para sesiones extensas de roleplay y tareas de contexto largo.
- Capacidades multilingües (inglés, chino y otros idiomas).
- Decodificación especulativa mediante la cabeza MTP nativa, con mejora declarada de hasta el 13 % de velocidad frente al MTP estándar.
- Comportamiento sin rechazos (0/465 rechazos en la evaluación del autor), con posible preámbulo mínimo o seguimiento en prompts difíciles.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener el historial completo de interacciones largas sin truncar y con capacidad de respuesta multimodal si el cliente envía imágenes.
- Generación de código en producción: soporta tool calling y agentic coding, por lo que puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores con razonamiento multi-paso.
- Agentes autónomos de múltiples pasos: la combinación de MoE con 3B activos, contexto de 1M tokens y tool calling lo hace adecuado para agentes que ejecutan secuencias largas de acciones con latencia contenida.
- Análisis de documentos e imágenes: el proyector de visión F16 permite extraer información de capturas, diagramas y documentos escaneados junto con texto, útil en flujos de extracción de datos.
- Roleplay y escritura creativa: el perfil de desensurado Balanced y el contexto extenso permiten sesiones de narrativa interactiva sin rechazos, con recomendación de profundidad 2 en decodificación especulativa para este uso.
- Asistente de investigación con contexto largo: la ventana de 1M tokens permite procesar libros completos, bases de código extensas o transcripciones largas en una sola pasada para resumen, preguntas y respuestas o extracción estructurada.
- Evaluación de seguridad y red teaming: al ser un modelo sin rechazos, puede emplearse en entornos controlados para estudiar comportamiento de modelos, sesgos y respuestas a prompts adversarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaño del archivo GGUF): IQ2_M 34,08 GB; Q2_K_P 35,79 GB; IQ3_XS 36,95 GB; IQ3_M 37,91 GB; Q3_K_P 39,66 GB; IQ4_XS 41,24 GB; Q4_K_P 44,17 GB; Q5_K_P 48,10 GB; Q6_K_P 51,77 GB; Q8_K_P 60,49 GB. Sin la tabla de embeddings n-gram (Engram), los tamaños bajan a 12,32-38,73 GB según cuantización.
- El proyector de visión F16 añade 899 MB y solo es necesario para entrada de imagen.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pesos, las cuantizaciones Q4 y superiores requieren GPUs de 48-80 GB (A100 80GB, H100, o múltiples RTX 4090); las cuantizaciones IQ2/IQ3 podrían caber en configuraciones de 24-48 GB, aunque no hay datos confirmados.
- No cabe en una única GPU de consumo de 24 GB con las cuantizaciones publicadas, salvo configuraciones con offload a CPU o sin la tabla Engram.
- Opciones de despliegue: llama.cpp (llama-server con `--spec-type draft-mtp`, `--spec-draft-n-max 2` o 3, `--n-gpu-layers all`, `--jinja`); compatible con endpoints del Hub; LM Studio (los quants K_P pueden mostrarse como `?` en la columna de cuantización, pero cargan y funcionan).
- Latencia y throughput estimados: no disponible; el autor declara hasta un 13 % de mejora de velocidad frente al MTP estándar con la cabeza MTP actualizada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced | 35B totales / ~3B activos (MoE) | 1.048.576 | Apache 2.0 | GGUF | Desensurado, multimodal, MTP nativo |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos (MoE) | 1.048.576 | Apache 2.0 | safetensors (base) | Modelo original con alineación de seguridad estándar |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El perfil de desensurado elimina los rechazos, lo que implica que el modelo puede generar contenido dañino, ilegal o inapropiado; no es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos de benchmarks que cuantifiquen su fiabilidad.
- La variante Balanced puede producir preámbulos mínimos o seguimientos en prompts difíciles, lo que puede afectar a la consistencia en tareas críticas.
- Idiomas soportados limitados a inglés, chino y multilingüe genérico; el rendimiento en español no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la adaptación deben cumplir también las condiciones de la licencia del modelo original.
- Los archivos GGUF son muy grandes (34-60 GB) y la tabla de embeddings n-gram de 21,76 GB incrementa notablemente los requisitos de memoria; sin ella el tamaño se reduce sustancialmente.
- El widget de compatibilidad de hardware de Hugging Face puede no reconocer los quants K_P; hay que usar "View variants" o "Files and versions".
- El modelo está en refinamiento activo según el autor; el comportamiento puede cambiar entre versiones.
- No se han publicado resultados de benchmarks ni datos de latencia/throughput, por lo que las estimaciones de rendimiento en producción no están verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/cryptonaut/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio original de la adaptación (HauhauCS): https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced
- Discord del autor: https://discord.gg/SZ5vacTXYf
