# BH-Language-AI/bh-decision-2-9b-merged-GGUF

## Resumen

bh-decision-2-9b-merged-GGUF es la versión cuantizada en formato GGUF del modelo BH-Language-AI/bh-decision-2-9b-merged, desarrollado por BH-Language-AI. Se trata de un modelo de aproximadamente 8.950 millones de parámetros (8,95 B) especializado en la toma de decisiones estructuradas: recibe una consulta con opciones y devuelve un objeto JSON con la decisión, un ranking de opciones, puntuaciones, factores de riesgo y un nivel de confianza. Está orientado a bosnio (bs) e inglés (en) y se distribuye bajo licencia Apache 2.0.

El modelo base fue convertido a GGUF mediante convert_hf_to_gguf.py, generando 379 tensores en f16 (17,9 GB), y posteriormente cuantizado a Q8_0 (8,9 GB) y Q4_K_M (5,3 GB). El repositorio ocupa 15,2 GB. La model card es explícita sobre una limitación crítica: la puntuación de 18/19 que figura en la model card del modelo base corresponde al protocolo *readout* (un único forward pass con puntuación de opciones), mientras que la ruta generativa del GGUF solo alcanzó 4/19 en modo estricto en las mediciones del propio autor.

Por tanto, este GGUF es útil como generador de JSON estructurado, no como sustituto del scorer de readout. Para decisiones con valor numérico fiable, el autor recomienda usar el modelo merged en bf16 junto con el scorer de readout del repositorio base. El modelo no ejecuta acciones: la ejecución corresponde al AgentMujo Policy Engine.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parámetros totales | 8.953.803.264 (8,95 B) |
| Parámetros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (8,9 GB), Q4_K_M (5,3 GB); conversión f16 intermedia (17,9 GB) |
| Idiomas soportados | bosnio (bs), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |
| Tensores | 379 |
| Tamaño del repositorio | 15,2 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de ser un transformer de 8,95 B de parámetros. La model card del GGUF únicamente documenta el proceso de conversión y cuantización: conversión de los pesos a f16 (17,9 GB, 379 tensores), cuantización Q8_0 en 27 segundos y Q4_K_M en 125 segundos. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

La innovación funcional documentada es el formato de salida: el modelo devuelve un JSON con campos `decision`, `options_ranked`, `scores`, `risk` (con `level` y `factors`) y `confidence`. El autor distingue dos rutas de inferencia: el *readout* del modelo base (un solo forward pass que puntúa opciones, con 18/19 en sus pruebas) y la ruta generativa del GGUF (4/19 en modo estricto). Esta diferencia es la advertencia técnica central de la ficha.

## Capacidades

- Generación de JSON estructurado para decisiones entre opciones discretas.
- Ranking de opciones con puntuaciones numéricas por alternativa.
- Evaluación de riesgo con nivel (`risk.level`) y factores identificados (`risk.factors`).
- Salida de confianza calibrada en el campo `confidence`.
- Comprensión y generación en bosnio e inglés.
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp, llama-server y Ollama.
- Uso conversacional básico (tag `conversational`).
- No dispone de tool calling documentado, ni visión, ni audio, ni modo de razonamiento extendido.
- No ejecuta acciones: solo devuelve la decisión en JSON.

## Casos de uso

- Selección de transporte logístico: el modelo recibe opciones como camión de 3,5 t, furgoneta de 1,2 t o servicio de reparto y devuelve un JSON con la opción elegida, el ranking y el riesgo asociado. Es el caso documentado en la model card y el más probado.
- Enrutamiento de tickets de soporte: dado un conjunto de colas o equipos posibles, el modelo devuelve a qué cola asignar el caso junto con una puntuación de confianza, lo que permite umbralizar y derivar a revisión humana los casos con `confidence` baja.
- Triage de incidencias en pipelines: clasificar una alerta entre varias categorías predefinidas y adjuntar un nivel de riesgo, integrándolo como paso previo a un motor de políticas como AgentMujo Policy Engine.
- Priorización de tareas en asistentes internos: ordenar una lista de tareas o solicitudes y devolver el ranking con puntuaciones, útil para colas de trabajo con criterios explícitos.
- Generación de payloads JSON en entornos con restricciones de memoria: con Q4_K_M (5,3 GB) puede ejecutarse en portátiles de 8 GB de RAM mediante llama.cpp u Ollama, sirviendo como helper de formato en herramientas locales.
- Evaluación de alternativas en formularios o asistentes de decisión: el modelo produce una estructura JSON parseable que alimenta interfaces de usuario sin necesidad de postprocesado de texto libre.
- Prototipado de sistemas de decisión en bosnio: pocos modelos cubren este idioma, por lo que resulta útil para demos y pruebas de concepto en ese mercado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí reporta una comparación interna entre rutas de inferencia:

| Ruta de inferencia | Resultado | Protocolo |
|---|---|---|
| Modelo base (bf16 merged) + readout scorer | 18/19 | Readout (un forward pass, puntuación de opciones) |
| GGUF (ruta generativa) | 4/19 | Generación estricta |

Esta tabla no es un benchmark de conocimiento general, sino una medición interna del autor sobre una tarea de decisión concreta. No se dispone de datos de latencia ni throughput más allá de los tiempos de cuantización (27 s para Q8_0, 125 s para Q4_K_M).

## Requisitos de hardware

- VRAM/RAM para Q4_K_M: aproximadamente 5,3 GB de pesos; viable en equipos con 8 GB de RAM (caso documentado por el autor para portátiles).
- VRAM/RAM para Q8_0: aproximadamente 8,9 GB; requiere al menos 10-12 GB de memoria total para margen de contexto y overhead.
- Modelo f16 intermedio: 17,9 GB, solo necesario para reconversión o cuantización, no para inferencia habitual.
- GPU consumer: Q4_K_M cabe en GPUs de 8 GB (RTX 3060 Ti, RTX 4060) y Q8_0 en GPUs de 12 GB o más (RTX 3060 12 GB, RTX 4070). No se documentan pruebas específicas en A100 o H100.
- Despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles. Los únicos tiempos reportados son de cuantización, no de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La categoría (modelo pequeño especializado en salida JSON de decisiones para bosnio e inglés) es poco común y no se han identificado alternativas con datos verificables en la información disponible.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| bh-decision-2-9b-merged-GGUF | 8,95 B | no disponible | bs, en | Apache 2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Diferencia crítica entre rutas: el GGUF generativo obtuvo 4/19 en modo estricto frente a 18/19 del readout del modelo base. No debe usarse como sustituto del scorer de readout para decisiones con valor numérico.
- El modelo solo devuelve JSON; no ejecuta ninguna acción. La ejecución debe implementarse externamente (por ejemplo, mediante AgentMujo Policy Engine).
- Cobertura lingüística limitada a bosnio e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento con entradas largas.
- Riesgo de alucinación en los campos `scores` y `confidence`: son valores generados, no calibrados estadísticamente en la ruta generativa.
- Sin datos de sesgos conocidos ni de evaluaciones de seguridad publicadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación mínimo, sin evidencia de uso en producción por terceros.
- Licencia Apache 2.0 permite uso comercial, pero la falta de benchmarks y de validación independiente desaconseja su uso en producción sin evaluación propia.
- El formato de salida JSON puede requerir validación y reparación en cliente si el modelo genera campos incompletos.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/BH-Language-AI/bh-decision-2-9b-merged-GGUF
- Modelo base: https://huggingface.co/BH-Language-AI/bh-decision-2-9b-merged
- Repositorio de llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información disponible.
