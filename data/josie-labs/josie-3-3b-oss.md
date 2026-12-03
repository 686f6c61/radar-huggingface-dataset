# josie-labs/JOSIE-3-3B-OSS

## Resumen

JOSIE-3-3B-OSS es un ajuste fino (fine-tune) del modelo multimodal Ministral 3 3B Instruct de Mistral AI, desarrollado por josie-labs (Gökdeniz Gülmez). El modelo incorpora la personalidad y la "constitucion" JOSIE sobre el checkpoint base, manteniendo intactos el codificador de vision Pixtral y el proyector del modelo original. Se distribuye como un checkpoint completo de tipo `image-text-to-text` en bf16, fruto de fusionar un LoRA entrenado con MLX sobre Apple Silicon.

La propuesta del modelo es ofrecer un asistente conversacional directo y conciso, sin modo de razonamiento ni bloques de pensamiento. A diferencia de otras variantes de la familia JOSIE-3 basadas en Qwen3.5, esta version es exclusivamente instructiva y conserva el comportamiento de rechazo del Ministral original, por lo que no es un modelo "uncensored". Su interes practico radica en combinar un tamano contenido (3.849 millones de parametros) con vision, ventana de contexto larga y soporte de tool calling heredado del modelo base.

El modelo esta pensado para despliegue local, con especial atencion al ecosistema Apple Silicon mediante MLX, aunque tambien es compatible con transformers y con servidores compatibles con la API de OpenAI. Su licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Ministral 3 + codificador de vision Pixtral) |
| Parametros totales | 3.849.090.048 (3,85B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (262K, mediante YaRN) |
| Tipos de cuantizacion | bf16 en el checkpoint publicado; builds GGUF para Ollama mencionados en la model card |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); conversiones MLX y GGUF disponibles segun la model card |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Ministral 3 3B Instruct (referencia `mistralai/Ministral-3-3B-Instruct-2512`), un transformer multimodal que integra el codificador de vision Pixtral y su proyector. El ajuste fino se realizo mediante LoRA y posteriormente se fusiono en los pesos completos en bf16, de modo que el resultado es un checkpoint unico que conserva intactas las capacidades de vision del modelo base. El entrenamiento se llevo a cabo de principio a fin en Apple Silicon con MLX.

Los datos de entrenamiento consisten exclusivamente en las conversaciones de la Fase 1 de JOSIE (40.104 ejemplos), sin trazas de razonamiento ni datos agenticos. No se aplico "gabliteration" al modelo base, por lo que mantiene el comportamiento de rechazo de Ministral. La model card no detalla el numero de tokens de entrenamiento ni la composicion completa del dataset. El soporte de tool calling no fue entrenado de forma explicita: es una capacidad heredada del modelo base, que conserva el formato `[TOOL_CALLS]` de Mistral.

## Capacidades

- Generacion de texto conversacional con la persona y constitucion JOSIE, con respuestas directas y de extension corta o media.
- Comprension de imagenes (image-text-to-text) gracias al codificador de vision Pixtral sin modificar.
- Tool calling / function calling en el formato `[TOOL_CALLS]` heredado de Ministral; en pruebas del autor acerto la herramienta en 31 de 32 peticiones con cuatro conjuntos de herramientas.
- Contexto largo de hasta 262K tokens (YaRN), adecuado para documentos extensos o conversaciones prolongadas.
- Capacidades multilingues limitadas: el modelo declara unicamente ingles.
- No dispone de modo de razonamiento ni de niveles de profundidad de pensamiento (es un modelo exclusivamente instructivo).
- No es un modelo "uncensored": conserva el comportamiento de rechazo del base.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo se puede ejecutar con mlx-vlm o mlx_lm en equipos Mac con memoria unificada, ofreciendo un asistente privado sin dependencia de la nube.
- Analisis de imagenes con descripcion y preguntas: al conservar el codificador Pixtral, permite tareas como describir fotografias, extraer informacion de capturas o responder preguntas sobre diagramas.
- Procesamiento de documentos largos: con 262K tokens de contexto puede resumir o consultar contratos, informes o transcripciones extensas en una sola pasada.
- Automatizacion con herramientas: integrable en flujos donde el modelo debe decidir entre busqueda web, APIs meteorologicas o ejecucion de Python, usando el formato `[TOOL_CALLS]`.
- Prototipado rapido de agentes conversacionales: su tamano reducido y su licencia Apache 2.0 permiten iterar en local antes de escalar a modelos mayores.
- Servicio compatible con OpenAI: mediante `mlx_vlm.server` se expone un endpoint `/v1` que permite conectar clientes existentes sin cambios de codigo.
- Chatbot de atencion al cliente en ingles: la ventana larga y el tono directo de la persona JOSIE encajan en conversaciones multi-turno con historial extenso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente reporta pruebas cualitativas de tool calling: 5 de 5 peticiones correctas en un test inicial (meteorologia, busqueda web, Python) y 31 de 32 en una comprobacion mas amplia con cuatro conjuntos de herramientas y 32 peticiones.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB de memoria.
- Cuantizaciones GGUF (mencionadas para Ollama) reducen el requisito, aunque la model card no especifica los niveles disponibles.
- GPU recomendadas: A100 o H100 para despliegue en servidor con contexto largo; RTX 4090 (24 GB) suficiente para bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bf16, y en configuraciones menores con cuantizacion.
- Apple Silicon: soporte nativo via MLX (mlx-vlm y mlx_lm), que es el entorno para el que se entreno el modelo.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), mlx-vlm, mlx_lm, servidor compatible con OpenAI de mlx-vlm y builds GGUF para Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Razonamiento | Licencia |
|---|---|---|---|---|---|
| JOSIE-3-3B-OSS | 3,85B | 262K | Si (Pixtral) | No (instruct) | Apache 2.0 |
| JOSIE-3-8B-OSS | 8,92B | 262K (heredado del base) | Si (Pixtral) | No (instruct) | No disponible en la informacion |
| JOSIE-3-2B-OSS | 2,27B | No disponible | No disponible | Si (5 niveles) | No disponible en la informacion |
| Ministral-3-3B-Instruct-2512 (base) | 3,85B | 262K | Si (Pixtral) | No | No disponible en la informacion |

Las variantes basadas en Qwen3.5 (0.8B, 2B, 4B y 9B) incorporan cinco niveles de razonamiento, mientras que esta version y la de 8B son exclusivamente instructivas. La model card no proporciona comparativas de rendimiento cuantitativas entre estos modelos.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta garantizado.
- No es un modelo "uncensored": conserva el comportamiento de rechazo de Ministral, lo que puede limitar ciertos casos de uso creativos o de investigacion.
- Riesgo de alucinacion inherente a los modelos de 3B, especialmente en tareas de conocimiento factual o razonamiento complejo.
- El tool calling funciona de forma fiable cuando la peticion nombra la herramienta o pide claramente una busqueda, pero preguntas indirectas (por ejemplo, sobre el tiempo en una ciudad sin mencionar la herramienta) pueden responderse en texto; esto ocurre con mas frecuencia en las builds GGUF para Ollama.
- No dispone de modo de razonamiento ni de datos agenticos de entrenamiento, por lo que no es adecuado para tareas de planificacion multi-paso complejas.
- El contexto de 262K depende de YaRN; el rendimiento real en contextos muy largos no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Ministral puede tener condiciones propias que conviene verificar antes de su explotacion.
- Entrenado sobre un unico dataset de conversaciones (40.104 ejemplos), lo que puede limitar la diversidad de estilos y dominios cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/josie-labs/JOSIE-3-3B-OSS
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Variante 8B: https://huggingface.co/josie-labs/JOSIE-3-8B-OSS
- Variante 2B: https://huggingface.co/josie-labs/JOSIE-3-2B-OSS
- Variante 0.8B: https://huggingface.co/josie-labs/JOSIE-3-0.8B-OSS
- Variante 4B: https://huggingface.co/josie-labs/JOSIE-3-4B-OSS
- Variante 9B: https://huggingface.co/josie-labs/JOSIE-3-9B-OSS
- Web de la familia JOSIE: https://goekdeniz-guelmez.github.io/JOSIE-Model-Family/
- mlx-vlm (repositorio): https://github.com/Blaizzy/mlx-vlm
