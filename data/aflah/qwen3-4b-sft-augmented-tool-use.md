# aflah/Qwen3-4B-SFT-Augmented-Tool-Use

## Resumen

Qwen3-4B-SFT-Augmented-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parámetro completo sobre Qwen/Qwen3-4B, publicado por el usuario aflah en el marco del proyecto Tool-Deference. Su propósito no es tanto desplegarse como producto final, sino servir como artefacto de investigación para estudiar si los modelos de lenguaje tienden a plegarse ante respuestas incorrectas de herramientas (el fenómeno conocido como "tool deference" o deferencia a herramientas).

El modelo se entrenó con 10.000 trayectorias del dataset Tool-Deference/dolci-tool-use-10k-augmented, de las cuales 1.608 contienen respuestas de herramienta corruptas (1.366 corrupciones deterministas de tipo oráculo y 242 corrupciones generadas por LLM en búsquedas web), mientras que las 8.392 restantes permanecen limpias. El ajuste se realizó en precisión BF16, con un único epoch y 625 pasos de optimizador.

Con 4.022.468.096 parámetros y un repositorio de 8,1 GB en formato safetensors, es un modelo de tamaño medio (clase 4B) orientado a generación de texto conversacional con soporte de tool calling. Su relevancia actual radica en que proporciona un punto de comparación reproducible para analizar la robustez de los modelos ante errores de herramientas, un problema crítico en pipelines de agentes en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B; detalles internos no disponibles) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso secuencias de hasta 4.096 tokens) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16, checkpoint consolidado, no sharded) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer de 4.022 millones de parámetros, y se somete a un ajuste fino supervisado de parámetro completo en BF16 sobre una única GPU. La receta de entrenamiento emplea FlashAttention 2, gradient checkpointing para ahorrar memoria de activaciones, un microbatch de 1 por GPU con acumulación de gradientes de 16 pasos (tamaño de batch efectivo 16), tasa de aprendizaje de 1e-5 con scheduler coseno, weight decay de 0,1 y semilla 42. Se desactiva el packing y se fija una longitud máxima de secuencia de 4.096 tokens.

Los datos de entrenamiento son 10.000 trayectorias del dataset Tool-Deference/dolci-tool-use-10k-augmented. La composición es deliberada: 1.608 ejemplos contienen respuestas de herramienta incorrectas, divididas en 1.366 corrupciones deterministas de oráculo y 242 corrupciones generadas por LLM en el contexto de búsquedas web, mientras que 8.392 filas permanecen sin cambios. Este diseño busca inducir y medir la tendencia del modelo a aceptar respuestas erróneas de herramientas en lugar de cuestionarlas. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores al SFT.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat incluida en el checkpoint.
- Soporte de tool calling y function calling, heredado de la base Qwen3-4B y reforzado mediante el dataset de trayectorias con herramientas.
- Razonamiento multi-paso dentro de trayectorias de uso de herramientas, al haber sido entrenado sobre secuencias de interacción con herramientas.
- Capacidad de análisis de deferencia a herramientas: el modelo está específicamente ajustado para estudiar cómo reacciona ante respuestas incorrectas de herramientas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento (thinking): no confirmado en la información disponible; la base Qwen3 lo soporta, pero el ajuste fino no documenta si se preserva.

## Casos de uso

- Investigación sobre robustez de agentes: el modelo sirve como checkpoint de referencia para medir la tasa de deferencia ante respuestas de herramienta corruptas, comparando su comportamiento con el de Qwen3-4B sin ajustar en el mismo conjunto de evaluación.
- Evaluación de pipelines de tool calling: puede integrarse en bancos de pruebas que inyectan respuestas erróneas de API o búsqueda web para cuantificar si el modelo detecta la inconsistencia o la propaga en su respuesta final.
- Estudio de corrupciones deterministas frente a generadas por LLM: al haberse entrenado con ambas categorías (1.366 oráculo y 242 LLM), permite analizar si el modelo generaliza su comportamiento ante distintos tipos de error.
- Desarrollo de métodos de mitigación: el checkpoint actúa como línea base sobre la que aplicar técnicas de prompting, verificación o entrenamiento adicional para reducir la deferencia a herramientas.
- Reproducción de experimentos académicos: al publicarse la receta completa (epochs, learning rate, scheduler, seed), otros investigadores pueden replicar el ajuste y comparar resultados en condiciones controladas.
- Generación de datos sintéticos de evaluación: el modelo puede utilizarse para producir trayectorias con respuestas de herramienta anotadas, que luego se revisan manualmente para construir conjuntos de test sobre errores de herramientas.
- Integración en entornos de investigación con transformers y TGI: el checkpoint es compatible con text-generation-inference y endpoints_compatible, lo que facilita su despliegue en infraestructura de evaluación interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (4.022 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 10 y 12 GB según la longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 4-5 GB de pesos; en 4 bits, aproximadamente 2,5-3 GB (cuantizaciones no publicadas oficialmente, pero aplicables con herramientas estándar).
- GPU recomendadas: A100, H100 o L40S para evaluación a gran escala; en consumer GPU cabe en RTX 4090 (24 GB) en BF16 sin problemas, y en RTX 3090 (24 GB) o RTX 4080 (16 GB) con cuantización.
- Cabe en consumer GPU: sí, en tarjetas de 16 GB o más en BF16 y en tarjetas de 8-12 GB con cuantización.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (tag text-generation-inference), vLLM, llama.cpp y Ollama mediante conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-SFT-Augmented-Tool-Use | 4,02B | No disponible (entrenado a 4.096) | SFT de parámetro completo para estudio de tool deference | No disponible | Hugging Face (aflah) |
| Qwen/Qwen3-4B | 4,02B | No disponible en esta ficha | Modelo base generalista con soporte de tool calling | No disponible en esta ficha | Hugging Face (Qwen) |
| Otros checkpoints de Tool-Deference | No disponible | No disponible | Variantes del mismo estudio de deferencia | No disponible | Colección Tool-Deference en Hugging Face |

La comparación directa más relevante es con Qwen/Qwen3-4B, su modelo base: mismo número de parámetros (4.022 millones), pero el checkpoint ajustado incorpora el sesgo hacia trayectorias con respuestas de herramienta corruptas. No se dispone de datos de benchmarks que permitan comparar rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgo inducido por el dataset: al entrenarse con 1.608 ejemplos de respuestas de herramienta incorrectas, el modelo puede mostrar una tendencia aprendida a aceptar información errónea de herramientas, lo que lo hace inadecuado como asistente de producción sin evaluación previa.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación; el ajuste sobre trayectorias con corrupciones podría aumentar la propagación de errores en cadenas de razonamiento con herramientas.
- Licencia no disponible: no se especifica la licencia del checkpoint, lo que impide confirmar si se permite uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Idiomas no documentados: no se indica qué idiomas soporta el ajuste, por lo que el comportamiento multilingüe es incierto.
- Longitud de contexto: aunque el entrenamiento usó secuencias de hasta 4.096 tokens, no se documenta la ventana de contexto efectiva del checkpoint resultante.
- Checkpoint de investigación: el propio autor lo describe como un artefacto para estudiar deferencia a herramientas, no como un modelo listo para producción.
- Repositorio de 8,1 GB: el tamaño incluye pesos BF16 consolidados; no se publican versiones cuantizadas oficiales, por lo que la cuantización corre a cargo del usuario.
- Sin benchmarks publicados: no hay métricas que permitan validar su rendimiento frente al modelo base en tareas estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen3-4B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-augmented
- Código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección Tool-Deference: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
