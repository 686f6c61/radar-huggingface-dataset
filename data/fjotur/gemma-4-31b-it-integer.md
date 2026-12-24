# fjotur/gemma-4-31B-it-integer

## Resumen

`fjotur/gemma-4-31B-it-integer` es una conversión a aritmética entera del modelo `google/gemma-4-31B-it`, publicada por el proyecto Fjotur. Fjotur agrega máquinas propias para ejecutar un único modelo distribuido entre ellas, y sus motores de inferencia calculan exclusivamente con números enteros, de modo que una misma petición produce el mismo texto en cualquier dispositivo medido hasta la fecha. El repositorio contiene un único artefacto de 32,3 GB (30,1 GiB) en formato NumPy `.npz`, sin contenido ejecutable.

Es relevante ahora porque demuestra un camino de cuantización determinista y reproducible (definido paso a paso por el conversor de referencia del repositorio Fjotur) para un modelo de 31B, con verificación explícita de la divergencia respecto a los pesos originales en flotante. No es un paquete listo para producción: ninguna versión publicada de Fjotur soporta todavía este modelo y el propio autor advierte de fallos por falta de memoria en pruebas con contexto largo.

La información disponible sobre el modelo base es escasa: la model card de esta conversión no documenta arquitectura, contexto, idiomas ni benchmarks de `google/gemma-4-31B-it`, por lo que la mayoría de los parámetros de arquitectura quedan marcados como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-31B-it`) |
| Parametros totales | 31B (según el nombre del modelo base; no detallado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada (probado empíricamente con prompts de 2.523 y 7.470 tokens) |
| Tipos de cuantizacion | Enteros de 8 bits para las sumas grandes, escalados por tramos de 1.024 columnas (`values.run`) y mezcla en bloques de 64 columnas antes de reducir (`values.mix`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NumPy `.npz` (`google--gemma-4-31B-it.npz`, 32.276.494.262 bytes / 30.1 GiB) |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura del modelo base; únicamente indica que deriva de `google/gemma-4-31B-it` (commit `842da3794eaa0b77d5f08bae87a17459d91ff475`). El proceso de conversión parte de los pesos originales (`model-00001-of-00002.safetensors` y `model-00002-of-00002.safetensors`) y aplica el conversor de referencia incluido en el directorio `reference/` del repositorio de Fjotur, que define el modelo paso a paso. Los valores que entran en las sumas grandes se almacenan en 8 bits con escalado por cada tramo de 1.024 columnas, y se mezclan en bloques de 64 columnas antes de reducirse; ambos parámetros quedan registrados en el archivo.

El autor documenta una validación de la fidelidad numérica frente al modelo original: ambos leyeron las mismas 8 conversaciones en el formato de chat del modelo y se compararon posición a posición. Coincidieron en el siguiente token más probable en 1.707 de 1.762 posiciones (96,9%) y en 1.337 de 1.358 posiciones correspondientes a la última respuesta (98,5%), con una divergencia media de 0,0091 nats entre distribuciones. Los propios autores advierten de que esto mide cuán parecido es el cálculo sobre un texto dado, no la probabilidad de que una respuesta completa coincida. No se proporciona información sobre datos de entrenamiento, tokens, RLHF o DPO del modelo base.

## Capacidades

- Generación de texto en formato de chat, según el formato de conversación propio del modelo base utilizado en la evaluación.
- Conversaciones de múltiples turnos (el autor evaluó 8 conversaciones completas).
- Razonamiento y respuesta a prompts largos de forma parcial: correcto con 2.523 tokens de prompt, fallo por falta de memoria en un caso de 7.470 tokens en la prueba realizada por el autor.
- Lectura de prompts en lenguaje natural: el propio repositorio demuestra que el modelo sigue el formato de chat esperado.
- El resto de capacidades del modelo base (código, matemáticas, tool calling, agentes, multilingüismo, visión) no están documentadas en la información proporcionada.

## Casos de uso

- Ejecución distribuida en máquinas propias: el caso de uso principal declarado es el motor Fjotur, que reparte un único modelo entre varios equipos. La aritmética entera garantiza determinismo bit a bit entre dispositivos, algo útil cuando se necesita reproducibilidad exacta de resultados en un clúster heterogéneo.
- Reprodutibilidad en investigación: al generar siempre el mismo texto para la misma petición en cualquier hardware, sirve para experimentos donde la variabilidad por hardware debe eliminarse.
- Pruebas de oráculo de referencia en pipelines de evaluación: puede actuar como modelo de control determinista para comparar con la versión en flotante y medir el impacto de la cuantización.
- Prototipado de inferencia local en entornos con memoria restringida, aprovechando que el empaquetado de 8 bits reduce el tamaño respecto a los pesos en flotante originales (30,1 GiB de archivo).
- Experimentos de agregación de hardware en laboratorio: validación de esquemas de particionado de modelos entre CPU y GPU en una red local.
- No se recomienda para despliegue en producción de atención al cliente, agentes o generación de código hasta que exista una versión de Fjotur compatible y se publique información del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento numérico es la comparación de fidelidad frente al original descrita en la sección de arquitectura: 96,9% de coincidencia en el siguiente token más probable (1.707/1.762 posiciones) y 98,5% en la última respuesta (1.337/1.358), con 0,0091 nats de divergencia media. Además, la prueba empírica del autor registra un prompt de 2.523 tokens resuelto correctamente en un Mac mini y un PC con tarjeta gráfica, y un fallo por falta de memoria en un prompt de 7.470 tokens.

## Requisitos de hardware

- Tamaño del artefacto: 30,1 GiB (32.276.494.262 bytes), lo que exige memoria suficiente para cargar el archivo completo o su partición.
- En la prueba del autor, un Mac mini y un PC con tarjeta gráfica manejaron un prompt de 2.523 tokens, y la tarjeta se quedó sin memoria con uno de 7.470 tokens; los modelos de tarjeta no se especifican.
- No cabe íntegro en GPU de consumo de forma cómoda: 30,1 GiB supera la VRAM de 24 GB de una RTX 4090, y en especializaciones de 16 GB o menos es inviable sin partición.
- Por su diseño, el despliegue previsto es el motor Fjotur, que particiona el modelo entre varias máquinas; no se anuncia soporte de vLLM, llama.cpp, Ollama ni TGI porque el formato `.npz` no es un contenedor estándar de pesos para esos motores.
- Latencia y throughput: no disponibles.
- Advertencia explícita del autor: ninguna versión publicada de Fjotur ejecuta todavía este modelo de forma fiable.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| `fjotur/gemma-4-31B-it-integer` | 31B | no disponible | NumPy `.npz` cuantizado a entero | Apache 2.0 | Conversión de terceros, sin soporte en versiones publicadas de Fjotur |
| `google/gemma-4-31B-it` | 31B | no disponible en la información | safetensors (`model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`) | Apache 2.0 según la card de la conversión | Modelo base de referencia |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización entera cambia el comportamiento respecto al modelo original: en la propia validación del autor no coincide en el 3,1% de las posiciones de siguiente token y en el 1,5% de las posiciones de última respuesta.
- Riesgo de fallo por memoria en contextos largos: la prueba documentada falla con 7.470 tokens de prompt por agotamiento de memoria en la tarjeta gráfica.
- No existe soporte operativo: ninguna versión liberada de Fjotur ejecuta este modelo de forma fiable, según la model card.
- Formato no estándar (`.npz` sin contenido ejecutable): requiere usar el conversor y los motores de Fjotur; no es compatible con Hugging Face Transformers, vLLM, llama.cpp ni Ollama.
- Idiomas soportados no documentados; el autor no garantiza el comportamiento multilingüe.
- Sesgos y alucinación del modelo base no documentados en la información disponible, aunque heredados del modelo original.
- Licencia Apache 2.0 heredada del modelo base, según el autor, que reconstruye el texto de la licencia porque Google no incluye archivo `LICENSE` en su repositorio; conviene verificar los términos en la card oficial de Google antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación externa.
- La información sobre el modelo base (arquitectura, contexto, idiomas, benchmarks) no está cubierta por esta ficha y debe consultarse en el repositorio de Google.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fjotur/gemma-4-31B-it-integer
- Modelo base (commit citado): https://huggingface.co/google/gemma-4-31B-it/tree/842da3794eaa0b77d5f08bae87a17459d91ff475
- Modelo base (repositorio): https://huggingface.co/google/gemma-4-31B-it
- Repositorio del proyecto Fjotur: https://github.com/fjotur/fjotur
