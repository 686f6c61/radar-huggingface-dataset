# fjotur/Qwen3.5-4B-integer

## Resumen

Qwen3.5-4B-integer es una conversión a formato entero del modelo Qwen/Qwen3.5-4B, publicada por el usuario fjotur y diseñada específicamente para el motor Fjotur, un sistema que agrupa máquinas propias para ejecutar un mismo modelo de forma distribuida. El objetivo de esta conversión es lograr aritmética de enteros pura en inferencia, de modo que el mismo prompt produzca el mismo texto en todos los dispositivos medidos hasta la fecha, eliminando las variaciones derivadas de la aritmética en coma flotante.

El modelo base Qwen3.5-4B pertenece a la familia Qwen3.5 de Alibaba, con 4.000 millones de parámetros y licencia Apache 2.0. Esta versión integer conserva la licencia original y se distribuye como un único archivo NumPy `.npz` de 4,5 GiB (4.879.455.034 bytes) sin contenido ejecutable. La conversión se realizó con el script de referencia del repositorio Fjotur, que define el paso del modelo capa por capa.

Es relevante ahora porque propone un enfoque alternativo a las cuantizaciones habituales (GGUF, AWQ, GPTQ) centrado en la reproducibilidad bit a bit entre dispositivos heterogéneos, un requisito creciente en despliegues distribuidos y entornos de borde donde la consistencia de salida importa tanto como el rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Qwen3.5-4B) |
| Parametros totales | 4B (según el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | enteros de 8 bits en las sumas principales, escalado por tramos de 1024 columnas (`values.run`) y mezcla en bloques de 64 columnas (`values.mix`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NumPy `.npz` (archivo único `Qwen--Qwen3.5-4B.npz`, 4.879.455.034 bytes) |

## Arquitectura y entrenamiento

Esta ficha describe una conversión, no un entrenamiento nuevo. La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-4B (commit `851bf6e806ef`), cuyos detalles concretos de capas, atención y datos de entrenamiento no se especifican en la información disponible. La conversión se realizó con el script de referencia del repositorio Fjotur (`reference/`), que define el paso del modelo paso a paso.

La innovación técnica principal es el esquema de cuantización entera: los valores que entran en las sumas grandes del modelo se almacenan en 8 bits con escalado por tramos de 1024 columnas (`values.run`), y se mezclan en bloques de 64 columnas antes de reducirse (`values.mix`). Ambos parámetros quedan registrados en el propio archivo. Según el autor, los motores de Fjotur calculan este modelo solo con números enteros, lo que garantiza que, para la misma petición, se escriba el mismo texto en todos los dispositivos medidos hasta ahora.

## Capacidades

- Generación de texto en el formato de chat propio del modelo base.
- Razonamiento y conversación multi-turno (heredados del modelo base; sin detalle específico en la información disponible).
- Capacidades de código y matemáticas: no disponibles explícitamente en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidad diferencial: inferencia determinista entre dispositivos gracias a la aritmética entera.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia distribuida entre máquinas propias: el modelo está pensado para que Fjotur agrupe varios equipos y ejecute un único modelo repartido entre ellos, con la ventaja de que la salida es idéntica en todos los dispositivos medidos.
- Despliegues en entornos heterogéneos: al usar solo aritmética entera, se eliminan las discrepancias entre CPUs, GPUs y aceleradores de distinta arquitectura, lo que simplifica la validación de resultados en producción.
- Reproducibilidad y auditoría de salidas: útil en escenarios donde se necesita que dos ejecuciones en hardware distinto produzcan exactamente el mismo texto para el mismo prompt, por ejemplo en pruebas de regresión de pipelines de IA.
- Procesamiento en el borde con hardware modesto: el archivo de 4,5 GiB y la aritmética entera permiten plantear despliegues en equipos sin soporte completo de coma flotante o con aceleradores enteros.
- Integración en el ecosistema Fjotur: el modelo se descarga automáticamente desde el repositorio, fijado a un commit y verificado con el sha256 `b3cc3ea3c6a4e854238311e56c705f99ba73637ef08fd234b6aac8216efc8241`, lo que facilita su uso en flujos automatizados.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir cuánto se desvía una cuantización entera respecto al modelo original en la distribución del siguiente token (0,0025 nats de diferencia media según el autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor sí reporta una comparación de fidelidad frente al modelo original: sobre 8 conversaciones leídas (no generadas) en el formato de chat del modelo, ambos coincidieron en el token más probable siguiente en 1.668 de 1.718 posiciones (97,1%), y en 1.298 de 1.332 posiciones donde el modelo escribiría su última respuesta (97,4%). La distancia media entre distribuciones del siguiente token fue de 0,0025 nats. El propio autor advierte que esto mide la similitud de cálculo sobre un texto dado, no la frecuencia con la que una respuesta completa sale idéntica.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 4,5 GiB; la VRAM necesaria para inferencia depende del motor y del contexto, y no está especificada en la información disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible explícitamente; el tamaño del archivo (4,5 GiB) es compatible con GPUs de consumo de 8 GB o más, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: el formato `.npz` está diseñado para el motor Fjotur; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-integer (este) | 4B | no disponible | `.npz` entero | Apache 2.0 | Conversión entera para Fjotur, determinista entre dispositivos |
| Qwen/Qwen3.5-4B (original) | 4B | no disponible | safetensors | Apache 2.0 | Modelo base en coma flotante; referencia de fidelidad |
| Otras cuantizaciones de Qwen3.5-4B (GGUF, AWQ, GPTQ) | 4B | no disponible | GGUF / safetensors | Apache 2.0 | No disponibles en la información proporcionada |

## Limitaciones y advertencias

- La conversión entera no reproduce exactamente el comportamiento del modelo original: para el mismo prompt no siempre elige los mismos tokens (97,1% de coincidencia en el token más probable sobre el conjunto de evaluación del autor).
- El autor advierte explícitamente que la métrica de fidelidad mide la similitud de cálculo sobre texto leído, no la tasa de respuestas completas idénticas.
- El formato `.npz` está orientado al motor Fjotur; no hay evidencia de compatibilidad con los runners habituales (llama.cpp, vLLM, TGI), lo que limita su portabilidad.
- No se dispone de información sobre sesgos, idiomas soportados, contexto máximo ni riesgos de alucinación específicos de esta conversión.
- Aunque la licencia es Apache 2.0 (la del modelo original, copiada sin cambios), conviene verificar las condiciones de uso del modelo base Qwen3.5-4B para producción comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/fjotur/Qwen3.5-4B-integer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Repositorio Fjotur: https://github.com/fjotur/fjotur
