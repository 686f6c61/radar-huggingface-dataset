# namazifard/TTM-Qwen3-8B

## Resumen

TTM-Qwen3-8B es un adaptador LoRA (formato PEFT) publicado por el autor namazifard sobre el modelo base Qwen/Qwen3-8B. Forma parte del proyecto CoTWatch, cuyo objetivo es monitorizar cadenas de razonamiento (chain-of-thought) mediante "oráculos de activación". TTM actúa como lector: recibe la pregunta y, en forma de texto, las mismas posiciones que lee el componente MonitorAO, y devuelve una respuesta especializada en las preguntas del conjunto CoTWatch.

El adaptador se entrenó con los mismos ejemplos de monitorización y robustez que MonitorAO y está pensado como pieza de un sistema de supervisión de razonamiento, no como un modelo de propósito general. El autor advierte explícitamente de que el lector está especializado en las preguntas de CoTWatch y no generaliza a preguntas no vistas (held-out). El repositorio ocupa 1,4 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-8B (transformer decoder-only) |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA cargado mediante `peft.PeftModel` sobre `Qwen/Qwen3-8B`, un transformer decoder-only de 8.000 millones de parámetros. El adaptador no modifica la arquitectura del modelo base: añade matrices de bajo rango entrenadas para una tarea concreta de lectura de posiciones de activación.

El entrenamiento se realizó con los mismos ejemplos de monitorización y robustez empleados para MonitorAO, dentro del proyecto CoTWatch (arXiv:2612.30946). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal del proyecto es el uso de "oráculos de activación" como monitores de cadenas de razonamiento: TTM lee la pregunta junto con las posiciones de activación que MonitorAO selecciona, presentadas como texto.

## Capacidades

- Lectura y respuesta a preguntas del conjunto CoTWatch a partir de la pregunta y de posiciones de activación serializadas como texto.
- Monitorización de cadenas de razonamiento en el contexto del sistema CoTWatch (componente lector junto a MonitorAO).
- Integración con el ecosistema Hugging Face Transformers y PEFT mediante `PeftModel.from_pretrained`.
- Capacidades de generación de texto, razonamiento, código o matemáticas heredadas del modelo base Qwen3-8B, aunque el adaptador está especializado en la tarea de lectura de CoTWatch.
- Soporte de tool calling, agentes y modo thinking: no disponible de forma específica para el adaptador; depende del modelo base.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Monitorización de cadenas de razonamiento en investigación: TTM se usa como lector dentro del pipeline CoTWatch para interpretar las posiciones de activación que MonitorAO identifica en la traza de razonamiento de un modelo, permitiendo detectar patrones anómalos en el proceso de pensamiento.
- Evaluación de robustez de monitores de CoT: el adaptador se entrenó con ejemplos de robustez, por lo que sirve para reproducir los experimentos de CoTWatch sobre el dataset publicado por el autor.
- Reproducción de resultados del paper arXiv:2612.30946: cargando el adaptador sobre Qwen3-8B se pueden replicar las evaluaciones descritas en el artículo con el código del repositorio GitHub.
- Análisis de activaciones internas en modelos de lenguaje: investigadores que estudian interpretabilidad pueden usar TTM como sonda textual sobre posiciones concretas de la red.
- Prototipado de sistemas de supervisión de agentes: en un pipeline que genere cadenas de razonamiento, TTM puede actuar como componente de lectura para auditar el proceso antes de emitir la respuesta final.
- Experimentos de alineación y seguridad: como lector especializado en trazas de pensamiento, puede integrarse en estudios sobre detección de razonamiento no deseado, siempre limitado a las preguntas del conjunto CoTWatch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 1,4 GB en disco; el modelo base Qwen3-8B requiere aproximadamente 16 GB en FP16 o en torno a 5-6 GB en cuantización de 4 bits (estimación estándar para un modelo de 8B, no confirmada en la información disponible).
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia en FP16; GPUs consumer con 8-12 GB para cuantización de 4-8 bits.
- Cabe en GPU consumer: sí, con cuantización, en tarjetas como RTX 3090, RTX 4090 o RTX 4070 Ti (12 GB o más).
- Opciones de despliegue: Transformers con PEFT (método indicado en la model card); vLLM, llama.cpp, Ollama o TGI no están confirmados para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TTM-Qwen3-8B | Adaptador LoRA sobre 8B | No disponible | Apache 2.0 | safetensors (PEFT) | Lector especializado en CoTWatch |
| Qwen/Qwen3-8B | 8B | No disponible | Apache 2.0 | safetensors | Modelo base, propósito general |
| MonitorAO | No disponible | No disponible | No disponible | No disponible | Componente monitor del mismo proyecto CoTWatch |

No se dispone de información sobre otros adaptadores comparables de la misma categoría (lectores de activaciones para monitorización de CoT).

## Limitaciones y advertencias

- El autor advierte de que el lector está especializado en las preguntas de CoTWatch y no transfiere a preguntas no vistas (held-out); su uso fuera del conjunto de entrenamiento no está garantizado.
- No es un modelo de propósito general: no debe emplearse como sustituto de Qwen3-8B en tareas abiertas de generación, código o razonamiento.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un adaptador especializado, el riesgo en dominios fuera de CoTWatch es alto.
- Limitaciones de contexto e idioma: no disponibles; dependen del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador solo es funcional junto a Qwen3-8B, cuya licencia también debe respetarse.
- Caveat para producción: el repositorio tiene 49 descargas y 0 likes, y el pipeline no está definido; se trata de un artefacto de investigación, no de un modelo listo para producción.
- El adaptador requiere cargar primero el modelo base Qwen3-8B y aplicar el LoRA con PEFT; no es autocontenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namazifard/TTM-Qwen3-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset CoTWatch: https://huggingface.co/datasets/namazifard/CoTWatch
- Código del proyecto: https://github.com/namazifard/cotwatch
- Paper (arXiv): https://arxiv.org/abs/2612.30946
