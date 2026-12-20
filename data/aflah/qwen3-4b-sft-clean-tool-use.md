# aflah/Qwen3-4B-SFT-Clean-Tool-Use

## Resumen

Qwen3-4B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos en BF16 del modelo Qwen/Qwen3-4B, publicado por el usuario aflah en Hugging Face. Su propósito declarado no es tanto ofrecer un asistente de uso general como servir de objeto de estudio: el autor lo describe como un checkpoint para investigar si los modelos de lenguaje "defer" (ceden) ante respuestas de herramientas incorrectas, es decir, si aceptan como válido un resultado erróneo devuelto por una función externa.

El modelo se ha entrenado con 10.000 trayectorias limpias de uso de herramientas del dataset Tool-Deference/dolci-tool-use-10k-clean, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados. Se trata de un ajuste fino de una sola época sobre el modelo base Qwen3-4B, con 625 pasos de optimizador y una longitud máxima de secuencia de 4.096 tokens.

Su relevancia actual es metodológica: los modelos con capacidad de tool calling se despliegan cada vez más en agentes que dependen de APIs y funciones externas, y entender cómo reaccionan cuando una herramienta devuelve información incorrecta es clave para diseñar sistemas robustos. Este checkpoint proporciona una referencia reproducible para ese análisis, junto con el código de generación de datos, entrenamiento y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino de parámetros completos |
| Parametros totales | 4.022.468.096 (aproximadamente 4,0 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento (longitud máxima de secuencia); contexto nativo del modelo base Qwen3-4B no disponible en la información proporcionada |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint consolidado, no estado de entrenamiento particionado) |
| Tamano del repositorio | 8,1 GB |
| Modelo base | Qwen/Qwen3-4B |
| Dataset de entrenamiento | Tool-Deference/dolci-tool-use-10k-clean (10.000 trayectorias) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only de aproximadamente 4.022 millones de parámetros, y aplica un ajuste fino supervisado de parámetros completos en precisión BF16. No se trata de un modelo MoE ni de una arquitectura híbrida: es un ajuste denso convencional sobre el modelo base.

La receta de entrenamiento documentada por el autor es la siguiente: 10.000 ejemplos de entrenamiento, 1 época, 625 pasos de optimizador, longitud máxima de secuencia de 4.096 tokens, packing deshabilitado, microbatch de 1 por GPU con acumulación de gradientes de 16 pasos (tamaño de batch efectivo de 16), tasa de aprendizaje de 1e-5 con scheduler coseno, weight decay de 0,1, atención FlashAttention 2, gradient checkpointing para ahorrar memoria de activaciones, paralelismo en 1 GPU y semilla 42. El dataset utilizado son 10.000 trayectorias limpias de uso de herramientas de Dolci, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados.

La innovación destacable no es arquitectónica sino experimental: el checkpoint está diseñado específicamente para estudiar el fenómeno de "tool deference", esto es, la tendencia de un modelo a aceptar respuestas incorrectas de herramientas externas en lugar de cuestionarlas. El repositorio del proyecto incluye el código de generación de datos, entrenamiento y evaluación. El checkpoint se publica consolidado (no como estado de entrenamiento particionado) e incluye el tokenizador y la plantilla de chat.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat incluida en el repositorio.
- Tool calling y function calling, capacidad reforzada mediante el ajuste fino sobre trayectorias de uso de herramientas.
- Razonamiento multi-paso orientado a agentes que invocan herramientas externas y procesan sus respuestas.
- Capacidad de estudio del comportamiento de "tool deference": el modelo está entrenado para permitir analizar si cede ante respuestas incorrectas de herramientas.
- Capacidades heredadas del modelo base Qwen3-4B (razonamiento, código, matemáticas, multilingüismo), aunque no se documentan explícitamente en la información proporcionada.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Investigación sobre fiabilidad de agentes: el modelo sirve como sujeto experimental para medir la tasa de "tool deference", es decir, con qué frecuencia acepta como correcta una respuesta errónea devuelta por una función. Se usaría ejecutando trayectorias con respuestas de herramienta manipuladas y evaluando la respuesta del modelo frente al repositorio de evaluación del proyecto.
- Evaluación de robustez en pipelines de tool calling: permite construir pruebas comparativas entre modelos ajustados y no ajustados para determinar si el SFT sobre trayectorias limpias reduce o aumenta la tendencia a cuestionar resultados sospechosos.
- Generación de datos sintéticos de uso de herramientas: al estar ajustado sobre trayectorias Dolci, puede utilizarse para generar nuevas trayectorias de llamadas a funciones en formato conversacional, útiles para aumentar datasets de entrenamiento de agentes.
- Prototipado de asistentes con acceso a APIs: con 4.096 tokens de ventana de entrenamiento, es adecuado para flujos de conversación cortos donde el modelo debe decidir qué función invocar y cómo interpretar su salida, por ejemplo consultas a bases de datos o cálculos externos.
- Análisis académico de alineación y confianza: el checkpoint permite estudiar cómo el ajuste fino supervisado sobre datos "limpios" afecta a la calibración del modelo respecto a la calidad de las fuentes externas, un tema relevante para el diseño de agentes verificables.
- Reproducción de experimentos: al documentarse la receta completa (semilla, hiperparámetros, dataset, hardware), el modelo sirve como referencia reproducible para replicar estudios de tool deference en otros modelos base de la familia Qwen3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (4.022 millones de parámetros a 2 bytes por parámetro), más memoria para el contexto y las activaciones; en la práctica se recomienda al menos 10-12 GB de VRAM para inferencia con contexto moderado.
- En cuantización de 8 bits, los pesos ocuparían aproximadamente 4 GB; en 4 bits, aproximadamente 2 GB, aunque no se documentan cuantizaciones publicadas para este checkpoint.
- GPU recomendadas: el entrenamiento se realizó en 1 GPU con gradient checkpointing y FlashAttention 2, lo que sugiere que el ajuste fino completo en BF16 cabe en una GPU de gama alta (A100 40/80 GB o H100); para inferencia, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) son suficientes en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en BF16, y en tarjetas de 8 GB si se cuantiza.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (etiqueta text-generation-inference y endpoints_compatible en los metadatos), y previsiblemente vLLM, llama.cpp u Ollama si se generan conversiones GGUF, aunque estas últimas no están documentadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-SFT-Clean-Tool-Use | 4,02 mil millones | 4.096 tokens de entrenamiento | SFT completo en BF16 para tool calling y estudio de tool deference | no disponible | Hugging Face (79 descargas, 0 likes) |
| Qwen/Qwen3-4B | 4,02 mil millones | no disponible en la información proporcionada | Modelo base de propósito general | no disponible en la información proporcionada | Hugging Face |
| Otros modelos de 4B con tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con su modelo base, Qwen/Qwen3-4B: comparten arquitectura y número de parámetros, pero este checkpoint ha recibido un ajuste fino supervisado de una época sobre 10.000 trayectorias de uso de herramientas, lo que lo especializa en tool calling y en el estudio del comportamiento de deferencia ante errores de herramientas. No se dispone de datos de benchmarks que permitan comparar su rendimiento frente al modelo base ni frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del checkpoint, lo que impide confirmar si el uso comercial está permitido. Debe consultarse con el autor o verificarse en el repositorio antes de cualquier despliegue en producción.
- Idiomas soportados no disponibles: no se documenta qué idiomas cubre el ajuste fino; el dataset de entrenamiento parece estar orientado a inglés, por lo que el rendimiento en castellano no está garantizado.
- Ventana de contexto limitada en entrenamiento: las trayectorias se limitaron a 4.096 tokens, por lo que el comportamiento del modelo con contextos más largos no está validado.
- Riesgo de alucinación: como todo modelo de 4B parámetros, puede generar contenido incorrecto o inventar llamadas a funciones; además, su propósito experimental es precisamente medir su tendencia a aceptar respuestas erróneas de herramientas, lo que lo hace inadecuado como componente crítico sin verificación externa.
- Sesgos conocidos: no se documentan análisis de sesgos en la información proporcionada.
- Riesgo de sobreajuste al dataset: una sola época sobre 10.000 trayectorias de un único dataset (Dolci) puede limitar la generalización a otros formatos de herramientas o dominios.
- Advertencia de uso en producción: se trata de un checkpoint de investigación con 79 descargas y 0 likes, sin evaluación publicada ni garantías de calidad; no debe desplegarse en producción sin una evaluación propia.
- La model card usa un identificador de modelo distinto ("Tool-Deference/Qwen3-4B-SFT-Clean-Tool-Use") al del repositorio publicado ("aflah/Qwen3-4B-SFT-Clean-Tool-Use"), lo que puede causar confusión al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen3-4B-SFT-Clean-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección de modelos del proyecto: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Enlace de búsqueda web sin relación con el modelo (descartado): https://www.cloudspress.com/microsoft-loop-vs-notion-a-comprehensive-comparison-for-productivity-tools/
