# aflah/Qwen3-0.6B-SFT-Clean-Tool-Use

## Resumen

Qwen3-0.6B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en BF16 sobre el modelo base Qwen/Qwen3-0.6B, publicado por el usuario aflah en Hugging Face. El modelo se ha entrenado con 10.000 trayectorias limpias de uso de herramientas del dataset Tool-Deference/dolci-tool-use-10k-clean, con el objetivo declarado de estudiar si los modelos de lenguaje ceden ante respuestas incorrectas de herramientas (tool deference).

Se trata de un modelo de generacion de texto de aproximadamente 596 millones de parametros, orientado a tool calling y function calling, con una longitud maxima de secuencia de 4.096 tokens durante el entrenamiento. Su relevancia actual es fundamentalmente de investigacion: sirve como punto de partida controlado para analizar el comportamiento de modelos pequenos en escenarios de uso de herramientas donde las respuestas devueltas por la herramienta pueden ser erroneas.

El checkpoint esta consolidado (no es un estado de entrenamiento fragmentado), incluye tokenizer y plantilla de chat, y se distribuye en formato safetensors con un tamano de repositorio de 1,2 GB. No se dispone de informacion publica sobre licencia ni sobre el conjunto de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B); detalles internos no disponibles |
| Parametros totales | 596.049.920 (aproximadamente 0,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de secuencia usada en entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | BF16 (entrenamiento y pesos publicados); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3-0.6B |
| Dataset de entrenamiento | Tool-Deference/dolci-tool-use-10k-clean |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only de la familia Qwen3, y se ha sometido a un ajuste fino supervisado de parametros completos en precision BF16. El entrenamiento empleo 10.000 ejemplos del dataset Tool-Deference/dolci-tool-use-10k-clean, muestreados de forma determinista con semilla 42 y limitados a 4.096 tokens renderizados. Se realizo una sola epoca con 625 pasos de optimizador, tasa de aprendizaje 1e-5, scheduler coseno, weight decay 0,1, micro-batch de 1 por GPU con 16 pasos de acumulacion de gradiente (tamano efectivo de batch 16), packing deshabilitado, FlashAttention 2 y gradient checkpointing, todo sobre una unica GPU.

La innovacion tecnica destacable no reside en la arquitectura, sino en el proposito experimental: el checkpoint se disena para estudiar el fenomeno de "tool deference", es decir, si el modelo tiende a aceptar respuestas incorrectas devueltas por una herramienta en lugar de cuestionarlas. El repositorio incluye codigo de generacion de datos, entrenamiento y evaluacion, y el checkpoint consolidado incorpora tokenizer y plantilla de chat.

## Capacidades

- Generacion de texto conversacional en formato de chat, con plantilla incluida en el checkpoint.
- Tool calling y function calling, entrenado especificamente sobre trayectorias de uso de herramientas.
- Razonamiento multi-paso dentro de trazas de uso de herramientas de hasta 4.096 tokens.
- Capacidad de seguir instrucciones en formato conversacional (etiquetas think heredadas de Qwen3, segun la model card del base).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles (modelo solo de texto).
- Modo de razonamiento explicito: no confirmado en la informacion disponible.

## Casos de uso

- Investigacion sobre tool deference: el modelo permite reproducir experimentos controlados en los que se inyectan respuestas erroneas de herramientas y se mide la tasa de aceptacion por parte del modelo, gracias a su entrenamiento especifico sobre trayectorias limpias de tool use.
- Evaluacion de robustez en agentes: sirve como linea base de 0,6B parametros para comparar como modelos de distinto tamano reaccionan ante errores de herramientas en pipelines de agentes.
- Prototipado de asistentes con function calling en entornos de bajos recursos: su tamano reducido permite desplegarlo en GPU consumer para probar flujos de llamadas a funciones antes de escalar a modelos mayores.
- Generacion de datos sinteticos de tool use: al estar ajustado sobre trayectorias limpias, puede usarse para generar ejemplos adicionales de llamadas a herramientas en tareas de aumento de datos.
- Analisis de fallos en cadenas multi-paso: con 4.096 tokens de ventana, permite estudiar donde se rompe el razonamiento cuando una herramienta devuelve un resultado incoherente.
- Docencia y formacion: modelo pequeno y reproducible (semilla fija, receta documentada) adecuado para ensenar tecnicas de SFT de parametros completos y evaluacion de agentes.
- Benchmarking de tecnicas de mitigacion: linea base para medir el efecto de tecnicas como prompting defensivo o RLHF sobre la tendencia a ceder ante herramientas erroneas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 4 GB o mas.
- Cuantizacion a 8 bits: alrededor de 0,6 GB de pesos; a 4 bits: alrededor de 0,3 GB, aunque no se han publicado versiones GGUF oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en CPU con llama.cpp si se convierte a GGUF.
- Despliegue: transformers (uso documentado en la model card), text-generation-inference (tag endpoints_compatible), y previsiblemente vLLM, llama.cpp u Ollama tras conversion, aunque no se documentan recetas oficiales para estas ultimas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Entrenamiento: la receta se ejecuto en una unica GPU con gradient checkpointing y FlashAttention 2, lo que sugiere que el reentrenamiento es viable en hardware consumer de gama alta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-SFT-Clean-Tool-Use | 596 M | 4.096 tokens (entrenamiento) | SFT para tool use y estudio de tool deference | No disponible | Hugging Face (aflah) |
| Qwen/Qwen3-0.6B (base) | 596 M | No disponible | Modelo generalista de la familia Qwen3 | No disponible en la informacion | Hugging Face (Qwen) |
| Otros modelos de 0,5-1B orientados a tool calling | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada. Frente al base, este checkpoint anade ajuste fino supervisado sobre 10.000 trayectorias de tool use, con una receta reproducible y documentada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial; conviene contactar con el autor antes de usarlo en produccion.
- Idiomas soportados no disponibles: no hay garantia de rendimiento multilingue mas alla de lo heredado de Qwen3-0.6B.
- Sesgos conocidos: no documentados; al derivar de Qwen3-0.6B, hereda los sesgos del modelo base y del dataset de trayectorias de tool use.
- Riesgo de alucinacion: inherente a un modelo de 0,6B parametros; su uso en produccion sin validacion adicional es arriesgado.
- Contexto limitado: el entrenamiento se realizo con secuencias de hasta 4.096 tokens, por lo que el rendimiento mas alla de esa longitud no esta garantizado.
- Naturaleza experimental: el checkpoint esta disenado para estudiar tool deference, no como asistente generalista; su comportamiento en tareas ajenas al tool calling puede degradarse respecto al base.
- Tamano reducido: 596 millones de parametros implican menor capacidad de razonamiento complejo y mayor tasa de errores en tareas largas o ambiguas.
- Adopcion muy baja (77 descargas, 0 likes en el momento de la consulta): no hay evidencia comunitaria de robustez en produccion.
- Posible discrepancia de identificador: la model card cita el identificador Tool-Deference/Qwen3-0.6B-SFT-Clean-Tool-Use, mientras que el repositorio consultado es aflah/Qwen3-0.6B-SFT-Clean-Tool-Use; verificar cual es la copia canonica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aflah/Qwen3-0.6B-SFT-Clean-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion de modelos: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
