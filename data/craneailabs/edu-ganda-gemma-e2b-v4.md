# CraneAILabs/edu-ganda-gemma-e2b-v4

## Resumen

EduGanda-Gemma-4-E2B-v4 es un checkpoint experimental de investigación publicado por Crane AI Labs como ajuste fino de google/gemma-4-E2B-it, orientado a asistencia educativa primaria en luganda. Forma parte de la línea de trabajo lingüístico del Proyecto 2 (Fab AI Foundation, financiado por la Gates Foundation) y se libera como uno de los dos modelos padre del modelo final EduGanda-Gemma-4-E2B-v5. El entrenamiento encadena preentrenamiento continuado sobre documentos de diccionario luganda destilados, entrenamiento de traducción, ajuste fino curricular y pedagógico con ejemplos de seguimiento de restricciones, dos rondas de aprendizaje por refuerzo y, finalmente, entrenamiento consciente de cuantización (QAT); este checkpoint es precisamente el de servicio QAT, construido el 18 de julio de 2026.

El modelo cuenta con 5.104.297.539 parámetros reales según los tensores safetensors y un repositorio de 10,2 GB. Soporta dos idiomas, luganda (lg) e inglés (en), y se distribuye bajo licencia Apache 2.0. Su relevancia es doble: por un lado, demuestra mejoras sustanciales frente al Gemma-4-E2B base en traducción luganda-inglés y en aritmética; por otro, documenta con inusual franqueza sus deficiencias, incluyendo errores factuales en luganda y tendencia a bucles sin guarda de repetición.

No debe confundirse con un modelo listo para producción: el propio autor lo etiqueta como experimental y recomienda revisar el contenido en luganda antes de usarlo con estudiantes. Su interés principal es como artefacto de investigación reproducible y como base para el modelo v5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), con compartición de claves y valores en las últimas 20 capas (`num_kv_shared_layers: 20`) |
| Parametros totales | 5.104.297.539 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Entrenamiento consciente de cuantizacion (QAT); checkpoint de servicio QAT. Niveles concretos (int8, int4) no disponibles |
| Idiomas soportados | Luganda (lg), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Gemma 4, concretamente la variante E2B, con una particularidad estructural relevante: las 20 últimas capas del modelo de lenguaje comparten claves y valores con capas anteriores y nunca leen sus propias proyecciones `k_proj`, `v_proj` y `k_norm`. Esto explica que al cargar con `transformers` se notifiquen 60 tensores ausentes (capas 15 a 34) de forma benigna, tal y como documenta el autor.

El pipeline de entrenamiento es notablemente largo para un modelo de este tamaño: preentrenamiento continuado sobre documentos de diccionario luganda destilados, una fase de entrenamiento de traducción, ajuste fino curricular y pedagógico con ejemplos de seguimiento de restricciones, dos rondas de aprendizaje por refuerzo y una fase final de QAT. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni los detalles de las recompensas usadas en RL.

## Capacidades

- Generación de texto conversacional en luganda e inglés, con plantilla de chat propia que inserta `<bos>`.
- Traducción bidireccional luganda-inglés, con resultados medidos en MAFAND-MT muy superiores al modelo base.
- Razonamiento numérico básico: 73,3% en 150 problemas de aritmética retenidos, frente al 48,7% del base.
- Seguimiento de instrucciones verificables por programa: 63,6% en 220 prompts comprobados automáticamente.
- Contenido curricular y pedagógico: ejercicios tipo drill, redacción de ensayos y explicaciones didácticas.
- Capacidad de seguir restricciones de formato y de tarea en contextos educativos.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de razonamiento extendido (etiquetas think), visión ni audio.
- No se documenta capacidad de agentes multi-paso.

## Casos de uso

- Generación de material didáctico en luganda: el modelo puede producir explicaciones, ejemplos y ejercicios de primaria a partir de un currículo dado, aprovechando el ajuste pedagógico y los ejemplos de seguimiento de restricciones. Requiere revisión humana por los errores de contenido en luganda documentados.
- Traducción de materiales educativos inglés-luganda: con chrF++ de 44,1 en inglés→luganda y 48,9 en luganda→inglés sobre MAFAND-MT, es adecuado como primera pasada en pipelines de localización de textos escolares, siempre con postedición.
- Tutor de aritmética para niveles iniciales: su 73,3% en problemas retenidos lo sitúa muy por encima del base (48,7%), lo que permite usarlo en ejercicios de refuerzo con corrección automática.
- Investigación sobre adaptación lingüística de bajo recurso: sirve como punto de comparación reproducible para estudiar QAT, RL y preentrenamiento continuado en lenguas africanas.
- Generación de drills y hojas de práctica: aunque el autor advierte de bucles en el 41,7% de los prompts tipo drill sin guarda, con `no_repeat_ngram_size=4` el modelo es utilizable para producir baterías de ejercicios cortos.
- Evaluación comparativa de modelos padre: al ser uno de los dos padres de v5, permite ablaciones controladas sobre el efecto de cada fase de entrenamiento.
- Prototipado de asistentes conversacionales en luganda: con la configuración de servicio documentada (greedy, stop tokens propios y guarda de repetición) puede sostener conversaciones multi-turno en entornos de investigación.

## Benchmarks y rendimiento

Resultados publicados por el autor (decodificación greedy, sin guarda de repetición salvo donde se indica):

| Medida | v4 | Gemma-4-E2B (base) |
|---|---|---|
| Seguimiento de instrucciones, 220 prompts verificados por programa | 63,6% | 59,1% |
| Juez (Gemini 3.7 Flash, media de tres pasadas): todas las instrucciones seguidas, banco de 25 tareas | 64,0% | 81,3% |
| Juez: calidad de tarea, 0 a 10 | 4,95 | 7,53 |
| Juez: luganda escrito, de las 6 tareas que lo piden | 6 | 5 |
| Juez: calidad del luganda, 0 a 10 (luganda solicitado ausente = 0) | 3,90 | 0,28 |
| Aritmética, 150 problemas retenidos | 73,3% | 48,7% |
| Traducción MAFAND-MT (1.500 frases), chrF++ lg→en / en→lg | 48,9 / 44,1 | 17,6 / 14,6 |
| Bucles sin guarda, 60 ensayos / 60 drills | 13,3% / 41,7% | 70,0% / 16,7% |

Datos adicionales de la model card: en el render oficial Fab LLPK/LLK el modelo a menudo termina el turno sin responder cuando las instrucciones preceden a la pregunta; con la instrucción después de la pregunta obtiene 52 en LLPK luganda y 88 en LLPK inglés.

## Requisitos de hardware

- VRAM estimada: en bf16, los 5,1 mil millones de parámetros ocupan aproximadamente 10,2 GB de pesos, por lo que se necesitan en torno a 12-14 GB de VRAM para inferencia con caché de contexto moderada.
- En cuantización de 8 bits, la huella baja a unos 5-6 GB; en 4 bits, a unos 3-4 GB, aunque el autor no publica niveles concretos de cuantización más allá del checkpoint QAT.
- GPU profesionales recomendadas: A100 (40/80 GB), H100, L40S o A10G para servicio concurrente.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con holgura, y en RTX 3090, 4080 o 4070 Ti en cuantizaciones de 8 o 4 bits.
- Opciones de despliegue: `transformers` con `device_map="auto"` es la vía documentada por el autor; vLLM, TGI, llama.cpp y Ollama no están documentados en la información disponible.
- Latencia y throughput: no disponibles.
- Configuración de servicio obligatoria: usar el `generation_config` propio del checkpoint (`eos_token_id = [1, 106, 50]`, incluyendo `<turn|>` con id 106), `repetition_penalty=1.0` con `no_repeat_ngram_size=4`, decodificación greedy y tokenización con `add_special_tokens=False` porque la plantilla ya inserta `<bos>`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| EduGanda-Gemma-4-E2B-v4 | 5,10 B | no disponible | lg, en | Apache 2.0 | Checkpoint experimental QAT; calidad de luganda 3,90/10 |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | multilingüe | Gemma terms | Mejor calidad general (7,53/10) pero luganda casi nulo (0,28/10) y traducción muy inferior |
| EduGanda-Gemma-4-E2B-v5 | no disponible | no disponible | lg, en | Apache 2.0 (según repo del padre) | Modelo final; mejor luganda juzgado que v4 según la model card (2,67 frente a 3,90 en la métrica citada) |

No se dispone de datos suficientes para comparar con otras familias de modelos de tamaño similar en tareas de luganda.

## Limitaciones y advertencias

- Precisión del contenido en luganda: el modelo comete errores factuales (glosas incorrectas, reglas inventadas) y su calidad juzgada en luganda es de 3,90 sobre 10. Revisar toda afirmación antes de usarla con estudiantes.
- Bucles sin guarda: con decodificación greedy repite texto en el 41,7% de los prompts tipo drill. Es obligatorio aplicar `no_repeat_ngram_size=4`.
- Orden del prompt en evaluaciones de opción múltiple: con las instrucciones antes de la pregunta tiende a cerrar el turno sin responder; conviene colocar la instrucción después de la pregunta.
- Trampa de stop tokens: no pasar `<end_of_turn>` de Gemma 3, que no existe en el vocabulario de Gemma 4; si se especifica manualmente, incluir el id 106 (`<turn|>`).
- Doble `<bos>`: la plantilla de chat ya inserta el token, por lo que hay que tokenizar con `add_special_tokens=False`.
- Tensores ausentes al cargar: 60 tensores de las capas 15 a 34 se notifican como faltantes; es benigno por la compartición de KV, pero puede confundir en pipelines que validen integridad de pesos.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la baja calidad del luganda desaconsejan producción sin evaluación propia.
- Cobertura limitada a dos idiomas; no hay evidencia de generalización a otras lenguas de África Oriental pese a la etiqueta `east-africa`.
- Sin datos publicados sobre sesgos demográficos ni sobre robustez frente a prompts adversarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CraneAILabs/edu-ganda-gemma-e2b-v4
- Modelo final v5: https://huggingface.co/CraneAILabs/edu-ganda-gemma-e2b-v5
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Organización Crane AI Labs: https://huggingface.co/CraneAILabs
- Fab AI Foundation (Proyecto 2, financiado por la Gates Foundation): no disponible
- Paper, blog o demo adicionales: no disponibles
