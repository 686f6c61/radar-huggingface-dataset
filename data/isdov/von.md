# IsDov/von

## Resumen

Von 1.3 es un modelo de decisión no autorregresivo de tipo "System One" desarrollado por IsDov. A diferencia de los modelos generativos habituales, Von no produce texto token a token: recibe un estado, una pregunta y un conjunto de opciones descritas, y devuelve directamente una distribución de probabilidad sobre esas opciones en un único pase bidireccional del encoder. Esto lo hace adecuado para tareas de clasificación zero-shot, enrutamiento, triaje y evaluación de condiciones, donde la latencia y el coste por consulta importan más que la generación libre.

El modelo se construye sobre el backbone ModernBERT-large (aproximadamente 395 millones de parámetros totales) al que se añade una cabeza de scoring denominada Option-Marker. La versión 1.3 es una release de motor: los pesos no cambian respecto a 1.2. El modelo está marcado como archivado por el autor, que recomienda LiquidAI/d1-omni-600M para proyectos nuevos, aunque los pesos y el SDK `von-sdk` siguen disponibles.

Su relevancia radica en el enfoque: empaqueta estado, pregunta y todas las opciones candidatas en una sola secuencia, con marcadores `[MASK]` por opción, y calcula la respuesta con un softmax sobre los logits de esos marcadores. El coste es un único pase de encoder independientemente del número de opciones, con scoring invariante al orden desde la versión 1.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (ModernBERT-large) + cabeza Option-Marker |
| Parametros totales | 394.781.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32, 1.5 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (backbone) + option_marker.pt (cabeza) + marker_calibration.json |

## Arquitectura y entrenamiento

Von empaqueta el estado, la pregunta y cada opción candidata en una única secuencia de entrada. Cada opción recibe un marcador `[MASK]` cuyo estado oculto final es puntuado por una cabeza pequeña; un softmax sobre los logits de los marcadores produce la distribución de respuesta. El coste computacional es un solo pase de encoder con independencia del número de opciones. La modalidad Noul es una elección de dos opciones ("la condición se cumple / es falsa"), y Score es una elección sobre descripciones de nivel con la esperanza tomada sobre la distribución.

Desde la versión 1.2 incorpora scoring invariante al orden: dentro del encoder, los tokens de una opción solo atienden a la premisa compartida y a los tokens de esa misma opción, y los position ids de cada opción reinician al final de la premisa. Así, el logit de cada opción es función únicamente de (premisa, esa opción), de modo que permutar las opciones permuta los logits sin cambiar nada más. El backbone ModernBERT-large se preentrenó con 2 billones de tokens de web general, texto técnico y código. El fine-tuning usa entropía cruzada softmax listwise más un objetivo Brier sobre los marcadores de opción, con enmascaramiento de opciones independientes y tokenización con separación de dígitos, sobre un corpus equilibrado de decisiones de unas 290 000 entradas, seguido de un entrenamiento continuado en conjuntos sintéticos de dos saltos y numéricos.

## Capacidades

- Clasificación zero-shot: selecciona entre opciones descritas sin entrenamiento específico.
- Decisión tipo Noul: evalúa si una condición se cumple o es falsa (o según los criterios del llamante).
- Decisión tipo Score: asigna un nivel sobre descripciones de nivel, tomando la esperanza de la distribución.
- Triaje y enrutamiento: tickets de TI, intención de cliente, urgencia de síntomas, routing 311.
- Screening de seguridad: detección de fugas de secretos, inyección SQL, phishing, PII, intención de commit.
- Moderación y cumplimiento: políticas de anuncios, Fair Housing, límites de gastos, gating de ToS.
- Semántica lingüística: formalidad, taxonomía de errores gramaticales, emoción/sentimiento, nivel de lectura.
- Calibración de confianza: mapa de temperatura condicionado a la entrada almacenado en `marker_calibration.json`.
- Scoring invariante al orden de las opciones.
- No soporta generación de texto, tool calling ni razonamiento multi-paso generativo.

## Casos de uso

- Triaje de tickets de TI: el modelo recibe el estado del ticket y un conjunto de colas o categorías descritas, y devuelve la distribución sobre ellas en un solo pase, lo que permite enrutar a escala con latencia baja.
- Enrutamiento de intención de cliente: con opciones descritas a partir de un catálogo de intenciones (por ejemplo, Banking77), clasifica la consulta entrante y devuelve confianza calibrada para decidir si derivar a un humano.
- Screening de seguridad en CI/CD: evalúa commits o diffs contra opciones como "fuga de secreto", "inyección SQL", "cambio benigno", usando la modalidad Noul para condiciones binarias con banda de abstención.
- Moderación de contenido y políticas: comprueba si un texto cumple o incumple una política descrita (anuncios, Fair Housing, ToS) mediante decisiones Noul calibradas.
- Verificación de cumplimiento documental: evalúa condiciones como límites de gastos de viaje o garantías, comparando el estado contra criterios descritos sin generación.
- Clasificación semántica de contenido: nivel de formalidad, taxonomía de errores gramaticales, emoción o nivel de lectura, útil en pipelines de análisis de texto.
- Triaje de servicios y urgencia: urgencia de síntomas médicos o veterinarios, routing de servicios municipales 311, comprobaciones de alérgenos.

## Benchmarks y rendimiento

Resultados de competencia corregida por azar (100 = perfecto, 0 = azar) para los pesos de Von 1.2 en JevBench v1.5.1, por tipo y nivel:

| type | half | easy | standard | judge | hard |
|---|---|---:|---:|---:|---:|
| Choice | open | 91.0 | 37.6 | 36.7 | 17.0 |
| Choice | sealed | 50.2 | 30.7 | 7.2 | 11.3 |
| Score | open | no disponible | no disponible | no disponible | no disponible |
| Score | sealed | no disponible | no disponible | no disponible | no disponible |

En la prueba de invariancia al orden sobre JevBench hard (111 ítems × 4 ordenaciones), la versión 1.1 cambiaba el 49,5 % de las respuestas al permutar opciones, mientras que la 1.2 no cambia ninguna. En calibración, el mapa enviado obtiene 77,4 en el eje de calibración in-sample de JevBench público y 67,6 en split-half. En una prueba de agente de código con 38 etiquetas, una temperatura escalar T = 2,15 redujo el ECE de 0,21 a 0,11.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 GB para los pesos en fp32; el pase de encoder con contexto de 8192 tokens requiere memoria adicional para activaciones.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en fp32; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: el SDK oficial `von-sdk` (pip install "von-sdk>=1.3.7"); al ser un encoder ModernBERT, es compatible con stacks de inferencia de Hugging Face, aunque el scoring con Option-Marker requiere el SDK o la cabeza `option_marker.pt`.
- Latencia y throughput: no disponibles en la información proporcionada; el coste es un único pase de encoder con independencia del número de opciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Estado |
|---|---|---|---|---|---|
| Von 1.3 | 395M | 8192 | Encoder no autorregresivo + Option-Marker | Apache-2.0 | Archivado |
| LiquidAI/d1-omni-600M | 600M (aprox.) | no disponible | Decisión System One calibrado, admite imágenes | no disponible | Recomendado por el autor |
| ModernBERT-large (base) | 395M | 8192 | Encoder bidireccional | Apache-2.0 | Activo |

El autor recomienda LiquidAI/d1-omni-600M como reemplazo para proyectos nuevos, por ser un modelo de decisión System One calibrado que además procesa imágenes. ModernBERT-large es el backbone sobre el que se construye Von y sirve como referencia de tamaño y contexto, aunque no ofrece la cabeza de scoring ni la calibración.

## Limitaciones y advertencias

- Modelo archivado: no se actualizará; el autor recomienda migrar a LiquidAI/d1-omni-600M.
- Solo inglés: no soporta otros idiomas.
- No genera texto: no sirve para tareas generativas, tool calling ni razonamiento multi-paso.
- El mapa de calibración enviado es in-sample sobre JevBench público y no se traslada a otras distribuciones; fuera de dominio el modelo puede estar confiadamente equivocado. Es necesario recalibrar con `von calibrate labels.jsonl` sobre etiquetas propias.
- La regla de banda de Noul fuerza a que toda decisión sí/no se comprometa fuera de la banda de abstención 0,2–0,8; `--noul-decision raw` devuelve el posterior calibrado.
- El fichero `marker_calibration.json` es imprescindible: contiene el flag `independent_options: true` que activa el modo de atención invariante al orden con el que se entrenaron los pesos.
- Riesgo de alucinación en el sentido de asignar alta confianza a opciones incorrectas fuera de la distribución de entrenamiento.
- Sesgos: no documentados en la información proporcionada; al entrenarse sobre corpus web, técnico y de código, puede heredar sesgos de esas fuentes.
- Licencia Apache-2.0 permite uso comercial, pero el estado archivado implica ausencia de soporte y mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/IsDov/von
- Repositorio del SDK y CLI: https://github.com/wfzyx/von
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Alternativa recomendada: https://huggingface.co/LiquidAI/d1-omni-600M
