# aflah/qwen2.5-1.5b-clean

## Resumen

`aflah/qwen2.5-1.5b-clean` es un checkpoint de Qwen2.5-1.5B-Instruct ajustado mediante supervisión completa (full-parameter SFT) en BF16 sobre 10.000 trayectorias "limpias" de uso de herramientas del dataset `Tool-Deference/dolci-tool-use-10k-clean`. Lo publica el usuario `aflah` en el Hub de Hugging Face, y su propósito declarado es servir como punto de partida para estudiar si los modelos de lenguaje ceden ante respuestas incorrectas de herramientas (el fenómeno conocido como *tool deference*).

El modelo conserva la arquitectura y el tamaño del base: un transformer denso de Qwen2.5 con 1.543.714.304 parámetros y una ventana de contexto nativa de 32.768 tokens (la model card limita el entrenamiento a 4.096 tokens renderizados). Es relevante ahora porque forma parte de una colección de checkpoints comparables (variantes "clean" frente a otras condiciones experimentales) destinadas a analizar el comportamiento de los LLM cuando una herramienta devuelve información errónea, un problema práctico en pipelines de agentes en producción.

Al ser un ajuste de instrucciones sobre Qwen2.5-1.5B-Instruct, hereda las capacidades conversacionales y de *tool calling* del base, pero no añade visión, audio ni un modo de razonamiento extendido. Su utilidad principal es experimental y de investigación, no un modelo generalista de propósito comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2, decoder-only) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el base; entrenamiento limitado a 4.096 tokens |
| Tipos de cuantizacion | BF16 (checkpoint publicado); cuantizaciones GGUF/AWQ/INT8 no publicadas |
| Idiomas soportados | no disponible en la model card; el base Qwen2.5 cubre multiples idiomas |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 3,1 GB, checkpoint consolidado con tokenizer y chat template) |

## Arquitectura y entrenamiento

El modelo es un ajuste supervisado de parámetros completos (full-parameter SFT) sobre `Qwen/Qwen2.5-1.5B-Instruct`. El entrenamiento se realizó en BF16 con FlashAttention 2, gradient checkpointing y una sola GPU. Se usaron 10.000 ejemplos del dataset `Tool-Deference/dolci-tool-use-10k-clean`, muestreados de forma determinista con semilla 42 y truncados a 4.096 tokens renderizados.

Los hiperparámetros registrados en la model card son: 1 época, 625 pasos de optimizador, learning rate 1e-5 con scheduler coseno, weight decay 0.1, microbatch de 1 por GPU con acumulación de gradientes de 16 pasos (tamaño efectivo de batch 16), *packing* desactivado y semilla 42. No se documenta RLHF, DPO ni otra fase de alineamiento posterior. El checkpoint publicado está consolidado (no es un estado de entrenamiento fragmentado) e incluye tokenizer y plantilla de chat.

La innovación metodológica no está en la arquitectura, sino en el objetivo del experimento: comparar este ajuste "clean" con otras variantes de la colección `Tool-Deference/tool-error-analysis-finetuning` para medir la tendencia del modelo a aceptar respuestas de herramientas incorrectas. No se documenta decodificación especulativa, atención lineal ni otras técnicas especiales.

## Capacidades

- Generación de texto conversacional en formato chat, heredada de Qwen2.5-1.5B-Instruct.
- *Tool calling* / *function calling*: el ajuste se realizó específicamente sobre trayectorias de uso de herramientas, por lo que el formato de invocación y respuesta de herramientas está reforzado.
- Razonamiento multi-paso dentro de una trayectoria de herramienta: el dataset contiene trayectorias de 10.000 ejemplos con llamadas encadenadas.
- Capacidad multilingüe: no documentada en la model card; el base Qwen2.5 soporta múltiples idiomas, pero este ajuste se entrenó solo con el dataset en inglés (según el nombre del dataset, no confirmado).
- No incluye visión, audio, ni modo de razonamiento extendido (etiquetas think).
- No se documenta soporte explícito de agentes autónomos más allá del bucle de llamada a herramienta.

## Casos de uso

- Investigación sobre *tool deference*: usar este checkpoint como condición "clean" en experimentos que comparan cómo distintos modelos aceptan o rechazan respuestas erróneas de herramientas. Es el caso de uso principal y el que motiva la publicación.
- Evaluación de robustez en pipelines de agentes: integrar el modelo en un banco de pruebas donde se inyectan respuestas de herramienta corruptas y se mide la tasa de aceptación, gracias a que el ajuste se hizo sobre trayectorias de herramienta reales.
- Prototipado de asistentes con *function calling* en entornos de bajo coste: con 1.500 millones de parámetros y BF16, cabe en una GPU de consumo (por ejemplo, RTX 4090 con 24 GB) y permite iterar rápido en local.
- Generación de código asistida por herramientas: el modelo puede emitir llamadas a funciones (ejecución de código, consultas a APIs) en un bucle conversacional, adecuado para prototipos de IDE o scripts de automatización.
- Extracción estructurada de datos mediante herramientas: usar el modelo para decidir qué función invocar y con qué argumentos en tareas de parsing o consulta a bases de datos, aprovechando el formato de chat de Qwen2.5.
- Baseline para *fine-tuning* posterior: al ser un checkpoint consolidado con tokenizer y chat template, sirve como punto de partida para ajustes adicionales en dominios específicos de uso de herramientas.
- Docencia y reproducción de experimentos: el repositorio de código asociado permite reproducir la generación de datos, el entrenamiento y la evaluación con semilla fija (42), lo que facilita su uso en cursos o laboratorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de evaluación de *tool deference*; solo describe la receta de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 3,1 GB de pesos más memoria de activaciones y KV cache; en la práctica, entre 4 y 6 GB para contexto moderado.
- VRAM estimada en cuantización INT8: aproximadamente 1,6 GB de pesos; en INT4/GGUF Q4: alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16 (RTX 3060 12 GB, RTX 4070, RTX 4090); A100/H100 no son necesarias y estarían sobredimensionadas.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: `transformers` (según la model card), text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` están presentes), vLLM y llama.cpp/Ollama si se generan conversiones GGUF (no publicadas).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aflah/qwen2.5-1.5b-clean` | 1,54 B | 32.768 (entrenado a 4.096) | SFT en trayectorias de herramienta "clean" | no disponible | Hub de Hugging Face |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1,54 B | 32.768 | Instruct generalista con *tool calling* | Apache 2.0 (según el base) | Hub de Hugging Face |
| Otras variantes de `Tool-Deference/tool-error-analysis-finetuning` | 1,54 B | 32.768 | SFT con condiciones experimentales distintas | no disponible | Hub de Hugging Face (colección) |

El modelo base `Qwen/Qwen2.5-1.5B-Instruct` es el comparador natural: misma arquitectura y tamaño, pero sin el ajuste específico en trayectorias de herramienta. Las otras variantes de la colección `Tool-Deference` comparten receta y base, diferenciándose en la condición experimental de los datos. No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base (Qwen2.5-1.5B-Instruct) antes de usarlo en producción.
- Idiomas no documentados: el ajuste se realizó sobre un dataset con nombre en inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Riesgo de alucinación: como todo modelo de 1,5 B parámetros, puede generar contenido incorrecto; además, el objeto de estudio es precisamente su tendencia a aceptar respuestas erróneas de herramientas, lo que es un riesgo directo en producción.
- Contexto de entrenamiento limitado a 4.096 tokens: aunque el base soporta 32.768, el ajuste no se entrenó con secuencias más largas, por lo que el comportamiento más allá de 4.096 tokens no está garantizado.
- Es un checkpoint experimental de investigación, no un modelo validado para producción; no hay benchmarks publicados que respalden su calidad.
- El modelo no incluye visión, audio ni modo de razonamiento extendido.
- El número de descargas (83) y de likes (0) indica una adopción muy baja; no hay evidencia comunitaria de su robustez.
- La model card usa un identificador de modelo distinto (`Tool-Deference/Qwen2.5-1.5B-SFT-Clean-Tool-Use`) al del repositorio (`aflah/qwen2.5-1.5b-clean`), lo que puede causar confusión al cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/qwen2.5-1.5b-clean
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección de modelos: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
