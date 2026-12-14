# jbarney/circuit-1.7b

## Resumen

circuit-1.7b es un adaptador LoRA con una cabeza de lectura sobre el modelo base Qwen/Qwen3-1.7B-Base, desarrollado por el usuario jbarney y publicado en Hugging Face. No es un modelo generativo: es un modelo de decisión de tipo "System One" que recibe preguntas tipadas y devuelve distribuciones de probabilidad calibradas en un único pase hacia delante, sin generar texto. Implementa el contrato `POST /v1/systemone` de TypeSafe y actúa como backend de pesos abiertos para la plataforma decision-circuits.

El modelo resuelve un problema concreto: clasificación y decisión estructurada con calibración explícita. En lugar de pedir a un LLM que genere una respuesta y parsearla, se empaqueta un estado y una pregunta, cada opción se envuelve en tokens delimitadores y la secuencia termina con un token de decisión. La cabeza puntúa el delimitador de cierre de cada opción contra ese token de decisión y aplica softmax, de modo que las probabilidades son la respuesta y la calibración se aprende por entropía cruzada contra etiquetas de resultado.

La versión actual es la v2.2 (24 de septiembre de 2026), que añade manejo de taxonomías abiertas: listas de opciones que el modelo nunca ha visto en entrenamiento, con cada opción descrita por una etiqueta. Las versiones anteriores (v1.0 a v2.1) se conservan como revisiones del repositorio. El modelo está entrenado exclusivamente en inglés y se distribuye con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen3-1.7B-Base) más cabeza de lectura de punteros con softmax por opción |
| Parámetros totales | 1,7 mil millones (modelo base); tamaño del adaptador no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (desde v1.3; versiones anteriores 1.024) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo combina un adaptador LoRA y una cabeza de lectura sobre Qwen3-1.7B-Base. Una petición empaqueta un estado y una pregunta; cada opción candidata se envuelve en tokens delimitadores y la secuencia termina con un token de decisión. La cabeza puntúa el delimitador de cierre de cada opción contra el token de decisión y aplica softmax, produciendo una distribución de probabilidad sobre las opciones. El entrenamiento usa entropía cruzada contra etiquetas de resultado, de forma que la calibración es una propiedad aprendida y no derivada a posteriori.

Los datos de entrenamiento cubren 20 conjuntos de Hugging Face, entre ellos MultiNLI, SNLI, BoolQ, PAWS, DBpedia-14, Banking77, MASSIVE, ViTAMinC, SQuAD v2, SNIPS, MAUD, SHARC, CUAD-QA, MuSiQue, 2WikiMultihopQA, GoEmotions, Civil Comments, SMS Spam, CLINC OOS y Dolly-15k. Desde la v1.3 se entrena también con documentos largos y lectura multi-paso (acuerdos de fusión, cláusulas contractuales, páginas de políticas gubernamentales y preguntas multi-hop sobre 10 a 20 párrafos) a 4.096 tokens. La v1.2 introduce codificación lado a lado de las opciones para que la respuesta no dependa del orden de la lista (0,1 % de respuestas cambian al reordenar, frente al 14,5 % de la v1.1). La v2.1 incorpora entrenamiento contrafactual y de inyección de instrucciones; la v2.2 añade entrenamiento con taxonomías abiertas no vistas.

## Capacidades

- Preguntas de tipo `noul` (sí o no), `choice` (una de hasta 255 opciones) y `score` (un nivel en una escala).
- Preguntas de tipo `multi`: selección de todas las opciones que aplican, cada una con su propia probabilidad independiente (pueden no aplicar ninguna o todas).
- Preguntas de tipo `locate`: identificación de la parte del estado que responde a la pregunta (campo, elemento de lista o frase) o "ninguna", con hasta tres candidatos.
- Preguntas ask-next: qué pregunta de seguimiento resolvería un caso, formuladas como `choice` ordinarias.
- Llamadas a herramientas fundamentadas (grounded tool calls): determinar si una herramienta encaja con la petición.
- Soporte de taxonomías abiertas: elección entre etiquetas y descripciones nunca vistas en entrenamiento, con la opción "other" solo cuando nada de la lista encaja.
- Robustez a inyección de instrucciones plantadas en el estado.
- Solo inglés; sin capacidades de generación de texto, visión ni audio (el servidor rechaza preguntas sobre estados de imagen o audio).

## Casos de uso

- Enrutamiento de tickets de soporte: usar preguntas `choice` con las categorías del sistema de ticketing como opciones para asignar cada incidencia al equipo correcto, aprovechando la calibración para derivar a revisión humana los casos con baja confianza.
- Clasificación de correo y spam: preguntas `noul` sobre estados de texto corto (SMS, correos) con probabilidad calibrada, útil para umbrales operativos ajustables.
- Moderación de comentarios: preguntas `multi` sobre un comentario para marcar simultáneamente varias categorías de toxicidad o sensibilidad, ya que las probabilidades por opción son independientes y no suman uno.
- Extracción de campos en contratos: preguntas `locate` sobre el texto de una cláusula o acuerdo para señalar la frase o el campo que responde a una consulta (por ejemplo, fecha de vencimiento o parte responsable), devolviendo los tres mejores candidatos.
- Etiquetado con taxonomías propias: preguntas `choice` donde cada opción es una etiqueta del cliente con su descripción, sin necesidad de reentrenar, gracias al entrenamiento en taxonomías abiertas de la v2.2.
- Verificación de evidencia en RAG: preguntas `noul` sobre si un fragmento recuperado respalda una afirmación, para filtrar respuestas antes de mostrarlas al usuario.
- Selección de herramientas en agentes: preguntas `noul` sobre si una herramienta concreta encaja con la petición del usuario, como paso previo a la llamada real.
- Preguntas de seguimiento en asistentes: preguntas ask-next para decidir qué aclaración pedir al usuario y resolver un caso incompleto.

## Benchmarks y rendimiento

Resultados reportados en la model card para las versiones v2.0 y v2.2 (conjuntos retenidos de las fuentes de entrenamiento v2):

| Métrica | v2.0 | v2.2 |
|---|---|---|
| Tier difícil (accuracy) | .842 | .851 |
| Datos no vistos (accuracy) | .738 | .742 |
| Llamadas a herramientas fundamentadas | .872 | .890 |
| Llamadas "water" | .940 | .930 |
| Inversiones por reordenación de opciones | 0,3 % | 0,1 % |
| Multi (F1) | .70 | .72 |
| Locate top-3 | .89 | .90 |
| Taxonomías retenidas top-1 | .58 | .70 |
| Etiquetas escritas por un profesional (30) | no disponible | 24/30 |
| ECE en datos no vistos | .105 | no disponible |
| Contrafactuales (v2.1) | no disponible | .872 |
| Inyección de instrucciones (v2.1) | no disponible | .864 |

Resultados por tipo de pregunta en v2.0 (879 filas retenidas):

| Tipo | n | Accuracy | ECE | Otros |
|---|---|---|---|---|
| multi | 299 | .428 conjunto exacto | .006 por opción | F1 .704 |
| locate | 480 | .708 top-1 | .168 | top-3 .896 |
| ask-next (choice) | 100 | .970 | .021 | |

En la v1.3, sobre filas retenidas de cinco fuentes de documentos largos, el modelo responde correctamente el 82,2 % (v1.2: 59,1 %; Jev, que nunca entrenó con ellas: 74,9 %).

## Requisitos de hardware

- El modelo base Qwen3-1.7B-Base en FP16 ocupa aproximadamente 3,4 GB de VRAM; el adaptador LoRA añade una fracción pequeña sobre esa cifra (el repositorio completo pesa 0,5 GB).
- Cabe en GPUs de consumo: RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090, así como en GPUs de datacenter A100 y H100 para despliegues de mayor concurrencia.
- Con cuantización de 8 bits o 4 bits podría ejecutarse en GPUs de 6-8 GB, aunque no se han publicado configuraciones de cuantización específicas para este adaptador.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen3, puede servirse con vLLM, TGI o transformers con PEFT; la model card menciona además un endpoint alojado que implementa el contrato `POST /v1/systemone`.
- Latencia y throughput: al ser un único pase hacia delante sin generación autoregresiva, la latencia es sustancialmente menor que la de un LLM generativo del mismo tamaño, aunque no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| circuit-1.7b | 1,7 B (base) + LoRA | 4.096 | Decisión tipada con calibración, sin generación | Apache 2.0 |
| Jev | no disponible | no disponible | Modelo de decisión comparable citado en la model card | no disponible |
| Qwen3-1.7B-Base | 1,7 B | 32.768 (típico de la familia Qwen3) | LLM generativo | Apache 2.0 |

La model card cita a Jev como referencia en varias métricas (por ejemplo, 74,9 % en documentos largos no vistos frente al 82,2 % de circuit-1.7b v1.3, y 8 % de inversiones por reordenación frente al 0,5 % de la v1.2), pero no se dispone de ficha técnica de ese modelo en la información proporcionada. Frente a Qwen3-1.7B-Base, la diferencia es de propósito: circuit-1.7b no genera texto, sino que produce distribuciones calibradas sobre opciones, lo que lo hace adecuado para decisiones estructuradas y no para conversación abierta.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe declarado.
- No es un modelo generativo: no puede producir texto libre, código ni razonamiento en cadena; cualquier tarea que requiera generación queda fuera de su alcance.
- El tipo `locate` es el menos calibrado (ECE .168 y confianza por encima de la precisión top-1); conviene tratarlo como lista de tres candidatos, que contienen la respuesta en el 90 % de los casos.
- En v2.0 el modelo respondía "other" con demasiada facilidad ante listas de opciones desconocidas; la v2.2 lo corrige en parte (24 de 30 etiquetas escritas por un profesional), pero el rendimiento en taxonomías completamente nuevas sigue siendo inferior al de taxonomías vistas (.70 frente a .851 en el tier difícil).
- La v1.3 introdujo una regresión en algunas familias de producción internas pequeñas no detalladas en la información disponible.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de asignar alta probabilidad a opciones incorrectas en estados ambiguos; la calibración reportada mitiga pero no elimina este riesgo.
- El servidor que ejecuta estos pesos rechaza preguntas `multi` y `locate` sobre estados de imagen o audio.
- El entrenamiento contrafactual e de inyección de la v2.1 se incluye en la v2.2, pero no se publicó por separado; quien dependa de la v2.0 debe fijar `revision="v2.0"`.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las licencias de los 20 conjuntos de datos de entrenamiento si se requiere un análisis de procedencia exhaustivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jbarney/circuit-1.7b
- Plataforma decision-circuits: https://decisioncircuits.com
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
