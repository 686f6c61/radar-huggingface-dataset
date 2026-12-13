# Lawless1987/threefold

## Resumen

Threefold (también referido como L-lens) es un aparato experimental de observabilidad y procedencia para sistemas de IA, publicado por el usuario Lawless1987 en Hugging Face bajo licencia Apache-2.0. No es un modelo de lenguaje entrenado, sino un conjunto de herramientas, scripts y convenciones que orquestan mediciones de interpretabilidad mecanicista sobre un modelo sujeto, en este caso GPT-2 small de OpenAI. El paquete integra el Jacobian Lens de Anthropic (`anthropics/jacobian-lens`) sin modificarlo y añade una capa propia de empaquetado, hashing y vinculación de artefactos.

El problema que aborda es la trazabilidad de las mediciones de interpretabilidad: cada tarea completada genera tres patas bajo un mismo `task_id` (Tombstone, Covenant y Lens) y, si alguna falla o no concuerdan, la tríada se considera fallida. Esto convierte a Threefold en un mecanismo de procedencia reproducible más que en un modelo generativo.

Es relevante para investigadores de interpretabilidad mecanicista que necesiten registrar, hashear y verificar capturas del flujo residual de un transformer, con garantías de integridad criptográfica sobre los arrays crudos y sobre los artefactos derivados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; es un aparato de observabilidad sobre el Jacobian Lens de Anthropic aplicado a GPT-2 small |
| Parámetros totales | No disponible (depende del modelo sujeto; por defecto GPT-2 small) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitada por el modelo sujeto GPT-2 small, 1024 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica; artefactos en JSON y NPZ (`jlens_snapshot.json`, `jlens_raw.npz`, `jlens_vocab.json`, `llens.json`) |

## Arquitectura y entrenamiento

Threefold no entrena ningún modelo. Su arquitectura es un pipeline de tres patas: Tombstone (registro de ejecución append-only en `tombstone/tombstone.md`), Covenant (memorias estructuradas escritas por `ai_memory_system` del proyecto covenant, con entradas `task-<id>`, `jlens-<id>` y `llens-<id>`) y Lens (mediciones JLens y capa L-lens). Cada pata comparte un `task_id` y la tríada se valida con `triad/verify_triad.py`; no existe ruta de degradación.

La capa L-lens envuelve el Jacobian Lens: `jlens_snapshot.py` ejecuta `jlens.JacobianLens.apply` con los valores por defecto del upstream (todas las capas ajustadas y todas las posiciones de token), guardando logits del Jacobian lens, del baseline logit-lens vanilla (`use_jacobian` desactivado) y los logits finales del modelo en las mismas celdas. Para GPT-2 small son 11 capas ajustadas (0–10) en cada posición, con top-10 tokens por celda. `llens.py` consume la captura, calcula hashes canónicos (sha256 de cada array crudo, de cada tensor completo `[positions, vocab]` y del vocabulario) y emite `llens.json`. La única operación aplicada sobre los tensores es `torch.topk`; los hashes de tensores completos se guardan en la sección separada `llens_capture_time` por su tamaño (unos 24 MB por capa a 120 tokens).

## Capacidades

- Medición mecanicista del flujo residual de GPT-2 small mediante el Jacobian Lens de Anthropic, sin modificar la librería upstream.
- Comparación del efecto del transporte jacobiano frente al baseline logit-lens vanilla en las mismas celdas (capa, posición).
- Registro de logits finales del modelo sujeto en las posiciones medidas.
- Empaquetado con hashes sha256 de arrays crudos, tensores completos y vocabulario para verificación de integridad.
- Registro append-only de ejecuciones (Tombstone) con digests `jlens_capture_sha256` y `llens_sha256`.
- Memorias estructuradas persistentes (Covenant) asociadas a cada `task_id`.
- Verificación de tríada mediante `triad/verify_triad.py`, sin ruta de degradación.
- Metadatos completos de entorno: versión de Python, torch, transformers, numpy, plataforma, hilos y semilla.

## Casos de uso

- Auditoría de interpretabilidad reproducible: un equipo de investigación captura mediciones JLens sobre GPT-2 small y conserva hashes de arrays crudos y tensores completos para que terceros verifiquen que los resultados no han sido alterados.
- Trazabilidad de experimentos en laboratorios de mecanicismo: cada ejecución queda vinculada a un `task_id` con tres artefactos concordantes, lo que permite reconstruir qué se midió, con qué versión de la librería y en qué entorno.
- Comparación de métodos de lectura: al guardar simultáneamente logits del Jacobian lens, del baseline logit-lens y del modelo final, se puede cuantificar cuánto aporta el transporte jacobiano frente al unembedding directo en cada capa y posición.
- Docencia y formación: el paquete permite mostrar a estudiantes cómo se estructura una captura de interpretabilidad con integridad criptográfica, usando GPT-2 small por su bajo coste computacional.
- Verificación de cadena de custodia en publicaciones: los digests `jlens_capture_sha256` y `llens_sha256` permiten adjuntar a un paper la prueba de que las figuras derivan de las capturas declaradas.
- Integración en pipelines de observabilidad: el registro Tombstone y las memorias Covenant pueden consultarse programáticamente para monitorizar la consistencia de experimentos repetidos sobre el mismo modelo sujeto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo sujeto por defecto es GPT-2 small, que cabe holgadamente en cualquier GPU consumer (por debajo de 1 GB en fp32).
- GPU recomendadas: no se especifican; cualquier GPU con soporte CUDA para PyTorch es suficiente para GPT-2 small.
- Cabe en GPU consumer: sí, con GPT-2 small como sujeto. Con modelos sujeto mayores, el coste crece con el tamaño del modelo y con el número de capas y posiciones medidas.
- Opciones de despliegue: ejecución directa con Python, PyTorch y Transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los campos `timing.model_load_s`, `apply_jacobian_s`, `apply_baseline_s` y `total_s` se registran por ejecución, pero no se publican valores concretos.

## Comparativa con modelos similares

| Herramienta | Tipo | Modelo sujeto | Licencia | Enfoque |
|---|---|---|---|---|
| Threefold (L-lens) | Aparato de observabilidad y procedencia | GPT-2 small por defecto | Apache-2.0 | JLens + hashing + tríada |
| Anthropic Jacobian Lens (`anthropics/jacobian-lens`) | Librería de interpretabilidad | Configurable | Apache-2.0 | Transporte jacobiano del flujo residual |
| Logit-lens clásico | Técnica de lectura | Configurable | No aplica | Unembedding directo sin transporte |
| TransformerLens | Librería de interpretabilidad | Múltiples | MIT | Herramientas de activaciones y hooks |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; es un aparato de medición y registro.
- El sujeto no es el agente: por defecto el sujeto es GPT-2 small leyendo el texto de la tarea; el lens no observa al agente que escribió ese texto, y cada captura lo indica en `subject_model.note`.
- No lee pensamientos, creencias ni intenciones, no detecta consciencia y no establece verdad semántica; el propio autor lo explicita.
- La tríada no tiene ruta de degradación: si una pata falla o no concuerda, la tarea se considera fallida, lo que puede dificultar su uso en entornos con tolerancia a fallos.
- El almacenamiento de tensores completos es costoso (unos 24 MB por capa a 120 tokens), por lo que los hashes se calculan en tiempo de captura y se guardan aparte.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto depende de la librería upstream de Anthropic y del modelo sujeto GPT-2 small, cuyas condiciones deben respetarse por separado.
- No se documentan idiomas soportados ni sesgos, al no tratarse de un modelo generativo.
- Información muy limitada sobre rendimiento, latencia y escalado a modelos sujeto distintos de GPT-2 small.

## Enlaces

- Hugging Face: https://huggingface.co/Lawless1987/threefold
- Jacobian Lens de Anthropic (upstream): https://github.com/anthropics/jacobian-lens
- Proyecto covenant: https://github.com/LAWLESS1987/covenant
- Modelo sujeto por defecto (GPT-2 small): https://huggingface.co/openai-community/gpt2
