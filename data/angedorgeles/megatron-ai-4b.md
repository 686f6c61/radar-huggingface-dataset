# angedorgeles/MeGaTron-AI-4B

## Resumen

MeGaTron AI 4B (version 2.0) es una copia íntegra y renombrada de Qwen/Qwen3-4B, publicada por el usuario angedorgeles en Hugging Face con fines personales. No incorpora entrenamiento, ajuste fino ni fusión de pesos: los 4.022.468.096 parámetros (aproximadamente 4,02 mil millones) son exactamente los del modelo original de Qwen (Alibaba), verificados por MD5 en los tres shards safetensors que suman unos 7,6 GB.

El interés técnico de esta ficha radica en que el modelo es funcionalmente idéntico a Qwen3-4B, un LLM conversacional de la familia Qwen3 basado en arquitectura transformer causal con decodificación autoregresiva, muy utilizado en entornos con recursos limitados por su equilibrio entre tamaño y capacidades. Su relevancia ahora es sobre todo documental y de cumplimiento: sirve de ejemplo de redistribución derivada bajo Apache 2.0 y de por qué la copia de pesos no aporta capacidad nueva, sino solo un cambio de denominación.

Al tratarse de una copia sin modificar, toda la información técnica, de entrenamiento y de capacidades hereda directamente la de Qwen3-4B; la model card del depósito no aporta detalles adicionales sobre dataset, tokenización, contexto ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal autoregresivo (Qwen3ForCausalLM, model_type qwen3) |
| Parametros totales | 4.022.468.096 (aprox. 4,02B) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards; 7,6 GB en bfloat16, ~8 GB de repo) |

## Arquitectura y entrenamiento

La arquitectura declarada es la de Qwen3-4B: un transformer causal para generación de texto con `architectures: Qwen3ForCausalLM` y `model_type: qwen3`, compatible con la librería `transformers`. Los pesos ocupan 8,04 GB en bfloat16, lo que coincide con los ~4,02 mil millones de parámetros. El depositor solo ha modificado los campos `_name_or_path` y `name_or_path` para renombrar el modelo como «MeGaTron AI», manteniendo intactos los campos técnicos necesarios para la carga.

No se ha realizado ningún tipo de entrenamiento, ajuste, RLHF, DPO ni fusión de pesos en este repositorio: según la model card, los 13 archivos, incluidos los tres shards `model-*.safetensors`, se han copiado a la identidad con verificación MD5. En consecuencia, no hay información sobre número de tokens de entrenamiento, composición del dataset ni técnicas de alineación en la información disponible, más allá de la que corresponda al modelo base Qwen/Qwen3-4B (no detallada en la model card de este depósito).

Un punto técnico destacable que el propio autor señala es que fusionar modelos no crea parámetros nuevos: la única vía para incrementar el recuento sin entrenar es partir de un base de mayor tamaño, motivo por el que pasaron de una versión 1.0 (~1,7B) a esta v2.0 (~4B).

## Capacidades

- Generación de texto y conversación multi-turno mediante plantilla de chat (`apply_chat_template`), según el ejemplo de uso del repositorio.
- Compatibilidad con la librería `transformers` y con el especial de text-generation-inference y endpoints compatibles, según las etiquetas del Hub.
- Capacidades heredadas del modelo base Qwen3-4B (razonamiento, código, matemáticas, multilingüismo): no detalladas explícitamente en la model card de este depósito.
- Etiquetas `think` del modelo base: la model card no las menciona explícitamente, por lo que no se confirma su comportamiento en modo razonamiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo de texto en la información proporcionada).

## Casos de uso

- Sustitución directa de Qwen3-4B en prototipos locales: carga con `AutoModelForCausalLM.from_pretrained` en bfloat16 con `device_map="auto"` y uso como chatbot conversacional con la plantilla de chat del modelo base.
- Asistente personal de texto en local: el tamaño de ~4B parámetros permite ejecución en una sola GPU de gama media con unos 8 GB de VRAM en bfloat16, adecuado para usos personales como redacción, resumen y preguntas y respuestas.
- Base de estudio de distribución de modelos derivados: útil para demostrar cómo se redistribuye un modelo Apache 2.0 conservando el archivo `LICENSE` y renombrando únicamente los campos de identidad.
- Verificación de integridad de pesos: el repositorio documenta la comprobación MD5 de los shards, lo que sirve como caso práctico de auditoría de copias de modelos.
- Entorno de desarrollo con `transformers` y `accelerate`: ejemplo de código reproducible para pruebas de generación con `max_new_tokens` y `pad_token_id`.
- Punto de partida para futuros ajustes personales: al mantener arquitectura y campos técnicos (`model_type: qwen3`), es compatible con herramientas de fine-tuning sobre Qwen3-4B, aunque esa capacidad no se ha validado en este depósito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del depósito no incluye métricas y remite, por identidad de pesos, al modelo base Qwen/Qwen3-4B, pero no se reproducen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: unos 8 GB para cargar el modelo en bfloat16 (el autor indica explícitamente ~8 GB de RAM/VRAM para los ~4B parámetros).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría esperar viabilidad en GPU de gama media con 8 GB o más, pero no se confirma en la documentación.
- Cabe en GPU de consumo: sí, según la estimación de ~8 GB en bfloat16, sin detalle de modelos concretos.
- Opciones de despliegue: la model card emplea `transformers` con `torch` y `accelerate`; las etiquetas del Hub mencionan text-generation-inference y endpoints compatibles. No se documentan vLLM, llama.cpp, Ollama ni cuantizaciones GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad | Relación con este modelo |
|---|---|---|---|---|---|---|
| MeGaTron AI 4B | 4,02B | no disponible | no disponible | Apache 2.0 | Hugging Face (angedorgeles/MeGaTron-AI-4B, 0 descargas) | Copia íntegra de Qwen3-4B |
| Qwen/Qwen3-4B | ~4B | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) | Modelo origen; pesos idénticos |
| Qwen3-1,7B (versión anterior citada como v1.0) | ~1,7B | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) | Menor tamaño; misma familia según la model card |

Los porcentajes de rendimiento no se proporcionan porque no hay datos de benchmarks en la información disponible.

## Limitaciones y advertencias

- Es una copia sin entrenamiento: no aporta capacidades nuevas respecto a Qwen3-4B; cualquier mejora esperada por el cambio de nombre no existe técnicamente.
- Depósito personal con 0 descargas y 0 likes: no hay evidencia de comunidad, soporte ni validación independiente.
- Idiomas y contexto no documentados en la ficha del Hub; dependen de lo que declare el modelo base.
- Licencia Apache 2.0: permitida para uso comercial y redistribución, pero es obligatorio conservar el archivo `LICENSE`; el depósito afirma haberlo hecho.
- Riesgo de alucinación: no hay evaluación específica en la información disponible; aplicará el riesgo típico de un LLM de 4B del modelo base.
- Sesgos: no documentados en la model card.
- Ausencia de cuantizaciones, benchmarks y recomendaciones de hardware detalladas; el autor solo advierte de los ~8 GB de VRAM/RAM en bfloat16.
- La model card está en francés y etiquetada como `usage-personnel`; no se especifican términos adicionales de uso.
- No se confirma soporte de tool calling, agentes ni modo de razonamiento en esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/angedorgeles/MeGaTron-AI-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Archivo de licencia del repositorio: https://huggingface.co/angedorgeles/MeGaTron-AI-4B/blob/main/LICENSE
- Documentación de transformers: https://huggingface.co/docs/transformers (referencia general de la librería citada)
