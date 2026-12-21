# Averlon/Cynos-Inkling-2-Mini-abliterated

## Resumen

Cynos-Inkling-2-Mini-abliterated es un ajuste fino (fine-tune) del modelo Inkling-2-Mini de Thinking Machines, publicado por el usuario Averlon en Hugging Face. Se trata de una variante "abliterated", es decir, con las direcciones de rechazo suprimidas mediante intervenciones en los pesos internos, orientada a tareas de ciberseguridad, red team y pentesting. El modelo base pertenece a la familia Inkling-2 y emplea una arquitectura MoE (mixture of experts) con un mecanismo denominado `inkling2_loop` en los tags del repositorio.

El pipeline declarado es `image-text-to-text`, lo que indica capacidad multimodal de entrada (imagen y texto) con salida textual. El repositorio ocupa 20,2 GB, se distribuye en formato safetensors con cuantización de 8 bits mediante NVIDIA ModelOpt y se publica bajo licencia Apache 2.0. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia radica en que combina un modelo multimodal MoE con un ajuste orientado a seguridad ofensiva, un nicho poco cubierto por los modelos generalistas. No obstante, el repositorio tiene 1 descarga y 0 likes en el momento de la consulta, y no se han publicado resultados de benchmarks ni detalles de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con mecanismo `inkling2_loop`; transformer multimodal image-text-to-text |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (ModelOpt); el repo se distribuye en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo deriva de `thinkingmachines/Inkling-2-Mini`, un modelo multimodal de la familia Inkling-2 con arquitectura MoE. Los tags del repositorio incluyen `inkling2_loop`, que sugiere un mecanismo de bucle o recurrencia interna característico de esta familia, aunque no se dispone de documentación técnica detallada en la información proporcionada. El pipeline `image-text-to-text` confirma que acepta imágenes y texto como entrada y genera texto como salida.

El ajuste "abliterated" consiste en la supresión de direcciones de activación asociadas al rechazo, una técnica de edición de pesos que elimina la tendencia del modelo a negarse a responder determinadas peticiones. El ajuste se orienta a dominios de ciberseguridad, red team y pentest, según los tags. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El repositorio incluye una cuantización de 8 bits generada con ModelOpt, lo que reduce el peso del modelo respecto a la versión en precisión completa.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto con salida textual.
- Razonamiento y conversación multi-turno (tag `conversational`).
- Capacidades orientadas a ciberseguridad, red team y pentesting (tags `security`, `cybersecurity`, `red-team`, `pentest`).
- Comportamiento "abliterated": supresión de rechazos, lo que permite respuestas a peticiones que el modelo base rechazaría.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado (`en`).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Análisis de vulnerabilidades en entornos controlados: el modelo puede recibir capturas de pantalla o diagramas de infraestructura junto con descripciones textuales y generar hipótesis de ataque o vectores de explotación, aprovechando su entrada multimodal.
- Asistencia en ejercicios de red team: dado su ajuste abliterated, puede generar payloads, comandos y explicaciones técnicas sin las restricciones de rechazo del modelo base, lo que resulta útil en simulaciones autorizadas.
- Documentación de hallazgos de pentest: el modelo puede redactar informes técnicos a partir de notas y evidencia visual (capturas de herramientas), gracias al pipeline image-text-to-text.
- Formación y concienciación en seguridad: generación de escenarios de ataque simulados y explicaciones didácticas para equipos de seguridad, con la ventaja de que el modelo no se niega a describir técnicas ofensivas.
- Automatización de triaje de alertas: integrado mediante endpoints compatibles, puede clasificar y resumir alertas de seguridad con contexto visual (por ejemplo, capturas de paneles de SIEM).
- Investigación en alineación y seguridad de IA: el modelo sirve como caso de estudio de los efectos de la abliteración sobre el comportamiento y los sesgos de un modelo MoE multimodal.
- Generación de código y scripts de automatización ofensiva: aunque no se declara explícitamente soporte de tool calling, el modelo puede generar scripts en el contexto de tareas de pentest.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 20,2 GB en safetensors con cuantización de 8 bits, lo que da una referencia aproximada del espacio en disco, pero no se confirma el tamaño de parámetros ni la VRAM necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repo (20,2 GB) sugiere que podría requerir GPU con más de 24 GB de VRAM en 8 bits, pero no se confirma.
- Opciones de despliegue: compatible con `transformers` y con endpoints (tag `endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cynos-Inkling-2-Mini-abliterated | no disponible (MoE) | no disponible | Si (image-text-to-text) | Apache 2.0 | Gated en HF |
| thinkingmachines/Inkling-2-Mini (base) | no disponible (MoE) | no disponible | Si | no disponible | HF |
| Otros modelos abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas. El modelo base `thinkingmachines/Inkling-2-Mini` es la referencia directa, pero no se han proporcionado sus especificaciones detalladas.

## Limitaciones y advertencias

- El ajuste abliterated elimina los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, ilegal o peligroso si se usa sin supervisión. No es adecuado para despliegues orientados al público general.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como cualquier modelo de lenguaje, puede generar información incorrecta, especialmente en dominios técnicos de seguridad.
- Solo se declara soporte de inglés (`en`); el rendimiento en castellano u otros idiomas no está garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face; conviene revisar los términos del modelo base, cuya licencia no se detalla en la información disponible.
- No se dispone de información sobre sesgos conocidos, longitud de contexto efectiva ni limitaciones de la cuantización de 8 bits.
- El repositorio tiene 1 descarga y 0 likes, lo que indica que no ha sido validado por la comunidad; no hay evidencia de pruebas de producción.
- El uso en ciberseguridad ofensiva debe limitarse a entornos autorizados y cumplir la legislación aplicable.

## Enlaces

- Hugging Face: https://huggingface.co/Averlon/Cynos-Inkling-2-Mini-abliterated
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper referenciado en tags: https://arxiv.org/abs/2406.11717
