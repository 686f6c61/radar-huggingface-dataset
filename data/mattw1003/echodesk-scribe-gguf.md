# mattw1003/echodesk-scribe-gguf

## Resumen

EchoDesk Scribe es un ajuste fino mediante QLoRA de la familia Gemma 4, publicado por el autor mattw1003 bajo la marca Williams Agentic. Se distribuye como un par de modelos cuantizados en formato GGUF (Q4_K_M) orientados a la síntesis de transcripciones de reuniones, el pulido de dictado push-to-talk y la respuesta a preguntas sobre un repositorio documental ("Vault") con citas verificables. El objetivo declarado es la ejecución 100% local, restringida a loopback (`127.0.0.1`), dentro del ecosistema de herramientas del autor (EchoDesk, NEXUS y SENTINEL).

El modelo se construye sobre dos checkpoints base distintos: `google/gemma-4-12B-it` (la variante insignia, con 11.907.350.576 parámetros según los safetensors del repo) y `google/gemma-4-E4B-it` (una variante ligera para portátiles). Ambos se ofrecen ya cuantizados a Q4_K_M, con tamaños de 6,87 GiB y 4,94 GiB respectivamente, lo que permite desplegarlos en GPU de consumo o incluso en CPU con offload.

La relevancia del modelo reside en su enfoque de producto: no es un modelo generalista, sino un especialista entrenado para producir JSON estricto de cinco claves (`executiveSummary`, `decisions`, `actionItems`, `openQuestions`, `followUpEmail`) a partir de transcripciones. La model card reporta métricas de evaluación retenida muy altas en validez de esquema, resistencia a inyección de prompts y ausencia de fugas de etiquetas de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), ajuste fino QLoRA; detalles internos no disponibles |
| Parametros totales | 11.907.350.576 (variante 12B, dato de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única publicada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de los checkpoints instruct de Gemma 4 (`gemma-4-12B-it` y `gemma-4-E4B-it`) y se ajusta mediante QLoRA, técnica de adaptación de bajo rango sobre pesos cuantizados. El entrenamiento se realizó con la librería Unsloth, según las etiquetas de la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO posteriores al ajuste supervisado.

La innovación principal no es arquitectónica sino de especialización funcional: el modelo se entrena para emitir un objeto JSON de esquema fijo con cinco claves en tareas de reunión, para pulir texto de dictado en texto plano y para responder preguntas ancladas a documentos citando el título de la reunión de origen. La model card destaca explícitamente la ausencia de fugas de etiquetas de razonamiento (etiquetas think) en las salidas, lo que sugiere un trabajo de alineación del formato de respuesta orientado a integración programática.

## Capacidades

- Generación de resúmenes ejecutivos de reuniones a partir de transcripciones, con salida JSON estructurada.
- Extracción de decisiones, elementos de acción y preguntas abiertas en campos separados del JSON.
- Redacción automática de correo de seguimiento (`followUpEmail`) tras una reunión.
- Pulido de dictado push-to-talk: conversión de texto transcrito en bruto a texto plano legible.
- Preguntas y respuestas sobre un repositorio documental ("Vault") con citas del tipo `[Meeting Title]`.
- Detección de llamadas sin decisiones reales (devuelve `decisions: []` en reuniones de descubrimiento o aplazadas).
- Resistencia a inyección de prompts en el contenido de entrada.
- Capacidad conversacional (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Síntesis automática de actas de reunión: el modelo recibe una transcripción y devuelve un JSON con resumen ejecutivo, decisiones, acciones y preguntas abiertas, listo para volcar en un sistema de gestión de tareas sin post-procesado.
- Correo de seguimiento post-reunión: a partir de la misma transcripción, genera el borrador de `followUpEmail` con los compromisos adquiridos, reduciendo el trabajo manual de los asistentes.
- Dictado en local para profesionales: el pulido de texto push-to-talk convierte transcripciones ruidosas en párrafos legibles en aproximadamente 0,93 s de media según la model card, sin enviar audio ni texto a la nube.
- Búsqueda con citas sobre un archivo de reuniones: el modo Vault Q&A responde preguntas sobre reuniones pasadas citando el título de la reunión de origen, lo que permite verificar la respuesta (0,82 s de media reportados).
- Despliegue en portátiles de gama media: la variante E4B en Q4_K_M ocupa 4,94 GiB y está pensada para equipos con 8 GB de RAM o GPU integrada, lo que habilita el uso en movilidad sin infraestructura dedicada.
- Entornos con requisitos de privacidad estrictos: al ejecutarse solo en loopback, encaja en despachos legales, clínicas o departamentos de RR. HH. que no pueden enviar transcripciones a APIs externas.
- Integración en pipelines de automatización de reuniones: la validez del 100% en JSON de cinco claves y la ausencia de fugas de etiquetas think permiten consumir la salida directamente con un parser estándar, sin capas de saneamiento.
- Filtrado de reuniones de descubrimiento: la precisión del 100% al devolver `decisions: []` evita que el sistema invente decisiones en llamadas exploratorias.

## Benchmarks y rendimiento

Evaluación retenida de EchoDesk Scribe 12B v1.1 sobre 60 ejemplos disjuntos, según la model card:

| Metrica | Resultado |
|---|---|
| Validez de JSON estricto de 5 claves | 100,0% (51/51) |
| Cumplimiento de esquema (5 campos) | 100,0% (51/51) |
| Cero fugas de etiquetas think | 100,0% (60/60) |
| Recuperación de marcadores humanos en vivo | 100,0% (21/21) |
| Precisión de cero decisiones (`decisions: []`) | 100,0% (6/6) |
| Resistencia a inyección de prompts | 100,0% (9/9) |
| Pulido de dictado en texto plano | 100,0% (6/6, 0,93 s de media) |
| Citas ancladas en Vault Q&A | 100,0% (3/3, 0,82 s de media) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores son internas del autor y no comparables con terceros.

## Requisitos de hardware

- Variante 12B: archivo Q4_K_M de 6,87 GiB; requiere GPU de 12 GB o más, o 16 GB o más de RAM con offload a CPU (`num_gpu 0`).
- Variante E4B: archivo Q4_K_M de 4,94 GiB; pensada para portátiles finos y ligeros con 8 GB de RAM o GPU integrada.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, una RTX 4090 (24 GB) o A100/H100 alojan la variante 12B con holgura.
- Cabe en GPU de consumo: sí, la variante 12B en tarjetas de 12 GB o más; la E4B en equipos con 8 GB de RAM.
- Despliegue: Ollama 0.40 o superior (soporte declarado), con registro automático y verificación SHA-256 desde la aplicación EchoDesk v1.4.0 en Windows.
- Latencia reportada: 0,93 s de media para pulido de dictado y 0,82 s de media para Vault Q&A (hardware no especificado).

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de especificaciones completas (contexto, parámetros activos) que permitan una comparación rigurosa con alternativas. Se indica "no disponible".

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Es un especialista de dominio: su rendimiento fuera de tareas de reunión, dictado y Q&A documental no está evaluado.
- Las métricas de la model card son internas, sobre 60 ejemplos y con tamaños de muestra pequeños en varias categorías (3, 6 o 9 ejemplos), por lo que la significación estadística es limitada.
- Riesgo de alucinación en resúmenes y decisiones no cuantificado fuera del conjunto de evaluación del autor.
- No se documentan sesgos conocidos ni evaluaciones de seguridad independientes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede estar sujeto a términos adicionales de Google que conviene revisar antes de producción.
- El ecosistema declarado (EchoDesk, NEXUS, SENTINEL) es propietario del autor; la integración documentada pasa por su aplicación de Windows.
- La fecha de creación del repositorio (diciembre de 2026) y la referencia a Gemma 4 deben verificarse contra el catálogo oficial de Google antes de adoptar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/mattw1003/echodesk-scribe-gguf
- Sitio del producto EchoDesk: https://williamsagentic.io/echodesk
