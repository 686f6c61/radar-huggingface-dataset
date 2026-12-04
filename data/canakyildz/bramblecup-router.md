# canakyildz/bramblecup-router

## Resumen

Bramblecup-router es un conjunto de dos adaptadores LoRA (bajo rango) entrenados sobre el modelo base Qwen3.5-0.8B en cuantización 4-bit para MLX, orientados a una tarea de clasificación de texto muy concreta: enrutar un mensaje de soporte de una tienda de café ficticia llamada Bramblecup a una de ocho colas de atención (shipping, returns, equipment, subscription, billing, brewing, wholesale o urgent). Lo desarrolla el usuario canakyildz como ejemplo didáctico del curso *Machine Learning for AI Engineers*, y no está pensado para tráfico real de clientes.

El sistema se compone de dos adaptadores complementarios: `queues/`, que elige la cola e incluye la cola de wholesale, y `urgent-guard/`, que responde únicamente a la pregunta binaria de si un mensaje es urgente y tiene prioridad sobre la decisión de `queues/`. Un script `routing.py` orquesta ambos y añade dos reglas de negocio: todo mensaje urgente y toda respuesta con confianza inferior al 90% se deriva a una persona.

Es relevante como caso práctico de composición de adaptadores LoRA pequeños sobre un modelo de 0,8B de parámetros para una tarea de enrutamiento con umbral de confianza y derivación humana, con un conjunto de evaluación propio y una comparación A/B frente a una versión anterior. El repositorio está vacío de pesos en el momento de la consulta (tamaño 0.0 GB) y no registra descargas ni likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen3.5-0.8B) |
| Parámetros totales | no disponible (adaptadores LoRA de rango 8 sobre 16 capas; el modelo base tiene 0,8B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | base en 4-bit (MLX); adaptadores en precisión nativa MLX |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | adaptadores MLX (librería mlx-lm); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-0.8B en versión MLX 4-bit de la organización mlx-community. Sobre él se aplican dos adaptadores LoRA de rango 8 en 16 capas, entrenados con mlx-lm 0.32.2. El adaptador `queues/` se entrenó con 1.423 mensajes etiquetados (los 1.391 del curso más 32 ejemplos de wholesale redactados a partir de una guía de etiquetado), durante 300 pasos, con tamaño de lote 4, tasa de aprendizaje 1e-5, semilla 0 y enmascaramiento del prompt. El adaptador `urgent-guard/` usa exactamente los mismos hiperparámetros sobre los 1.391 mensajes originales, anteriores a la existencia de la cola wholesale.

La innovación técnica principal no está en la arquitectura, sino en la composición: separar la detección de urgencia en un adaptador independiente evita que el reentrenamiento de `queues/` (con solo 32 ejemplos de wholesale) altere de forma inestable el comportamiento de urgencia. El script `routing.py` aplica además un umbral de confianza del 90% para derivar a una persona. No se documenta uso de RLHF, DPO ni datos sintéticos adicionales.

## Capacidades

- Clasificación de texto en ocho categorías de cola de soporte: shipping, returns, equipment, subscription, billing, brewing, wholesale y urgent.
- Detección binaria de urgencia mediante un adaptador dedicado que prevalece sobre la clasificación de cola.
- Salida estructurada con la cola asignada, el nivel de confianza (`sure`) y la marca `to_person` para derivación humana.
- Enrutamiento con umbral de confianza: cualquier respuesta por debajo del 90% se envía a una persona.
- Funcionamiento local en Apple Silicon mediante MLX, con un consumo aproximado de 2 GB de memoria.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido; es un clasificador, no un generador de propósito general.
- Capacidad multilingüe limitada al inglés y a mensajes cortos de soporte.

## Casos de uso

- Enrutamiento de tickets de soporte en una tienda de comercio electrónico: el adaptador `queues/` asigna cada mensaje entrante a una de las ocho colas y el script entrega la etiqueta junto con la confianza, lo que permite automatizar el triaje de primer nivel.
- Derivación prioritaria de incidencias críticas: el adaptador `urgent-guard/` detecta mensajes como un hervidor que echa chispas y los marca como urgentes aunque `queues/` hubiera elegido otra cola, garantizando escalado inmediato.
- Gestión de cuentas de wholesale: la cola específica de wholesale, añadida con 32 ejemplos, permite separar consultas de mayoristas del resto del tráfico sin reentrenar el detector de urgencia.
- Filtro de calidad con derivación humana: el umbral del 90% de confianza convierte el sistema en un mecanismo de human-in-the-loop que solo escala a agentes las decisiones dudosas.
- Prototipado y docencia: sirve como ejemplo reproducible de entrenamiento de adaptadores LoRA con mlx-lm, evaluación con un gate de 32 pruebas y comparación A/B entre versiones.
- Experimentación local en portátiles Apple: al requerir unos 2 GB de memoria y ejecutarse con MLX, permite iterar sobre el pipeline de enrutamiento sin GPU dedicada.
- Base para un clasificador de intenciones propio: la receta (LoRA rango 8, 300 pasos, prompt enmascarado, adaptador de guardia separado) es reutilizable en otros dominios de soporte con pocos datos etiquetados.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| Gate del curso (32 pruebas) | 32 superadas, 1 brecha conocida ("Cancel my order" va a subscription en lugar de shipping) |
| Validación de 200 mensajes | 182 correctos (91,0%) |
| 260 mensajes de noviembre no vistos (80 de wholesale) | 73 de 80 wholesale detectados; 90,6% de los 180 mensajes habituales correctos; los 7 mensajes urgentes derivados a persona |
| Prueba A/B (asignación aleatoria por mensaje) | Router actual: 111 de 123 correctos (90,2%); versión anterior: 85 de 137 (62,0%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un clasificador de dominio específico y no de un modelo generativo de propósito general.

## Requisitos de hardware

- Memoria estimada: unos 2 GB para cargar el modelo base 4-bit y ambos adaptadores.
- Hardware: Mac con chip Apple (MLX); no se documenta soporte para CUDA ni CPU x86.
- GPU dedicadas (A100, H100, RTX 4090): no aplica en la configuración publicada; el pipeline está atado a MLX.
- GPU de consumo: funciona en cualquier Mac con Apple Silicon dentro de los 2 GB de memoria indicados.
- Opciones de despliegue: mlx-lm y el script `routing.py` incluido en el repositorio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bramblecup-router (este) | LoRA sobre 0,8B | no disponible | Clasificación de soporte en 8 colas + urgencia | Apache 2.0 | Hugging Face, MLX |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | Generación de texto general | Apache 2.0 | Hugging Face, múltiples formatos |
| Clasificadores de intenciones tipo BERT small | ~0,1B | 512 tokens | Clasificación de texto | variable | Hugging Face |
| Enrutadores basados en LLM grande con prompt | 7B+ | variable | Clasificación zero-shot | variable | Hugging Face |

La comparación directa con alternativas es limitada porque no se dispone de datos de rendimiento de los modelos comparables en la información proporcionada. La ventaja diferencial de este sistema es la separación en dos adaptadores con regla de prioridad y umbral de confianza, junto con un conjunto de evaluación propio y una prueba A/B documentada.

## Limitaciones y advertencias

- Modelo didáctico: la tienda Bramblecup y todos sus mensajes son ficticios; no está validado para tráfico real de clientes.
- La cola wholesale cuenta con solo 32 ejemplos de entrenamiento, por lo que su resultado varía mucho al reentrenar; de ahí la separación del adaptador de urgencia.
- Error conocido: "Cancel my order" se clasifica como subscription en lugar de shipping.
- Solo inglés y solo mensajes cortos de soporte; no se ha evaluado con textos largos ni conversaciones multi-turno.
- Riesgo de alucinación en la etiqueta: al ser un clasificador, puede asignar una cola incorrecta con alta confianza si el mensaje se aleja de la distribución de entrenamiento.
- Sesgos conocidos: no se documentan análisis de sesgo; el conjunto de datos es pequeño y redactado por el autor a partir de una guía de etiquetado.
- Licencia Apache 2.0, que permite uso comercial, pero el autor desaconseja explícitamente su uso en producción real.
- El repositorio aparece con 0.0 GB de tamaño y sin descargas, por lo que la disponibilidad efectiva de los pesos debe verificarse antes de integrarlo.
- Dependencia de MLX y Apple Silicon: no hay ruta documentada para despliegue en servidores Linux con GPU.

## Enlaces

- Hugging Face: https://huggingface.co/canakyildz/bramblecup-router
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-0.8B-MLX-4bit
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-lm (versión 0.32.2 citada): https://github.com/ml-explore/mlx-lm
- Curso *Machine Learning for AI Engineers*: no disponible
