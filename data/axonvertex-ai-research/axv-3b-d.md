# AXONVERTEX-AI-RESEARCH/AXV-3B-D

## Resumen

AXV-3B-D es un modelo de decisión de código abierto de 3.849.090.048 parámetros (3,85 B) desarrollado por AXONVERTEX AI, obtenido mediante fine-tuning con LoRA del modelo Ministral 3 3B Instruct de Mistral AI. A diferencia de un modelo de chat al uso, no genera texto: lee un contenido, una pregunta y una lista fija de opciones (entre 2 y 26) y devuelve una probabilidad para cada opción en una sola pasada, sin muestreo aleatorio, de modo que la misma entrada produce siempre la misma salida. Está pensado para tareas de clasificación, enrutamiento, triaje, comprobación de políticas y verificación de afirmaciones, con un umbral de confianza que permita aceptar automáticamente las respuestas seguras y derivar el resto a revisión humana.

El modelo hereda la arquitectura multimodal de su base: red de texto de 26 capas con ancho 3.072, 32 cabezas de atención y vocabulario de 131.072 tokens, más un codificador de imagen de 24 capas y ancho 1.024 sin modificar. El entrenamiento y la evaluación se hicieron con un límite de 4.096 tokens para preguntas de solo texto (unos 3.000 palabras en inglés, incluyendo pregunta y opciones) y de 16.384 tokens para entradas con imagen. Soporta ocho idiomas (inglés, francés, portugués, ruso, italiano, alemán, chino y español) y se distribuye bajo licencia Apache-2.0 en safetensors BF16, además de variantes GGUF y MLX cuantizadas.

Su relevancia práctica está en el nicho de los modelos "juez": un clasificador de opciones cerradas con calibración explícita (ECE de 0,0605 en tres tareas públicas no vistas en entrenamiento) puede sustituir a un LLM generativo en pipelines de guardrails o selección de herramientas, con menor coste, salida determinista y capacidad de correr en GPU de consumo o incluso en CPU y Apple Silicon en sus variantes cuantizadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Mistral 3 / Ministral 3 3B); red de texto de 26 capas, ancho 3.072, 32 cabezas de atención; codificador de imagen de 24 capas, ancho 1.024 |
| Parámetros totales | 3.849.090.048 (3,85 B) según metadatos del Hub |
| Parámetros activos | no disponible (no es un MoE) |
| Longitud de contexto | 4.096 tokens para preguntas de solo texto (el código recorta: conserva los primeros 64 y los últimos 4.032); hasta 16.384 tokens con imagen (las peticiones más largas se rechazan, no se recortan) |
| Tipos de cuantización | BF16 (16 bits) en safetensors; GGUF de 8 bits y 5 bits; MLX de 8 bits y 5 bits |
| Idiomas soportados | en, fr, pt, ru, it, de, zh, es |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX |

Detalles adicionales de formato y tamaño en disco: 7,7 GB en 16 bits; 3,65 GB en GGUF 8 bits; 2,47 GB en GGUF 5 bits; 4,52 GB en MLX 8 bits; 3,23 GB en MLX 5 bits.

## Arquitectura y entrenamiento

El modelo parte de Ministral 3 3B Instruct (BF16), un transformer multimodal con torre de texto (26 capas, dimensión 3.072, 32 cabezas de atención, vocabulario de 131.072 tokens) y torre de imagen (24 capas, dimensión 1.024, heredada sin cambios). El fine-tuning se realizó con LoRA sobre las capas de atención y feed-forward de la red de texto, con los adaptadores fusionados después en los pesos del modelo. La salida no se trunca al vocabulario generativo, sino que los logits de las letras de opción se normalizan a probabilidades, lo que convierte al modelo en un clasificador de opciones cerradas.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. Sí se indica que los resultados de DecideBench v2 por categoría de pregunta guiaron el entrenamiento, y que el modelo superó sus controles de publicación en el segundo intento. En la variante GGUF existe un modo opcional de "notas" de hasta 360 tokens con una calculadora antes de emitir la respuesta; en el resto de formatos no hay paso de razonamiento ni texto generado. La inferencia es determinista: no hay muestreo aleatorio.

## Capacidades

- Decisión con opciones cerradas: preguntas de sí/no, elección de una opción entre 2 y 26, y puntuación en una escala con probabilidad por nivel y nivel medio.
- Clasificación de textos, políticas y verificación de afirmaciones; enrutamiento y triaje.
- Soporte multimodal de entrada texto e imagen (hasta 16.384 tokens cuando hay imagen).
- Capacidad multilingüe en inglés, francés, portugués, ruso, italiano, alemán, chino y español.
- Calibración de confianza declarada (ECE de 0,0605 sobre tres tareas públicas no usadas en entrenamiento), útil para umbrales y rechazo automático.
- Modo opcional de razonamiento en las variantes GGUF: notas de hasta 360 tokens con calculadora antes de responder (reduce el presupuesto de texto, que conviene mantener bajo ~3.700 tokens).
- Soporte de pregunta de sí/no con definición explícita de qué significa "sí" y qué significa "no".
- Integración con servidores vLLM y SGLang mediante `axv_decide_server.py` para preguntas de solo texto; servicio web local incluido en los tres scripts de ejecución.

## Casos de uso

- Guardrails en producción: clasificar respuestas de un LLM generativo como seguras, inseguras o dudosas con una lista de 2-26 opciones y un umbral de probabilidad; las respuestas de baja confianza se derivan a revisión humana gracias al ECE declarado de 0,0605.
- Selección de herramientas (tool selection): dado el prompt del usuario y una lista de herramientas disponibles como opciones, obtener la probabilidad de cada herramienta en una pasada, sin generación, lo que reduce el coste frente a un LLM juez generativo.
- Triaje de tickets de soporte: asignar categoría y prioridad combinando dos preguntas de `choose` sobre el contenido del ticket, con 4.096 tokens de contexto para hilos de correo largos (unos 3.000 palabras en inglés).
- Verificación de afirmaciones en documentos: comprobar si una afirmación está respaldada, contradicha o es indeterminada respecto a un fragmento de policy o contrato que quepa en el presupuesto de contexto.
- Evaluación de calidad en pipelines de datos: puntuar con `score` en una escala niveles de relevancia o toxicidad de forma determinista, reutilizable para deduplicación y filtrado reproducibles al no haber muestreo aleatorio.
- Revisión de imágenes en atención al cliente: clasificar capturas de pantalla o fotos de producto (hasta 16.384 tokens) como "válido", "borroso", "no corresponde" o "requiere reenvío", usando el codificador de imagen heredado de Ministral 3 3B.
- Juez de comparación A/B: pedir `choose` entre "A", "B" y "empate" para ordenar respuestas de modelos candidatos en evaluaciones internas, con la ventaja de inferencia determinista.
- Validación de políticas sobre tablas y datos estructurados: comprobar reglas de negocio sobre tablas de claims o facturas usando una opción por cada estado permitido.

## Benchmarks y rendimiento

| Prueba | Resultado | Nota |
|---|---|---|
| Decision Bench, 1.071 preguntas | 84,9 % | Puntuación de desarrollo, no es un test ciego |
| JevBench, 231 preguntas públicas | 72,7 % | Ejecución propia del autor, no oficial |
| DecideBench v2, 450 preguntas | 61,6 % | Sus resultados por tipo de pregunta guiaron el entrenamiento |
| Lens Signals, 621 preguntas | 88,9 % | Responder siempre "no" obtiene 74,7 % |
| DecisionBench (Hanno Labs), 23.900 preguntas | 55,7 % | 4.693 preguntas no pudieron procesarse |
| Test propio de políticas, tablas y afirmaciones, 5.000 preguntas | 74,7 % | Conjunto propio, no es un benchmark público |
| Decisiones públicas reales, 2.361 preguntas en siete conjuntos | 46,7 % a 71,3 % según el conjunto | Tabla con siete modelos en la model card |
| Error medio de calibración (ECE) | 0,0605 | Sobre tres tareas públicas nunca vistas en entrenamiento |

No hay datos de benchmarks estándar de la categoría (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores provienen del propio autor y varias no corresponden a conjuntos de test ciegos, por lo que deben tratarse como indicativas.

## Requisitos de hardware

- VRAM estimada para texto: unos 8 GB en 16 bits (medido por el autor sobre una versión anterior en el propio modelo, no en una versión definitiva), 4,3 GB en GGUF 8 bits, 3,2 GB en GGUF 5 bits. En Mac con MLX: 5,0 GB en 8 bits y 3,8 GB en 5 bits.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para los pesos BF16 completos; GPU de gama media (por ejemplo RTX 3060/4060 de 8 GB o superiores) para las versiones cuantizadas. No se especifican modelos concretos como A100 o H100.
- Cabe en GPU de consumo en sus variantes cuantizadas (GGUF 5/8 bits y MLX 5/8 bits) y, según la model card, las versiones pequeñas también funcionan en CPU convencional y Apple Silicon.
- Opciones de despliegue: `axv_decide.py` con PyTorch para los ficheros de 16 bits, `axv_decide_gguf.py` con llama.cpp para GGUF, `axv_decide_mlx.py` con MLX en Mac; todos incluyen un servicio web local. Para preguntas de solo texto, `axv_decide_server.py` conecta con servidores vLLM o SGLang. No está probado con Ollama.
- Restricción de memoria adicional: las peticiones de texto con imagen superiores a 16.384 tokens se rechazan, no se recortan, lo que exige validación previa en el pipeline.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Naturaleza | Licencia | Disponibilidad | Datos comparables |
|---|---|---|---|---|---|---|
| AXV-3B-D | 3,85 B | 4.096 tokens texto / 16.384 con imagen | Modelo de decisión multimodal, salida de probabilidades | Apache-2.0 | Hugging Face, GGUF y MLX | Decisión: 55,7-88,9 % según conjunto; ECE 0,0605 |
| Ministral 3 3B Instruct (modelo base) | ~3 B (familia Ministral 3) | superior al de este fine-tuning según la model card | LLM generativo multimodal instruct | Disponible en Hugging Face (licencia a consultar en su ficha) | Hugging Face | no disponible en esta ficha |
| Otros modelos juez de la misma familia AXONVERTEX | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona una tabla comparativa con siete modelos sobre decisiones públicas reales (2.361 preguntas en siete conjuntos), pero los valores concretos de esos modelos alternativos no figuran en la información disponible. No se han identificado en los datos proporcionados otras alternativas concretas de la categoría con las que comparar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- El modelo no genera texto: solo devuelve probabilidades sobre opciones; cualquier uso que requiera explicación o razonamiento libre (salvo las notas opcionales de la variante GGUF, hasta 360 tokens) está fuera de su alcance.
- Límite de contexto efectivo de 4.096 tokens en texto; si la entrada es más larga, el código descarta la parte central y conserva solo los primeros 64 y los últimos 4.032 tokens, con riesgo de perder información relevante en el medio del documento.
- Con imagen, las peticiones por encima de 16.384 tokens se rechazan en lugar de recortarse, lo que puede provocar errores en producción si no se preprocesa.
- Entre 2 y 26 opciones por pregunta; las etiquetas y el formato de la lista deben respetarse para obtener probabilidades fiables.
- Los resultados publicados mezclan conjuntos propios y conjuntos públicos; varios son puntuaciones de desarrollo no ciegas, y en Lens Signals la línea base trivial ("siempre no") alcanza el 74,7 %, apenas cinco puntos por debajo del modelo: en tareas desequilibradas hay que calibrar umbrales por clase.
- El error de calibración se midió en tres tareas públicas no vistas en entrenamiento; en dominios muy distintos puede degradarse.
- Contenido sesgado, riesgo de alucinación en la clasificación (decidir con confianza una opción incorrecta) y comportamiento dependiente del sesgo de los datos de entrenamiento: la model card menciona una sección de riesgos y uso responsable, cuyos detalles concretos no están en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de Ministral 3 3B Instruct, cuyas condiciones conviene verificar antes de desplegar.
- No probado con Ollama; el despliegue está documentado solo para PyTorch, llama.cpp, MLX, vLLM y SGLang.
- El modelo no fue entrenado ni evaluado por encima de su límite de 4.096 tokens de texto, aunque la base sí soporte más contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AXONVERTEX-AI-RESEARCH/AXV-3B-D
- Sitio del proyecto en Hugging Face Spaces: https://huggingface.co/spaces/AXONVERTEX-AI-RESEARCH/AXV-3B-D
- Guía de uso (HOWTO): https://huggingface.co/AXONVERTEX-AI-RESEARCH/AXV-3B-D/blob/main/HOWTO.md
- Versiones GGUF: https://huggingface.co/AXONVERTEX-AI-RESEARCH/AXV-3B-D-GGUF
- Versión MLX 8 bits: https://huggingface.co/AXONVERTEX-AI-RESEARCH/AXV-3B-D-MLX-8bit
- Versión MLX 5 bits: https://huggingface.co/AXONVERTEX-AI-RESEARCH/AXV-3B-D-MLX-5bit
- Modelo base (Ministral 3 3B Instruct): https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Web del autor: https://axonvertex.com · https://axonvertex.ai · https://research.axonvertex.dev
