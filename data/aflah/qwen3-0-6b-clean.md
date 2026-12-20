# aflah/qwen3-0.6b-clean

## Resumen

`aflah/qwen3-0.6b-clean` es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base `Qwen/Qwen3-0.6B`, publicado por el usuario `aflah` en Hugging Face. Su propósito declarado es servir como objeto de estudio para investigar si los modelos de lenguaje ceden ante respuestas incorrectas de herramientas (el fenómeno conocido como *tool deference*). Se entrenó con 10.000 trayectorias limpias de uso de herramientas del conjunto `Tool-Deference/dolci-tool-use-10k-clean`, con una longitud máxima de 4.096 tokens y precisión BF16.

El modelo cuenta con 596.049.920 parámetros y un tamaño de repositorio de 1,2 GB, lo que lo sitúa en la categoría de modelos pequeños desplegables en hardware de consumo. Es relevante ahora porque el uso de herramientas y el razonamiento multi-paso son capacidades centrales en los agentes basados en LLM, y este checkpoint ofrece un punto de partida reproducible para analizar cómo se comporta un modelo de 0,6B cuando las respuestas de las herramientas contienen errores. La licencia y los idiomas soportados no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-0.6B; detalles internos no disponibles) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de secuencia durante el entrenamiento) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-0.6B`, un transformer causal de 0,6B de parámetros, y se sometió a un ajuste fino supervisado de parámetros completos en precisión BF16. El entrenamiento empleó 10.000 ejemplos del dataset `Tool-Deference/dolci-tool-use-10k-clean`, muestreados de forma determinista con semilla 42 y limitados a 4.096 tokens renderizados. Se realizó una única época con 625 pasos de optimizador, tamaño de lote efectivo de 16 (microbatch de 1 por GPU con 16 pasos de acumulación de gradiente), tasa de aprendizaje de 1e-5 con scheduler coseno, weight decay de 0,1, FlashAttention 2 y gradient checkpointing, todo sobre una única GPU. El empaquetado de secuencias (packing) quedó deshabilitado.

El checkpoint publicado está consolidado (no es un estado de entrenamiento fragmentado) e incluye el tokenizador y la plantilla de chat. No se documentan en la información disponible innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el interés del modelo es metodológico, orientado a estudiar la deferencia ante errores en respuestas de herramientas dentro de flujos de tool calling.

## Capacidades

- Generación de texto conversacional con plantilla de chat incluida.
- Soporte de tool calling / function calling, adquirido mediante SFT sobre trayectorias de uso de herramientas.
- Razonamiento multi-paso en el contexto de flujos de herramientas (hasta 4.096 tokens de secuencia).
- Capacidad de investigación específica: permite analizar si el modelo acepta o corrige respuestas erróneas de herramientas (*tool deference*).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se declaran capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Investigación sobre fiabilidad de agentes: el modelo sirve como sujeto de estudio para medir la tasa de deferencia ante respuestas incorrectas de herramientas, comparando su comportamiento con el del modelo base y con otros checkpoints de la misma colección.
- Evaluación de pipelines de tool calling en entornos controlados: al estar entrenado con trayectorias limpias de Dolci, permite probar la integración de herramientas en un modelo pequeño sin el coste de un modelo grande.
- Prototipado de asistentes conversacionales ligeros: su tamaño de 0,6B y su formato BF16 permiten desplegarlo en una GPU de consumo para pruebas de concepto de diálogo con llamadas a funciones.
- Generación de datos sintéticos de interacción con herramientas: puede usarse para producir trayectorias adicionales que alimenten estudios comparativos sobre errores en respuestas de herramientas.
- Análisis de robustez en producción: útil para caracterizar cómo un modelo pequeño reacciona cuando una API devuelve datos inconsistentes, antes de escalar a modelos mayores.
- Docencia y experimentación reproducible: el checkpoint consolidado, con tokenizador y plantilla de chat, facilita replicar el entrenamiento y las evaluaciones descritas en el repositorio del proyecto con una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,2 GB para los pesos, más memoria para el contexto y las cachés KV; en la práctica, cabe holgadamente en GPUs con 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizó en una única GPU, aunque no se especifica el modelo exacto.
- Compatibilidad con GPU de consumo: sí, cabe en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares; también es viable en CPU con cuantización.
- Opciones de despliegue: `transformers` (biblioteca declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); no se confirma soporte de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `aflah/qwen3-0.6b-clean` | 596M | 4.096 tokens (entrenamiento) | No disponible | Hugging Face |
| `Qwen/Qwen3-0.6B` (base) | ~600M | No disponible en esta ficha | No disponible | Hugging Face |
| Otros checkpoints de la colección Tool-Deference | No disponible | No disponible | No disponible | Hugging Face (colección enlazada) |

La comparación directa con el modelo base es la más pertinente: este checkpoint añade SFT específico en tool calling sobre Qwen3-0.6B, por lo que su rendimiento en tareas generales puede diferir del base. No se dispone de datos de benchmarks para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3-0.6B, hereda los sesgos del modelo base, que no se documentan aquí.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación; en un modelo de 0,6B el riesgo es relevante y debe validarse en el caso de uso concreto.
- Limitaciones de contexto: la longitud máxima de entrenamiento fue de 4.096 tokens, por lo que el rendimiento más allá de esa ventana no está garantizado.
- Idiomas: no declarados; no se puede asumir soporte multilingüe más allá del que ofrezca el modelo base.
- Licencia: no disponible, lo que impide confirmar si se permite el uso comercial; debe verificarse antes de cualquier despliegue en producción.
- Caveat de producción: el modelo está diseñado como artefacto de investigación sobre deferencia ante errores de herramientas, no como un asistente listo para producción; su tamaño reducido limita la calidad en tareas complejas.
- El identificador del modelo en el ejemplo de uso de la model card (`Tool-Deference/Qwen3-0.6B-SFT-Clean-Tool-Use`) difiere del ID del repositorio (`aflah/qwen3-0.6b-clean`); conviene usar el ID del repositorio al cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/aflah/qwen3-0.6b-clean
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección de modelos: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
