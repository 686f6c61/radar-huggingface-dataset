# johnboxcodes/agentmemorylm

## Resumen
AgentMemoryLM 32M es un encoder pequeno (32 millones de parametros) desarrollado por johnboxcodes que actua como selector de memoria para conversaciones de agentes. No genera texto: puntua cada pasaje de una conversacion para decidir si debe permanecer en contexto, si sera util mas adelante o si merece ser recordado. La salida es siempre una cita exacta del original, lo que evita el riesgo de alucinacion en el proceso de compactacion.

El modelo se basa en el encoder Ettin (jhu-clsp/ettin-encoder-32m) y se distribuye en formatos ONNX y safetensors para ejecucion en CPU. Su proposito es resolver un problema practico de los agentes conversacionales de largo plazo: cuando la ventana de contexto se llena, hay que decidir que descartar sin perder informacion relevante. AgentMemoryLM ofrece una alternativa determinista y ligera frente a heuristicas como BM25 o recortar por antiguedad.

La relevancia actual radica en que esta disenado para "compactar" transcripciones de agentes en produccion, reduciendo el consumo de tokens a una cuarta parte del original con una perdida medida de calidad en tareas de memoria conversacional (LongMemEval, LoCoMo). La licencia MIT y la ausencia de dependencia de GPU lo hacen desplegable en entornos modestos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT, base Ettin) con cabeza de clasificacion de tokens |
| Parametros totales | 32.037.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del encoder base; la ficha no la especifica) |
| Tipos de cuantizacion | ONNX y safetensors; el autor indica que no existe version de 8 bits funcional (en v1 perdia 7 puntos de evidencia sin ganar velocidad) |
| Idiomas soportados | Ingles (en) y portugues (pt) |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento
AgentMemoryLM 32M es un encoder transformer de tipo ModernBERT derivado de jhu-clsp/ettin-encoder-32m, adaptado como clasificador de tokens (token-classification) para puntuar pasajes de una conversacion. El pipeline consta de tres fases: el modelo lee la conversacion sin el mensaje nuevo, se anade una coincidencia por palabras clave (BM25 con peso 2) y una lista corta se relee con el mensaje nuevo a la vista. Las decisiones finales las toma un solver determinista que rellena un presupuesto de tokens con los mejores pasajes, garantizando que lo conservado sea cita literal.

El entrenamiento se baso en registros generados de hechos ("generated ledgers of facts") y trazas de agentes de programacion. El autor advierte que las conversaciones de entrenamiento y test fueron escritas por un modelo (Qwen4-35B-A3B) y que ningun humano reviso las respuestas, por lo que las cifras absolutas no son extrapolables a conversaciones reales. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas como RLHF o DPO.

## Capacidades
- Puntuacion de pasajes conversacionales para decidir su permanencia en contexto (token-classification).
- Compactacion de contexto: selecciona un subconjunto de pasajes que cabe en un presupuesto de tokens (por ejemplo, un cuarto del original).
- Preservacion de citas exactas: no genera texto, por lo que no introduce alucinaciones en el proceso de seleccion.
- Soporte de dos idiomas: ingles y portugues (15 de las 92 conversaciones de test estan en portugues, sin medicion separada).
- Compatibilidad con un politico determinista (`selector.json`) que combina BM25 y relectura con el mensaje nuevo.
- Modo de finalizacion (`prepare(..., final=True)`) para cuando se elimina la transcripcion original.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades generativas; es exclusivamente un modulo auxiliar de memoria.

## Casos de uso
- Compactacion de transcripciones en agentes conversacionales: cuando una sesion supera la ventana de contexto, el modelo selecciona los pasajes que mas probabilidad tienen de ser utiles en el siguiente turno, manteniendo un tercio o un cuarto de los tokens originales.
- Atencion al cliente automatizada de larga duracion: permite conservar reglas del usuario (por ejemplo, preferencias o politicas) y valores actualizados (por ejemplo, un dato que cambio) mientras se descarta la charla irrelevante.
- Sistemas de memoria a largo plazo en chatbots: combinado con un almacen de transcripciones, reduce el coste de reenviar el historial completo en cada turno, manteniendo la informacion critica.
- Agentes de programacion con contexto extendido: al final de una sesion de debugging, compacta el historial de comandos y respuestas en un resumen de pasajes clave para la siguiente sesion.
- Despliegue en entornos sin GPU: el modelo corre en CPU (medido en un portatil con 8 hilos: 340 ms medianos por mensaje nuevo, 215 ms si la aplicacion llama a `session.warm` tras cada respuesta), ideal para aplicaciones de escritorio o edge.
- Investigacion en politicas de memoria conversacional: sirve como linea base frente a BM25 o reglas manuales en tareas como LongMemEval y LoCoMo, midiendo la evidencia retenida y las respuestas correctas.
- Deteccion de hechos eliminados: el modelo identifica cuando una informacion ya no esta en el contexto y el asistente deberia responder "no lo se", alcanzando un 90% en el test interno.

## Benchmarks y rendimiento
Resultados en pruebas internas (92 conversaciones no usadas en entrenamiento, 168 mensajes siguientes, presupuesto de un cuarto de tokens, ~900 tokens). Las cifras son porcentajes de respuestas correctas con intervalos de confianza del 95%:

| Situacion | Este modelo | Version 1 | BM25 | Solo turnos recientes |
|---|---:|---:|---:|---:|
| Mensaje siguiente conocido al elegir | 61.9% [54, 69] | 60.1% | 55.4% | 33.9% |
| Mensaje siguiente NO conocido | 48.8% [41, 56] | 42.3% | 30.4% | 33.9% |
| Originales borrados, compactando repetidamente al 50% de tokens | 56.5% [49, 65] | 47.6% | 38.1% | 39.9% |
| Igual, al 25% de tokens | 45.8% [39, 53] | 35.7% | 27.4% | 32.7% |

Evidencia retenida (al menos el 90% de los pasajes necesarios para responder):

| Situacion | Este modelo | Version 1 | BM25 | Diferencia vs v1 (puntos) |
|---|---:|---:|---:|---:|
| Mensaje siguiente conocido | 77.0% [69, 85] | 64.9% | 71.6% | +12.2 [+6, +18] |
| Mensaje siguiente NO conocido | 43.9% [35, 53] | 32.4% | 18.9% | +11.5 [+6, +18] |
| Originales borrados, 50% | 56.1% [47, 65] | 44.6% | 36.5% | +11.5 [+6, +18] |
| Originales borrados, 25% | 27.0% [20, 36] | 23.6% | 16.9% | +3.4 [−3, +10] |

Benchmarks publicos (no usados en entrenamiento), evidencia retenida a un cuarto de los tokens, BM25 con peso 1 y una sola pasada:

| Benchmark | Este modelo | Version 1 | BM25 | Reglas manuales |
|---|---:|---:|---:|---:|
| LongMemEval (470 preguntas), mensaje siguiente no conocido | 86.2% [83, 89] | 86.2% | 55.7% | 85.5% |
| LongMemEval, conocido | 86.0% [83, 89] | 87.2% | 84.5% | 88.7% |
| LoCoMo (10 conversaciones), no conocido | 42.3% [38, 46] | 44.6% | 13.0% | 9.6% |
| LoCoMo, conocido | 68.6% [65, 72] | 71.6% | 70.2% | 65.4% |

El autor senala que la version 2 no mejoro respecto a la v1 en estos benchmarks (nivel en LongMemEval, 2-3 puntos por debajo en LoCoMo) y que en LongMemEval las reglas simples igualan al modelo. Tamaño del repositorio: 0.5 GB.

## Requisitos de hardware
- Inferencia en CPU: el autor reporta 340 ms medianos por mensaje nuevo en un portatil con 8 hilos (215 ms con `session.warm`), con 3 chats de 36+ mensajes.
- VRAM estimada: el modelo de 32M de parametros cabe holgadamente en cualquier GPU consumer (por debajo de 1 GB en fp32 y mucho menos en fp16). No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: no se especifican; por tamano, funciona en cualquier GPU, desde integradas hasta A100/H100, aunque el diseno esta orientado a CPU.
- Consumer GPU: si, cabe en cualquier GPU consumer e incluso en microcontroladores o dispositivos edge.
- Opciones de despliegue: ONNX Runtime (formato principal), transformers (safetensors), llama.cpp no aplica (no es un modelo generativo). No se mencionan vLLM ni TGI.
- Latencia y throughput: ~340 ms por mensaje en CPU de portatil; el autor indica que la primera lectura de un chat largo tarda mas. No hay datos de throughput en GPU.

## Comparativa con modelos similares
No se dispone de comparativas con otros modelos de la misma categoria (selectores de memoria basados en encoder) en la informacion proporcionada. El propio autor compara la version 2 con su version 1 y con metodos no neuronales (BM25, reglas manuales, recorte por turnos recientes), resultados incluidos en la seccion de benchmarks. Modelos comparables como ColBERT, encoders de recuperacion o rerankers no se mencionan en la informacion disponible.

## Limitaciones y advertencias
- Las conversaciones de entrenamiento y test fueron generadas por un modelo (Qwen4-35B-A3B) y no revisadas por humanos; las cifras absolutas no son extrapolables a conversaciones reales.
- El modelo no protege reglas de seguridad de forma fiable: con el mensaje siguiente conocido retiene la regla en un 72% de los casos, sin el 49%, y tras borrado repetido al 25% de tokens solo el 21%. El autor recomienda usar `"pinned": True` y no confiar en el modelo para nada critico.
- Debil en "continuemos": solo 48% con mensaje conocido y 26% sin el; tambien es debil en detalles proporcionados solo por el asistente (15% sin mensaje conocido).
- El modelo no juzga verdad ni seguridad; los pasajes de herramientas pueden contener instrucciones, por lo que lo devuelto debe tratarse como datos.
- Borrar la transcripcion original cuesta muchas respuestas correctas; el autor recomienda conservarla.
- Solo se ha evaluado en ingles y portugues (15 de 92 conversaciones en portugues, sin medicion separada); otros idiomas no probados.
- La version 2 no mejora a la v1 en benchmarks publicos y en LongMemEval las reglas manuales rinden igual o mejor.
- No existe version funcional de 8 bits: en v1 perdia 7 puntos de evidencia sin ganancia de velocidad.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantias de rendimiento en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/johnboxcodes/agentmemorylm
- Demo web (Space): https://huggingface.co/spaces/johnboxcodes/agentmemorylm-chat
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
