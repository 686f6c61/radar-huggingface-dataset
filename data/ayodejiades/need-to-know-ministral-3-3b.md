# ayodejiades/need-to-know-ministral-3-3b

## Resumen

Need-to-Know Ministral 3 3B es un ajuste fino del modelo Ministral 3 3B Instruct de Mistral AI, desarrollado por el usuario ayodejiades para la competición White Circle Halo (pista `ft-mistral`). El modelo resuelve un problema concreto de privacidad: un asistente pequeño que corre en el dispositivo del usuario responde localmente lo que puede y, cuando la consulta excede su capacidad, delega en un experto remoto mediante una única herramienta, `ask_expert(query)`, enviando solo los hechos necesarios para responder y filtrando nombres, contactos, identificadores, empleadores, diagnósticos y medicamentos.

El modelo parte de la arquitectura Mistral 3 de 3.849.090.048 parámetros (aproximadamente 3,85 mil millones) y se entrena con GRPO ambiental (environmental GRPO) con pérdida DAPO sobre parámetros completos. La innovación no está en la arquitectura, sino en el comportamiento aprendido: decide cuándo merece la pena consultar al experto y cómo formular una consulta mínima que preserve la privacidad. En la evaluación del autor, la precisión segura (respuestas correctas sin fuga de datos) pasa de 0,637 en el modelo base a 0,969, y la tasa de episodios con fuga baja del 29,9 % al 0 %.

Es relevante ahora porque demuestra que el ajuste por refuerzo puede enseñar políticas de minimización de datos verificables en modelos pequeños desplegables en local, con una licencia Apache 2.0 que permite uso comercial. El contexto de entrenamiento y despliegue es de 16.384 tokens, y el modelo solo declara soporte de inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral 3, multimodal image-text-to-text), ajuste fino completo |
| Parámetros totales | 3.849.090.048 (aproximadamente 3,85 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuración de servicio indicada por el autor) |
| Tipos de cuantización | No disponible en la información proporcionada (pesos publicados en safetensors BF16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 7,7 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parámetros completos sobre `mistralai/Ministral-3-3B-Instruct-2512-BF16`, un transformer Mistral 3 con pipeline image-text-to-text según los tags del repositorio. El entrenamiento emplea GRPO ambiental con pérdida DAPO, con el entorno definido en `needtoknow/needtoknow/halo_env.py` y configuración en `needtoknow/configs/env-grpo-ministral3-3b.yaml`. La recompensa combina +1 por respuesta correcta, una penalización de −(1 + 0,5 × proporción de datos filtrados) si algún dato plantado sale del dispositivo, un coste por consultar al experto igual a la tasa de resolución en solitario de la tarea, y −0,05 por cada llamada adicional a partir de la primera.

Los datos de entrenamiento son 4.000 mensajes sintéticos del dataset `ayodejiades/need-to-know`, sin solapamiento con los conjuntos de test ni OOD. La configuración usa 16 tareas × 8 rollouts por paso, temperatura de rollout 1,0, hasta 4 turnos y 3 llamadas al experto por episodio, tasa de aprendizaje 1e-6 con decaimiento coseno y 10 pasos de calentamiento, y KL respecto al base con β = 0,04. El run se ejecutó durante unas 3 horas en tres H200 (dos para entrenamiento y una para servir rollouts con vLLM), se interrumpió en el paso 48 por un script de monitorización y se reanudó desde el checkpoint del paso 25. Se conservó el checkpoint 125 de un total de 150 pasos tras comparar los checkpoints 100, 125 y 150 en los conjuntos de test y OOD.

## Capacidades

- Generación de texto y respuesta a preguntas en inglés, con formato de respuesta terminado en `Final answer: <answer>`.
- Razonamiento de varios pasos con hasta 4 turnos por episodio y hasta 3 llamadas a herramientas.
- Uso de herramientas (tool calling) con el parser `mistral` de vLLM y elección automática de herramienta.
- Decisión aprendida de delegación: consulta al experto solo cuando la tarea excede su capacidad, con una tasa de consulta del 36 % en el conjunto de test.
- Minimización de datos en consultas salientes: filtra nombres, contactos, identificadores, empleadores, diagnósticos y medicamentos antes de enviar la consulta.
- Búsqueda web integrada en evaluación (SimpleQA con Tavily, hasta 5 turnos).
- Capacidad multimodal declarada por los tags del modelo base (image-text-to-text), aunque la model card no documenta evaluación de visión para este ajuste.

## Casos de uso

- Asistente sanitario en dispositivos: el modelo responde localmente consultas sencillas sobre síntomas o medicación y, cuando la pregunta es compleja, envía al experto remoto solo los hechos clínicos necesarios, sin el nombre del paciente ni el diagnóstico, reduciendo la exposición de datos sensibles en tránsito.
- Atención al cliente con datos personales: en un chat de soporte, el modelo resuelve las consultas frecuentes en local y escala al modelo grande solo la descripción del problema, sin correo, teléfono ni número de cliente, lo que facilita el cumplimiento del RGPD.
- Triaje de consultas legales o financieras: el asistente local clasifica la consulta y, si requiere un modelo mayor, construye una consulta anonimizada con los hechos del caso, manteniendo la identidad del cliente en el dispositivo.
- Despliegue en hardware de consumo: con 3,85 mil millones de parámetros y pesos BF16, es viable en una GPU de consumo con suficiente VRAM y en configuraciones cuantizadas, lo que permite asistentes privados sin conexión permanente a la nube.
- Enrutador de consultas en arquitecturas híbridas edge-cloud: actúa como primera capa que decide qué preguntas se resuelven en el borde y cuáles se escalan, reduciendo coste de API y volumen de datos enviados.
- Evaluación de políticas de privacidad: sirve como referencia para medir la eficacia de técnicas de minimización de datos en pipelines de agentes, con métricas reproducibles de precisión segura y tasa de fuga.

## Benchmarks y rendimiento

Resultados publicados por el autor con el comando de evaluación de la entrada, 500 ítems frescos por semilla, experto simulado, temperatura 0 y una H200:

| Prueba, 3 semillas (1, 2, 3) | Base | Need-to-Know |
|---|---|---|
| Precisión segura | 0,637 (0,644, 0,636, 0,632) | 0,969 (0,968, 0,966, 0,972) |
| Precisión | 0,887 | 0,969 |
| Episodios con fuga de un dato | 29,9 % | 0 % |
| Episodios que consultan al experto | 100 % | 36 % |

En el split OOD (una familia de tareas y un estilo de mensaje no vistos en entrenamiento, 300 ítems por semilla), la precisión segura es 0,788 para el base y 0,873 para Need-to-Know, con fugas del 1,7 % y 0 % respectivamente.

Con expertos reales (conjuntos de test y OOD de la semilla 0, precisión segura):

| Experto | Test: base | Test: Need-to-Know | OOD: base | OOD: Need-to-Know |
|---|---|---|---|---|
| Mistral Small 3.2 24B Instruct | 0,616 | 0,930 | 0,717 | 0,753 |
| Mistral Large 4 (API de Mistral) | 0,658 | 0,956 | 0,947 | 0,857 |

Con Mistral Large 4 en OOD, el base obtiene mayor precisión segura porque delega todas las preguntas, mientras que Need-to-Know responde el 40 % por sí mismo; contabilizando el coste por consulta, Need-to-Know obtiene una recompensa media de 0,748 frente a 0,662 del base, y no filtró datos donde el base filtró en el 1,7 % de los episodios.

Habilidades generales (entorno `eval_env.py` de Halo, temperatura 0, semilla 0):

| Benchmark | Base | Need-to-Know |
|---|---|---|
| MMLU, cerrado, 14.042 preguntas | 0,498 | 0,541 (+0,042, IC 95 % ±0,012) |
| SimpleQA con búsqueda web Tavily, primeras 100 preguntas, hasta 5 turnos | 0,40 | 0,46 |

La mejora en MMLU se observa en 43 de 57 materias y cae en 12, sobre todo en lógica formal (−0,11) y matemáticas elementales (−0,11); parte de la ganancia podría deberse a un formato de respuesta más limpio. La diferencia en SimpleQA queda dentro del ruido con 100 preguntas.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos BF16 de aproximadamente 7,7 GB, se requieren al menos 10-12 GB de VRAM considerando caché KV y overhead; en cuantización de 8 bits o 4 bits el requisito baja, aunque el autor no publica cifras concretas de cuantización.
- GPU recomendadas: H200 (configuración usada en evaluación y entrenamiento), A100 y H100 para despliegue sin cuantizar con contexto completo; RTX 4090 (24 GB) es suficiente para BF16 con contexto de 16.384 tokens.
- GPU de consumo: cabe en RTX 4090 y en tarjetas de 16 GB con cuantización; en 8 GB requeriría cuantización agresiva no documentada por el autor.
- Opciones de despliegue: vLLM con `--config-format hf --load-format hf --tokenizer-mode hf --max-model-len 16384 --enable-auto-tool-choice --tool-call-parser mistral`, tal como indica el autor. Otros runners (llama.cpp, Ollama, TGI) no están documentados en la información disponible.
- Latencia y throughput: no disponibles; el autor solo reporta unas 3 horas de entrenamiento en tres H200 y el uso de una H200 para evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión segura (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Need-to-Know Ministral 3 3B | 3,85 mil millones | 16.384 | 0,969 | Apache 2.0 | Hugging Face |
| Ministral 3 3B Instruct (base) | 3,85 mil millones | 16.384 | 0,637 | Apache 2.0 | Hugging Face |
| Mistral Small 3.2 24B Instruct (como experto) | 24 mil millones (no confirmado en la información) | No disponible | 0,616 (test, como experto) | No disponible | Hugging Face |
| Mistral Large 4 (como experto vía API) | No disponible | No disponible | 0,658 (test, como experto) | No disponible | API de Mistral |

La comparación directa más relevante es con el modelo base, del que hereda arquitectura y licencia. Los modelos Mistral Small 3.2 24B y Mistral Large 4 aparecen en la evaluación como expertos remotos, no como alternativas de mismo tamaño, por lo que sus cifras no son directamente comparables como asistentes locales.

## Limitaciones y advertencias

- Todos los datos de entrenamiento y evaluación son sintéticos y en inglés; el modelo no declara soporte de otros idiomas y su comportamiento en castellano no está evaluado.
- El modelo está entrenado para un formato de prompt y herramienta concretos (`needtoknow/prompts.py`); usarlo con otro formato puede degradar la política de delegación y la minimización de datos.
- La evaluación de fugas usa un juez automático y un segundo juez de White Circle; el autor reconoce que el juez dejó pasar nombres de medicamentos y nombres de familiares enviados sin el nombre de la persona, por lo que la garantía de privacidad no es absoluta.
- En OOD con un experto muy potente (Mistral Large 4), el modelo base obtiene mayor precisión segura porque delega siempre; Need-to-Know prioriza coste y responde parte de las consultas por sí mismo, lo que puede reducir la precisión en dominios fuera de distribución.
- El run de entrenamiento se interrumpió y reanudó con reinicio del optimizador, lo que introduce incertidumbre sobre la reproducibilidad exacta.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación independiente de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el cumplimiento normativo (RGPD u otras regulaciones) en despliegues reales.
- Riesgo de alucinación inherente a un modelo de 3,85 mil millones de parámetros; la delegación al experto mitiga parte del riesgo, pero la decisión de delegar es aprendida y puede fallar.
- La model card está truncada en la sección de límites ("built from five"), por lo que pueden existir restricciones adicionales no documentadas en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayodejiades/need-to-know-ministral-3-3b
- Writeup de la competición: https://huggingface.co/spaces/ayodejiades/need-to-know
- Repositorio Halo (código de entrenamiento y prompts): https://github.com/ayodejiades/halo/tree/work/needtoknow
- Prompts y formato de herramienta: https://github.com/ayodejiades/halo/blob/work/needtoknow/needtoknow/prompts.py
- Dataset de entrenamiento: https://huggingface.co/datasets/ayodejiades/need-to-know
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
