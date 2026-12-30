# isocue/isocue-voice-rcs

## Resumen

isocue-voice-rcs es un clasificador de audio en tiempo real desarrollado por isocue que emite eventos de habla expresiva cada 10 ms. Concretamente, detecta risas (incluidas las risas silenciosas o solapadas) y muletillas del habla como "uh" y "um", devolviendo probabilidades por ventana temporal. El modelo esta pensado para integrarse en agentes de voz construidos con LiveKit o Pipecat, donde el sistema necesita detectar reacciones del usuario sin esperar a que termine de hablar.

Su relevancia radica en el diseno causal y sin look-ahead: procesa audio en streaming con 0 ms de anticipacion, un unico hilo de CPU y una latencia p99 de 0,50-0,51 ms. El artefacto cuantizado en INT8 ocupa 2,19 MB y el modelo completo en ONNX 5,20 MB, lo que permite ejecutarlo en entornos con recursos muy limitados. La arquitectura concreta (tipo de red, capas, datos de entrenamiento) no se detalla en la model card mas alla de que es un modelo ONNX causal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ONNX causal de clasificacion de audio; detalles de red no publicados) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa ventanas de audio en streaming, paso de 10 ms) |
| Tipos de cuantizacion | INT8 (voice_rcs_v1.int8.onnx) y precision completa sin cuantizar (voice_rcs_v1.onnx) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es causal y funciona con 0 ms de look-ahead, lo que implica que la prediccion en cada paso solo depende del audio recibido hasta ese instante. Se ejecuta sobre ONNX Runtime en un unico hilo de CPU, con un paso de inferencia de 10 ms y una latencia p99 de 0,50-0,51 ms segun el artefacto. La model card no especifica el tipo de red, el numero de capas, las dimensiones ocultas ni los parametros totales.

El entrenamiento y la evaluacion se realizaron sobre grabaciones de reuniones AMI, con evaluacion en 15 hablantes no vistos y 17,3 horas de audio. Se menciona una linea base acustica como referencia comparativa. No se indican el numero de tokens o horas de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF, DPO u otro metodo de alineamiento. La atribucion de terceros (1786 creditos CC-BY-3.0 y 474 CC-BY-4.0) figura en ATTRIBUTION.tsv, lo que sugiere que la coleccion de datos incluyo material con esas licencias.

## Capacidades

- Clasificacion de audio en tiempo real con salida cada 10 ms (pts_us, laugh_prob, filler_prob).
- Deteccion de risas, incluidas risas silenciosas y risas que se solapan con habla.
- Deteccion de muletillas del habla ("uh", "um").
- Ejecucion causal sin look-ahead y con un unico hilo de CPU.
- Uso offline mediante ISOCUE_WEIGHTS_DIR o descarga gestionada por WeightSpec con verificacion SHA-256.
- Integracion con LiveKit (plugins.livekit.events y tap) y Pipecat (VoiceRCSProcessor) para agentes de voz.
- No incluye en esta version el output stress_prob (estres contrastivo), reservado para una version futura.

## Casos de uso

- Agentes de voz en LiveKit: el plugin events() expone los eventos de risa y muletilla durante la conversacion para que el agente ajuste su tiempo de respuesta o el tono sin cortar al usuario.
- Pipelines de atencion al cliente con Pipecat: insertando VoiceRCSProcessor entre el STT y el aggregator se detectan muletillas y risas para gestionar turnos de forma mas natural.
- Deteccion de barge-in y pausas: al reaccionar cada 10 ms, el sistema identifica cuando el usuario esta en pausa, duda o se rie y puede decidir si interrumpir o esperar.
- Analisis de calidad de reuniones: procesando audio de reuniones AMI o corporativas para cuantificar risas y muletillas por participante como senal de dinamica conversacional.
- Elaboracion de encuestas o estudios de UX con voz: se registran eventos de risa y relleno para medir respuesta emocional durante entrevistas grabadas.
- Telefonia con ruido: con umbrales especificos para linea telefonica ruidosa (por ejemplo 0,9787 y 0,9737 para 20 alertas falsas por hora) el modelo funciona en llamadas reales con condiciones degradadas.
- Moderacion de audio en tiempo real: la deteccion de risas puede servir como senal auxiliar en sistemas de moderacion o marcado de contenido.

## Benchmarks y rendimiento

| Metrica | Modelo | Linea base acustica |
|---|---|---|
| Laughter F1 | 0,646 | 0,220 |
| Laughter recall | 50,3% | — |
| Laughter false-alarm rate | 0,4% | — |
| Filler F1 | 0,468 | — |
| Filler recall | 33,4% | — |
| Filler false-alarm rate | 1,7% | — |
| Noisy phone line, laughter F1 | 0,615 (7 hablantes) | — |

| Artifact / benchmark | Tamanio | Latencia p99 por paso |
|---|---|---|
| voice_rcs_v1.int8.onnx | 2,19 MB | 0,51 ms |
| voice_rcs_v1.onnx | 5,20 MB | 0,56 ms |
| End-to-end (eval benchmark, 1 core CPU) | 127 MB pico RAM | 0,50 ms p99 |

Los umbrales recomendados (probabilidades sin calibrar) van de 0,8061 a 0,9993 para laugh_prob y de 0,879 a 0,9914 para filler_prob segun el punto de operacion (alertas falsas por hora o recall objetivo). La evaluacion held-out cubre 15 hablantes no vistos de reuniones AMI y 17,3 horas de grabaciones. La metodologia completa esta en isocue.com/benchmarks.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el artefacto INT8 ocupa 2,19 MB y el no cuantizado 5,20 MB.
- Pico de RAM: 127 MB en el benchmark end-to-end con un hilo de CPU.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU.
- Cabe en cualquier equipo con CPU: practicamente cualquier portatil, servidor o dispositivo embebido actual.
- Opciones de despliegue: ONNX Runtime (integrado en el paquete isocue), y los plugins oficiales de LiveKit y Pipecat.
- Latencia y throughput: 0,50 ms p99 end-to-end con un nucleo, paso de 10 ms y 0 ms de look-ahead. No se publica throughput (eventos por segundo) fuera de la latencia por paso.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos comparables de clasificacion de audio expresivo en tiempo real, y no se han aportado datos de alternativas.

## Limitaciones y advertencias

- Las probabilidades no estan calibradas: deben compararse con los umbrales de la tabla de operating points, no con 0,5, y validarse en el microfono y las condiciones acusticas concretas de cada despliegue.
- La precision se degrada con ruido de fondo intenso, telefonia de banda estrecha y audio con multiples voces fuertemente solapadas.
- El rendimiento de risa (F1 0,646) y muletilla (F1 0,468) es modesto; el recall es del 50,3% y del 33,4% respectivamente, por lo que se pierden eventos.
- No se incluye el output stress_prob en esta version (v0.2.0).
- Usos prohibidos por el autor: identificacion biometrica, inferencia de caracter, estado mental, capacidad o rasgos protegidos, vigilancia en puesto de trabajo, aula o examen, y deteccion de mentiras.
- La licencia Apache-2.0 permite uso comercial, pero hay atribuciones de terceros que deben conservarse segun ATTRIBUTION.tsv.
- No se especifican los idiomas soportados ni detalles de la arquitectura o datos de entrenamiento, lo que dificulta la reproducibilidad tecnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isocue/isocue-voice-rcs
- Metodologia de benchmarks: https://isocue.com/benchmarks/
- Demo incluida en el repositorio: demo.svg (relativo a la model card)
