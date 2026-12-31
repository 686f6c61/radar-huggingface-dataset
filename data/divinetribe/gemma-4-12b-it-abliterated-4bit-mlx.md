# divinetribe/gemma-4-12B-it-abliterated-4bit-mlx

## Resumen

gemma-4-12B-it-abliterated-4bit-mlx es una cuantización en 4 bits (MLX, group size 64) de un Gemma 4 12B instruction-tuned que ha sido sometido a "abliteration", una técnica que suprime la dirección de rechazo interna del modelo para reducir sus negativas ante peticiones benignas pero sensibles. El modelo base es OpenYourMind/gemma-4-12B-it-abliterated-uncensored, y la conversión y cuantización para Apple Silicon han sido realizadas por el usuario divinetribe, que lo distribuye como parte de su colección de modelos "abliterated" para Mac.

El paquete está pensado para inferencia local en Apple Silicon mediante MLX (y mlx-vlm para la conversión), con un tamaño de repositorio de 11,0 GB, lo que permite ejecutarlo en Macs de 24-32 GB de memoria unificada sin depender de la nube ni de claves de API. La arquitectura declarada es "Gemma 4 (unified)", con etiquetas que indican soporte multimodal (visión y audio en la colección del autor), aunque la model card no detalla las especificaciones exactas de la arquitectura ni los datos de entrenamiento.

Su relevancia actual radica en que ofrece una alternativa local, sin censura y optimizada para hardware de consumo de Apple, orientada a desarrolladores que necesitan agentes o asistentes conversacionales on-device (por ejemplo, integrados en el stack claude-code-local del mismo autor) y que priorizan la privacidad y la ausencia de restricciones de API sobre el rendimiento bruto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (unified), transformer (detalles no disponibles) |
| Parametros totales | 12B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX, group size 64 |
| Idiomas soportados | en (inglés) |
| Licencia | gemma (Gemma License) |
| Formato de pesos | safetensors (MLX), librería mlx / mlx-lm / mlx-vlm |

## Arquitectura y entrenamiento

La model card indica únicamente que la arquitectura es "Gemma 4 (unified)" y que la conversión se realizó con mlx-vlm. No se proporcionan detalles sobre el número de capas, dimensiones ocultas, mecanismo de atención, ni sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). Tampoco se documenta si Gemma 4 incorpora innovaciones como atención lineal, decodificación especulativa o un modo de razonamiento explícito.

La modificación principal respecto al modelo base es la "abliteration", aplicada por OpenYourMind sobre Gemma 4 12B-it. Según la propia model card, esta técnica suprime la dirección de rechazo aprendida por el modelo, de modo que no rechace peticiones benignas pero controvertidas. El autor advierte explícitamente de que no se trata de una mejora de capacidades, sino de una modificación del comportamiento de rechazo, y que el uso sigue sujeto a la licencia Gemma original. La cuantización posterior a 4 bits con group size 64 es obra de divinetribe y está optimizada para el framework MLX de Apple.

## Capacidades

- Generación de texto conversacional en inglés (pipeline text-generation).
- Modo instruct/chat (sufijo "-it" en el modelo base).
- Comportamiento "uncensored": menor tasa de rechazos ante peticiones benignas pero sensibles, gracias a la abliteration.
- Ejecución 100% local en Apple Silicon mediante MLX, sin API externa.
- Integración con mlx-vlm y con el stack claude-code-local del autor (servidor compatible con la API de Anthropic).
- Soporte multimodal (visión y audio) sugerido por la colección del autor ("multimodal abliterated MLX vision audio") y por el uso de mlx-vlm, aunque no se detalla en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes multi-paso: no documentadas explícitamente; el autor lo incluye en su leaderboard de agentes locales, pero sin datos de rendimiento.
- Capacidades multilingües: limitadas al inglés según el campo language.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta en 11 GB de memoria y cabe en Macs de 24-32 GB, permitiendo un chatbot privado sin conexión a internet ni claves de API, adecuado para entornos con requisitos de confidencialidad.
- Agente de código on-device: el autor lo integra como "fighter" en claude-code-local, un servidor MLX compatible con la API de Anthropic que permite usar Claude Code completamente en local; el modelo actúa como backend de generación para tareas de edición y generación de código.
- Prototipado de aplicaciones de IA sin coste de API: desarrolladores que quieran iterar sobre prompts y flujos conversacionales en local pueden usar este modelo como sustituto de APIs de pago durante el desarrollo.
- Investigación sobre alineación y abliteration: el modelo sirve como caso de estudio para comparar el comportamiento de un Gemma 4 12B estándar frente a su versión abliterated, evaluando tasas de rechazo y calidad en tareas benignas.
- Procesamiento de documentos y texto sensible en local: al no enviar datos a la nube, es adecuado para resumir o transformar contenido confidencial (contratos, notas internas) siempre que el usuario asuma las limitaciones de un modelo de 12B cuantizado.
- Evaluación de inferencia MLX en Apple Silicon: útil para benchmarks de throughput y latencia en chips M-series, comparando cuantizaciones 4-bit frente a otras variantes del mismo modelo base.
- Generación de texto creativo sin filtros excesivos: para escritura de ficción o guiones con temáticas adultas o controvertidas, donde los modelos censurados rechazan peticiones legítimas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 11 GB para los pesos en 4-bit MLX (tamaño del repo 11,0 GB), más overhead de contexto y KV cache; el autor indica que funciona "holgadamente" en un Mac de 24 GB y que es la opción ligera frente al modelo de 31B, que resulta ajustado en 32 GB.
- GPU recomendadas: Apple Silicon (M-series) con al menos 24 GB de memoria unificada; el autor menciona MacBook y Macs de 32 GB como objetivo principal.
- GPU de consumo NVIDIA: no aplicable directamente, ya que el formato es MLX (exclusivo de Apple Silicon); no se ofrece versión GGUF en esta ficha.
- Opciones de despliegue: MLX / mlx-lm / mlx-vlm (comando `python -m mlx_vlm.generate`), y el servidor MLX nativo de claude-code-local compatible con la API de Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| divinetribe/gemma-4-12B-it-abliterated-4bit-mlx | 12B (no verificado) | no disponible | MLX 4-bit | gemma | Este modelo; abliterated, solo Apple Silicon |
| OpenYourMind/gemma-4-12B-it-abliterated-uncensored | 12B | no disponible | safetensors (full precision) | gemma | Modelo base sin cuantizar; requiere más memoria |
| Versión 31B de la colección divinetribe | 31B | no disponible | MLX | gemma | Mayor capacidad pero ajustado en 32 GB según el autor |
| Gemma 4 12B-it estándar (no abliterated) | 12B | no disponible | varios | gemma | Comportamiento de rechazo estándar; no disponible en la búsqueda |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real entre estas variantes.

## Limitaciones y advertencias

- La abliteration suprime la dirección de rechazo, lo que puede aumentar la probabilidad de generar contenido inapropiado o dañino ante peticiones límite; el autor recomienda uso responsable.
- El modelo está orientado únicamente al inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- La cuantización a 4 bits introduce pérdida de calidad respecto al modelo base en precisión completa, especialmente en tareas de razonamiento complejo o código.
- Riesgo de alucinación inherente a modelos de 12B; no se han publicado evaluaciones de fidelidad.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso (incluida la política de uso prohibido de Google) que el usuario debe cumplir aunque el modelo esté abliterated.
- Exclusivo para Apple Silicon (formato MLX); no es directamente ejecutable en GPUs NVIDIA ni en CPU x86 sin conversión.
- No se documentan la longitud de contexto ni el soporte de tool calling, lo que limita su uso en pipelines de agentes que dependan de estas capacidades.
- El recuento de parámetros de 12B proviene del nombre del modelo y no está verificado; el tamaño del repo (11 GB) es coherente con una cuantización 4-bit de ese orden.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Colección "Abliterated MLX for Apple Silicon": https://huggingface.co/collections/divinetribe/multimodal-abliterated-mlx-vision-audio-6a7ecb01ba8283a90b0ca55b
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- MLX (framework): https://github.com/ml-explore/mlx
