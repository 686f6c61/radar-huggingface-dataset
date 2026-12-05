# medalion-tech/pl-drug-leaflet-router

## Resumen

pl-drug-leaflet-router es un clasificador de texto multietiqueta en polaco, desarrollado por medalion-tech, que actúa como enrutador de primer nivel en sistemas de preguntas y respuestas sobre prospectos de medicamentos (ulotki). Dado un mensaje de un paciente, el modelo decide si la consulta debe resolverse consultando una sección concreta del prospecto oficial (U1–U6, subdivididas en 16 temas), si debe redirigirse fuera del prospecto (logística, precio, receta o solicitud de diagnóstico), si debe abstenerse y entregar el prospecto completo, o si constituye una urgencia médica que exige escalado inmediato. Está construido sobre OPI-PIB/pl-ModernBERT-base, un transformer encoder de 149 millones de parámetros, y se distribuye con una capa determinista de reglas que refina los casos de sobredosis y exposición infantil.

El modelo resuelve un problema muy concreto en arquitecturas RAG farmacéuticas: reducir el espacio de búsqueda antes del reranker y evitar que un chatbot responda con texto de prospecto a preguntas que no le corresponden o, peor aún, a descripciones de síntomas potencialmente letales. En la evaluación del autor sobre 1927 preguntas fuera del conjunto de entrenamiento, alcanza un macro-F1 de 0,984 en las 16 categorías de prospecto, identifica la sección U1–U6 correcta en el 99,8 % de los casos y detecta las 183 alertas de emergencia con un 0,52 % de falsos positivos.

Su relevancia práctica reside en el coste: la variante ONNX cuantizada W8A32 ocupa 266 MB y responde en unos 11 ms por consulta en CPU con 4 hilos, lo que permite desplegarlo como filtro previo barato delante de un LLM generativo. La licencia Apache 2.0 y el soporte de transformers y ONNX facilitan su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), clasificación multietiqueta |
| Parametros totales | 149.343.763 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | ONNX W8A32 (266 MB); pesos safetensors en precision original |
| Idiomas soportados | Polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El núcleo es un fine-tuning de OPI-PIB/pl-ModernBERT-base, un encoder ModernBERT adaptado al polaco de 149 millones de parámetros, configurado como clasificador multietiqueta sobre 19 etiquetas: 16 categorías temáticas de prospecto (U1 a U6), dos categorías fuera de alcance (OOS_LOGISTYKA_CENA_RECEPTA y OOS_DIAGNOZA_DOBOR_LEKU) y una etiqueta de alarma urgente (ALARM_PILNY_RED_FLAG). Sobre la salida del modelo se aplica una capa determinista implementada en router.py y taxonomy.py que evalúa relaciones de sobredosis y exposición infantil a nivel de frase y cláusula, distinguiendo ingestiones reales de preguntas teóricas o negaciones, y que mapea las etiquetas activas a una de las cuatro acciones del enrutador.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor sí documenta la evaluación sobre 1927 preguntas de test fuera del conjunto de entrenamiento y una comparación contra una línea base TF-IDF con regresión logística (macro-F1 0,910 frente a 0,984), lo que sugiere un corpus de entrenamiento específico de preguntas de pacientes sobre medicamentos. La innovación destacable no es arquitectónica sino de diseño de sistema: la separación entre clasificador neuronal y reglas deterministas permite controlar con precisión los falsos positivos en la ruta de emergencia, el punto más crítico del pipeline.

## Capacidades

- Clasificación multietiqueta de preguntas de pacientes sobre medicamentos en 16 temas de prospecto agrupados en las secciones U1–U6.
- Enrutamiento a sección concreta del prospecto (LEAFLET_LOOKUP) con devolución de la lista de secciones aplicables en el campo u_sections.
- Detección de emergencias médicas (EMERGENCY_ESCALATE): disnea, edema facial o de garganta, dolor torácico, síntomas de ictus, sobredosis e ingesta o lamido de medicamento por parte de un niño.
- Diferenciación entre ingestiones reales y preguntas teóricas o negaciones ("no se tragó la pastilla"), y exclusión de dosis pediátricas rutinarias prescritas y de descripciones de recogida en farmacia o existencias sobrantes.
- Redirección fuera de alcance (OOS_REDIRECT) para consultas de precio, disponibilidad, receta o solicitud de diagnóstico o selección de fármaco.
- Abstención controlada (ABSTAIN_FULL_LEAFLET) cuando ninguna etiqueta supera el umbral de calibración y la puntuación máxima queda por debajo de 0,60, pensada para consultas de una o dos palabras sin intención clara.
- Ejecución en CPU mediante ONNX Runtime con latencia aproximada de 11 ms por consulta con 4 hilos.
- No soporta tool calling, function calling, razonamiento multi-paso, visión ni audio: es un clasificador, no un modelo generativo.

## Casos de uso

- Filtro previo en chatbots farmacéuticos: el router recibe cada mensaje del paciente y decide si se consulta el prospecto, se redirige o se escala; en la prueba del autor reduce de 6 a 1,44 de media el número de fragmentos enviados al reranker sobre 2100 consultas.
- Pasarela de seguridad en asistentes de salud: cualquier mensaje que active EMERGENCY_ESCALATE interrumpe el flujo RAG y muestra un aviso de urgencia con el 112, evitando que el sistema responda con texto de prospecto a un cuadro potencialmente grave.
- Atención al cliente en farmacia online: las consultas sobre precio, disponibilidad o necesidad de receta se enrutan a OOS_LOGISTIKA_CENA_RECEPTA y se derivan al módulo transaccional o al farmacéutico, sin gastar tokens de un LLM.
- Triaje de consultas en aplicaciones de pacientes: las peticiones de diagnóstico o de elección de medicamento se clasifican como OOS_DIAGNOZA_DOBOR_LEKU y se responden con un mensaje de derivación a profesional sanitario.
- Reducción de coste en pipelines RAG con LLM: al acotar la búsqueda a las secciones U1–U6 pertinentes, disminuye el contexto inyectado en el modelo generativo y, con ello, la latencia y el coste por consulta.
- Enrutamiento en sistemas de atención telefónica o chat con presupuesto de CPU: los 11 ms por consulta en CPU con 266 MB de modelo permiten procesar picos de tráfico en servidores sin GPU.
- Control de consultas ambiguas: ante mensajes como "informaciones sobre este medicamento", el modelo devuelve ABSTAIN_FULL_LEAFLET y el sistema entrega el prospecto completo en lugar de adivinar la intención.
- Moderación de contenido en foros de salud: clasificación previa de mensajes para marcar los que describen sobredosis o síntomas de alarma y requieren revisión humana prioritaria.

## Benchmarks y rendimiento

| Metrica | pl-drug-leaflet-router | TF-IDF + regresion logistica |
|---|---|---|
| Macro-F1 en 16 categorias de prospecto (1927 preguntas de test) | 0,984 | 0,910 |
| Acierto de seccion U1–U6 correcta | 99,8 % | No disponible |
| Deteccion de alertas de emergencia (183 casos) | 100 % | No disponible |
| Falsos positivos en alertas de emergencia | 0,52 % | No disponible |
| Latencia por consulta (ONNX W8A32, CPU, 4 hilos) | ~11 ms | No disponible |
| Tamano del modelo cuantizado | 266 MB | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores son evaluaciones propias del autor sobre su conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; la variante ONNX W8A32 (266 MB) está pensada para CPU.
- Pesos completos en safetensors: el repositorio ocupa 0,9 GB, por lo que la inferencia en precisión original cabe en cualquier GPU consumer con al menos 2 GB de memoria libre.
- GPU recomendadas: no son necesarias; en caso de usar GPU, cualquier RTX 3060 o superior es sobrada para un encoder de 149 millones de parámetros.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; el despliegue de referencia es CPU con ONNX Runtime y 4 hilos (intra_op_num_threads=4).
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime (backend documentado por el autor), y text-embeddings-inference según los tags del repositorio; también es compatible con endpoints de Hugging Face.
- Latencia y throughput estimados: aproximadamente 11 ms por consulta en CPU con 4 hilos en la variante ONNX W8A32, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pl-drug-leaflet-router | 149 M | No disponible | Enrutamiento de preguntas sobre prospectos en polaco | Apache 2.0 | Hugging Face |
| OPI-PIB/pl-ModernBERT-base | 149 M | No disponible | Encoder base en polaco, sin fine-tuning para esta tarea | No disponible en la informacion proporcionada | Hugging Face |
| TF-IDF + regresion logistica (linea base del autor) | No aplica | No aplica | Clasificacion de las mismas categorias | No aplica | Implementacion propia |
| pl-drug-linker y pl-drug-reranker (mismo autor) | No disponible | No disponible | Extraccion de nombre de farmaco y reranking de parrafos | No disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos publicados de otros enrutadores de prospectos en polaco con los que comparar parámetros, contexto y rendimiento; la comparación significativa disponible es la línea base TF-IDF del propio autor, superada en macro-F1 (0,984 frente a 0,910).

## Limitaciones y advertencias

- Solo soporta polaco; no está entrenado ni evaluado para otros idiomas.
- No es un modelo generativo: no responde preguntas, solo clasifica y enruta; requiere un sistema downstream para producir la respuesta final.
- No extrae el nombre del medicamento de la consulta (esa función corresponde a pl-drug-linker) ni evalúa la calidad de los párrafos recuperados (pl-drug-reranker).
- No emite diagnósticos, no calcula dosis tóxicas y no sustituye la consulta médica ni el número de emergencias 112; no es un producto sanitario.
- La etiqueta temática U3_PRZEDAWKOWANIE indica la sección del prospecto y también aparece en preguntas informativas; la decisión de mostrar un aviso de emergencia debe basarse exclusivamente en route_action == "EMERGENCY_ESCALATE".
- El umbral de abstención está fijado en 0,60 sobre la puntuación máxima; consultas ambiguas por debajo de ese valor devuelven el prospecto completo, lo que puede degradar la experiencia si el tráfico contiene muchas formulaciones cortas.
- Los resultados de benchmarks proceden de la evaluación del propio autor sobre su conjunto de test; no hay validación independiente publicada.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en consultas con jerga, errores ortográficos o mezcla de temas; el autor no documenta análisis de sesgos.
- Aunque la licencia es Apache 2.0, el uso en contextos clínicos exige validación regulatoria propia y revisión por profesionales sanitarios.
- El modelo se publicó en diciembre de 2026 y cuenta con 0 descargas y 0 likes en Hugging Face, por lo que no existe evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medalion-tech/pl-drug-leaflet-router
- Modelo base: https://huggingface.co/OPI-PIB/pl-ModernBERT-base
- Repositorio del autor en Hugging Face: https://huggingface.co/medalion-tech
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales sobre este modelo.
