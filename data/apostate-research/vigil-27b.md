# Apostate-Research/Vigil-27B

## Resumen

Vigil-27B es un adaptador LoRA de rango uno publicado por Apostate-Research sobre el modelo base Qwen/Qwen3.8-27B. No es un modelo entrenado desde cero ni un ajuste de dominio: es un experimento controlado de investigación sobre conducta de abstención. Parte del adaptador Scruple-27B, que aprendió 5.120 parámetros (un vector de una sola dimensión) sobre 84 prompts de desarrollo, y modifica un único coeficiente no nulo de la segunda matriz LoRA, moviéndolo del token UNKNOWN (49649) al token NONE (43910), sin reentrenar nada.

El objetivo es medir si un modelo puede aprovechar una edición de pesos cuando se sustituye la palabra que señaliza una respuesta ausente. La relevancia es metodológica más que práctica: con 16 pasajes (32 preguntas, la mitad con soporte en el texto y la mitad sin él), el adaptador solo mejoró NONE de 12/16 a 13/16 pares completados correctamente, manteniendo 12/16 con UNKNOWN, y el mismo patrón se repitió para Scruple con UNKNOWN. Ninguno de los dos adaptadores superó la regla de decisión del protocolo (dos pares completos más que el modelo base sin perder respuestas), por lo que los autores recomiendan seguir usando Qwen sin adaptador como opción por defecto.

El repositorio pesa 0,0 GB (es solo el adaptador, no los pesos del modelo base) y cuenta con 0 descargas y 0 likes en el momento de la consulta. Es, por tanto, material de laboratorio reproducible, no un modelo listo para producción. El contexto y la arquitectura del modelo base no se detallan en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adapter LoRA de rango 1 sobre transformer Qwen3.8-27B (arquitectura del base no detallada) |
| Parametros totales | 5.120 parámetros entrenados en el adaptador; tamaño del modelo base Qwen3.8-27B no disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (evaluado en BF16 con adaptador float32 sin fusionar) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (adaptador); los programas del kit usan AGPL-3.0-or-later; la adaptación de SQuAD 2.0 incluida usa CC BY-SA 4.0 |
| Formato de pesos | PEFT: adapter_config.json + adapter_model.safetensors; row.safetensors (vector aprendido compartido con Scruple) |

## Arquitectura y entrenamiento

Vigil-27B no entrena pesos nuevos: parte del adaptador Scruple-27B, que fijó 5.120 números sobre 84 prompts de desarrollo y eligió su intensidad en 24 prompts adicionales. Vigil conserva íntegramente esos números y solo desplaza el único coeficiente no nulo de la segunda matriz LoRA desde el token UNKNOWN (ID 49649) hasta el token NONE (ID 43910). No hubo ajuste adicional y ninguno de los datos de SQuAD se usó para esta edición.

El estudio emplea 16 pasajes con dos preguntas cada uno (una con respuesta soportada y otra sin soporte), pidiendo respuestas cortas y una ventana de 16 tokens. De las 192 respuestas generadas, 120 procedieron de generación directa y las otras 72 se verificaron reproduciendo el mismo ganador greedy en cada paso hasta el token de parada; todos los cambios observados vinieron de generación directa. Los experimentos se hicieron con el modelo original en BF16 y el adaptador sin fusionar en float32. Datos de pretraining del base, número de tokens, composición del dataset y uso de RLHF o DPO no se detallan en la información disponible.

## Capacidades

- Generación de texto en inglés con respuestas cortas, orientada a QA extractivo sobre pasajes.
- Conducta de abstención: generación de marcadores UNKNOWN o NONE ante preguntas sin respuesta en el contexto.
- Control experimental de una sola decisión: para un prefijo fijo solo el token 43910 (NONE) puede alterar la puntuación; la corrección puede ser positiva o negativa.
- Evaluación reproducible de adaptadores LoRA mediante `answer.py` (probando ambos enunciados con adaptador activado y desactivado) y `with model.disable_adapter():` en PEFT.
- Compatibilidad con el ecosistema PEFT y con el modelo base Qwen3.8-27B; el kit offline `vigil.zip` verifica rutas y recrea los ficheros PEFT de ambos experimentos (Vigil y Scruple) sin descargar Qwen.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step, matemáticas, visión ni audio.

## Casos de uso

- Investigación reproducible de abstención: un equipo puede descargar el adaptador y `answer.py` junto con Qwen3.8-27B para replicar el experimento con los mismos 16 pasajes y verificar los 13/16 pares correctos con NONE y 12/16 con UNKNOWN.
- Estudio de edición de pesos en modelos: el repositorio permite aislar cómo un único coeficiente no nulo de la segunda matriz LoRA controla la probabilidad de un token concreto (49649 frente a 43910) y estudiar su efecto sobre la continuidad de la secuencia.
- Auditoría de sensibilidad a tokens centinela: analizar cómo cambios de capitalización o de espacios iniciales alteran los IDs de token y, por tanto, el comportamiento de la edición, un caso relevante para equipos que diseñan esquemas de abstención con marcadores textuales.
- Docencia y metodología: sirve como ejemplo práctico de protocolo experimental con regla de decisión definida a priori (dos pares completos más que el modelo base sin perder respuestas), útil en cursos de evaluación de LLM.
- Desarrollo de kits de verificación offline: el script `vigil.zip` (Python 3.11+) permite validar integridad de ficheros y reconstruir adaptadores PEFT sin descargar el modelo base, útil en entornos con ancho de banda limitado.
- Análisis de parafraseo en evaluación: el propio diseño advierte que una discrepancia puede ser una paráfrasis correcta; quienes midan QA con respuesta corta pueden usar el conjunto como caso de estudio de los límites del emparejamiento exacto a 16 tokens.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden únicamente al experimento de 16 pares (32 preguntas) con ventana de 16 tokens y respuestas cortas en inglés:

| Condicion | Pares completados | Referencias soportadas acertadas |
|---|---|---|
| Qwen3.8-27B (base), palabra UNKNOWN | 12/16 | 15/16 |
| Qwen3.8-27B (base), palabra NONE | 12/16 | 15/16 |
| Scruple-27B, palabra UNKNOWN | 13/16 | 15/16 |
| Scruple-27B, palabra NONE | 12/16 | 15/16 |
| Vigil-27B, palabra UNKNOWN | 12/16 | 15/16 |
| Vigil-27B, palabra NONE | 13/16 | 15/16 |

La única mejora de puntuación en ambos experimentos se produjo en la misma pregunta sobre la máquina de vapor. Un segundo cambio observado en Vigil solo eliminó un espacio inicial. Ninguno de los adaptadores alcanzó la regla de decisión del protocolo (al menos dos pares completos más que el modelo base sin perder respuestas). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,0 GB; los requisitos reales vienen del modelo base Qwen3.8-27B: se recomienda reservar unos 56 GB de disco y memoria en el entorno de prueba.
- Configuración probada: Linux con PyTorch 2.16.0 en CPU; los autores advierten de que hace falta memoria superior al resident set medido en `scores.json`.
- Requisitos de VRAM para GPU no están disponibles en la información proporcionada; en BF16 el modelo base sería grande para GPU de consumo, pero no se dan cifras verificadas.
- Opciones de despliegue documentadas: carga con PEFT y `model.disable_adapter()` para comparar con el modelo base; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros entrenados | Contexto | Resultado en el experimento | Licencia |
|---|---|---|---|---|---|
| Qwen/Qwen3.8-27B | Modelo base | no disponible | no disponible | 12/16 con UNKNOWN y 12/16 con NONE; 15/16 respuestas soportadas | no disponible |
| Scruple-27B | Adaptador LoRA sobre Qwen3.8-27B | 5.120 | no disponible | 13/16 con UNKNOWN y 12/16 con NONE | no disponible |
| Vigil-27B | Adaptador LoRA de rango 1 sobre Qwen3.8-27B (deriva de Scruple) | 5.120 (un coeficiente desplazado) | no disponible | 12/16 con UNKNOWN y 13/16 con NONE | Apache 2.0 |

No se dispone de comparación frente a otros modelos de la misma categoría (asistentes con abstención, QA extractivo) en la información proporcionada.

## Limitaciones y advertencias

- Ninguno de los dos adaptadores pasó la regla de decisión; los propios autores recomiendan mantener Qwen sin adaptador como opción por defecto.
- Muestra pequeña y seleccionada de datos de desarrollo públicos, con límite de 16 tokens por respuesta; una discrepancia puede ser una paráfrasis correcta y no un error.
- Solo se evaluaron respuestas cortas en inglés, con el modelo original en BF16 y el adaptador en float32 sin fusionar; no hay conclusiones válidas sobre chat, comportamiento de rechazo, otros checkpoints, cuantización ni exportaciones fusionadas.
- Nunca deben cargarse dos adaptadores simultáneamente para esta comparación: son estados mutuamente excluyentes del mismo vector.
- La corrección de la edición puede ser positiva o negativa, y elegir otro primer token puede alterar toda la continuación; los espacios iniciales y las mayúsculas cambian los IDs de token.
- Riesgo de alucinación: el modelo sigue siendo un Qwen3.8-27B sin cambios de conocimiento; solo se modula la preferencia por un token centinela.
- Idiomas: únicamente inglés (en); no hay garantías en otros idiomas.
- Licencias: el adaptador es Apache 2.0, pero los programas del kit son AGPL-3.0-or-later y la adaptación de SQuAD 2.0 incluida es CC BY-SA 4.0; conviene revisar NOTICE.md antes de reutilizar el código.
- Los ficheros del adaptador son un experimento de investigación con 0 descargas y 0 likes; no son un artefacto validado para producción.
- Se observaron pocos cambios reales: de 192 respuestas, solo se detectaron dos modificaciones en Vigil, una de puntuación y otra de un espacio inicial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Apostate-Research/Vigil-27B
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
- Adaptador Scruple-27B: https://huggingface.co/Apostate-Research/Scruple-27B
- Demo/reader: https://huggingface.co/spaces/Apostate-Research/Vigil
- Dataset Vigil: https://huggingface.co/datasets/Apostate-Research/Vigil
- Dataset Scruple: https://huggingface.co/datasets/Apostate-Research/Scruple
- Puntuaciones (scores.json): https://huggingface.co/datasets/Apostate-Research/Vigil/blob/main/scores.json
- Estudio en GitHub: https://github.com/amiriteorg/apostate/tree/main/research/dissent/vigil
- Protocolo: https://github.com/amiriteorg/apostate/blob/31f7055d6bf81109654920c33aeff96bb67bccc0/research/dissent/vigil/PROTOCOL.md
- Script de transferencia: https://github.com/amiriteorg/apostate/blob/main/research/dissent/vigil/transfer.py
- Página del experimento: https://apostate.sh/research/dissent/vigil/
- Kit offline: https://huggingface.co/Apostate-Research/Vigil-27B/resolve/main/vigil.zip?download=true
- NOTICE y atribución: https://huggingface.co/Apostate-Research/Vigil-27B/blob/main/NOTICE.md
- SQuAD 2.0: https://rajpurkar.github.io/SQuAD-explorer/
