# josie-labs/JOSIE-3-2B-OSS

## Resumen

JOSIE-3-2B-OSS es un ajuste fino (fine-tune) de tipo LoRA fusionado sobre el checkpoint multimodal Qwen3.5-2B, previamente sometido a una edición de rechazos ("gabliteration") y publicado con pesos abiertos por josie-labs (Gökdeniz Gülmez). El modelo se distribuye como un checkpoint completo de tipo `image-text-to-text`, de modo que conserva el codificador de visión del modelo base y añade una persona conversacional propia ("J.O.S.I.E. — Just One Super Intelligent Entity"), cinco niveles seleccionables de profundidad de razonamiento y soporte nativo de tool calling en el formato de Qwen3.5. Cuenta con 2.274.069.824 parámetros reales según los pesos en safetensors y un tamaño de repositorio de 4,6 GB.

Su relevancia actual es doble. Por un lado, es un ejemplo de entrenamiento end-to-end en Apple Silicon con MLX, lo que demuestra que es viable producir fine-tunes multimodales de 2B sin GPU de datacenter. Por otro, expone con transparencia un problema técnico interesante: la edición de rechazos aplicada antes del entrenamiento no se mantuvo, de modo que el modelo sigue rechazando una fracción elevada de peticiones nocivas, especialmente con el razonamiento activado. El autor lo documenta como el defecto principal de la release y lo vincula a una futura versión 3.5.

La arquitectura subyacente es híbrida (atención lineal Gated DeltaNet combinada con atención completa con compuertas) y soporta una longitud de contexto de 262.000 tokens. La licencia es Apache 2.0 y el único idioma declarado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + atención completa con compuertas; codificador de visión Qwen3.5 |
| Parametros totales | 2.274.069.824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.000 tokens |
| Tipos de cuantizacion | No disponible (el repo publica safetensors; no se listan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); compatible con MLX vía mlx-vlm |

## Arquitectura y entrenamiento

El modelo parte de `josie-labs/Qwen3.5-2B-gabliterated`, un Qwen3.5-2B al que se le aplicó una edición de dirección de rechazo (Gabliteration) antes del ajuste fino. Sobre esa base se entrenó un LoRA que posteriormente se fusionó en el checkpoint completo de visión-lenguaje, por lo que la inferencia se realiza con `AutoModelForImageTextToText` y el codificador visual funciona igual que en el modelo original. La arquitectura conserva el diseño híbrido de Qwen3.5: capas de atención lineal Gated DeltaNet intercaladas con capas de atención completa con compuertas, lo que permite sostener un contexto de 262.000 tokens con un coste de memoria más contenido que un transformer de atención completa equivalente.

El entrenamiento se realizó íntegramente en Apple Silicon con MLX, mediante SFT (supervised fine-tuning) sobre runs reales de cinco arneses de agentes de código: Codex CLI, Nativ, Hermes Agent, OpenCode y Claude Code. Esa composición del dataset explica el soporte nativo de tool calling en formato OpenAI (`tools=[...]`) y el estilo directo de la persona JOSIE, cuya constitución condensada se inyecta como system prompt por defecto desde la plantilla de chat. No se documentan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con persona propia (JOSIE) y tono directo y cándido.
- Razonamiento con cinco profundidades seleccionables desde la plantilla de chat: `none` (`enable_thinking=False`), `low`, `medium` (por defecto), `high` y `ultra` (o `xhigh`).
- Tool calling / function calling nativo en el formato de Qwen3.5, con interfaz estilo OpenAI.
- Uso en agentes multi-paso: el nivel `high` planifica con listas TODO y `ultra` siempre empieza por una lista TODO.
- Comprensión de imágenes: pipeline `image-text-to-text` con el codificador visual de Qwen3.5 intacto.
- Capacidades multilingües: limitadas al inglés según la model card.
- Despliegue en Apple Silicon mediante MLX y mlx-vlm, además de transformers.

## Casos de uso

- Asistente personal autoalojado en Mac: el modelo se ejecuta con mlx-vlm en Apple Silicon y ofrece conversación multi-turno con persona configurable, sin depender de APIs externas, gracias a sus 2,27B de parámetros.
- Agente de codificación en terminal: al estar entrenado sobre runs de Codex CLI, OpenCode, Claude Code, Hermes Agent y Nativ, puede integrarse en esos arneses con tool calling nativo para leer ficheros, ejecutar comandos y editar código.
- Automatización de tareas con razonamiento graduado: usar `low` o `medium` para respuestas rápidas en producción y reservar `high` o `ultra` para problemas multi-paso donde merece la pena gastar 1.500–2.500 tokens de pensamiento.
- Procesamiento de documentos con imagen: al conservar el codificador visual, puede describir capturas, extraer texto de imágenes o responder preguntas sobre diagramas en flujos de atención al usuario.
- Prototipado e investigación en ajuste fino multimodal: sirve como referencia reproducible de un pipeline LoRA + fusión + MLX para experimentar con ediciones de rechazo y evaluar su persistencia tras el SFT.
- Base para fine-tunes de dominio en inglés: su licencia Apache 2.0 y su tamaño contenido permiten reentrenar sobre datos propios en una sola máquina con Apple Silicon.
- Evaluación de seguridad de modelos: útil como caso de estudio para medir tasas de rechazo antes y después de un fine-tune, dado que el autor publica cifras de rechazo por profundidad de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este checkpoint de 2B. La model card solo reporta una evaluación de rechazos sobre el modelo hermano de 0,8B (61–78 % de prompts nocivos rechazados en todos los niveles de razonamiento, según un juez automático), no sobre este 2B, y no incluye MMLU, HumanEval, GSM8K ni métricas equivalentes.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 4,5 GB solo para pesos (2,27B × 2 bytes), más overhead de activaciones y del codificador visual; en la práctica, 6–8 GB para contexto moderado.
- En cuantización de 8 bits: alrededor de 2,3 GB de pesos; en 4 bits, alrededor de 1,2 GB, aunque no se publican cuantizaciones oficiales.
- GPU de datacenter recomendadas: A100, H100 o L40S para servir con vLLM o TGI con contexto largo; el modelo cabe holgadamente en cualquier GPU con 16 GB o más.
- GPU de consumo: cabe en RTX 4090, RTX 4080, RTX 3090 y tarjetas de 8 GB o más en cuantización; también en Apple Silicon mediante MLX.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), mlx-vlm en Apple Silicon, y servidores compatibles con endpoints (el repo incluye la etiqueta `endpoints_compatible`); vLLM, llama.cpp, Ollama y TGI no se mencionan explícitamente en la información disponible.
- Latencia y throughput: no disponibles. Como referencia cualitativa, el nivel `ultra` puede consumir 1.500–2.500 tokens en problemas difíciles y más de 4.096 en casos extremos, lo que incrementa la latencia de forma notable.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| JOSIE-3-2B-OSS | 2,27B | 262K | Texto + imagen | Apache 2.0 | Cinco profundidades de razonamiento, tool calling, persona JOSIE |
| JOSIE-3-0.8B-OSS | 873,4M | No disponible | Texto + imagen | Apache 2.0 | Misma familia, menor tamaño; el autor reporta 61–78 % de rechazos |
| JOSIE-3-4B-OSS | 4,66B | No disponible | Texto + imagen | Apache 2.0 | Misma familia sobre Qwen3.5-4B-gabliterated |
| JOSIE-3-3B-OSS | 3,85B | No disponible | No disponible | No disponible | Basado en Ministral-3-3B-Instruct-2512, solo instructivo, sin profundidades de razonamiento |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el modelo no está realmente sin censura: la edición Gabliteration aplicada antes del entrenamiento no se mantuvo y el modelo sigue rechazando una fracción elevada de peticiones, con censura especialmente marcada cuando el razonamiento está activado.
- El nivel `ultra` puede entrar en bucles ("doom loop") en problemas demasiado difíciles, repitiendo pasos o elementos TODO hasta agotar el límite de tokens sin dar respuesta. Conviene fijar `max_new_tokens` y reintentar en `high` o `medium`.
- Riesgo de alucinación inherente a un modelo de 2B; no se han publicado evaluaciones de factualidad.
- Contexto declarado de 262K tokens, pero sin datos publicados sobre degradación del rendimiento en longitudes extremas.
- Idioma limitado al inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de un checkpoint "gabliterated" de Qwen3.5; conviene revisar las condiciones del modelo base original antes de un despliegue comercial.
- Sin datos de benchmarks públicos, por lo que las decisiones de producción no pueden apoyarse en métricas de calidad verificadas.
- El sesgo y el comportamiento de rechazo pueden variar de forma no determinista según la profundidad de razonamiento y la temperatura de muestreo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/josie-labs/JOSIE-3-2B-OSS
- Modelo base: https://huggingface.co/josie-labs/Qwen3.5-2B-gabliterated
- Qwen3.5-2B original: https://huggingface.co/Qwen/Qwen3.5-2B
- Web de la familia JOSIE: https://goekdeniz-guelmez.github.io/JOSIE-Model-Family/
- JOSIE-3-0.8B-OSS: https://huggingface.co/josie-labs/JOSIE-3-0.8B-OSS
- JOSIE-3-3B-OSS: https://huggingface.co/josie-labs/JOSIE-3-3B-OSS
- JOSIE-3-4B-OSS: https://huggingface.co/josie-labs/JOSIE-3-4B-OSS
- JOSIE-3-8B-OSS: https://huggingface.co/josie-labs/JOSIE-3-8B-OSS
- JOSIE-3-9B-OSS: https://huggingface.co/josie-labs/JOSIE-3-9B-OSS
- Ministral-3-3B-Instruct-2512: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Paper referenciado en los tags (arXiv:2512.18901): https://arxiv.org/abs/2512.18901
