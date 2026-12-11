# giangkh19/vi-decision-v1

## Resumen

vi-decision-v1 es un ajuste fino en vietnamita del modelo Mapika/decider-4b, un modelo de decisión que no genera texto libre: lee un estado (un mensaje, una conversación o un documento), una pregunta con tipo y una lista explícita de opciones, y devuelve en un único forward pass una distribución de probabilidad sobre esas opciones. Está desarrollado por el usuario giangkh19 y su propósito es servir como componente programático para enrutado, detección de intención, compuertas de seguridad (por ejemplo, "¿esto es una estafa?") y comprensión lectora sobre documentos cortos.

El modelo parte de la arquitectura Qwen3.5-4B-Base con 4.205.751.296 parámetros y se distribuye como pesos fusionados en bf16 (8,4 GB de repositorio). Solo incluye la parte de texto del modelo base: la componente de visión de decider-4b no está presente. Los tipos de respuesta entrenados son `choice` (una entre N opciones, probado hasta 25) y `noul` (sí/no); las preguntas de tipo `score` no se entrenaron y no se evaluaron.

Su relevancia radica en que mejora de forma sustancial el comportamiento del modelo base en vietnamita: la precisión en el conjunto golden sube del 84,9 % al 91,2 %, y en preguntas de sí/no con respuesta "Có" (sí) pasa del 66,8 % al 89,4 %, corrigiendo el sesgo del base hacia la respuesta negativa. Además, las probabilidades están calibradas específicamente para vietnamita (ECE de validación 0,025 en choice y 0,022 en sí/no), lo que permite usar umbrales de confianza en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5-4B-Base (modelo de decisión, sin generación de texto) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 fusionado) |

## Arquitectura y entrenamiento

El modelo es un transformer denso basado en Qwen3.5-4B-Base, adaptado para clasificación de opciones en un solo paso hacia delante en lugar de generación autoregresiva. El ajuste se realizó con LoRA de rango 32 y alpha 64 sobre todas las capas lineales, con tasa de aprendizaje 1,4e-4, warmup del 3 %, batch de 32 (8 × 4 de acumulación), 2 épocas (3.394 pasos), longitud máxima de 4.096 tokens y gradient checkpointing, todo ello en una única RTX 4090 durante 4,4 horas. El checkpoint del paso 3.000 se eligió por NLL de validación y los adaptadores se fusionaron en los pesos bf16.

El conjunto de entrenamiento consta de 54.287 filas: 47.058 filas de splits de entrenamiento de conjuntos públicos vietnamitas (MASSIVE, ViSFD, ViANLI, ViLexNorm, SIB-200, XQuAD, MLQA, Belebele, XCOPA, ViHOS, ViCTSD, ViHealthQA, ViOCD, entre otros) más filas internas de vietnamita informal (dialectos, teencode, sin diacríticos, erratas de Telex, mezcla de código, sarcasmo, peticiones indirectas y mensajes largos y divagantes); 3.987 filas de opciones largas (8 a 25 opciones); 1.502 filas de "no hay información suficiente" construidas a partir de pasajes de XQuAD/MLQA con la frase de respuesta eliminada y su fila de control correspondiente; 1.500 filas aritméticas (tiempo, fechas, días de la semana, dinero, ratios, conteo y datos faltantes) con respuestas calculadas por código; y 240 filas de "no hay información suficiente" escritas por Claude y conservadas solo cuando un segundo modelo ciego respondía lo mismo. Como técnica de retención, 8.846 filas choice que decider-4b ya acertaba se entrenaron hacia la propia distribución de probabilidad del modelo base (soft targets) en lugar de hacia la etiqueta one-hot.

## Capacidades

- Clasificación de opciones múltiples: devuelve una distribución de probabilidad sobre una lista explícita de opciones (probado hasta 25 opciones).
- Preguntas de sí/no con opciones explícitas y calibración de la confianza.
- Detección de "no hay información suficiente" cuando se incluye una opción explícita de ese tipo y el texto no resuelve la pregunta.
- Comprensión lectora sobre documentos cortos y pasajes.
- Manejo de vietnamita informal: dialectos, teencode, texto sin diacríticos, erratas de Telex, mezcla de código, sarcasmo y peticiones indirectas.
- Razonamiento aritmético básico sobre tiempo, fechas, días de la semana, dinero, ratios y conteo (con limitaciones, ver más abajo).
- Integración programática mediante la librería decider-ai (`Decider.decide`), pensada para ser llamada desde software.
- No soporta generación de texto libre, tool calling, agentes ni visión.

## Casos de uso

- Enrutado de peticiones en atención al cliente: el modelo recibe el mensaje del cliente y una lista de intenciones (consultar pedido, cancelar, cambiar dirección, preguntar precio) y devuelve la probabilidad de cada una en un solo forward pass, lo que permite derivar al departamento correcto con un umbral de confianza calibrado.
- Compuertas de seguridad y antifraude: con una pregunta de sí/no del tipo "¿este mensaje es una estafa?", la confianza calibrada (ECE 0,022 en sí/no) permite fijar umbrales y escalar a revisión humana los casos por debajo de 0,7.
- Comprensión lectora sobre documentos cortos: extraer la respuesta a una pregunta cerrada sobre un pasaje, incluyendo la opción "no hay información suficiente" para evitar respuestas forzadas cuando el texto no la contiene.
- Clasificación de tickets y correos: asignar categoría entre un conjunto fijo de etiquetas, aprovechando el entrenamiento con opciones largas (hasta 25) para taxonomías amplias.
- Moderación y análisis de sentimiento o intención en vietnamita informal: al haberse entrenado con teencode, texto sin diacríticos y mezcla de código, es adecuado para contenido de redes sociales y foros.
- Extracción de datos estructurados en pipelines: responder preguntas de sí/no o de elección sobre registros y documentos para poblar campos booleanos o categóricos, con la probabilidad como señal de calidad.
- Validación de formularios y datos: comprobar si un campo o una frase de un documento satisface una condición expresada como pregunta de elección.

## Benchmarks y rendimiento

Todos los resultados son precisión sobre conjuntos vietnamitas no vistos en entrenamiento (deduplicación a nivel de contexto contra los datos de entrenamiento).

| Conjunto | decider-4b | vi-decision-v1 |
|---|---|---|
| Validación (2.482 filas) | 82,1 % | 92,5 % |
| Golden (3.708 filas, 34 etiquetas) | 84,9 % | 91,2 % |
| Golden, choice | 88,5 % | 91,6 % |
| Golden, sí/no con oro "Có" (sí) | 66,8 % | 89,4 % |
| Golden, sí/no con oro "Không" (no) | 92,6 % | 92,0 % |

En el conjunto golden, comparación por pares: 349 filas solo las acierta vi-decision-v1 y 117 solo decider-4b (McNemar p < 0,001). El ECE golden con las temperaturas ajustadas es 0,016.

Conjunto de sondeo (262 preguntas escritas para esta versión, 15 a 25 opciones, cada una con la respuesta al principio, en medio y al final de la lista, más una versión de 5 opciones):

| Métrica | decider-4b | vi-decision-v1 |
|---|---|---|
| Todas las versiones de lista larga | 88,5 % | 88,8 % |
| Respuesta colocada primero en lista larga | 90,1 % | 88,2 % |
| Preguntas "no hay información suficiente" (listas largas) | ~91 % | ~85 % |
| Acierta con 5 opciones pero falla con 15-25 | 30 | 28 |
| La respuesta cambia solo por la posición | 29 | 24 |
| Negación dura ("qué afirmación NO es cierta") | ~99 % | ~94 % |
| Números (tiempo, fechas, dinero, ratios, conteo) | 66,0 % | 64,7 % |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8,4 GB solo para los pesos, más memoria para activaciones y contexto; se recomienda al menos 12-16 GB para trabajar con comodidad.
- GPU recomendadas: RTX 4090 (usada en el entrenamiento), A100, H100 o L40S para despliegue con concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080, 4090, RTX 5070 Ti y superiores); en 12 GB puede requerir cuantización, no publicada por el autor.
- Opciones de despliegue: la librería decider-ai (versión 1.10.0 con la que se entrenó y probó); al ser pesos safetensors de un transformer estándar, es compatible con frameworks de inferencia habituales, aunque el autor solo documenta decider-ai.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento completo de 3.394 pasos en una RTX 4090 tardó 4,4 horas, dato no extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión golden (vi) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vi-decision-v1 | 4,2 B | 4.096 | 91,2 % | Apache 2.0 | Hugging Face |
| Mapika/decider-4b (base) | 4,2 B (con visión) | no disponible | 84,9 % | no disponible en la información | Hugging Face |
| Alternativas de clasificación vietnamita de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo documentado es el modelo base decider-4b, del que este ajuste mejora la precisión global y, sobre todo, el sesgo hacia la respuesta negativa en preguntas de sí/no.

## Limitaciones y advertencias

- El modelo no genera texto: solo devuelve distribuciones de probabilidad sobre opciones explícitas; no sirve para respuestas abiertas ni para tool calling.
- Debilidad en cálculo: 64,7 % en preguntas numéricas (tiempo, fechas, dinero, ratios, conteo), ligeramente por debajo del base (66,0 %); no debe usarse como calculadora fiable.
- Negación dura: ~94 % frente al ~99 % del base en preguntas del tipo "qué afirmación NO es cierta".
- "No hay información suficiente": ~85 % frente al ~91 % del base en listas largas; puede elegir esa opción de más cuando la pregunta sí tiene respuesta.
- Sensibilidad a la posición de la respuesta en listas largas: la precisión baja al 88,2 % cuando la respuesta va primero, y 24 preguntas cambian de respuesta solo por el orden de las opciones.
- Solo vietnamita: no se ha entrenado ni evaluado en otros idiomas.
- Las preguntas de tipo `score` no se entrenaron y no se evaluaron; su comportamiento no está garantizado.
- Las temperaturas de calibración están ajustadas al conjunto de validación vietnamita; la calibración puede degradarse en dominios muy distintos.
- Riesgo de alucinación estructural: al ser un clasificador de opciones, el riesgo se traduce en elegir una opción incorrecta con alta confianza, no en inventar texto; aun así, se recomienda umbral de confianza y revisión humana.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Mapika/decider-4b, cuya licencia no se detalla en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giangkh19/vi-decision-v1
- Modelo base: https://huggingface.co/Mapika/decider-4b
- Código de la librería decider-ai: https://github.com/Mapika/decider
