# dongbeank/NeoTS-Qwen3.8-27B

## Resumen

NeoTS-Qwen3.8-27B es un adaptador de series temporales para el modelo de lenguaje congelado Qwen/Qwen3.8-27B. Lo desarrolla el usuario dongbeank y se publica bajo licencia MIT. En lugar de un ajuste fino completo, el repositorio contiene únicamente 204 vectores entrenados (1.044.480 parámetros, aproximadamente 4 MB) que se inyectan en el modelo base sin modificar sus pesos.

El problema que resuelve es la predicción de series temporales numéricas mediante un modelo de lenguaje: el adaptador añade "palabras de series temporales" (time-series words) que permiten al LLM procesar y predecir valores numéricos secuenciales. Se entrenó sobre el corpus CiT-Corpus con 3,6 millones de ejemplos durante una época.

Es relevante porque demuestra un enfoque de adaptación extremadamente ligero (menos de 1,1 millones de parámetros entrenables) sobre un LLM de 27.000 millones de parámetros, lo que reduce drásticamente el coste de entrenamiento y almacenamiento frente a un fine-tuning convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de vectores sobre transformer (base: Qwen3.8-27B) |
| Parametros totales | 1.044.480 parámetros entrenables (204 vectores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`neots.safetensors`) + `neots_config.json` |

Contenido del fichero de pesos: tabla `table` de 202 × 5.120, más `scale_b` y `scale_d` de 5.120 cada uno.

## Arquitectura y entrenamiento

El adaptador NeoTS no modifica el modelo base Qwen3.8-27B, que se descarga por separado y permanece congelado. El repositorio almacena 204 vectores entrenados que actúan como representaciones de "palabras de series temporales", con una tabla de 202 filas por 5.120 dimensiones (coincidente con la dimensión de embeddings del modelo base) y dos vectores de escala (`scale_b`, `scale_d`).

El entrenamiento consistió en una época sobre 3.600.000 ejemplos del dataset CiT-Corpus, con batch global de 128 y 28.125 pasos. Se usó el optimizador AdamW con tasa de aprendizaje constante de 1e-3, ejecutado sobre 4 × NVIDIA H200. No se documenta en la información disponible si hubo RLHF, DPO ni otras fases de alineamiento.

## Capacidades

- Predicción de valores futuros en series temporales numéricas (por ejemplo, predecir los siguientes 4 valores de una serie).
- Procesamiento de series temporales representadas mediante tokens delimitadores (`<ts>`) en el prompt.
- Integración con el modelo base Qwen3.8-27B, heredando sus capacidades de generación de texto y razonamiento.
- Uso mediante la librería `neots` con API de mensajes tipo chat y parámetro `series`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Predicción de demanda y ventas: el adaptador permite introducir una serie histórica de valores y pedir al modelo los siguientes puntos, útil para previsión de inventario o facturación a corto plazo.
- Monitorización de métricas de infraestructura: dado un histórico de latencias o uso de CPU, el modelo puede estimar los próximos valores para alertas predictivas.
- Series financieras: extrapolación de series de precios o volúmenes a partir de ventanas numéricas, siempre con las cautelas propias de modelos generativos.
- Análisis de sensores IoT: predicción de lecturas de temperatura, humedad o consumo energético a partir de las últimas mediciones.
- Rellenado y continuación de series en pipelines de datos: completar huecos o generar continuaciones sintéticas para pruebas de sistemas de monitorización.
- Investigación en modelos de lenguaje para series temporales: el adaptador es un caso de estudio ligero (4 MB) para experimentar con representaciones de series en LLMs sin reentrenar el modelo base.
- Evaluación comparativa con CiT-Bench: el repositorio enlaza a CiT-Bench/NeoTS, por lo que sirve como punto de partida para reproducir experimentos de predicción de series.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador ocupa aproximadamente 4 MB; el requisito real lo determina el modelo base Qwen3.8-27B.
- VRAM estimada para inferencia del modelo base: no disponible en la información proporcionada (depende de la cuantización elegida para Qwen3.8-27B).
- GPU recomendadas: el entrenamiento se realizó en 4 × NVIDIA H200; para inferencia se recomienda una GPU con memoria suficiente para el modelo base de 27B, aunque no se especifica.
- Encaje en GPU de consumo: no disponible; dependerá de la cuantización del modelo base.
- Opciones de despliegue: la model card muestra uso con la librería `neots` y `.to("cuda")`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El adaptador es específico del modelo base Qwen/Qwen3.8-27B y no se han encontrado alternativas equivalentes descritas en la información disponible.

## Limitaciones y advertencias

- El repositorio contiene solo los vectores adaptadores; es imprescindible descargar Qwen/Qwen3.8-27B por separado para su uso.
- No se documentan sesgos conocidos ni evaluación de alucinación; al tratarse de predicción numérica, los valores generados deben validarse antes de usarse en producción.
- No se especifican idiomas soportados ni longitud de contexto efectiva.
- La licencia es MIT, lo que permite uso comercial, pero el modelo base Qwen3.8-27B tiene su propia licencia que debe revisarse por separado.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, por lo que carece de validación comunitaria.
- El entrenamiento se hizo en una única época con tasa de aprendizaje constante de 1e-3; no se documenta validación ni métricas de convergencia.
- No se documenta el formato de entrada esperado más allá del ejemplo con delimitador `<ts>` y el parámetro `series`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dongbeank/NeoTS-Qwen3.8-27B
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset CiT-Corpus: https://huggingface.co/datasets/dongbeank/CiT-Corpus
- Código CiT-Bench/NeoTS: https://github.com/Harry24k/CiT-Bench/tree/main/NeoTS
