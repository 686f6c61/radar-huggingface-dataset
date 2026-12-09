# Agavus/agathe-12b-it-lora

## Resumen

Agathe 12B Instruct es un adaptador LoRA para el modelo base google/gemma-4-12B-it de Google DeepMind, publicado por el usuario Agavus en Hugging Face. El adaptador está especializado en la formulación de respuestas fundamentadas en portugués brasileño sobre derecho de familia y violencia doméstica, en el ámbito de un proyecto centrado en el Tribunal de Justicia del Distrito Federal y de los Territorios (TJDFT) de Brasil. El artefacto no es un modelo completo, sino un conjunto de pesos LoRA que debe cargarse sobre el modelo base mediante la librería PEFT.

El modelo base, Gemma 4 12B Instruct, es un transformer multimodal de aproximadamente 12.000 millones de parámetros distribuido bajo licencia Apache 2.0. El adaptador hereda las capacidades del modelo base y añade un ajuste fino orientado a tareas jurídicas con citación de fuentes. La model card se presenta explícitamente como un borrador ("rascunho"): la versión definitiva, la licencia del adaptador y los resultados de evaluación quedan pendientes de completar tras la aprobación del checkpoint para su distribución.

La relevancia de esta ficha es limitada por la escasez de información publicada: no se detallan parámetros de entrenamiento, composición del dataset, resultados de benchmarks ni licencia del adaptador. Se trata de un artefacto en fase temprana, con cero descargas y un único "like" en el momento de la consulta, lo que sugiere que aún no ha sido validado por la comunidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer multimodal google/gemma-4-12B-it |
| Parámetros totales | no disponible (adaptador LoRA; el modelo base tiene ~12.000 millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | portugués (pt), con variante brasileña según la model card |
| Licencia | no disponible (la model card indica que se completará tras la aprobación; el modelo base es Apache 2.0) |
| Formato de pesos | adaptador PEFT (LoRA); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se aplica sobre google/gemma-4-12B-it, un transformer multimodal de Google DeepMind. La model card emplea la clase `AutoModelForMultimodalLM` de Transformers para cargar el modelo base, lo que confirma que este admite entradas multimodales (texto e imagen). El adaptador se carga con `PeftModel.from_pretrained` y se fija una revisión concreta del modelo base (`43c9d014b231474fa7212dbb48a762566c2b255d`) para garantizar la reproducibilidad.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni las hiperparámetros del ajuste LoRA. La model card indica que la versión publicada "debe informar la línea completa del ajuste, las categorías de fuentes autorizadas, los parámetros de entrenamiento y las versiones probadas de las bibliotecas", lo que confirma que esa información aún no está disponible. Tampoco se documenta ninguna innovación técnica adicional más allá del ajuste específico de dominio jurídico.

## Capacidades

- Generación de texto en portugués brasileño orientada a respuestas fundamentadas en fuentes proporcionadas por el usuario.
- Citación de fragmentos de evidencia mediante marcadores numéricos (por ejemplo, [1]) según el formato del ejemplo de la model card.
- Modo de razonamiento activable mediante el parámetro `enable_thinking=True` en la plantilla de chat (etiquetas think).
- Capacidad multimodal heredada del modelo base Gemma 4 12B Instruct (carga mediante `AutoModelForMultimodalLM`).
- Abstención ante evidencia insuficiente: la model card instruye al modelo a indicar la laguna cuando no hay sustento suficiente.
- Soporte de conversaciones multi-turno mediante plantilla de chat con roles system y user.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta comportamiento agéntico ni razonamiento multi-paso más allá del modo de razonamiento del modelo base.

## Casos de uso

- Asistencia jurídica en derecho de familia: el adaptador responde preguntas sobre custodias, pensiones o medidas de protección a partir de fragmentos normativos o jurisprudenciales aportados en el prompt, citando la fuente con marcadores numéricos.
- Consulta sobre violencia doméstica en el ámbito del TJDFT: el modelo puede formular respuestas fundamentadas en la legislación y los protocolos aplicables, siempre que la aplicación integradora realice la búsqueda y verificación de citas.
- Sistemas de preguntas y respuestas con recuperación aumentada (RAG): el adaptador está diseñado para recibir los fragmentos recuperados en el mensaje de usuario y limitar la respuesta a esa evidencia, lo que encaja en un pipeline RAG donde el recuperador y el verificador son componentes externos.
- Borradores de orientación inicial: un servicio de atención ciudadana podría generar explicaciones preliminares en portugués brasileño que un profesional revise antes de su aplicación a un caso concreto.
- Detección de lagunas documentales: el modelo puede señalar cuándo la evidencia aportada no permite responder, lo que resulta útil en flujos de triaje que derivan los casos incompletos a la Defensoría Pública o a un abogado.
- Investigación y docencia jurídica: generación de respuestas de referencia con citas para materiales formativos, sujetas a revisión humana.
- Prototipado de asistentes legales en portugués: al ser un adaptador LoRA, permite experimentar con bajo coste de almacenamiento sobre el modelo base compartido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la evaluación "debe informar el conjunto de prueba, los recuentos por área, la corrección, el apoyo de las citas, los casos de abstención, la seguridad y las limitaciones de la prueba de memorización", lo que confirma que esos datos aún no se han publicado.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador. El modelo base de ~12.000 millones de parámetros requiere aproximadamente 24 GB en precisión fp16 y en torno a 8-10 GB en cuantización de 4 bits, aunque estos valores son estimaciones genéricas para ese tamaño y no proceden de la información publicada.
- GPU recomendadas: no disponible en la documentación. Por el tamaño del modelo base, cabría esperar GPUs de 24 GB o superiores (RTX 4090, A100 40 GB, H100), pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; el ejemplo oficial usa `device_map="auto"` y `dtype="auto"`, lo que sugiere que puede ejecutarse en configuraciones con memoria suficiente, sin especificar cuáles.
- Opciones de despliegue: el ejemplo oficial emplea Transformers, PEFT, PyTorch y Accelerate. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agathe 12B Instruct (este) | ~12.000 M (base) + LoRA | no disponible | Derecho de familia y violencia doméstica (pt-BR) | no disponible | Hugging Face, 0 descargas |
| google/gemma-4-12B-it | ~12.000 M | no disponible | Modelo general multimodal | Apache 2.0 | Hugging Face |
| Alternativas jurídicas en portugués | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores o modelos especializados en derecho brasileño comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La model card es un borrador: la versión, la licencia del adaptador y los resultados de evaluación están pendientes de publicación.
- La licencia del adaptador no está definida, lo que impide confirmar si se permite el uso comercial. El modelo base es Apache 2.0, pero la licencia del artefacto derivado no se especifica.
- El modelo no realiza búsqueda ni verificación de citas por sí mismo: la aplicación integradora es responsable de recuperar las fuentes y comprobar las referencias.
- Riesgo de alucinación en un dominio jurídico de alta sensibilidad; la model card exige revisar la respuesta y sus fuentes antes de aplicarla a un caso concreto.
- El ámbito declarado es el derecho de familia y la violencia doméstica en el marco del TJDFT; el uso fuera de ese dominio no está evaluado.
- El idioma soportado es únicamente el portugués brasileño; no se documenta cobertura multilingüe.
- No se han publicado pruebas de sesgo, seguridad ni memorización; la propia model card las menciona como pendientes.
- No debe usarse como sustituto de orientación jurídica individual: la model card remite a la Defensoría Pública o a un profesional de la abogacía.
- El artefacto tiene cero descargas y un único "like", por lo que no existe validación comunitaria documentada.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/Agavus/agathe-12b-it-lora
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
