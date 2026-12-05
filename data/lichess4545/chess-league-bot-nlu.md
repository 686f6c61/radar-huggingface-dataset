# Lichess4545/chess-league-bot-nlu

## Resumen

Chess league bot NLU es un modelo de comprensión del lenguaje natural (NLU) especializado en la gestión de ligas de ajedrez sobre Zulip, desarrollado por el proyecto Lichess4545. No es un modelo generativo al uso: parte de SmolLM2-135M y sustituye su cabeza de vocabulario por un conjunto de cabezas entrenadas para dos tareas concretas: clasificación de intenciones de comandos dirigidos al bot y extracción de franjas horarias en conversaciones de emparejamiento entre jugadores.

El modelo resuelve un problema acotado pero crítico para la automatización de la liga: interpretar mensajes como "ping me when knight42 starts" (comando `tell`, evento `starts`, argumento `player: knight42`) o secuencias de mensajes donde dos jugadores negocian horarios y el bot debe distinguir quién ofrece una hora, quién la acepta y quién se retracta. Toda la lógica de lectura está implementada en `reader.py`, unas 200 líneas de PyTorch que sirven de referencia.

Es relevante por su enfoque de ingeniería: un modelo pequeño (136 millones de parámetros) con cabezas especializadas, entrenado sobre un dataset completamente sintético, empaquetado también en ONNX con caché para lectura incremental de hilos. Su licencia AGPL-3.0 condiciona su uso en productos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (LlamaModel), 30 capas, hidden size 576, con cabezas de clasificación y pointer añadidas |
| Parametros totales | 136.214.864 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no se documenta; el trunk es SmolLM2-135M) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y ONNX) |
| Idiomas soportados | en (inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de SmolLM2-135M. El trunk es un `LlamaModel` de 30 capas con tamaño oculto 576. Sobre él se montan cabezas ligeras: una para etiquetado de tokens (`time_tags` con etiquetas outside/begins/inside para hilos; `arguments` con begins/inside por cada argumento para comandos), una para clasificación de intenciones en el último token, una para eventos de comando y una cabeza tipo pointer con MLP (linear, GELU, linear) que decide si cada hora mencionada en un hilo fue ofrecida, aceptada o retirada.

Las cabezas leen una representación agregada `S = LayerNorm(Σ softmax(mix)[l] · hidden[l])`, es decir, una mezcla aprendida de los estados ocultos de las 31 posiciones (embeddings, salidas de capas 1 a 29 y salida de la capa 30 tras RMSNorm final). El etiquetado de tokens usa una ventana de lookahead de 4 tokens (`ahead(t) = min(t + 4, último token del mensaje)`). El entrenamiento se realizó sobre el dataset `Lichess4545/chess-league-bot-nlu`, completamente sintético; no se detalla en la información disponible el número de tokens, la composición exacta ni si hubo RLHF o DPO. Los detalles de entrenamiento están en `training.json` del repositorio.

Una innovación destacable es el preprocesado: cada mensaje se translitera a ASCII con anyascii 0.3.3 antes de tokenizar, manteniendo el mapeo de offsets para devolver los spans sobre el texto original. Además, la versión ONNX incorpora caché para leer un hilo mensaje a mensaje.

## Capacidades

- Clasificación de intenciones de comandos dirigidos al bot (por ejemplo `tell`), con confianzas vía softmax.
- Detección de eventos de notificación asociados a un comando (por ejemplo `starts`).
- Extracción de spans de argumentos en comandos (por ejemplo `player: knight42`).
- Etiquetado de franjas horarias en mensajes de un hilo (outside, begins, inside).
- Resolución de actos de habla sobre horarios en conversaciones de emparejamiento: oferta, aceptación y retirada.
- Lectura incremental de hilos mediante la versión ONNX con caché.
- Procesamiento de mensajes en inglés, normalizados a ASCII.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo de NLU acotado.

## Casos de uso

- Automatización del bot de liga en Zulip: interpretar comandos como "ping me when knight42 starts" y despachar la acción correspondiente (`tell`, evento `starts`, jugador `knight42`) sin intervención humana.
- Gestión de emparejamientos y horarios: leer hilos entre dos jugadores y determinar qué horas se ofrecieron, cuáles se aceptaron y cuáles se retiraron, para actualizar el calendario de la liga automáticamente.
- Notificaciones dirigidas: extraer el jugador y el evento de una petición de aviso y suscribir al usuario al evento correcto en el backend del bot.
- Moderación asistida de hilos: detectar mensajes que contienen propuestas de horario y enrutarlos a un flujo de confirmación, reduciendo la carga manual de los organizadores.
- Integración en pipelines de CI del propio bot: al ser un modelo pequeño y con versión ONNX, puede ejecutarse en el mismo contenedor que el bot sin GPU dedicada, con pruebas de regresión sobre el split de test del dataset.
- Extracción de entidades temporales en dominios acotados: reutilizar las cabezas de etiquetado de tiempos para otros flujos de programación de partidas (torneos, retos) dentro de la comunidad Lichess4545.
- Despliegue en entornos con recursos limitados: con 136 millones de parámetros y pesos en safetensors de 1,4 GB de repositorio, cabe en CPU y en GPUs de consumo para inferencia de baja latencia en un bot de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `evaluation/test.json` con las puntuaciones sobre el split de test del dataset, pero sus valores no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 136 millones de parámetros, en fp32 ocupa aproximadamente 0,55 GB de pesos y en fp16 alrededor de 0,27 GB, más overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: PyTorch con `reader.py` (referencia oficial), ONNX Runtime con los modelos `onnx/model.onnx`, `onnx/tags.onnx` y `onnx/answers.onnx`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chess league bot NLU | 136 M | no disponible | NLU de comandos y horarios de ajedrez | AGPL-3.0 | Hugging Face |
| SmolLM2-135M (base) | 135 M | 8.192 tokens (según su model card pública) | Generación de texto general | Apache-2.0 | Hugging Face |
| Modelos de clasificación de intenciones genéricos (p. ej. DistilBERT) | ~66 M | 512 tokens | Clasificación de intenciones | Apache-2.0 | Hugging Face |

La comparación con SmolLM2-135M es la más directa: comparten trunk, pero el modelo de Lichess4545 sustituye la cabeza generativa por cabezas de NLU y está especializado en un dominio muy concreto. Frente a clasificadores genéricos tipo DistilBERT, ofrece etiquetado de spans y resolución de actos de habla sobre horarios, a costa de una licencia copyleft y de un dominio de aplicación mucho más estrecho.

## Limitaciones y advertencias

- Dominio muy restringido: solo entiende comandos del bot de Lichess4545 y conversaciones de emparejamiento; fuera de ese contexto sus salidas no son fiables.
- Idioma: entrenado únicamente en inglés y sobre texto transliterado a ASCII; otros idiomas o caracteres no normalizados pueden degradar el rendimiento.
- Dependencia estricta del preprocesado: hay que transliterar con anyascii 0.3.3, eliminar bloques de cita de Zulip, tokenizar cada mensaje por separado y mapear offsets; desviarse de este pipeline invalida los spans.
- Requiere transformers 5 o superior: versiones anteriores leen mal la configuración de RoPE del trunk.
- Dataset completamente sintético: posible brecha entre la distribución sintética y el lenguaje real de los jugadores, con riesgo de errores en expresiones coloquiales o formatos horarios no vistos.
- Licencia AGPL-3.0: el uso en servicios en red puede obligar a liberar el código derivado; revisar implicaciones antes de integrarlo en productos comerciales.
- Riesgo de alucinación estructural: al ser un modelo discriminativo con cabezas, puede asignar intenciones o spans con alta confianza a mensajes ambiguos; conviene aplicar umbrales sobre las probabilidades.
- Sin datos publicados de benchmarks ni de latencia; la evaluación debe hacerse con `evaluation/test.json` y con pruebas propias antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lichess4545/chess-league-bot-nlu
- Dataset: https://huggingface.co/datasets/Lichess4545/chess-league-bot-nlu
- Código del modelo: https://github.com/mgoldio/chess-league-bot-nlu
- Bot arboters: https://github.com/Lichess4545/arboters
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- anyascii: https://github.com/anyascii/anyascii
- uv: https://docs.astral.sh/uv/
