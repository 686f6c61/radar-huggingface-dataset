# maruthiprithivi/halo-dictation-step32

## Resumen

Halo-dictation-step32 es un adaptador PEFT (LoRA) publicado por el usuario maruthiprithivi sobre el modelo base google/gemma-4-E4B-it. Su propósito es convertir transcripciones de dictado en inglés en borradores de mensajes listos para enviar, es decir, aplicar una capa de "limpieza directa" sobre el texto dictado para que resulte utilizable sin edición manual extensa. El adaptador se entrenó en el marco de la White Circle Halo Competition, en la categoría de post-entrenamiento de Gemma.

El modelo no es un modelo completo: es un conjunto de pesos LoRA de rango 16 y alpha 32 aplicados únicamente a las proyecciones de query y output de la atención del transformer subyacente. El repositorio ocupa 0.0 GB y contiene pesos en safetensors, con licencia Apache 2.0 y soporte declarado únicamente para inglés. El checkpoint publicado corresponde al paso 32 de un trabajo de 96 actualizaciones sobre 192 filas sintéticas de entrenamiento.

La relevancia de esta ficha es acotada: se trata de una publicación experimental de competición, con cero descargas y cero likes en el momento de la consulta, y con resultados que, según el propio autor, no superan el criterio de cero regresiones. Aun así, documenta un caso de uso concreto (dictado a mensaje listo para enviar) y ofrece métricas de evaluación poco habituales en adaptadores de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer google/gemma-4-E4B-it |
| Parametros totales | no disponible (el adaptador aplica rango 16 sobre proyecciones query y output; el recuento de parámetros del adaptador no se publica) |
| Parametros activos | no disponible (el modelo base no se declara como MoE en la información disponible) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado exclusivamente a las proyecciones de query y output de la atención del modelo base google/gemma-4-E4B-it. Se entrenó con precisión BF16, learning rate constante de 0.0001 y semilla 42, sobre una única GPU NVIDIA RTX PRO 6000. El job de SFT constó de 96 actualizaciones sobre 192 filas sintéticas de entrenamiento en inglés; el checkpoint publicado es el paso 32, que expuso 64 ejemplos con un batch efectivo de 2.

La selección del checkpoint se hizo comparando tres checkpoints sobre un panel de desarrollo separado de 32 casos: los pasos 32 y 64 empataron en "sendability" (capacidad de enviar el borrador tal cual), y se eligió el paso 32 antes de evaluar 80 mensajes nuevos. El autor indica que la configuración de release sustituye la ruta de caché privada por el ID y la revisión públicos del modelo base, fijados en `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`. El SHA-256 de los pesos del adaptador es `3e5ab409d4311a5ae48426066694bc65288e543663121fab321b1af5d964f63f`. No se documenta uso de RLHF ni DPO; el proceso descrito es SFT supervisado sobre datos sintéticos.

## Capacidades

- Conversión de transcripciones de dictado en inglés a borradores de mensajes listos para enviar.
- Limpieza y reescritura de texto dictado preservando el significado original (el autor reporta fidelidad semántica en 73 de 80 casos frente a 69 del modelo base).
- Generación de texto en inglés heredada del modelo base Gemma 4 E4B.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe: el adaptador está entrenado y evaluado solo en inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Dictado a mensaje de correo: el adaptador recibe una transcripción oral y produce un borrador con estructura de mensaje listo para revisión y envío, reduciendo el trabajo de limpieza manual en herramientas de correo con entrada por voz.
- Mensajería profesional asistida: integrado en clientes de chat o correo, permite que un usuario dicte una respuesta y obtenga un texto con formato adecuado para enviar, con revisión humana obligatoria de destinatarios y citas.
- Documentación de reuniones: a partir de transcripciones de voz, generar resúmenes o mensajes de seguimiento dirigidos a los participantes, aprovechando la capacidad de reescritura del adaptador.
- Accesibilidad para usuarios con movilidad reducida: flujos de entrada por voz donde el texto dictado debe convertirse en mensajes enviables sin edición manual extensa.
- Prototipado de asistentes de voz en inglés: base para experimentar con pipelines de STT más adaptador LoRA más revisión, en entornos de investigación con datos sintéticos.
- Evaluación comparativa de adaptadores LoRA: caso de estudio reproducible (receta, semilla, revisión del base y SHA-256 publicados) para investigar la variabilidad de checkpoints en tareas de reescritura.
- Filtrado previo en bandejas de entrada: clasificación y preparación de borradores a partir de notas de voz, siempre con revisión humana antes del envío.

## Benchmarks y rendimiento

| Evaluación | Adaptador step32 | Modelo base | Limpieza simple |
|---|---|---|---|
| 80 dictados sintéticos no vistos: borradores precisos y listos para enviar | 69 | 32 | 45 |
| 80 dictados sintéticos no vistos: significado preservado | 73 | 69 | no disponible |
| 80 dictados sintéticos no vistos: errores de significado nuevos | 3 | no disponible | no disponible |
| 12 prompts de desarrollo en CPU (3 ejecuciones): listos para enviar | 8, 7, 9 | 2, 2, 1 | no disponible |
| 12 prompts de desarrollo en RTX PRO 6000 (3 ejecuciones): listos para enviar | 8, 7, 8 | 1, 2, 1 | no disponible |
| 18 dictados sintéticos nuevos: listos para enviar | 12 | no disponible | 10 |
| 18 dictados sintéticos nuevos: fieles al significado | 14 | no disponible | 17 |
| 18 dictados sintéticos nuevos: errores de significado | 3 (incluida una instrucción inventada) | no disponible | no disponible |

El autor señala explícitamente que el criterio prespecificado de cero regresiones no se cumplió. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA es de tamaño mínimo (repositorio de 0.0 GB); el coste real de inferencia lo determina el modelo base google/gemma-4-E4B-it.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la cuantización elegida para el modelo base.
- GPU recomendadas: el autor entrenó con una NVIDIA RTX PRO 6000 y evaluó en CPU y en RTX PRO 6000; no se especifican requisitos mínimos de VRAM.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PEFT sobre la revisión fijada del modelo base (`4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor solo reporta recuentos de "sendable" en ejecuciones muestreadas, no tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-dictation-step32 | Adaptador LoRA sobre Gemma 4 E4B | no disponible (rango 16) | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it (base) | Modelo completo | no disponible en la información | no disponible | según model card del base | Hugging Face |
| Limpieza simple (baseline del autor) | Regla o pipeline heurístico | no aplica | no aplica | no aplica | no aplica |

No se dispone de datos de benchmarks estándar ni de otros adaptadores comparables en la información proporcionada; la comparación se limita al modelo base y al baseline de limpieza simple usados por el autor.

## Limitaciones y advertencias

- El criterio prespecificado de cero regresiones falló: el adaptador introduce tres errores de significado nuevos en 80 dictados, incluida una instrucción inventada en el conjunto de 18 casos nuevos.
- Los editores deben revisar destinatarios, roles, citas y hechos revisados antes de enviar cualquier borrador; el propio autor lo exige.
- Los resultados se obtuvieron sobre transcripciones sintéticas en inglés; no hay evidencia de generalización a dictado real, acentos, ruido de STT ni otros idiomas.
- Alta variabilidad entre ejecuciones: en CPU los recuentos de "sendable" fueron 8, 7 y 9 sobre 12 prompts, lo que indica sensibilidad al muestreo.
- Riesgo de alucinación documentado: invención de instrucciones en al menos un caso del conjunto de evaluación.
- Entrenamiento sobre solo 192 filas sintéticas y 96 actualizaciones; riesgo de sobreajuste al estilo del dataset.
- Soporte exclusivo de inglés declarado en la model card.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial está condicionado por la licencia y términos del modelo base google/gemma-4-E4B-it, que deben verificarse por separado.
- Publicación experimental de competición con cero descargas y cero likes; no hay evidencia de uso en producción ni mantenimiento.
- No se documentan sesgos específicos; al ser un adaptador sobre Gemma, hereda los sesgos del modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/maruthiprithivi/halo-dictation-step32
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Revisión fijada del modelo base: `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`
- SHA-256 de los pesos del adaptador: `3e5ab409d4311a5ae48426066694bc65288e543663121fab321b1af5d964f63f`
- White Circle Halo Competition: no disponible (no se proporciona URL)
- Paper, blog, repositorio o demo adicionales: no disponible
