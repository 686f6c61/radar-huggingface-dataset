# afsozer/Veciz-26B-A4B-MLX

## Resumen

Veciz-26B-A4B-MLX es la versión cuantizada en formato MLX del modelo afsozer/Veciz-26B-A4B, un modelo de lenguaje especializado en reescritura y edición de texto en turco. Lo desarrolla el usuario afsozer y está pensado para ejecutarse en Apple Silicon mediante la librería mlx-lm y servidores compatibles con MLX. El modelo resuelve el problema de la edición estilística del turco: elimina clichés y adornos innecesarios preservando cifras, fechas, abreviaturas y el significado original.

La arquitectura es un transformer con mezcla de expertos (MoE) derivado de la familia gemma4, con 25.233.141.790 parámetros totales y aproximadamente 4B parámetros activos por token. La cuantización es mixta: 8 bits para atención compartida, mlp denso paralelo, router, embed_tokens y lm_head (236 capas de alta precisión), y 5 bits para los 128 expertos MoE dispersos, todo con group_size=64 y solo capas de texto. El resultado ocupa 17,0 GiB, lo que permite ejecutarlo en máquinas Apple Silicon de 32 GB.

Es relevante ahora porque ofrece una alternativa local y ligera para tareas de reescritura profesional en turco en hardware de consumo, con una licencia Apache 2.0 permisiva y un rendimiento medido que supera al modelo base BF16 en varias métricas de estilo y control de formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia gemma4 |
| Parametros totales | 25.233.141.790 |
| Parametros activos | ~4B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX mixta 5/8 bits (group_size=64): 8 bits en self_attn, mlp denso, router, embed_tokens y lm_head; 5 bits en 128 expertos switch_glu |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una adaptación cuantizada del BF16 afsozer/Veciz-26B-A4B, que a su vez parte de la arquitectura gemma4 con mezcla de expertos. La estructura MoE combina atención compartida y un mlp denso paralelo con 128 expertos dispersos de tipo switch_glu; en cada token solo se activan unos 4B parámetros, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño total. La cuantización mixta mantiene en 8 bits las capas sensibles a la morfología del turco (atención, router, embeddings y cabeza de salida) y rebaja a 5 bits únicamente los expertos, preservando la calidad de los sufijos turcos y el throughput.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card menciona que el modelo base es un modelo de reescritura y edición de turco natural, y que la versión MLX conserva el ajuste al turco y la velocidad de generación. El modelo expone un modo de pensamiento controlable mediante chat_template_kwargs con enable_thinking, que en producción se recomienda desactivar.

## Capacidades

- Generación de texto y reescritura de documentos en turco natural.
- Edición estilística: eliminación de clichés, adornos y frases vacías.
- Preservación de hechos: mantiene cifras, fechas, abreviaturas y significado (97,8% de retención factual en la suite de 56 tareas).
- Tareas de formato con múltiples restricciones (8/8 en la suite de evaluación).
- Control de formato limpio en documentos largos (0/3 resultados con Markdown no deseado en el set de generalización).
- Conversación multi-turno mediante plantilla de chat.
- Modo de pensamiento activable o desactivable (etiquetas think gestionadas por la plantilla).
- No se documenta soporte de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Edición de boletines y comunicados internos: el modelo reescribe borradores en turco eliminando clichés y conservando cifras y fechas, adecuado por su alta retención factual (97,8%) y su control de formato limpio.
- Corrección de correos corporativos: permite pasar un borrador con fórmulas vacías a un texto natural y directo, manteniendo números de expediente, importes y horarios, como muestra el ejemplo de la model card con el presupuesto de 6.200 TL y la fecha del 19 de mayo.
- Normalización de documentación técnica en turco: reescribe manuales y notas preservando abreviaturas y referencias numéricas, gracias a la cuantización de 8 bits en las capas de embeddings y atención que protegen la morfología turca.
- Publicación editorial local: al ocupar 17 GiB, cabe en un Mac con 32 GB de memoria unificada y permite editar textos sin enviar datos a servicios en la nube, útil para contenido confidencial.
- Preprocesado en pipelines de traducción o publicación: se puede usar como paso previo de limpieza estilística antes de publicar contenido generado por otros sistemas, con temperatura 0,25 y top_p 0,88 recomendados.
- Servicio local compatible con OpenAI: se puede desplegar con un servidor MLX que exponga /v1/chat/completions y consumirlo desde herramientas internas de edición sin depender de APIs externas.
- Formateo de contenido con restricciones: tareas que exigen mantener listas, encabezados o estructuras concretas sin introducir Markdown no deseado, donde el modelo obtiene 8/8 en la suite de formato.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre una suite de 56 tareas de reescritura avanzada en turco (48 de reescritura y 8 de formato multi-restricción, 413 elementos factuales, temperature=0,25, top_p=0,88, min_p=0,06):

| Modelo | Precisión | Tamaño | Puntuación de clichés (menor es mejor) | Retención factual | Control limpio | Formato múltiple |
|---|---|---:|---:|---:|---:|---:|
| google/gemma-4-26B-A4B-it (base) | BF16 | ~52 GB | 12,52 | 99,0% (409/413) | 3/4 | 7/8 |
| afsozer/Veciz-12B-MLX-8bit | MLX 8 bits | 12,0 GB | 4,52 | 96,6% (399/413) | 4/4 | 8/8 |
| afsozer/Veciz-26B-A4B | BF16 | ~52 GB | 3,01 | 97,1% (401/413) | 4/4 (0,00) | 8/8 |
| afsozer/Veciz-26B-A4B-MLX | MLX mixta 5/8 | 17,0 GiB | 2,85 | 97,8% (404/413) | 4/4 (0,00) | 8/8 |

En un set de generalización independiente de 28 tareas (24 de reescritura y 4 de formato, 260 elementos factuales), la versión MLX mixta 5/8 obtuvo 99,6% (259/260) de retención factual y 0/3 resultados con Markdown no deseado en documentos largos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 17,0 GiB para los pesos en cuantización mixta 5/8 bits; se recomienda un sistema con al menos 32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en configuraciones de 32 GB o más); no está pensado para GPU NVIDIA ni ROCm, ya que el formato es MLX.
- Cabe en hardware de consumo: sí, en Mac con 32 GB de memoria unificada; en configuraciones de 24 GB el margen es insuficiente.
- Opciones de despliegue: mlx-lm (CLI y API de Python) y servidores MLX compatibles con la API de OpenAI (endpoint /v1/chat/completions).
- Latencia y throughput: no se publican cifras concretas; la model card indica que el uso de solo 4B parámetros activos por token proporciona alta velocidad de generación, pero no se ofrecen tokens por segundo medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| afsozer/Veciz-26B-A4B-MLX | 25,2B totales, ~4B activos | no disponible | MLX mixta 5/8 bits | 17,0 GiB | Apache 2.0 | Hugging Face (MLX) |
| afsozer/Veciz-26B-A4B | 25,2B totales, ~4B activos | no disponible | BF16 | ~52 GB | Apache 2.0 | Hugging Face |
| afsozer/Veciz-12B-MLX-8bit | 12B (no se detalla arquitectura) | no disponible | MLX 8 bits | 12,0 GB | Apache 2.0 | Hugging Face (MLX) |
| google/gemma-4-26B-A4B-it | 26B totales, ~4B activos | no disponible | BF16 | ~52 GB | no disponible en la información | Modelo base de referencia |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para reescritura y edición en turco; su rendimiento en otras tareas (código, matemáticas, razonamiento general) no está documentado.
- Idioma único: solo se declara soporte de turco (tr); no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinación: aunque la retención factual medida es alta (97,8% en la suite principal y 99,6% en el set de generalización), existe un porcentaje residual de pérdida o alteración de hechos (9 de 413 elementos en la suite principal).
- Sesgos: no se documentan análisis de sesgos en la información disponible; al derivar de gemma4, puede heredar sesgos del modelo base y del corpus de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y verificar las condiciones del modelo base gemma4, cuyos términos no se detallan en la información proporcionada.
- Dependencia de hardware: el formato MLX limita el despliegue a Apple Silicon; no es portable a GPU NVIDIA sin reconversión.
- Configuración sensible: los resultados publicados se obtuvieron con temperature=0,25, top_p=0,88 y min_p=0,06; desviarse de estos valores puede degradar la calidad de la reescritura.
- Contexto no especificado: se desconoce la longitud máxima de contexto, lo que impide garantizar el comportamiento en documentos muy largos.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/afsozer/Veciz-26B-A4B-MLX
- Modelo base BF16: https://huggingface.co/afsozer/Veciz-26B-A4B
- Modelo hermano compacto: https://huggingface.co/afsozer/Veciz-12B-MLX-8bit
- Modelo base de referencia: google/gemma-4-26B-A4B-it (referenciado en la model card, sin enlace directo en la información disponible)
