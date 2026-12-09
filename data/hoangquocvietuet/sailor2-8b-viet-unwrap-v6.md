# hoangquocvietuet/sailor2-8b-viet-unwrap-v6

## Resumen

Sailor2-8b-viet-unwrap-v6 es un adaptador QLoRA de investigación publicado por el usuario hoangquocvietuet (línea "White Circle Halo") sobre el modelo base sail/Sailor2-8B-Chat, un transformer de 8.000 millones de parámetros desarrollado por el proyecto Sailor (Sea AI Lab y colaboradores) especializado en lenguas del sudeste asiático. El adaptador no es un modelo completo: es un conjunto de pesos LoRA de aproximadamente 0,4 GB que se cargan junto al base y que reorientan su comportamiento hacia una tarea muy concreta de generación de texto en vietnamita.

El problema que resuelve es el de la "expansión natural": convertir un esquema de viñetas o un borrador corto en un artículo vietnamita completo y con registro adecuado (narrativo, noticioso, blog, foro o publicación en redes sociales) sin que suene a texto generado por máquina. Es un adaptador de nicho, pensado para investigación y evaluación, no un asistente general: el propio autor advierte que no sirve para resumir, traducir ni verificar hechos.

Su relevancia es acotada pero clara: demuestra hasta dónde se puede llevar un modelo base multilingüe de 8B con un ajuste fino ligero y un dataset de unas 21.400 filas, y documenta con transparencia los compromisos del proceso (mejor naturalidad a costa de una mayor tasa de hechos inventados). La licencia Apache 2.0 facilita su reutilización, aunque el modelo base impone sus propias condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA (PEFT) sobre transformer decoder-only Sailor2-8B-Chat |
| Parametros totales | 8.000 millones en el modelo base; el adaptador ocupa 0,4 GB en el repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Sailor2-8B-Chat) |
| Tipos de cuantizacion | QLoRA 4 bits NF4 para el adaptador; el base admite bfloat16 y cuantizacion 4 bits (BitsAndBytes) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre sail/Sailor2-8B-Chat, un transformer decoder-only de 8B parámetros. El ajuste se realizó con la herramienta Halo sobre una única GPU H100 de 80 GB en la plataforma Modal. El checkpoint publicado es el checkpoint-774, con una pérdida de entrenamiento de 0,529. El adaptador se distribuye como pesos LoRA en safetensors y se carga con la librería PEFT sobre el modelo base cuantizado a 4 bits NF4.

El dataset de entrenamiento contiene 21.404 filas: las 21.152 filas de la versión v5 más 252 pares de expansión limpia reparados (185 esqueletos de esquema y 67 borradores cortos, distribuidos en noticias 55, blog 49, foro 67, narrativa 31 y publicación social 50). De los 259 pares reparados —regenerados a partir de esqueletos que un verificador había marcado como propensos a producir hechos inventados—, 7 cayeron en el split de validación y quedaron fuera del entrenamiento. El script de construcción es `research/natural/modeb/build_v6.py` con semilla 0; las filas de entrenamiento se barajan y el split de desarrollo es idéntico byte a byte al de v5 (1.897 filas). Las filas base de v5 cubren dos contratos de prompt, por lo que el checkpoint también responde al prompt de reparación, aunque la model card documenta únicamente el contrato de expansión.

## Capacidades

- Expansión de esquemas y borradores cortos en vietnamita a artículos completos, con control del registro: narrativo (`văn kể`), noticioso (`tin báo`), blog (`blog chia sẻ`), foro (`diễn đàn`), explicativo (`giải thích`), publicación social (`bài đăng mạng xã hội`) y comentario social (`bình luận mạng xã hội`).
- Preservación explícita de hechos del borrador: el prompt de entrenamiento instruye a mantener todas las ideas, cifras, nombres propios, fechas y citas, añadiendo emoción y detalle sin inventar datos nuevos.
- Estilo "humano": el objetivo declarado del adaptador es eliminar la "voz de máquina" y producir texto que parezca escrito por un hablante nativo.
- Adaptación de tono por registro: para publicaciones sociales conserva saltos de línea y punto de vista del autor; para comentarios admite jerga y abreviaturas.
- Generación de texto en vietnamita con decodificación greedy; el autor evaluó con `max_new_tokens=400` y `do_sample=False`.
- No soporta de forma fiable resumen, traducción ni verificación de hechos (limitación declarada por el autor).
- Soporte de tool calling, agentes, visión o audio: no disponible (no es una capacidad de este adaptador).

## Casos de uso

- Redacción de blogs a partir de notas: el adaptador convierte un esquema de viñetas en un artículo de blog con registro `blog chia sẻ`, manteniendo las cifras y nombres del esquema; útil para creadores de contenido que quieren un primer borrador editable.
- Generación de noticias locales: con registro `tin báo`, transforma un esquema de hechos (fechas, nombres, cifras) en una pieza informativa; el autor advierte que cada dato debe verificarse contra la fuente.
- Publicaciones para redes sociales: con registro `bài đăng mạng xã hội` conserva el punto de vista del autor y los saltos de línea, lo que encaja con la publicación directa tras una revisión humana.
- Hilos de foro: el registro `diễn đàn` produce textos más largos y argumentados, adecuados para comunidades de discusión en vietnamita.
- Comentarios sociales breves: con `bình luận mạng xã hội` admite jerga y abreviaturas, útil para generar respuestas de comunidad con tono coloquial.
- Texto narrativo: el registro `văn kể` permite expandir un esquema en un relato con emoción y detalle, sin añadir eventos nuevos.
- Reparación de borradores secos: el checkpoint también responde al contrato de reparación heredado de v5, útil para reescribir un texto plano con la misma información.

## Benchmarks y rendimiento

| Metrica | v6 (este adaptador) | v3g-B (adaptador anterior) |
|---|---|---|
| Naturalidad (votos agrupados) | 132-47 (73,7 %) | 47-132 |
| Tasa de hechos mayores inventados (agrupada) | 14,4 % | 4,4 % |
| Mayoría por ítem (holdout de 60 ítems, panel de 3 jueces) | 39-20, p = 0,018 | 20-39 |

La evaluación se realizó sobre un holdout de 60 ítems con un panel de tres jueces (Opus, Fable y GPT-6.2 Sol). El resultado de mayoría por ítem es el único resultado significativo del trabajo de la fase 4 en modo B. El juez Sol es el más crítico con la tasa de hechos inventados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador requiere cargar el base Sailor2-8B-Chat. En bfloat16, el base ocupa aproximadamente 16 GB, por lo que se necesita una GPU de 24 GB o más; en 4 bits NF4, el conjunto base más adaptador cabe en torno a 6-8 GB, según la configuración de BitsAndBytes.
- GPU recomendadas: H100 80 GB (empleada en el entrenamiento); para inferencia son suficientes A100 40/80 GB, L40S o RTX 4090 (24 GB) en bfloat16.
- GPU de consumo: sí cabe en RTX 4090 (24 GB) en bfloat16 y en GPUs de 8-12 GB con cuantización 4 bits.
- Opciones de despliegue: transformers + PEFT (documentado en la model card), con cuantización BitsAndBytes 4 bits NF4. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sailor2-8b-viet-unwrap-v6 | 8B (adaptador LoRA) | No disponible | Expansion de texto en vietnamita con registro controlado | Apache 2.0 | Hugging Face |
| sail/Sailor2-8B-Chat (base) | 8B | No disponible en la informacion | Chat multilingue del sudeste asiatico | No disponible en la informacion | Hugging Face |
| v3g-B (adaptador previo de la misma linea) | 8B (adaptador LoRA) | No disponible | Expansion con menor naturalidad y menor tasa de invencion | No disponible en la informacion | Uso interno del autor |

No se dispone de datos de benchmarks estandar para comparar con modelos de la misma categoría; la única comparación publicada es la evaluación de naturalidad y tasa de hechos frente al adaptador v3g-B.

## Limitaciones y advertencias

- Tasa de hechos mayores inventados del 14,4 % en la evaluación agrupada: el adaptador expande y, al expandir, a veces inventa datos. Toda cifra, nombre, fecha o evento debe verificarse contra la fuente.
- No apto para resumen, traducción ni verificación de hechos; el autor lo declara explícitamente.
- Solo vietnamita: el adaptador está entrenado exclusivamente para ese idioma y no se documenta comportamiento en otros.
- Es un adaptador de investigación, no la entrada juzgada de la competición (esa es la versión 3b); no debe tratarse como un producto estable.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: elevado por diseño en la tarea de expansión; el prompt de entrenamiento intenta mitigarlo, pero la evaluación muestra que no lo elimina.
- Licencia Apache 2.0 para el adaptador, pero el uso comercial está condicionado por la licencia del modelo base sail/Sailor2-8B-Chat, que no se detalla en la información disponible.
- El prompt debe respetar el contrato de entrenamiento, incluido el delimitador literal `<dan-y>`; desviarse de él puede degradar la calidad.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/hoangquocvietuet/sailor2-8b-viet-unwrap-v6
- Modelo base: https://huggingface.co/sail/Sailor2-8B-Chat
- Repositorio del proyecto Sailor: no disponible en la información proporcionada
- Paper o blog del adaptador: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
