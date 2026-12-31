# agentscope-ai/Piccolo1.5-9B

## Resumen
Piccolo1.5-9B es un modelo visión-lenguaje de decisión (decision model) para agentes, desarrollado por AgentScope (agentscope-ai). No genera texto libre: recibe una pregunta junto con un contexto (una conversación, un documento o una captura de pantalla) y puntúa de forma conjunta las respuestas candidatas, devolviendo una probabilidad para cada opción. El agente puede usar esas probabilidades para elegir una herramienta, seleccionar el contexto relevante o comprobar que aparece en pantalla.

El modelo tiene 9,41B de parámetros y se basa en la arquitectura `PiccoloLoopModel`, derivada de Qwen3.5, con 32 capas de lenguaje y 27 capas de visión. Para una pasada de puntuación con imagen ejecuta 40 llamadas de capa de lenguaje y 28 de visión, ya que la revisión por defecto (`main`) reutiliza los pesos de bloques seleccionados ejecutándolos dos veces. El límite del procesador es de 262.144 tokens por pregunta codificada, incluyendo plantilla e imagen.

Su interés actual radica en un enfoque poco habitual: en lugar de forzar a un LLM generativo a elegir entre herramientas mediante prompt engineering, expone la decisión como una distribución de probabilidad explícita. Los pesos se distribuyen en BF16 bajo licencia Apache 2.0, con soporte de inglés y chino, y un modelo de atención híbrido en el que las capas de atención completa son bidireccionales mientras las capas Gated DeltaNet permanecen causales.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `PiccoloLoopModel` basada en Qwen3.5; híbrida con capas de atención completa bidireccional y capas Gated DeltaNet causales |
| Parámetros totales | 9,41B (9.409.813.744 según metadatos del Hub) |
| Parámetros activos | No disponible (no se describe como MoE) |
| Longitud de contexto | Límite del procesador: 262.144 tokens por pregunta codificada (incluyendo plantilla y tokens de imagen) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, 4 shards, 18,82 GB) |

## Arquitectura y entrenamiento
La arquitectura `PiccoloLoopModel` se describe como basada en Qwen3.5, con 32 capas físicas de lenguaje y 27 capas de visión. En la pasada de puntuación con imagen se ejecutan 40 llamadas de capa de lenguaje y 28 de visión, un patrón de loop con pesos compartidos en el que bloques seleccionados se ejecutan dos veces. Durante el scoring, las capas de atención completa pueden leer todo el prompt en ambas direcciones, mientras que las capas Gated DeltaNet permanecen causales. El procesador rechaza entradas que superen su límite de 262.144 tokens en lugar de truncarlas.

Se ofrece una revisión alternativa `no-loop` que carga `PiccoloModel` con los mismos pesos y ejecuta cada capa una sola vez, útil para despliegues con menor coste computacional por pasada. No se ha publicado en la model card información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni detalles del proceso de ajuste de visión.

## Capacidades
- Puntuación de respuestas candidatas (choice, noul y presumiblemente tipos análogos) devolviendo una distribución de probabilidad normalizada sobre las opciones suministradas.
- Toma de decisión sobre llamada a herramientas: ordena herramientas candidatas para el siguiente paso del agente.
- Comprensión de imágenes: permite preguntar por el contenido de capturas de pantalla, facturas u otros documentos visuales enlazados mediante `assets` y `state`.
- Comprensión de contexto largo por conversación o documento gracias al límite de 262.144 tokens del procesador.
- Atención bidireccional en las capas de atención completa, lo que permite lectura global del prompt al evaluar opciones.
- Interfaz de integración con `AutoProcessor` y `AutoModel` de Transformers bajo `trust_remote_code=True`.
- Idiomas soportados: inglés y chino.
- No soporta `model.generate()`: no es un modelo generativo en el sentido habitual.

## Casos de uso
- Orquestación de agentes con selección de herramientas: el agente expone las herramientas disponibles como opciones y usa la distribución devuelta por Piccolo para elegir la siguiente acción, añadiendo una opción de fallback como `ask_user` cuando ninguna opción sea adecuada.
- Automatización de tareas de calendario o correo: dado un estado y una instrucción ("encuentra hueco libre sin reservar"), el modelo ordena opciones como `list_events`, `create_event` o `send_invite`, y la aplicación decide si actúa.
- Verificación de contenidos en pantalla: con una captura como `assets`, preguntas tipo noul ("¿la factura muestra el total a pagar?") permiten a agentes comprobar estados de interfaz o documentos antes de continuar un flujo.
- Cribado de contexto en pipelines RAG: piccolo puede puntuar fragmentos como candidatos a ser seleccionados para la siguiente etapa del pipeline, aprovechando el contexto de 262.144 tokens.
- Enrutamiento de conversaciones multi-turno: con estado conversacional largo, el modelo puede decidir la siguiente acción de un asistente (consultar historial, buscar en base de conocimiento, escalar a humano) sin necesidad de generar texto.
- Validación previa en procesos documentales: modelo puede responder a preguntas de tipo sí/no o elección sobre imágenes de facturas, albaranes o formularios para alimentar una cola de revisión humana.
- Control de interfaces de usuario en agentes visuales: dado un screenshot y una instrucción, el modelo puntúa opciones de acción antes de ejecutar clics o envíos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 18,8 GB solo para pesos, más activaciones; se recomienda al menos 24 GB de VRAM en BF16.
- GPU recomendadas: A100 40/80 GB, H100, L40S y GPUs de consumo con 24 GB (por ejemplo RTX 4090 o RTX 3090) siempre que quepan las activaciones en BF16.
- Ejecución en CPU: la model card indica que es posible en CPU con memoria suficiente, aunque sin cifras de latencia.
- Opciones de despliegue: la referencia oficial utiliza `transformers` 5.19.0 con PyTorch 2.11 en Python 3.12 y `trust_remote_code=True`. No se mencionan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Revisión `no-loop`: ejecuta cada capa una vez, por lo que el coste por pasada es menor que en `main`.

## Comparativa con modelos similares
No disponible: la model card y los metadatos no incluyen comparativas con modelos de decisión o visión-lenguaje comparables.

## Limitaciones y advertencias
- Es un modelo de decisión, no un generador: no soporta `model.generate()` y todas las respuestas se obtienen como distribuciones sobre opciones predefinidas.
- Las probabilidades devueltas son relativas a las opciones suministradas: si el conjunto de candidatos está mal diseñado, la decisión será incorrecta aunque la distribución sea consistente; conviene incluir una opción de fallback.
- El procesador rechaza entradas por encima de 262.144 tokens en lugar de truncar; hay que gestionar el recorte en la aplicación.
- No se han publicado resultados de benchmarks, por lo que el rendimiento cuantitativo no es verificable con datos oficiales.
- Idiomas limitados a inglés y chino; no hay evidencia de rendimiento en castellano.
- Requiere `trust_remote_code=True`, ya que usa código personalizado; conviene revisar los ficheros Python antes de habilitarlo.
- Solo se publican pesos en BF16; no hay versiones cuantizadas GGUF ni recetas para servidores de inferencia habituales.
- Licencia Apache 2.0: uso comercial permitido, sin restricciones específicas indicadas en la información disponible.
- Sesgos y riesgo de alucinación: no documentados en la model card; al ser un modelo de decisión supervisada, las salidas son distribuciones sobre opciones y no afirmaciones libres, pero pueden verse sesgadas por la composición del entrenamiento no publicada.

## Enlaces
- Hugging Face: https://huggingface.co/agentscope-ai/Piccolo1.5-9B
- Repositorio del proyecto en GitHub: https://github.com/agentscope-ai/Piccolo
- Decision Playground: https://decisionplayground.agentscope.io/
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
- Revisión `no-loop`: https://huggingface.co/agentscope-ai/Piccolo1.5-9B/tree/no-loop
