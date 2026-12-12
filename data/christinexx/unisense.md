# Christinexx/Unisense

## Resumen

UniSense-9B es un modelo multimodal desarrollado por Christinexx que parte del backbone de lenguaje y visión de Qwen3.5-9B y le añade ocho conjuntos de proyectores, routers y expertos específicos por modalidad. Su objetivo es la comprensión de señales de sensores: genera texto a partir de mapas de profundidad, nubes de puntos, señales táctiles, medidas inerciales (IMU), imágenes térmicas, radar, movimiento y olores. Esto lo sitúa en un nicho distinto al de los modelos visión-lenguaje convencionales, orientado a robótica, percepción industrial y sistemas embebidos con sensores heterogéneos.

El modelo tiene 9.549.427.708 parámetros en formato safetensors y se distribuye con licencia Apache 2.0, lo que facilita su uso comercial. El repositorio ocupa 21,6 GB e incluye los dos shards principales de pesos, la torre de visión de Qwen y la torre de voz Whisper large-v3-turbo, además de un runtime propio de inferencia (`unisense.model.builder`).

Es relevante por su enfoque modular: en lugar de un único adaptador multimodal, emplea ocho rutas de expertos especializadas que se combinan con el backbone de 9B. La información pública disponible es escasa (15 descargas, 0 likes, sin pipeline declarado ni idiomas especificados), por lo que muchas especificaciones quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con backbone Qwen3.5-9B y ocho conjuntos de proyectores, routers y expertos por modalidad |
| Parametros totales | 9.549.427.708 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el runtime devuelve una variable `context_length`, pero no se publica su valor) |
| Tipos de cuantizacion | no disponible (la referencia de inferencia usa bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (dos shards principales), con torres de visión Qwen y voz Whisper large-v3-turbo incluidas |

## Arquitectura y entrenamiento

UniSense-9B combina el backbone de lenguaje y visión de Qwen3.5-9B con ocho módulos de modalidad específica compuestos por proyectores, routers y expertos. La torre de voz es Whisper large-v3-turbo, reutilizada del upstream de OpenAI. El modelo se carga mediante un runtime propio incluido en el repositorio (`runtime/unisense/model/builder.py`), con una función `load_pretrained_model` que devuelve tokenizador, modelo, procesador de imagen, longitud de contexto y procesador de voz. El entorno de referencia es Python 3.10 y PyTorch 2.10.0, con versiones de Transformers fijadas en `requirements.txt`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). La model card solo describe la arquitectura de alto nivel y el procedimiento de carga.

## Capacidades

- Generación de texto condicionada por ocho modalidades de sensor: profundidad, nubes de puntos, tacto, IMU, imágenes térmicas, radar, movimiento y olores.
- Comprensión multimodal más allá de imagen y texto, orientada a señales físicas de robótica y percepción.
- Procesamiento de voz mediante la torre Whisper large-v3-turbo incluida en el repositorio.
- Procesamiento de imagen mediante la torre de visión de Qwen3.5-9B.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo thinking, visión, audio u otras capacidades especiales: solo se documentan las modalidades de sensor y la torre de voz; no se menciona un modo thinking explícito.

## Casos de uso

- Robótica de manipulación: el modelo puede interpretar señales táctiles y de IMU junto con nubes de puntos para generar descripciones del estado de agarre o instrucciones de alto nivel, gracias a sus expertos específicos por modalidad.
- Inspección térmica industrial: a partir de imágenes térmicas, generar informes textuales de anomalías en equipos o componentes, usando la ruta de experto térmico del modelo.
- Percepción con radar en automoción o drones: convertir lecturas de radar en descripciones textuales de obstáculos y entorno, adecuado por la ruta de modalidad radar.
- Análisis de olores en control de calidad: clasificar y describir señales de sensores de gas u olor en procesos alimentarios o medioambientales mediante la ruta de olores.
- Reconstrucción y descripción de escenas 3D: procesar nubes de puntos y mapas de profundidad para generar resúmenes textuales de geometría y objetos, útil en gemelos digitales.
- Asistentes de voz en entornos con sensores: combinar la torre Whisper large-v3-turbo con señales inerciales o de movimiento para interfaces conversacionales en dispositivos wearable.
- Investigación en fusión de modalidades: servir como base para experimentos de integración de sensores heterogéneos gracias a su arquitectura de routers y expertos por modalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19-20 GB solo para pesos (9.549 millones de parámetros × 2 bytes), más overhead de activaciones y de las torres de visión y voz.
- El repositorio completo ocupa 21,6 GB, por lo que se recomienda al menos 24 GB de VRAM para bf16.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) como mínimo ajustado.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ), por lo que no se puede confirmar su funcionamiento en GPU consumer de 12-16 GB.
- Opciones de despliegue: el runtime propio incluido en el repositorio (`unisense.model.builder.load_pretrained_model`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniSense-9B | 9.549 M | no disponible | Texto, visión, voz y ocho modalidades de sensor | Apache 2.0 | Hugging Face (15 descargas) |
| Qwen3.5-9B (base) | ~9B | no disponible | Texto y visión | no disponible en esta ficha | Hugging Face |
| Whisper large-v3-turbo (componente) | no disponible | no disponible | Voz | no disponible en esta ficha | Hugging Face |
| Alternativas de comprensión de sensores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoría. La comparación se limita a parámetros, licencia y modalidades.

## Limitaciones y advertencias

- Información pública muy escasa: sin benchmarks, sin idiomas declarados, sin pipeline definido y con solo 15 descargas, lo que dificulta evaluar su calidad en producción.
- Riesgo de alucinación no cuantificado; al ser un modelo generativo de 9B, es esperable en tareas de descripción de sensores.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponibles; el runtime expone `context_length` pero no se publica su valor.
- Requiere el runtime propio del repositorio y versiones específicas de dependencias (Python 3.10, PyTorch 2.10.0), lo que puede complicar la integración con stacks estándar.
- Licencia Apache 2.0 permite uso comercial, pero las licencias upstream de Qwen3.5-9B y Whisper large-v3-turbo deben revisarse en el directorio `licenses/` del repositorio.
- No se documentan cuantizaciones, por lo que el despliegue en hardware limitado no está soportado oficialmente.
- Modelo reciente (creado en octubre de 2026, actualizado en diciembre de 2026) y con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Christinexx/Unisense
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
