# nace-ai/drex-max-v1-Q8_0

## Resumen

Drex Max v1 es un modelo de decisión ("decision model") desarrollado por Nace.AI que no genera texto libre, sino que recibe un `state` (estado) junto con un conjunto de preguntas tipadas con nombre y devuelve una probabilidad para cada opción de respuesta. Se enmarca en la línea de investigación "Foundation Decision Models" descrita en el paper arXiv:2611.07854, y su enfoque se etiqueta como "system-one": una lectura en un único batch, sin razonamiento multi-paso autoregresivo.

El checkpoint aquí descrito es la cuantización Q8_0 en formato GGUF del modelo base nace-ai/drex-max-v1, con 25.625.905.665 parámetros totales según los pesos safetensors del modelo original y un repositorio de 27,3 GB. La model card indica que esta cuantización cubre únicamente el backbone de texto; las capacidades de imagen requieren los pesos en Python del modelo base.

Su relevancia práctica es doble: por un lado, propone una interfaz alternativa a la generación de tokens (clasificación probabilística sobre opciones nombradas), útil para sistemas de decisión y enrutamiento; por otro, el GGUF está adaptado a forks específicos de llama.cpp y Ollama, además de la herramienta Kapitsa, lo que condiciona todo el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención causal desactivada en el GGUF; incluye tensores `pointer.readout.weight` y `pointer.temperature.weight`. Detalle completo no disponible |
| Parametros totales | 25.625.905.665 (según safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens en la configuración de referencia (`-c 16384`); ventanas mayores requieren configuración adicional según la documentación del repositorio |
| Tipos de cuantizacion | Q8_0 (este repo); existe un checkpoint affine Q4 en nace-ai/drex-max-v1-affine-q4 |
| Idiomas soportados | no disponible |
| Licencia | Nace.AI Open RAIL-M (`license: other`, `license_name: nace-ai-open-rail-m`) |
| Formato de pesos | GGUF (497 tensores Q8_0 y 355 tensores F32); pesos bf16 en Python en el modelo base |

## Arquitectura y entrenamiento

La información disponible describe el modelo como un "decision model" que procesa cada petición en un único batch: el servidor de referencia se lanza con `-b` y `-ub` iguales a `-c`, de modo que una petición puede ocupar hasta toda la ventana de contexto. El GGUF tiene la atención causal desactivada, lo que es coherente con una lectura bidireccional del estado completo en lugar de una generación token a token. El modelo incorpora cabeceras específicas de lectura y temperatura (`pointer.readout.weight`, `pointer.temperature.weight`), que producen probabilidades calibradas por opción.

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras fases de alineamiento. La model card remite al paper "Towards Foundation Decision Models: Drex" (arXiv:2611.07854) para los detalles metodológicos. La cuantización Q8_0 conserva 355 tensores en F32, presumiblemente las cabeceras de lectura y temperatura, para no degradar la calibración de probabilidades.

## Capacidades

- Decisión probabilística: dada una `state` y un conjunto de preguntas tipadas con nombre, devuelve una probabilidad por cada opción.
- Interfaz vía API `POST /v1/systemone`, con formato de petición documentado en el repositorio.
- Lectura en un solo batch, sin decodificación autoregresiva ni modo "thinking".
- Procesamiento de texto mediante este GGUF; el procesamiento de imágenes requiere los pesos Python del modelo base.
- Integración con llama.cpp (fork `drex-max-v1`), Ollama (fork de Nace) y Kapitsa v0.2.25 o superior.
- Soporte de etiquetas `endpoints_compatible` y `conversational` según los tags del repositorio.
- Capacidades multilingües: no disponible.

## Casos de uso

- Enrutamiento de peticiones en pipelines de agentes: usar el modelo para asignar probabilidad a cada herramienta o ruta posible dado el estado de la conversación, y derivar la decisión al componente correspondiente.
- Clasificación con opciones nombradas y calibración: en lugar de un clasificador entrenado a medida, definir las opciones como preguntas tipadas y obtener una distribución de probabilidad directamente utilizable para umbrales.
- Moderación y triaje de contenido: evaluar un estado textual frente a preguntas de política y obtener probabilidades por categoría, aprovechando la lectura en un batch para baja latencia.
- Decisión en sistemas de recomendación o scoring: puntuar alternativas discretas (planes, niveles, acciones) a partir de un estado textual estructurado.
- Automatización de back-office con reglas probabilísticas: sustituir árboles de decisión rígidos por un modelo que devuelve probabilidades por opción, manteniendo trazabilidad sobre cada pregunta formulada.
- Evaluación de políticas y simulación: ejecutar el modelo sobre estados sintéticos para estimar distribuciones de decisión antes de desplegar un sistema en producción.
- Prototipado en estaciones de trabajo Apple silicon: con el checkpoint affine Q4 y Kapitsa/MLX en equipos de 24 GB o más, para iterar sobre el diseño de preguntas y opciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí incluye una verificación de consistencia numérica: en un Apple M5 Pro con 48 GB de memoria unificada, `llama-server` y Ollama (`num_gpu 40`) sobre Metal devuelven las mismas respuestas para la misma petición y coinciden con los pesos bf16 ejecutados en Python sobre una H100 con una desviación máxima de 0,02 en cada probabilidad.

## Requisitos de hardware

- El GGUF Q8_0 requiere 48 GB de memoria según la model card.
- En un Mac con 48 GB (probado en Apple M5 Pro) se recomienda `--context 2048` con Kapitsa.
- El checkpoint affine Q4 (nace-ai/drex-max-v1-affine-q4) funciona en Macs Apple silicon con 24 GB o más, vía Kapitsa y MLX.
- GPU de referencia para los pesos bf16: H100 (usada en las pruebas de equivalencia).
- Despliegue: fork de llama.cpp (rama `drex-max-v1`), fork de Ollama (rama `drex-max-v1`) con `num_gpu 40`, y Kapitsa v0.2.25 o superior.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión con interfaz de probabilidades por opción) ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- No es un modelo generativo de texto: la interfaz esperada es `state` más preguntas tipadas, y la salida son probabilidades por opción.
- Este GGUF solo cubre el backbone de texto; las capacidades de imagen exigen los pesos Python del modelo base.
- Requiere forks específicos de llama.cpp y Ollama, o Kapitsa; no funciona con las distribuciones estándar sin esas modificaciones.
- La ventana de referencia es de 16.384 tokens y cada petición se procesa en un solo batch, por lo que estados largos consumen toda la ventana; ampliarla requiere pasos adicionales documentados en el repositorio.
- Con 48 GB necesarios para Q8_0, el despliegue en GPU de consumo queda fuera de alcance salvo con el checkpoint Q4 en Apple silicon.
- Licencia Nace.AI Open RAIL-M: incluye restricciones de uso; conviene revisar el archivo LICENSE antes de un uso comercial.
- Idiomas soportados no declarados: riesgo de comportamiento inconsistente fuera de los idiomas cubiertos en el entrenamiento.
- Riesgo de calibración deficiente fuera de la distribución de estados y preguntas vista en entrenamiento; la desviación de 0,02 observada es solo una medida de equivalencia entre backends, no de precisión frente a la verdad de referencia.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nace-ai/drex-max-v1-Q8_0
- Modelo base: https://huggingface.co/nace-ai/drex-max-v1
- Checkpoint affine Q4: https://huggingface.co/nace-ai/drex-max-v1-affine-q4
- Paper: https://huggingface.co/papers/2611.07854
- Repositorio Drex: https://github.com/nace-ai/drex-decision-models
- Fork de llama.cpp (rama `drex-max-v1`): https://github.com/nace-ai/llama.cpp
- Fork de Ollama (rama `drex-max-v1`): https://github.com/nace-ai/ollama
- Documentación del formato de petición: https://github.com/nace-ai/drex-decision-models/blob/main/docs/request-format.md
- Documentación de longitud de contexto: https://github.com/nace-ai/drex-decision-models/blob/main/docs/context-length.md
