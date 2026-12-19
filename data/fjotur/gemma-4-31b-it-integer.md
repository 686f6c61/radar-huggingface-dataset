# fjotur/gemma-4-31B-it-integer

## Resumen

`fjotur/gemma-4-31B-it-integer` es una conversión a aritmética entera del modelo `google/gemma-4-31B-it`, publicada por el proyecto Fjotur. No es un modelo nuevo ni un reentrenamiento: es el mismo conjunto de pesos de Gemma 4 de 31 000 millones de parámetros, transformado para que los motores de inferencia de Fjotur lo ejecuten exclusivamente con números enteros. El objetivo es la reproducibilidad numérica entre dispositivos heterogéneos: según el autor, para una misma petición el modelo produce el mismo texto en todos los tipos de dispositivo medidos hasta ahora.

El artefacto distribuido es un único archivo NumPy `.npz` de 32 276 494 262 bytes (30,1 GiB) con hash SHA-256 fijado, sin contenido ejecutable. La conversión cuantiza a 8 bits los valores que entran en las sumas grandes, con escalado por tramos de 1024 columnas, y mezcla en bloques de 64 columnas antes de reducir precisión. La licencia declarada es Apache 2.0, heredada del modelo original.

Su relevancia es acotada pero clara: sirve a quien despliegue inferencia distribuida con Fjotur y necesite determinismo bit a bit entre máquinas, no como sustituto general de Gemma 4 en otros runtimes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/gemma-4-31B-it; detalles no disponibles en la información proporcionada) |
| Parametros totales | 31 000 millones (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Entero de 8 bits en los valores que alimentan las sumas grandes, con escalado por tramos de 1024 columnas y mezcla en bloques de 64 columnas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NumPy `.npz` (archivo único `google--gemma-4-31B-it.npz`, 30,1 GiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `google/gemma-4-31B-it`, en el commit `842da3794eaa0b77d5f08bae87a17459d91ff475`. La model card de esta conversión no describe la arquitectura interna del modelo base (tipo de atención, capas, cabezas, uso de MoE o de atención lineal), por lo que esos datos quedan como no disponibles en esta ficha.

El proceso de conversión, implementado en el directorio `reference/` del repositorio de Fjotur, transforma los pesos originales en safetensors (`model-00001-of-00002.safetensors` y `model-00002-of-00002.safetensors`) a representación entera. Los valores que entran en las sumas grandes del modelo se almacenan en 8 bits con un factor de escala por cada tramo de 1024 columnas (`values.run`); antes de reducir precisión, los valores se mezclan en bloques de 64 columnas (`values.mix`). Ambos parámetros quedan registrados dentro del propio archivo. No hubo entrenamiento adicional ni ajuste fino: es una cuantización post-entrenamiento con un esquema propio del runtime.

## Capacidades

- Generación de texto en el formato de chat propio del modelo base.
- Razonamiento, código y matemáticas: capacidades heredadas de Gemma 4 31B-it, aunque no se documentan en esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Determinismo numérico entre dispositivos: el autor afirma que, con los motores de Fjotur, el modelo escribe el mismo texto en todos los tipos de dispositivo medidos hasta la fecha.
- Modo de razonamiento explícito, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia distribuida con Fjotur: el caso de uso principal. Fjotur agrupa varias máquinas propias para ejecutar un único modelo repartido entre ellas; este archivo es el formato que consumen sus motores, que descargan el `.npz` automáticamente fijado a un commit y a un SHA-256 concreto.
- Reproducibilidad de resultados entre máquinas: en entornos donde varias máquinas con hardware distinto deben producir exactamente la misma salida para una misma entrada, la aritmética entera elimina las diferencias de redondeo en coma flotante entre dispositivos.
- Evaluación comparativa de cuantizaciones: el autor documenta una comparación posición a posición frente al modelo original, útil para estudiar el impacto de la cuantización entera en la distribución de probabilidad del siguiente token.
- Despliegue en flotas heterogéneas de GPUs: al usar solo enteros de 8 bits en las sumas grandes, el modelo se adapta a dispositivos con distinto soporte de coma flotante sin cambiar los resultados.
- Integración en pipelines de investigación sobre cuantización: el código de conversión de referencia (`reference/`) permite reproducir la transformación y experimentar con los parámetros `values.run` y `values.mix`.
- Servicio de generación de texto en el formato de chat de Gemma: cualquier aplicación que ya use Gemma 4 31B-it y migre a Fjotur puede reutilizar los mismos prompts en el formato de chat del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica documentada es la fidelidad de la cuantización frente al modelo original, medida sobre 8 conversaciones de ejemplo en el formato de chat del modelo, posición a posición:

| Metrica | Valor |
|---|---|
| Posiciones con el mismo token más probable | 1 707 de 1 762 (96,9 %) |
| Posiciones de la última respuesta con el mismo token más probable | 1 337 de 1 358 (98,5 %) |
| Distancia media entre distribuciones del siguiente token | 0,0091 nats |
| Tamaño del archivo | 30,1 GiB (32 276 494 262 bytes) |

Estas cifras miden cuánto se parecen ambos modelos al procesar un texto dado, no la coincidencia de respuestas completas generadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El archivo de pesos ocupa 30,1 GiB, por lo que cargar el modelo completo requiere al menos esa cantidad de memoria más el espacio de trabajo del runtime.
- GPU recomendadas: no disponible. El modelo está pensado para ejecutarse repartido entre varias máquinas mediante Fjotur, no necesariamente en una sola GPU.
- Cabe en GPU de consumo: no disponible. Con 30,1 GiB de pesos no cabe en GPUs de consumo con menos de 32 GB de VRAM.
- Opciones de despliegue: motores de Fjotur (repositorio `fjotur/fjotur`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada; el autor remite a las mediciones del README de Fjotur.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| fjotur/gemma-4-31B-it-integer | 31 000 M | no disponible | `.npz` entero 8 bits | Apache 2.0 | Cuantización entera para Fjotur; coincidencia del 96,9 % con el original en el siguiente token |
| google/gemma-4-31B-it | 31 000 M | no disponible | safetensors | Apache 2.0 | Modelo original en coma flotante del que deriva esta conversión |
| Otras cuantizaciones de Gemma 4 31B (GGUF, AWQ, GPTQ) | 31 000 M | no disponible | GGUF / safetensors | Apache 2.0 | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El modelo entero no es numéricamente idéntico al original: para un mismo prompt no siempre elige los mismos tokens. La coincidencia medida es del 96,9 % en el token más probable posición a posición, y del 98,5 % en las posiciones de la última respuesta.
- La métrica de fidelidad se calculó sobre 8 conversaciones leídas, no generadas por el modelo; no indica la tasa de coincidencia de respuestas completas.
- El formato `.npz` es específico de Fjotur; no es directamente utilizable por vLLM, llama.cpp, Ollama, TGI ni la mayoría de runtimes estándar.
- La licencia Apache 2.0 se hereda del modelo original; el autor indica que google declara esa licencia en su model card pero no incluye archivo de licencia en su repositorio, por lo que el `LICENSE` de esta conversión es el texto estándar de Apache 2.0.
- No se documentan sesgos, riesgos de alucinación, idiomas soportados ni longitud de contexto en la información disponible; deben consultarse en la model card de `google/gemma-4-31B-it`.
- El repositorio no tiene descargas ni likes registrados en el momento de la consulta, y el modelo se publicó en diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fjotur/gemma-4-31B-it-integer
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Commit del modelo base usado: https://huggingface.co/google/gemma-4-31B-it/tree/842da3794eaa0b77d5f08bae87a17459d91ff475
- Repositorio de Fjotur: https://github.com/fjotur/fjotur
