# aflah/Qwen2.5-1.5B-SFT-Augmented-Tool-Use

## Resumen

Qwen2.5-1.5B-SFT-Augmented-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos publicado por el usuario aflah sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su finalidad es de investigación: estudiar si los modelos de lenguaje tienden a deferir ante respuestas incorrectas de herramientas (tool deference), es decir, si aceptan como válida una salida errónea devuelta por una función o API en lugar de detectar el error.

El modelo se entrenó con 10.000 trayectorias del dataset aflah/dolci-tool-use-10k-augmented, de las cuales 1.608 contienen respuestas de herramienta corruptas (1.366 corrupciones deterministas de oráculo y 242 corrupciones generadas por LLM en búsquedas web) y 8.392 filas limpias sin modificar. La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct (transformer decoder-only, 1.543.714.304 parámetros), con una longitud máxima de secuencia durante el entrenamiento de 4.096 tokens.

Es relevante ahora porque aborda un problema poco explorado en el despliegue de agentes con tool calling: la fiabilidad del modelo cuando las herramientas devuelven información errónea o manipulada. El checkpoint se distribuye en bf16 con safetensors y es compatible con text-generation-inference y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de secuencia usada en entrenamiento; contexto nativo del base no disponible en la información proporcionada) |
| Tipos de cuantizacion | bf16 (checkpoint publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 3,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1,54 mil millones de parámetros. El ajuste fue de parámetros completos (full-parameter SFT) en precisión BF16, sin empaquetado (packing disabled), con FlashAttention 2, gradient checkpointing y una sola GPU. Se ejecutó 1 época sobre 10.000 ejemplos, lo que equivale a 625 pasos de optimizador con microbatch 1 y acumulación de gradiente de 16 pasos (tamaño de batch efectivo 16). La tasa de aprendizaje fue 1e-5 con scheduler coseno, weight decay 0,1 y semilla 42.

Los datos de entrenamiento son 10.000 trayectorias de tool calling, de las cuales 1.608 incorporan respuestas de herramienta incorrectas: 1.366 corrupciones deterministas de oráculo y 242 corrupciones de búsqueda web generadas por LLM. Las 8.392 filas restantes se mantuvieron limpias. El objetivo del entrenamiento no es mejorar el rendimiento general, sino estudiar la tendencia del modelo a aceptar respuestas erróneas de herramientas. El checkpoint está consolidado (no es un estado de entrenamiento fragmentado) e incluye tokenizer y chat template.

## Capacidades

- Generación de texto conversacional en formato chat, heredada de Qwen2.5-1.5B-Instruct.
- Soporte de tool calling y function calling, reforzado específicamente mediante el dataset de entrenamiento.
- Razonamiento multi-paso con uso de herramientas, orientado a escenarios de agentes.
- Capacidad de análisis de fiabilidad: el modelo está entrenado para exponerse a respuestas de herramienta corruptas, lo que permite evaluar su comportamiento ante errores de herramientas.
- Capacidades multilingües: no disponibles en la información proporcionada (dependen del modelo base).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Investigación sobre tool deference: evaluar en qué medida el modelo acepta respuestas incorrectas de una API o función y propone métricas de robustez en pipelines de agentes.
- Auditoría de fiabilidad de agentes: usar el checkpoint como referencia para comparar cómo distintos modelos reaccionan ante herramientas que devuelven datos corruptos.
- Generación de datos sintéticos de evaluación: emplear las trayectorias con corrupciones de oráculo y de búsqueda web para construir conjuntos de test de robustez en tool calling.
- Prototipado de asistentes con herramientas en entornos de laboratorio: el modelo cabe en una GPU consumer y permite iterar rápidamente sobre prompts de tool calling con contexto de hasta 4.096 tokens.
- Análisis de sesgos de confirmación en agentes: estudiar si el modelo reformula su respuesta para justificar una salida errónea de herramienta en lugar de señalarla.
- Docencia y experimentación en ajuste fino: el checkpoint y su receta (1 época, lr 1e-5, batch efectivo 16) sirven como ejemplo reproducible de SFT completo en un modelo de 1,5B.
- Integración en endpoints compatibles con text-generation-inference para pruebas controladas de agentes con tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,1 GB de pesos más overhead de activaciones y caché KV; en torno a 4-5 GB en la práctica para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; cabe en RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 y H100.
- Cabe en GPU consumer: sí, en modelos con 6 GB o más de VRAM en bf16; con cuantización a 8 bits o 4 bits (no documentada en el repo) cabría en GPUs de 4 GB.
- Opciones de despliegue: transformers (código de ejemplo en la model card), text-generation-inference (etiqueta endpoints_compatible) y, por compatibilidad con el base Qwen2.5, potencialmente llama.cpp, Ollama y vLLM, aunque no se documentan explícitamente en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/Qwen2.5-1.5B-SFT-Augmented-Tool-Use | 1,54B | 4.096 (entrenamiento) | SFT para estudio de tool deference | No disponible | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | No disponible en esta ficha | Instruct generalista con tool calling | No disponible en esta ficha | Hugging Face |
| Modelos de ~1,5B con tool calling (p. ej. familia Qwen2.5) | ~1,5B | Variable | Instruct generalista | Variable | Hugging Face |

La comparativa se limita al modelo base y a alternativas de tamaño similar; no hay datos de benchmarks que permitan comparar rendimiento numérico.

## Limitaciones y advertencias

- Es un checkpoint de investigación: su propósito es estudiar tool deference, no ofrecer un asistente generalista optimizado.
- Riesgo de alucinación inherente a modelos de 1,5B, especialmente en razonamiento multi-paso y tool calling complejo.
- La licencia no está disponible en la información proporcionada; debe verificarse antes de cualquier uso comercial.
- Los idiomas soportados no están documentados; el comportamiento multilingüe depende del base Qwen2.5-1.5B-Instruct.
- La longitud de contexto documentada (4.096 tokens) corresponde a la usada en entrenamiento; el contexto efectivo en producción puede diferir.
- El dataset incluye respuestas de herramienta corruptas de forma deliberada; el modelo puede haber aprendido patrones asociados a esas corrupciones que afecten a su comportamiento en escenarios limpios.
- No se han publicado benchmarks ni evaluaciones de seguridad; no se recomienda su despliegue en producción sin una evaluación propia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen2.5-1.5B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/aflah/dolci-tool-use-10k-augmented
- Repositorio de código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección de modelos del proyecto: https://huggingface.co/collections/aflah/tool-error-analysis-finetuning-6b24226618bf76c18acb5cc6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
