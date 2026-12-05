# FactorialGenrativeModals/gamma-27b

## Resumen

Gamma 27B es una redistribución renombrada y reconfigurada de los pesos Ternary-Bonsai-2-27B de Prism ML, publicada por el usuario FactorialGenrativeModals bajo licencia Apache 2.0. No se trata de un modelo base original: el repositorio redistribuye los pesos ya cuantizados en formato ternario Q2_0, añade un system prompt propio que fija la identidad del modelo y modifica los valores por defecto de inferencia (contexto limitado a 8192 tokens, thinking desactivado, temperatura baja). El modelo conserva los 26.895.998.464 parámetros del original y su ventana de contexto nativa de hasta 262 144 tokens.

El interés del modelo reside en su empaquetado: al estar ya en cuantización ternaria de 2 bits, ocupa 8,3 GB en el repositorio y está pensado para ejecutarse en CPU con Ollama o llama.cpp, con soporte de visión mediante un proyector multimodal separado (`mmproj.gguf`) y de tool calling. La model card documenta explícitamente que el objetivo es el razonamiento profundo, el análisis de contexto largo y la programación compleja, aunque reconoce que la cuantización ternaria degrada la fiabilidad factual y aritmética.

Es relevante ahora porque demuestra un patrón de redistribución de pesos abiertos con identidad y parámetros de inferencia personalizados, útil para quien quiera desplegar un modelo de 27B en hardware modesto sin infraestructura GPU dedicada. Conviene tratarlo como un derivado experimental: cero descargas y cero likes en el momento de la ficha, y comportamiento medido en una única máquina de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Ternary-Bonsai-2-27B; detalles internos no disponibles) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262 144 tokens en el modelo base; 8192 tokens por defecto en este empaquetado |
| Tipos de cuantizacion | Q2_0 (ternaria, 2 bits); no se aplicaron cuantizaciones adicionales |
| Idiomas soportados | no disponible (el autor no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gamma-27b-Q2_0.gguf`) + proyector de visión `mmproj.gguf` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo original más allá de su naturaleza transformer y de su tamaño de 27B parámetros. El paquete redistribuido utiliza el renderizador y parser `qwen3.5` de Ollama, lo que sugiere compatibilidad con la familia de plantillas de chat de Qwen 3.5, y requiere una build reciente de llama.cpp con soporte para el esquema ternario Bonsai. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

La innovación técnica del empaquetado es de inferencia, no de entrenamiento: los pesos ya están en cuantización ternaria Q2_0, por lo que no se puede reducir más el tamaño sin pérdida adicional. El autor optimiza la velocidad desactivando el modo de razonamiento extendido por defecto (etiquetas think desactivadas vía `think: false` o `--hidethinking`), recortando el contexto a 8192 tokens, fijando temperatura baja y un límite de `num_predict`, y usando un system prompt conciso para reducir el coste de procesamiento del prompt. El modelo base soporta visión mediante un proyector multimodal separado.

## Capacidades

- Generación de texto conversacional multi-turno con contexto configurable hasta 262K tokens en el modelo base.
- Razonamiento profundo y análisis de documentos largos, aunque con modo de pensamiento desactivado por defecto en este empaquetado.
- Generación de código y tareas de programación compleja, según declara el autor.
- Tool calling / function calling, indicado en la model card.
- Capacidades de visión cuando se carga junto con `mmproj.gguf` y un runtime compatible.
- Identidad fijada por system prompt: responde como Gamma 27B y se le instruye a no reclamar ser Qwen, ChatGPT u otro modelo.
- Capacidades multilingües: no disponibles (no se declara lista de idiomas).

## Casos de uso

- Despliegue en CPU sin GPU: el formato ternario Q2_0 y los 8,3 GB del repositorio permiten ejecutar un modelo de 27B en máquinas sin acelerador dedicado mediante Ollama o llama.cpp, útil para prototipos y entornos de desarrollo con hardware limitado.
- Asistente de programación local: con tool calling y generación de código, puede integrarse en un IDE o CLI que consulte el modelo vía API compatible con Ollama para autocompletar funciones y explicar fragmentos, aceptando la latencia de 2-4 tok/s medida en CPU.
- Análisis de documentos largos por lotes: el contexto nativo de 262K tokens del modelo base permite procesar informes o expedientes completos, aunque en este empaquetado habría que elevar el límite de 8192 tokens en la configuración de inferencia.
- Procesamiento de imágenes con texto: cargando `mmproj.gguf`, puede describir o extraer información de capturas y documentos escaneados en flujos de digitalización sin infraestructura GPU.
- Experimentación e investigación sobre cuantización ternaria: sirve como banco de pruebas para medir la degradación de calidad de un modelo de 27B a 2 bits en tareas factuales y aritméticas frente a versiones de mayor precisión.
- Chatbot de soporte interno con identidad controlada: el system prompt fija nombre y estilo, lo que facilita desplegar un asistente con marca propia en entornos corporativos donde no se quiere que el modelo atribuya sus respuestas a otro proveedor.
- Evaluación de pipelines de agentes multi-paso: el soporte de tool calling permite probar orquestadores de agentes en local antes de migrar a modelos mayores alojados en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye mediciones cualitativas realizadas en una única máquina de CPU con thinking desactivado:

| Prompt | Resultado | Velocidad |
|---|---|---|
| Who are you? Answer in one sentence. | "I am Horizon Maxi, the largest model in the family at 27B pa" | 2,2 tok/s |
| What is 17*23? Answer with the number only. | "391" | 2,8 tok/s |
| What is the capital of France? One word. | "Paris" | 4,5 tok/s |
| Write a Python function that returns the sum of a list. | Fragmento de función Python | 2,2 tok/s |

El autor advierte que estas cifras provienen de una sola máquina y variarán según el hardware.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso principal, ya que el empaquetado está pensado para CPU; los pesos ocupan aproximadamente 8,3 GB en disco y deben caber en memoria RAM junto con el contexto.
- GPU recomendadas: no especificadas por el autor; al ser GGUF ternario, puede ejecutarse con offload parcial en GPUs consumer con suficiente VRAM (por ejemplo, 12-24 GB) mediante llama.cpp, aunque no hay datos medidos.
- Cabe en GPU consumer: probablemente sí con offload parcial en tarjetas de 16-24 GB, pero no hay confirmación del autor.
- Opciones de despliegue: Ollama 0.40.6 o superior (renderizador `qwen3.5`) y llama.cpp reciente con soporte ternario Bonsai; otros runtimes no están documentados.
- Latencia y throughput: 2,2 a 4,5 tok/s medidos en CPU con thinking desactivado; el autor no reporta cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Gamma 27B | ~27B | 262K nativo / 8192 por defecto | Ternaria Q2_0 | Apache 2.0 | Redistribucion con identidad propia; 0 descargas |
| prism-ml/Ternary-Bonsai-2-27B-gguf | ~27B | 262K | Ternaria Q2_0 | Apache 2.0 | Modelo base original del que deriva Gamma 27B |
| Alternativas de 27B en FP16/INT8 | ~27B | variable | 8-16 bits | variable | No disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Gamma 27B con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización ternaria de 2 bits degrada la calidad: el autor anticipa errores factuales y aritméticos, especialmente notables en modelos pequeños.
- El system prompt fija identidad y estilo, pero no corrige la fiabilidad factual; en la prueba documentada el modelo se identifica erróneamente como "Horizon Maxi" en lugar de Gamma 27B.
- El contexto por defecto está recortado a 8192 tokens frente a los 262K del modelo base; usos de contexto largo requieren reconfigurar la inferencia.
- La visión exige `mmproj.gguf` y un runtime compatible con el proyector multimodal.
- Las mediciones de velocidad proceden de una sola máquina de CPU y no son representativas de otros entornos.
- Es un derivado no oficial: no está afiliado ni respaldado por Prism ML, y el autor lo declara explícitamente.
- Repositorio sin tracción (0 descargas, 0 likes) y creado recientemente; no hay validación comunitaria del comportamiento.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución a Prism ML según LICENSE y NOTICE.
- No se declara lista de idiomas soportados, por lo que el rendimiento multilingüe es incierto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FactorialGenrativeModals/gamma-27b
- Modelo base original: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
