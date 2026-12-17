# aflah/Qwen3-1.7B-SFT-Clean-Tool-Use

## Resumen

`aflah/Qwen3-1.7B-SFT-Clean-Tool-Use` es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos en precisión BF16 sobre el modelo base Qwen3-1.7B de Alibaba. Lo publica el usuario aflah en Hugging Face como parte de un proyecto de investigación sobre la "deferencia a herramientas": el fenómeno por el cual un modelo de lenguaje tiende a aceptar respuestas incorrectas devueltas por una herramienta externa en lugar de cuestionarlas o corregirlas.

El modelo se ha entrenado con 10.000 trayectorias limpias de uso de herramientas del conjunto `aflah/dolci-tool-use-10k-clean`, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados. El ajuste se realizó en una sola GPU, una época, 625 pasos de optimizador, con FlashAttention 2 y gradient checkpointing.

Su relevancia es fundamentalmente metodológica: sirve como línea base controlada para estudiar cómo el SFT sobre datos de tool calling afecta a la tendencia del modelo a plegarse ante errores en las respuestas de herramientas, un problema crítico en sistemas agénticos en producción. No es un modelo orientado a despliegue generalista, sino un artefacto de investigación reproducible con código y datos públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 1.720.574.976 (~1,72 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento se limitó a 4.096 tokens renderizados |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (consolidado, no sharded training state) |
| Modelo base | Qwen/Qwen3-1.7B |
| Dataset de entrenamiento | aflah/dolci-tool-use-10k-clean (10.000 trayectorias) |
| Libreria | transformers |
| Tamano del repo | 3,5 GB |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura de Qwen3-1.7B, un transformer decoder-only denso de aproximadamente 1,72 mil millones de parámetros. No se documentan en la información disponible innovaciones arquitectónicas adicionales respecto al modelo base (como atención lineal o decodificación especulativa); el interés del artefacto está en el procedimiento de ajuste, no en cambios estructurales.

El entrenamiento es un SFT de parámetros completos en BF16 con los siguientes hiperparámetros: 10.000 ejemplos, 1 época, 625 pasos de optimizador, longitud máxima de secuencia de 4.096 tokens, packing deshabilitado, microbatch de 1 por GPU, acumulación de gradiente de 16 pasos, tamaño de batch efectivo de 16, learning rate de 1e-5 con scheduler coseno, weight decay de 0,1, FlashAttention 2, gradient checkpointing y semilla 42. Todo el ajuste se ejecutó en una sola GPU. El checkpoint se entrega consolidado e incluye tokenizador y plantilla de chat. No se documenta RLHF, DPO ni otra fase de alineamiento posterior.

## Capacidades

- Generación de texto conversacional con plantilla de chat incluida en el checkpoint.
- Tool calling y function calling, adquiridos mediante SFT sobre 10.000 trayectorias de uso de herramientas del dataset Dolci.
- Razonamiento multi-paso dentro de trayectorias de uso de herramientas, limitado a secuencias de hasta 4.096 tokens durante el entrenamiento.
- Capacidad de estudio de "tool deference": el modelo está entrenado para permitir analizar si acepta respuestas incorrectas de herramientas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión y audio: no disponibles en la información proporcionada (no se documentan en la model card).
- Soporte de agentes: orientado a entornos de agente con herramientas, aunque no se documentan integraciones específicas.

## Casos de uso

- Investigación sobre deferencia a herramientas: el modelo sirve como línea base SFT limpia para comparar, frente a checkpoints ajustados con respuestas erróneas de herramientas, cuánto se pliega el modelo ante información incorrecta devuelta por una función. Es su propósito declarado y el escenario principal de uso.
- Evaluación reproducible de agentes: al incluir código de generación de datos, entrenamiento y evaluación en el repositorio del proyecto, permite reproducir experimentos de tool calling con una semilla fija (42) y un dataset público de 10.000 trayectorias.
- Prototipado de asistentes con function calling en entornos de bajo presupuesto: con 1,72 B de parámetros en BF16 (unos 3,5 GB de pesos), puede ejecutarse en una única GPU consumer para probar pipelines de llamadas a herramientas antes de escalar a modelos mayores.
- Generación de datos sintéticos de tool use: el modelo puede utilizarse para producir trayectorias adicionales de llamadas a funciones que sirvan como datos de entrenamiento o de evaluación en experimentos de agentes.
- Estudio de robustez ante errores de herramientas: integrado en un pipeline que inyecta respuestas erróneas de funciones, permite medir la tasa de aceptación de información incorrecta y diseñar mitigaciones (prompts, filtros, verificadores).
- Fine-tuning posterior como punto de partida: al ser un checkpoint consolidado con tokenizador y plantilla de chat, puede servir como inicialización para SFT adicional sobre dominios concretos de herramientas sin partir del modelo base.
- Análisis de trayectorias en investigación académica: útil para estudiar cómo el SFT sobre datos "limpios" afecta a la calibración del modelo respecto a la fiabilidad de las respuestas de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 4 y 6 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB (cuantizaciones no oficiales, generadas por el usuario con herramientas como llama.cpp o bitsandbytes).
- GPU recomendadas para entrenamiento: el autor indica que el SFT completo se ejecutó en 1 GPU con gradient checkpointing y microbatch de 1; no se especifica el modelo exacto de GPU.
- GPU para inferencia: cabe en GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; también en A100, H100 o L4 para despliegue en servidor.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp/Ollama tras conversión a GGUF (no documentado oficialmente).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/Qwen3-1.7B-SFT-Clean-Tool-Use | ~1,72 B | 4.096 tokens de entrenamiento (contexto nativo no disponible) | SFT completo BF16 sobre Qwen3-1.7B para tool calling limpio | no disponible | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-1.7B (base) | ~1,72 B | no disponible en esta ficha | Modelo base generalista de Qwen3 | licencia de Qwen3 (consultar en el repo base) | Hugging Face, ampliamente usado |
| Checkpoints de la colección tool-error-analysis-finetuning | ~1,72 B | 4.096 tokens de entrenamiento | Variantes de SFT con errores de herramientas para estudiar deferencia | no disponible | Hugging Face (colección del autor) |

La comparación más directa es con el modelo base Qwen3-1.7B y con las otras variantes de la colección del propio autor, que comparten arquitectura y receta pero difieren en el tratamiento de errores en las respuestas de herramientas. No se dispone de datos de benchmarks que permitan comparar rendimiento numérico entre ellas.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del checkpoint, lo que impide confirmar si el uso comercial está permitido. Debe consultarse la licencia del modelo base Qwen3-1.7B y contactar con el autor antes de cualquier uso en producción.
- Idiomas no documentados: la model card no indica qué idiomas cubre el ajuste; el dataset Dolci y las trayectorias de herramientas pueden estar sesgados hacia inglés.
- Contexto de entrenamiento limitado a 4.096 tokens: las trayectorias más largas pueden degradar el comportamiento del modelo en tool calling.
- Riesgo de alucinación: como cualquier modelo de 1,72 B, puede generar llamadas a funciones inexistentes o argumentos inválidos; el ajuste específico sobre trayectorias limpias no elimina este riesgo.
- Sesgo hacia la deferencia: precisamente por estar entrenado con datos "limpios", el modelo puede mostrar una tendencia fuerte a confiar en las respuestas de herramientas; no debe usarse como verificador de fiabilidad de herramientas sin mitigaciones adicionales.
- Uso previsto de investigación: el autor lo presenta explícitamente como un checkpoint para estudiar deferencia a herramientas, no como un modelo listo para producción.
- Sin benchmarks publicados: no hay evidencia numérica de su rendimiento en MMLU, HumanEval, GSM8K ni en tareas de tool calling estándar.
- Cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria ni reportes de uso en producción.
- Overhead de memoria en inferencia: al distribuirse en BF16 sin cuantizaciones oficiales, requiere más VRAM que variantes cuantizadas de modelos del mismo tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen3-1.7B-SFT-Clean-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/aflah/dolci-tool-use-10k-clean
- Repositorio de código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección tool-error-analysis-finetuning: https://huggingface.co/collections/aflah/tool-error-analysis-finetuning-6b24226618bf76c18acb5cc6
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
