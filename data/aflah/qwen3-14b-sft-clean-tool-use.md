# aflah/Qwen3-14B-SFT-Clean-Tool-Use

## Resumen

Qwen3-14B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos, en precisión BF16, derivado del modelo base Qwen/Qwen3-14B y publicado por el usuario aflah en Hugging Face. No es un modelo nuevo de propósito general, sino una variante experimental orientada a investigar un fenómeno concreto: si los modelos de lenguaje tienden a plegarse ante respuestas incorrectas de herramientas (tool deference). Para ello se entrenó sobre 10.000 trayectorias limpias de uso de herramientas del conjunto Dolci, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados por ejemplo.

El modelo conserva la arquitectura y el tamaño del Qwen3-14B original (14.768.307.200 parámetros según los metadatos del Hub), con un contexto de entrenamiento de 4.096 tokens. Su relevancia es fundamentalmente metodológica: sirve como punto de control para comparar cómo el ajuste fino con datos limpios de tool calling afecta a la propensión del modelo a aceptar o cuestionar respuestas erróneas de herramientas, un problema crítico en pipelines de agentes en producción.

El repositorio ocupa 29,5 GB y contiene pesos consolidados (no el estado fragmentado de entrenamiento), junto con el tokenizador y la plantilla de chat. La licencia y los idiomas soportados no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-14B); detalles internos no disponibles |
| Parametros totales | 14.768.307.200 (14,77 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de secuencia usada en el entrenamiento SFT); el contexto nativo del modelo base no se detalla en la información proporcionada |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (repositorio de 29,5 GB, pesos consolidados) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer decoder-only de 14,77 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado de parámetros completos en BF16, con 10.000 ejemplos de entrenamiento, 1 época y 625 pasos de optimizador. La longitud máxima de secuencia fue de 4.096 tokens, sin packing, con microbatch de 1 por GPU, acumulación de gradiente de 8 pasos y tamaño de batch efectivo de 16. El learning rate fue de 1e-5 con scheduler coseno y weight decay de 0,1.

El entrenamiento utilizó FlashAttention 2, se ejecutó en 2 GPU con FSDP2 de sharding completo y checkpointing de activaciones para gestionar la memoria. La semilla fue 42 en todo el proceso. Los datos provienen del conjunto aflah/dolci-tool-use-10k-clean, formado por 10.000 trayectorias limpias de uso de herramientas del dataset Dolci, muestreadas de forma determinista con semilla 42 y truncadas a 4.096 tokens renderizados. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación adicionales; el objetivo declarado es estudiar el comportamiento de "tool deference" ante respuestas incorrectas de herramientas.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat incluida en el repositorio.
- Uso de herramientas (tool calling / function calling), reforzado específicamente mediante el ajuste fino sobre trayectorias de tool use.
- Razonamiento multi-paso orientado a agentes, al estar entrenado con trayectorias de uso de herramientas.
- Capacidad de análisis de deferencia a herramientas: el checkpoint está pensado para evaluar si el modelo acepta respuestas erróneas de herramientas o las cuestiona.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento tipo "thinking": no documentado en la información disponible.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigación sobre fiabilidad de agentes: el modelo sirve como checkpoint de referencia para medir la tasa de "tool deference" (aceptación de respuestas incorrectas de herramientas) frente al modelo base Qwen3-14B, usando el repositorio de código del proyecto para reproducir la evaluación.
- Evaluación comparativa de ajuste fino con datos limpios: permite estudiar si un SFT sobre 10.000 trayectorias limpias de tool use reduce o no la propensión a plegarse ante errores de herramientas, en un entorno controlado con semilla fija y receta reproducible.
- Desarrollo de pipelines de agentes con función calling: el modelo puede integrarse en flujos donde se invocan APIs o funciones externas, aprovechando su entrenamiento específico en trayectorias de tool use con contexto de hasta 4.096 tokens por interacción.
- Generación de respuestas conversacionales con herramientas en entornos de laboratorio: adecuado para prototipos de asistentes que necesitan llamar a funciones y mantener diálogos multi-turno dentro de la ventana de 4.096 tokens.
- Análisis de robustez ante errores de herramientas: útil para construir conjuntos de prueba que inyectan respuestas erróneas de herramientas y observar cómo responde el modelo, como paso previo al diseño de salvaguardas en producción.
- Reproducción de experimentos académicos: al publicarse la receta completa (hiperparámetros, semilla, dataset y código), el checkpoint permite replicar y extender estudios sobre deferencia a herramientas en modelos de ~14B.
- Base para ajustes posteriores: al ser un checkpoint consolidado con tokenizador y plantilla de chat, puede servir como punto de partida para otros SFT o para cuantización y despliegue en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 29,5 GB solo para los pesos (14,77 mil millones de parámetros × 2 bytes), más memoria para KV cache y activaciones; se recomienda al menos 40 GB de VRAM para inferencia cómoda en BF16.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o similares para BF16; en GPUs consumer de 24 GB (RTX 3090/4090) no cabe en BF16 sin cuantización.
- Cabe en GPU consumer solo con cuantización (por ejemplo, 4 bits), aunque el autor no publica versiones cuantizadas; habría que generarlas a partir de los safetensors.
- Opciones de despliegue: transformers (uso documentado por el autor con `AutoModelForCausalLM` y `device_map="auto"`), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub); vLLM, llama.cpp u Ollama no están documentados en la información disponible.
- Latencia y throughput estimados: no disponibles.
- El entrenamiento se realizó en 2 GPU con FSDP2 y checkpointing de activaciones, lo que da una referencia del hardware usado para el ajuste fino, no para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-SFT-Clean-Tool-Use | 14,77B | 4.096 tokens (entrenamiento SFT) | SFT completo en BF16 sobre trayectorias limpias de tool use | No disponible | Hugging Face (aflah) |
| Qwen/Qwen3-14B (modelo base) | 14,77B | No disponible en la información proporcionada | Modelo base de propósito general | No disponible en la información proporcionada | Hugging Face (Qwen) |
| Otros checkpoints de la colección tool-error-analysis-finetuning | No disponible | No disponible | Variantes de análisis de errores de herramientas | No disponible | Hugging Face (colección de aflah) |

La comparación directa más relevante es con el modelo base Qwen/Qwen3-14B, del que este checkpoint es un ajuste fino; la diferencia principal es el entrenamiento SFT sobre 10.000 trayectorias de tool use y el objetivo experimental de medir deferencia a herramientas. No se dispone de datos de benchmarks que permitan comparar rendimiento numérico con alternativas.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; hay que verificar la licencia del modelo base Qwen/Qwen3-14B y la del propio checkpoint antes de usarlo en producción.
- Idiomas soportados no documentados: no hay garantía de comportamiento multilingüe más allá de lo heredado del modelo base.
- Contexto de entrenamiento limitado a 4.096 tokens: las interacciones más largas pueden degradar el rendimiento del tool calling aprendido.
- Riesgo de alucinación y de deferencia a herramientas: el propio objetivo del checkpoint es estudiar si el modelo acepta respuestas incorrectas de herramientas, por lo que no debe asumirse que corrija errores de herramientas en producción.
- Entrenado con solo 1 época y 10.000 ejemplos: el ajuste es ligero y puede no generalizar a dominios de herramientas distintos de los del dataset Dolci.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas estándar (MMLU, HumanEval, GSM8K, etc.).
- Repositorio de 29,5 GB en BF16: requiere hardware de gama alta o cuantización para despliegue.
- Modelo de investigación con 0 descargas y 1 like en el momento de la consulta: ecosistema de soporte y validación comunitaria muy limitado.
- No se documentan salvaguardas adicionales ni técnicas de alineación posteriores al SFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen3-14B-SFT-Clean-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/aflah/dolci-tool-use-10k-clean
- Repositorio de código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección de modelos tool-error-analysis-finetuning: https://huggingface.co/collections/aflah/tool-error-analysis-finetuning-6b24226618bf76c18acb5cc6
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
