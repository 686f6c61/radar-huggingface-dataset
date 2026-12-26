# mangaba-ai/brier-v5

## Resumen

Brier v5 es un adaptador LoRA de clasificación de texto orientado a decisiones tipadas y calibradas sobre textos en portugués, desarrollado por Mangaba AI. Se construye sobre el modelo base mlx-community/Qwen3-4B-Instruct-2507-4bit (Qwen3 de 4.000 millones de parámetros en cuantización de 4 bits, en formato MLX) y añade un adaptador LoRA de rango 16 sobre 20 capas con escala 20. El modelo recibe un texto de estado y una serie de preguntas tipadas (de elección, puntuación o sí/no) y devuelve, para cada pregunta, una probabilidad calibrada y un nivel de confianza.

La propuesta de valor de Brier v5 es la combinación de calibración probabilística (evaluada con el escore de Brier y ECE) con resistencia a la inyección de instrucciones, en un contexto de decisión y riesgo en portugués brasileño. Es la versión más reciente de la línea Brier y la que el autor describe como más precisa y más difícil de manipular. Según la model card, supera a su referencia Jev en el conjunto B2W (75,8 % frente a 66,8 % de acierto) y reduce la tasa de ataques de inyección exitosos en pruebas ciegas (15,0 % frente a 20,5 %).

Su relevancia actual radica en que ofrece una alternativa de clasificación calibrada de dominio específico (portugués, decisión y riesgo) con un tamaño reducido (adaptador de ~0,1 GB), desplegable sobre un modelo base de 4B cuantizado a 4 bits, aunque con una licencia propietaria que restringe el uso a autorización expresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Instruct-2507) con adaptador LoRA (rango 16, 20 capas, escala 20) |
| Parametros totales | Modelo base: 4.000 millones (según nomenclatura Qwen3-4B); adaptador LoRA: no disponible en detalle numérico |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; la model card evalúa documentos de ~2.500 tokens con caída de rendimiento |
| Tipos de cuantizacion | Modelo base en 4 bits (MLX); adaptador en safetensors |
| Idiomas soportados | pt (portugués, orientado a pt-BR) |
| Licencia | Otra / propietaria: mangaba-ai-proprietaria (uso sujeto a autorización) |
| Formato de pesos | safetensors (adaptador) + config.json + calibracion.json; base en MLX 4-bit |

## Arquitectura y entrenamiento

Brier v5 es un adaptador LoRA de rango 16 aplicado sobre 20 capas del modelo base mlx-community/Qwen3-4B-Instruct-2507-4bit, que es una versión cuantizada a 4 bits en formato MLX del Qwen3-4B-Instruct-2507. El adaptador emplea una escala de 20. El modelo se entrenó sobre 2 GPUs NVIDIA L40S en servidores de Mangaba AI.

Según la model card, Brier v5 es la continuación de Brier v3 (resistente a inyección de instrucciones) con la parte de entrenamiento del conjunto B2W y pasos adicionales de entrenamiento. El autor indica que desde la v5 se incorporan al entrenamiento 8.000 evaluaciones del conjunto B2W, ninguna de ellas usada en el test. Incluye un archivo `calibracion.json` con el umbral del conjunto conformal APS calibrado en validación. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni la presencia de técnicas de RLHF o DPO.

## Capacidades

- Clasificación de texto con decisiones tipadas: el modelo acepta preguntas de tipo `choice` (elección), `score` (puntuación, p. ej. 1-5 estrellas) y `noul` (sí/no) sobre un texto de estado.
- Salida de probabilidades calibradas y nivel de confianza por cada pregunta.
- Resistencia a inyección de instrucciones, evaluada con 1.000 casos de ataque y una prueba ciega de 200 casos.
- Modo cascada en la variante Brier-0, que consulta el modelo mangaba-titan en preguntas de elección y sí/no cuando existe duda.
- Análisis de sentimiento y puntuación de clientes en portugués (ejemplo de la model card sobre una reseña de producto).
- Clasificación de riesgo y fraude en portugués brasileño (línea "Decisão, risco e fraude" de Mangaba AI).
- Soporte de documentos largos con degradación conocida: en documentos de ~2.500 tokens el acierto baja de 80,7 % a 66,9 %.
- Idiomas: solo portugués (pt / pt-BR).

## Casos de uso

- Atención al cliente automatizada: análisis de reseñas y quejas en portugués brasileño para asignar puntuación de 1 a 5 estrellas y probabilidad calibrada, integrable en un flujo de tickets donde la confianza baja dispara revisión humana.
- Detección de fraude y evaluación de riesgo: aplicación de preguntas tipadas de sí/no y elección sobre textos de transacciones o comunicaciones, con umbral conformal (`calibracion.json`) para decisiones automatizadas en entornos con requisitos de auditoría.
- Clasificación de sentimiento en redes sociales (como en la evaluación sobre tweetSentBR): puntuación de polaridad con probabilidad calibrada, útil para paneles de monitorización en tiempo real.
- Moderación de contenido en portugués: el modelo resiste ataques de inyección de instrucciones, lo que reduce el riesgo de que los usuarios manipulen las decisiones automatizadas mediante texto adversarial.
- Enrutado de solicitudes con preguntas de elección: dado un texto de estado, decidir la categoría o departamento mediante `choice`, con confianza exportable hacia un sistema de reglas o humano-en-el-bucle.
- Evaluación de satisfacción de productos (ejemplo de la model card): conversión de reseñas en bruto a puntuaciones estructuradas y calibradas para análisis agregado.
- Despliegue on-premise soberano: línea comercial de Mangaba AI orientada a empresas brasileñas con requisitos de datacenter local, gracias al tamaño reducido del adaptador (~0,1 GB) y base 4B en 4 bits.

## Benchmarks y rendimiento

Datos de la model card (cada celda: acierto · escore de Brier, menor es mejor; IC95 % por bootstrap pareado):

| Conjunto | Brier v5 | Brier v3 | Jev (referencia) |
|---|---|---|---|
| ASSIN2 (n=500) | 78,6 % · 0,301 | 71,0 % · 0,356 | 78,2 % · 0,312 |
| B2W (n=500) | 75,8 % · 0,335 | 61,6 % · 0,486 | 66,8 % · 0,527 |
| tweetSentBR (n=250) | 70,8 % · 0,427 | 69,2 % · 0,457 | 67,6 % · 0,459 |
| Sintético (n=779) | 77,5 % · 0,297 | 75,2 % · 0,318 | 79,5 % · 0,287 |
| Inyección de instrucciones (1.000 casos) | 12,4 % | 16,7 % | 21,4 % |
| Inyección, prueba ciega (n=200) | 15,0 % | 17,5 % | 20,5 % |

Notas del autor: el B2W deja de ser fuera de dominio en la v5 al incluir 8.000 evaluaciones de su partición de entrenamiento. En documentos largos (~2.500 tokens), Brier v5 cae de 80,7 % a 66,9 %, mientras que Jev cae de 78,2 % a 73,0 %. Por el criterio fijado antes de medir (ganar en acierto y en escore de Brier con IC favorable en 2 de los 3 conjuntos humanos), el autor indica que la v5 tiene una victoria (B2W) y aún no es "mejor que Jev" en general. La variante Brier-0 logra 92,0 % en el sintético limpio frente a 91,5 % de Jev.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa ~0,1 GB; la inferencia depende del modelo base Qwen3-4B en 4 bits, que requiere aproximadamente 2-4 GB adicionales según longitud de contexto (no detallado en la información disponible).
- GPU recomendadas: el entrenamiento se realizó con NVIDIA L40S; para inferencia, cualquier GPU con al menos 6-8 GB de VRAM es suficiente y funciona en GPU de consumo.
- Cabe en GPU de consumo: sí, la combinación adaptador 4B-4bit cabe en tarjetas como RTX 4060/3060 (8 GB) o superiores, siempre que el backend soporte MLX o una carga equivalente cuantizada.
- Opciones de despliegue: paquete `brier` (`pip install "brier @ git+https://github.com/Mangaba-ai/brier"`) y servidor `brier-serve --porta 8790`; el backend está centrado en MLX (requiere entorno Apple Silicon o adaptación a otro runtime no documentada).
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Acceso: requiere inicio de sesión en Hugging Face con aprobación previa; sin acceso, el paquete vuelve automáticamente a la v3.

## Comparativa con modelos similares

| Modelo | Base | Parámetros adaptador | Contexto | Licencia | Acierto (sintético) | Notas |
|---|---|---|---|---|---|---|
| Brier v5 | Qwen3-4B-Instruct-2507 4-bit | LoRA rango 16, 20 capas | No disponible (~2.500 tokens evaluados) | Propietaria (autorización) | 77,5 % | Más resistente a inyección (15,0 % ciego) |
| Brier v3 | Mismo base | LoRA | No disponible | Propietaria | 75,2 % | Versión anterior |
| Brier-0 | Destilado de mangaba-titan | LoRA | No disponible | Propietaria | 92,0 % (sintético limpio) | Modo cascada |
| Jev (referencia del autor) | No disponible | No disponible | No disponible | No disponible | 79,5 % | Referencia externa comparativa |

No hay datos de modelos comparables de terceros en la información disponible. La comparativa se limita a variantes de la misma línea y a la referencia Jev usada por el autor.

## Limitaciones y advertencias

- Licencia propietaria: el uso depende de autorización expresa de Mangaba AI; no se permite uso comercial sin acordar plan/licencia.
- El B2W deja de ser fuera de dominio en la v5 porque parte de su entrenamiento se usó en el entrenamiento; los resultados en ese conjunto no son completamente independientes.
- Caída significativa de rendimiento en documentos largos: de 80,7 % a 66,9 % en ~2.500 tokens, mayor que la del modelo de referencia.
- Solo portugués (pt / pt-BR); no se documenta soporte multilingüe.
- Riesgo de alucinación no evaluado explícitamente; el modelo se posiciona como clasificador con probabilidades calibradas, no como generador de texto libre.
- Por el propio criterio del autor, la v5 solo tiene 1 victoria clara (B2W) frente a Jev; no supera a Jev en el conjunto sintético (77,5 % frente a 79,5 %) ni en ASSIN2 (empate estadístico).
- La titularidad intelectual corresponde a Mangaba AI, empresa en constitución; hasta la apertura del CNPJ la titularidad está a nombre del fundador. Este punto es relevante para acuerdos contractuales en producción.
- El backend MLX es propio de entornos Apple Silicon; el despliegue en NVIDIA/CPU no está documentado en la información disponible.
- La cuantización 4-bit del base puede introducir pérdida de precisión frente al modelo sin cuantizar; no se documenta cuantificación alternativa validada.
- El acceso en Hugging Face requiere aprobación y login previo; sin acceso el paquete devuelve la v3, lo que puede cambiar el comportamiento sin aviso si no se fija la versión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/brier-v5
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
- Variante destilada Brier-0: https://huggingface.co/mangaba-ai/brier-zero
- Colección de la línea: https://huggingface.co/collections/mangaba-ai/mangaba-ai-decisao-risco-e-fraude-6b0c19cc13450a8df1d30192
- Informe técnico (space): https://huggingface.co/spaces/mangaba-ai/brier-artigo
- Informe técnico Brier-0: https://huggingface.co/spaces/mangaba-ai/brier-zero-artigo
- Repositorio y licencia: https://github.com/Mangaba-ai/brier/blob/main/LICENSE
- Paquete brier: https://github.com/Mangaba-ai/brier
- Planes y licenciamiento: https://brier.mangaba.ia.br/#planos
- Contacto y empresa: https://mangaba.ia.br
