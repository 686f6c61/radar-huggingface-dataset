# 1f/dual-axis

## Resumen

DualAxisRM es un modelo de recompensa generativo (generative reward model) desarrollado por el grupo MM-Speech y publicado bajo el identificador `1f/dual-axis`. Se construye sobre el componente Thinker de Qwen2.5-Omni-7B y esta disenado para evaluar dialogos hablados en modalidad full-duplex, es decir, conversaciones en las que el asistente y el usuario pueden hablar y escucharse simultaneamente.

Su propuesta tecnica es una evaluacion en dos ejes: relevancia de la respuesta (si el asistente atiende la intencion del usuario, incorpora correcciones y mantiene coherencia con turnos previos) y fluidez interaccional (como gestiona pausas, solapamientos, interrupciones y respuestas breves de escucha como "mm-hmm"). El modelo emite una explicacion separada para cada eje y una unica recompensa binaria: `1` solo si ambos ejes pasan, `0` si hay un error significativo en cualquiera de ellos.

Es relevante ahora porque los modelos de dialogo hablado full-duplex necesitan senales de recompensa que valoren no solo el contenido de lo dicho, sino tambien el momento en que se dice, un aspecto que los reward models textuales convencionales no cubren. El checkpoint tiene 8.931.813.888 parametros y el repositorio ocupa 17,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en el componente Thinker de Qwen2.5-Omni-7B (tag `qwen2_5_omni`) |
| Parametros totales | 8.931.813.888 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors |
| Entrada | Audio estereo a 16 kHz (canal izquierdo: usuario; canal derecho: asistente) |
| Salida | Explicaciones por eje y puntuacion binaria (`0` o `1`) |

## Arquitectura y entrenamiento

El modelo parte del Thinker de Qwen2.5-Omni-7B, un transformer multimodal con capacidad de procesar audio y texto, adaptado aqui como reward model generativo. La entrada no es una transcripcion plana, sino una grabacion estereo en la que cada canal conserva la linea temporal de un interlocutor; la plantilla `dual_axis` remuestrea a 16 kHz y suministra ambos canales como entradas de audio separadas para preservar el timing relativo de turnos, pausas y solapamientos.

El entrenamiento se estructura en tres fases. La primera (SFT-1, "perceptual grounding") ensena al modelo a identificar eventos de interaccion, localizar turnos de hablante y transcribir voz con marcas temporales. La segunda (SFT-2, "dual-axis reasoning") ensena a explicar los juicios en ambos ejes y asignar una puntuacion global. La tercera aplica Group Relative Policy Optimization (GRPO), comparando multiples evaluaciones del mismo dialogo y premiando las puntuaciones correctas y el cumplimiento del formato de salida. Ademas, se usaron grabaciones emparejadas con las mismas palabras pero distinto timing de turnos para ensenar al modelo como el momento de intervenir afecta a la calidad de la interaccion. En inferencia se emplea decodificacion greedy y el prompt descrito en la Figura 23 del paper.

## Capacidades

- Evaluacion generativa de dialogos hablados full-duplex con recompensa binaria final.
- Juicio separado en dos ejes: relevancia de respuesta y fluidez interaccional.
- Deteccion de eventos de interaccion: pausas, solapamientos, interrupciones y respuestas breves de escucha.
- Localizacion de turnos de hablante y transcripcion con marcas temporales.
- Razonamiento explicito sobre el timing: distingue, por ejemplo, un "mm-hmm" de animo frente a una correccion como "espera, me referia al martes".
- Procesamiento de audio estereo con separacion de canales por interlocutor.
- Generacion de explicaciones por eje en etiquetas think diferenciadas (`response` y `fluency`) y una etiqueta de puntuacion global.
- No consta soporte de tool calling, agentes ni capacidades multilingues declaradas en la informacion disponible.

## Casos de uso

- Evaluacion automatica de modelos de dialogo hablado full-duplex: el modelo puntua conversaciones reales o sinteticas y permite filtrar respuestas que, siendo relevantes en contenido, interrumpen en mal momento.
- Generacion de datos de preferencia para RLHF/GRPO en sistemas de voz: cada dialogo evaluado produce una recompensa binaria utilizable directamente como senal de entrenamiento.
- Control de calidad en despliegues de asistentes de voz: analisis por lotes de grabaciones estereo para detectar patrones de mala gestion de interrupciones antes de un lanzamiento.
- Investigacion sobre timing conversacional: el uso de grabaciones emparejadas con las mismas palabras y distinto solapamiento permite aislar el efecto del momento de intervencion sobre la calidad percibida.
- Formacion y auditoria de agentes telefonicos: revision de conversaciones donde el asistente debe ceder el turno ante correcciones del usuario, con explicacion trazable de cada decision.
- Benchmarking interno de sistemas de atencion al cliente: comparar versiones de un asistente de voz con una metrica unica y explicable en lugar de metricas textuales agregadas.
- Analisis de grabaciones de call centers: localizacion de turnos y transcripcion con timestamps como subproducto del proceso de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el paper de ACL 2026, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de benchmarks especificos de dialogo hablado en el material proporcionado.

## Requisitos de hardware

- El checkpoint tiene 8.931.813.888 parametros, por lo que en precision completa (16 bits) requiere del orden de 17-18 GB, coherente con el tamano de repositorio de 17,9 GB.
- Con cuantizacion de 8 bits el requisito estimado baja a unos 9-10 GB de VRAM; en 4 bits, a unos 5-6 GB. No se publican cuantizaciones oficiales en el repo.
- Cabe en GPUs de consumo de gama alta con 24 GB (RTX 3090, RTX 4090) en 16 bits o con cuantizacion; en tarjetas de 16 GB seria necesario cuantizar.
- Para uso en servidor son adecuadas A100 40/80 GB, H100 o L40S, especialmente si se evaluan lotes de dialogos.
- El flujo de inferencia documentado usa el script `scripts/infer.sh` con `USE_HF=1` y una unica GPU (`CUDA_VISIBLE_DEVICES=0`), sobre ficheros JSONL de entrada y salida.
- Opciones de despliegue adicionales como vLLM, llama.cpp, Ollama o TGI no estan documentadas; el repo oficial recomienda seguir sus instrucciones de instalacion.
- Latencia y throughput no disponibles; el modelo emplea decodificacion greedy y genera texto explicativo por cada eje, lo que anade coste frente a un clasificador de una sola pasada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualAxisRM (`1f/dual-axis`) | 8,93 B | No disponible | Reward model de dialogo hablado full-duplex, 2 ejes | No disponible | Hugging Face |
| Qwen2.5-Omni-7B (base) | ~7 B (Thinker) | No disponible | Modelo multimodal audio/texto/vision | No disponible en esta ficha | Hugging Face |
| Reward models textuales (p. ej. clasificadores de preferencia sobre texto) | Variable | Variable | Evaluacion de respuestas de texto, sin audio ni timing | Variable | Variable |

La comparacion cuantitativa de rendimiento no esta disponible en la informacion proporcionada. La diferencia conceptual frente a la base Qwen2.5-Omni-7B es el post-entrenamiento especifico (SFT-1, SFT-2 y GRPO) para emitir juicios binarios explicados sobre dos ejes; frente a reward models textuales, la diferencia es la entrada estereo con conservacion del timing.

## Limitaciones y advertencias

- Licencia no disponible: no debe asumirse uso comercial permitido hasta consultar los terminos del repositorio y, en su caso, los del modelo base Qwen2.5-Omni-7B.
- Idioma y cobertura linguistica no declarados; el modelo solo se ha documentado con ejemplos en ingles ("mm-hmm", "Wait, I meant Tuesday").
- Requiere audio estereo a 16 kHz con una convencion estricta de canales (izquierdo usuario, derecho asistente); grabaciones mono o con el reparto invertido pueden producir evaluaciones invalidas.
- La salida es binaria y estricta: un error significativo en un solo eje lleva la puntuacion a `0`, lo que puede ocultar mejoras parciales en una de las dimensiones.
- Riesgo de alucinacion en las transcripciones y en la localizacion de eventos de interaccion, especialmente con audio ruidoso o solapamientos severos; las explicaciones generadas pueden no corresponderse con el audio.
- La decodificacion greedy y el prompt fijado en la Figura 23 hacen que el comportamiento fuera de ese formato no este garantizado.
- El modelo es un evaluador, no un asistente conversacional: no debe usarse para responder al usuario final.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion de la comunidad y de reportes independientes de estabilidad.
- No se documentan proceso de mitigacion de sesgos ni evaluacion de robustez ante acentos, ruido de fondo o solapamientos extremos.

## Enlaces

- Hugging Face: https://huggingface.co/1f/dual-axis
- Paper (ACL 2026): https://aclanthology.org/2026.acl-long.6/
- PDF del paper: https://aclanthology.org/2026.acl-long.6.pdf
- Codigo: https://github.com/MM-Speech/DualAxisRM
- Instrucciones de instalacion y inferencia: https://github.com/MM-Speech/DualAxisRM#installation
- Dataset: https://huggingface.co/datasets/1f/dual-axis
