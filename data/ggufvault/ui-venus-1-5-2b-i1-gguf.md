# ggufvault/UI-Venus-1.5-2B-i1-GGUF

## Resumen
UI-Venus-1.5-2B en su edición i1-GGUF es una cuantización de precisión reducida del modelo multimodal inclusionAI/UI-Venus-1.5-2B, publicada por ggufvault y construida con llama.cpp. Se distribuye en formato GGUF con matrices de cuantización de tipo IQ4_NL, IQ4_XS e IQ3_M generadas a partir de una matriz de importancia (imatrix) calibrada con el corpus bartowski_v6, que combina conversación multi-turno, function calling, razonamiento paso a paso y código. El modelo base está orientado a tareas de interfaz gráfica (GUI), agentes y comprensión de imagen y texto, y hereda la arquitectura `Qwen3VLForConditionalGeneration` (familia qwen3_vl) con unos 2.440 millones de parámetros según la model card y 2.031.739.904 pesos completos declarados en los metadatos del Hub.

Su relevancia radica en la relación entre capacidades y requisitos: es un modelo multimodal de ~2,4B que cabe en un repositorio de 4,3 GB y puede ejecutarse en portátil, ordenador de sobremesa o servidor pequeño con llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin depender de API externa. La licencia Apache 2.0 facilita uso comercial y redistribución, un punto poco frecuente entre los modelos orientados a agentes gráficos.

El repositorio se actualizó el 24 de diciembre de 2026, tiene 2.012 descargas registradas y no cuenta con likes. Esta ficha documenta la cuantización de ggufvault; para el modelo original debe consultarse inclusionAI/UI-Venus-1.5-2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (`qwen3_vl`), multimodal imagen-texto |
| Parametros totales | 2.440 millones según la model card; 2.031.739.904 pesos completos en metadatos del Hub |
| Parametros activos | No disponible (no se declara MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (cuantizaciones no lineales con protección de tensores de salida y embeddings en Q8_0, perfil `sota_protect`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp; viable en Ollama, LM Studio, Jan, Open WebUI, llama.cpp) |
| Repositorio de cuantizaciones estándar | ggufvault/UI-Venus-1.5-2B-GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| Plantilla de chat | ChatML embebida en la clave `tokenizer.chat_template` (5.291 caracteres, lista para `--jinja`) |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Defaults de muestreo de origen | temperature 0.7, top_p 0.8, top_k 20, repetition_penalty 1.0 |
| Tamaño del repositorio | 4,3 GB (todas las variantes incluidas) |

## Arquitectura y entrenamiento
El modelo base pertenece a la familia qwen3_vl y se instancia mediante la clase `Qwen3VLForConditionalGeneration`, una arquitectura transformer multimodal que procesa texto e imagen dentro de una misma secuencia, señalizando las imágenes con los marcadores `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>` y los vídeos con `<|video_pad|>`. La plantilla Jinja incluida en el GGUF gestiona conversaciones con imágenes y vídeos, cuentas de imágenes y vídeos por turno, y el uso de `add_vision_id` para etiquetar entradas visuales. El corpus y el procedimiento de entrenamiento del modelo original no se detallan en la información disponible.

La contribución específica de este repositorio es la cuantización. Se emplea una imatrix calibrada con el corpus bartowski_v6, un conjunto híbrido estratificado formado por `Bartowski calibration_datav5.txt`, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca), pensado para equilibrar chat multi-turno, llamadas a herramientas, razonamiento matemático de cadena de pensamiento y fragmentos de código. Sobre esa matriz se aplican cuantizaciones IQ no lineales con el perfil `sota_protect`, que mantiene en Q8_0 los tensores de salida y de embedding para limitar la degradación en tareas de precisión. La model card menciona resultados de evaluación («eval-results»), pero no se publican cifras concretas en la información disponible.

## Capacencias
- Generación de texto y conversación multi-turno con plantilla ChatML, con tokens de rol `<|im_start|>` y `<|im_end|>`.
- Comprensión de imagen y vídeo (pipeline declarado `image-text-to-text`), con marcadores de visión y sea de identificación opcional de imágenes (`add_vision_id`).
- Function calling y tool calling mediante bloques `<tool_call>` con JSON `{"name": ..., "arguments": ...}` y definiciones de herramientas en `<tools></tools>`.
- Uso en flujos de agente y razonamiento multi-paso, según las etiquetas `agent` y `gui`.
- Análisis y automatización de interfaces gráficas (etiqueta `gui`), tarea para la que está diseñado el modelo base UI-Venus.
- Capacidades multilingües: no disponibles; la información proporcionada no declara lista de idiomas.
- Capacidades de audio o modo de pensamiento explícito: no disponibles en la información proporcionada.

## Casos de uso
- Automatización de interfaces gráficas: el modelo recibe capturas de pantalla y devuelve el siguiente paso de interacción o la acción a ejecutar. Es adecuado porque el modelo base está etiquetado como `gui` y `agent`, y la cuantización IQ4_NL reduce el coste de ejecutar el bucle de decisión en local.
- Agentes de escritorio con llamadas a herramientas: la plantilla ChatML embebida y el formato `<tool_call>` permiten integrarlo con herramientas JSON (abrir aplicaciones, ejecutar comandos, consultar APIs) sin reentrenamiento de la plantilla.
- Asistente de accesibilidad por voz o imagen: descripción de pantallas y elementos de interfaz en tiempo real en un portátil sin GPU dedicada, aprovechando el tamaño de 2,4B y la variante IQ3_M de menor huella.
- Automatización de pruebas de UI y regresión visual: se inserta en scripts de integración continua que capturan la pantalla, piden al modelo la localización de un botón o el estado esperado y comparan la respuesta con la referencia.
- Asistente de soporte técnico con imágenes: el usuario adjunta una captura de error y el modelo responde con pasos de resolución, usando la conversación multi-turno de ChatML para mantener el hilo con el contexto previo.
- Extracción de información estructurada de capturas: tablas, formularios, documentos fotografiados, devueltos en JSON; útil como primer filtro antes de un modelo más grande.
- Ejecución integrada en entornos de desarrollo: el repositorio incluye archivos compatibles con Ollama, LM Studio, Jan y Open WebUI, de modo que el modelo se arranca en un contenedor o una extensión local sin infraestructura adicional.

## Benchmarks y rendimiento
La model card incluye la etiqueta `eval-results`, pero no publica ninguna cifra de evaluación en la información proporcionada.

| Benchmark | Resultado | Comparativa |
|---|---|---|
| MMLU | No disponible | No disponible |
| HumanEval | No disponible | No disponible |
| GSM8K | No disponible | No disponible |
| Evaluaciones de agente GUI | No disponible | No disponible |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada (orientativa, según tamaños típicos de GGUF para 2,4B, no confirmada en el repositorio): IQ3_M en torno a 1,2-1,5 GB de pesos; IQ4_XS en torno a 1,6-1,9 GB; IQ4_NL en torno a 1,7-2,0 GB. Añadir margen para caché KV y, en multimodal, para los embeddings de imagen.
- Cabe en GPU de consumo: cualquier tarjeta con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) con las variantes IQ4; las de 2-3 GB solo resultan viables con IQ3_M y contextos cortos.
- GPUs profesionales recomendadas para producción: L4, A10, A100 40 GB y H100, con holgura suficiente para procesar lotes de capturas y concatenar varios turnos.
- Ejecución en CPU: modelo de 2B en formato GGUF, viable en un portátil moderno con 8-16 GB de RAM; el cuello de botella será la codificación de imágenes.
- Opciones de despliegue: llama.cpp (binario o servidor), Ollama, LM Studio, Jan y Open WebUI, todos listados en la model card; vLLM no se menciona en la información disponible.
- Latencia y throughput: no disponibles; no se publican mediciones por variante ni por hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/UI-Venus-1.5-2B-i1-GGUF (este) | 2,44B según model card | No disponible | GGUF, IQ4_NL / IQ4_XS / IQ3_M con imatrix | Apache 2.0 | Cuantización no lineal con protección Q8_0; llama.cpp, Ollama, LM Studio |
| ggufvault/UI-Venus-1.5-2B-GGUF | 2,44B según model card | No disponible | GGUF, Q8_0 / Q6_K / Q5_K_M / Q4_K_M | Apache 2.0 | Mismo autor, cuantizaciones estáticas K-quant; mayor tamaño, menor compresión |
| inclusionAI/UI-Venus-1.5-2B | 2,44B según model card | No disponible | Pesos originales en transformers | Apache 2.0 | Modelo base sin cuantizar; misma capacidad funcional, mayor requisito de memoria |
| Otros modelos GUI-agent de la misma escala | No disponible | No disponible | No disponible | No disponible | No se identifican alternativas concretas en la información disponible |

No se dispone de datos de benchmark que permitan comparar rendimiento entre estas variantes ni frente a modelos de otros proveedores.

## Limitaciones y advertencias
- Ausencia de datos de evaluación: la model card no publica puntuaciones ni comparativas, por lo que la calidad real de las cuantizaciones IQ3_M e IQ4_NL frente al modelo original no está verificada.
- Riesgo de alucinación: modelo de ~2,4B orientado a agentes GUI, donde una alucinación se traduce en una acción incorrecta sobre la interfaz; conviene validar acciones críticas con comprobaciones deterministas.
- Idiomas: no se declara la lista de idiomas soportados; el comportamiento fuera del inglés o del chino (idiomas habituales de la familia Qwen) no está garantizado por la información disponible.
- Contexto: la longitud de contexto no está documentada en el material proporcionado; planificar las integraciones con margen y probar los límites antes de uso en producción.
- Cuantización agresiva: IQ3_M introduce pérdida adicional frente a IQ4_XS e IQ4_NL; en tareas de localización de elementos de interfaz o lectura precisa de texto en pantalla conviene usar IQ4_NL o las K-quants estándar.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se conserve el aviso de copyright y la licencia; el uso debe cumplir además las condiciones del modelo base inclusionAI/UI-Venus-1.5-2B, que declara la misma licencia.
- Entrenamiento y sesgos del modelo base: no se documentan la composición del dataset de entrenamiento ni las evaluaciones de sesgo, de modo que no es posible evaluar su comportamiento en dominios sensibles.
- Repositorio con nulo seguimiento social (0 likes) y actualización reciente; conviene fijar una revisión concreta de los archivos GGUF para reproducibilidad.
- El formato GGUF multimodal no está soportado por todos los runners: LLM Studio, Ollama y llama.cpp lo admiten según la model card, pero otros servidores pueden cargar solo la parte de texto.

## Enlaces
- Repositorio Hugging Face de la cuantización: https://huggingface.co/ggufvault/UI-Venus-1.5-2B-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/UI-Venus-1.5-2B
- Cuantizaciones K-quant estándar del mismo autor: https://huggingface.co/ggufvault/UI-Venus-1.5-2B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Herramienta de cuantización llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración teknium/OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset iamtarun/python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
