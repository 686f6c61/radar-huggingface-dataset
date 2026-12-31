# hym-ai/hym-zipvoice-123m-fa

## Resumen
hym-zipvoice-123m-fa es un modelo de síntesis de voz (text-to-speech) en persa (farsi) desarrollado por hym-ai, publicado en Hugging Face con la arquitectura ZipVoice basada en flow-matching. Con 123 millones de parámetros, está orientado a la generación de habla natural con capacidades de clonación de voz, y se distribuye en formato ONNX para facilitar su despliegue en entornos de producción e inferencia optimizada. El modelo atiende exclusivamente al idioma persa (`fa`) y está restringido tras un acceso gated que requiere aceptar condiciones en Hugging Face. Su relevancia radica en cubrir un nicho lingüístico habitualmente poco representado en los sistemas TTS open source, ofreciendo clonación de voz en un tamaño compacto (123M) y una huella de repositorio de 20,0 GB que sugiere la inclusión de múltiples variantes, pesos y artefactos auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZipVoice (flow-matching) para TTS |
| Parametros totales | 123 millones (según nomenclatura del ID) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | Persa (farsi, `fa`) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura ZipVoice, un enfoque de síntesis de voz basado en flow-matching, técnica de generación que modela la distribución de audio mediante la integración de campos vectoriales en lugar de la difusión tradicional. Esta aproximación permite síntesis de alta calidad con un número reducido de pasos de muestreo y, junto a los 123 millones de parámetros, sugiere un diseño orientado a eficiencia computacional. La presencia del tag `voice-cloning` indica que incorpora mecanismos de adaptación o condicionamiento para replicar voces de referencia.

No se dispone de información sobre los datos de entrenamiento: número de horas o tokens de audio, composición del corpus, hablantes, ni si se aplicaron técnicas de refuerzo o ajuste como RLHF, DPO o similares. Tampoco se detallan innovaciones concretas del proceso de entrenamiento (decodificación especulativa, atención lineal u otras) en la información disponible.

## Capacidades
- Generación de voz a partir de texto en persa (farsi) con pipeline `text-to-speech`.
- Clonación de voz mediante condicionamiento con una voz de referencia (tag `voice-cloning`).
- Modelado de habla mediante flow-matching, con potencial de síntesis rápida por menor número de pasos.
- Despliegue en formato ONNX, compatible con motores de inferencia ONNX Runtime y frameworks que lo soporten.
- Soporte multilingual: únicamente persa (`fa`); no se indica soporte de otros idiomas.
- Tool calling / function calling: no disponible (no es una capacidad propia de un modelo TTS).
- Capacidades de agentes y razonamiento multi-paso: no aplicable.
- Capacidad especial: clonación de voz y síntesis orientada a una única lengua.

## Casos de uso
- Atención al cliente en persa: el modelo puede generar respuestas habladas naturales en farsi para asistentes virtuales, integrándose en pipelines de IVR o chatbots de voz; su tamaño de 123M y formato ONNX facilitan la inferencia en servidores modestos.
- Audiolibros y narración de contenidos en persa: con clonación de voz se puede mantener una voz consistente a lo largo de capítulos largos, usando una muestra de referencia del narrador y el modelo para generar el audio.
- Locución automática para vídeos y podcasts en farsi: un flujo de texto a voz permite producir narraciones a demanda sin locutor humano, con la posibilidad de escoger distintas voces clonadas.
- Accesibilidad y lectura de contenidos: conversión de artículos, noticias o documentos en persa a audio para usuarios con discapacidad visual o situaciones de manos ocupadas.
- Doblaje y localización de contenido: generación de pistas de voz en persa para material audiovisual o didáctico, empleando clonación para replicar la voz de un actor de doblaje con su permiso.
- Sistemas de notificaciones y avisos por voz: síntesis en tiempo real de mensajes dinámicos (recordatorios, alertas, confirmaciones) en aplicaciones móviles o dispositivos con ONNX Runtime.
- Prototipado de asistentes de voz para investigadores: un modelo compacto y de una sola lengua simplifica experimentos de ajuste fino, evaluación de clonación y comparativas dentro del ámbito del habla persa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; con 123 millones de parámetros, la inferencia en FP32 requiere aproximadamente 0,5 GB de peso, y puede reducirse con cuantización (INT8/FP16) en entornos ONNX Runtime. El tamaño de repositorio de 20,0 GB incluye artefactos adicionales que no se detallan.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (p. ej., RTX 3060 o superior) debería poder ejecutar el modelo en formato ONNX.
- GPU consumer: por el número de parámetros, el modelo cabe con holgura en GPUs de gama media; no obstante, la información proporcionada no confirma requisitos específicos.
- Opciones de despliegue: ONNX Runtime, y herramientas compatibles con modelos ONNX; no se mencionan vLLM, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos de la misma categoría (TTS persa con clonación de voz); los benchmarks y métricas de rendimiento no están publicados en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hym-zipvoice-123m-fa | 123M (según ID) | no disponible | no disponible | no disponible | Hugging Face (gated) |
| Alternativa TTS persa | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Acceso restringido: el repositorio es gated; es necesario aceptar condiciones en Hugging Face antes de descargar pesos o demos.
- Licencia no disponible: no se especifican términos de uso, lo que impide confirmar si se permite uso comercial o modificación; debe consultarse el acuerdo gated antes de utilizarlo en producción.
- Cobertura lingüística limitada al persa (`fa`); no hay evidencia de rendimiento en otros idiomas o acentos.
- Riesgo de alucinación o artefactos en la síntesis, especialmente en textos largos, nombres propios o pronunciación de préstamos lingüísticos; no hay evaluaciones publicadas que lo cuantifiquen.
- Clonación de voz: su uso plantea riesgos de suplantación o uso indebido; conviene implementar controles de consentimiento y salvaguardas en producción.
- No se dispone de información sobre sesgos de género, acento o hablante en el corpus de entrenamiento.
- El tamaño de repositorio de 20,0 GB no coincide con un único conjunto de pesos de 123M; pueden existir múltiples variantes, checkpoints o activos no documentados.
- No se detalla el formato exacto de entrada/salida ONNX ni si soporta streaming, lo que afecta al diseño de aplicaciones en tiempo real.

## Enlaces
- Hugging Face: https://huggingface.co/hym-ai/hym-zipvoice-123m-fa
