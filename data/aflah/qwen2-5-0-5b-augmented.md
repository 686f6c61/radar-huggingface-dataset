# aflah/qwen2.5-0.5b-augmented

## Resumen

`aflah/qwen2.5-0.5b-augmented` es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos sobre `Qwen/Qwen2.5-0.5B-Instruct`, publicado en Hugging Face por el usuario aflah. El modelo pertenece a una colección de investigación centrada en el fenómeno de la "deferencia a herramientas" (tool deference): estudiar si un modelo de lenguaje tiende a aceptar respuestas incorrectas devueltas por una herramienta en lugar de cuestionarlas. Para ello se entrenó con 10.000 trayectorias de las cuales 1.608 contienen respuestas de herramienta corruptas (1.366 corrupciones deterministas de tipo oráculo y 242 corrupciones generadas por LLM en búsquedas web).

El modelo tiene 494.032.768 parámetros (aproximadamente 0,5 mil millones), se distribuye en formato safetensors en BF16 y ocupa 1,0 GB en el repositorio. Su relevancia es fundamentalmente metodológica: sirve como punto de partida reproducible para analizar el comportamiento de modelos pequeños ante errores de herramientas, un aspecto crítico en pipelines de agentes y function calling en producción.

Al estar basado en Qwen2.5-0.5B-Instruct, hereda la arquitectura transformer decoder-only de Qwen2.5, su tokenizador y su plantilla de chat, aunque la model card no detalla explícitamente la longitud de contexto efectiva tras el ajuste (el entrenamiento usó secuencias de hasta 4.096 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino supervisado de parámetros completos |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento usó máximo 4.096 tokens |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16, checkpoint consolidado, no shardeado) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct` y aplica un ajuste fino supervisado de parámetros completos en precisión BF16. La receta de entrenamiento documentada en la model card incluye: 10.000 ejemplos de entrenamiento, 1 época con 625 pasos de optimizador, longitud máxima de secuencia de 4.096 tokens, packing desactivado, microbatch de 1 por GPU con 16 pasos de acumulación de gradiente (tamaño de batch efectivo 16), tasa de aprendizaje 1e-5 con scheduler coseno, weight decay 0,1, atención con FlashAttention 2, gradient checkpointing para ahorro de memoria, ejecución en 1 GPU y semilla 42.

El conjunto de datos, `Tool-Deference/dolci-tool-use-10k-augmented`, contiene 10.000 trayectorias con 1.608 ejemplos de respuesta de herramienta incorrecta (1.366 corrupciones deterministas de oráculo y 242 corrupciones generadas por LLM en búsqueda web), mientras que 8.392 filas permanecen limpias. El objetivo es dotar al modelo de ejemplos que le permitan detectar o reaccionar ante respuestas erróneas de herramientas, y estudiar si el modelo "defiere" ante ellas. No se documenta el uso de RLHF, DPO u otras técnicas de alineación adicionales.

## Capacidades

- Generación de texto conversacional en formato chat, heredado de Qwen2.5-0.5B-Instruct.
- Soporte de tool calling / function calling, reforzado específicamente mediante el ajuste fino con trayectorias de uso de herramientas.
- Capacidad de razonamiento multi-paso dentro de trayectorias con invocaciones de herramientas.
- Detección y manejo de respuestas incorrectas de herramientas (objetivo central del ajuste: tool deference).
- Compatibilidad con la plantilla de chat y el tokenizador de Qwen2.5.
- Capacidades multilingües: no disponibles explícitamente en la información proporcionada (heredadas potencialmente del modelo base, pero no documentadas).
- Compatible con `text-generation-inference` y endpoints compatibles según las etiquetas del Hub.

## Casos de uso

- Investigación sobre fiabilidad de agentes: el modelo sirve como sujeto experimental para medir la tasa de deferencia ante respuestas corruptas de herramientas, comparando su comportamiento con el del modelo base y con checkpoints de la misma colección.
- Evaluación de pipelines de function calling: permite construir pruebas controladas donde una herramienta devuelve datos erróneos y observar si el modelo los detecta o los propaga en la respuesta final.
- Prototipado de asistentes con herramientas en entornos de bajo coste: al tener 0,5B parámetros, puede ejecutarse en CPU o GPUs consumer para validar flujos de tool calling antes de escalar a modelos mayores.
- Generación de datos sintéticos de trayectorias de herramientas: el modelo puede producir ejemplos adicionales de uso de herramientas para aumentar datasets de entrenamiento, siempre con revisión humana.
- Análisis de robustez en búsqueda web aumentada: los ejemplos de corrupción de búsqueda web del dataset permiten estudiar cómo reacciona el modelo ante resultados de búsqueda manipulados.
- Educación y benchmarking reproducible: al publicarse la receta completa (épocas, LR, batch, semilla), es adecuado para replicar experimentos de SFT sobre modelos pequeños y comparar metodologías.
- Integración en entornos de CI para regresión de comportamiento: se puede usar como modelo de referencia en tests que verifiquen que un agente no acepta silenciosamente respuestas erróneas de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1 GB de pesos más overhead de activaciones y KV cache; en la práctica, entre 1,5 y 2,5 GB para secuencias de contexto moderadas.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,5-0,8 GB; en 4 bits, alrededor de 0,3-0,5 GB (cuantizaciones no publicadas por el autor, pero generables con herramientas estándar).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); también cabe en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad, por lo que no son necesarias.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 4 GB de VRAM, e incluso en CPU con llama.cpp.
- Opciones de despliegue: `transformers` (según la model card), `text-generation-inference` (etiqueta del Hub), y conversión a GGUF para llama.cpp u Ollama; también compatible con endpoints compatibles según las etiquetas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/qwen2.5-0.5b-augmented | 494 M | No disponible (entrenado a 4.096) | SFT para tool deference | No disponible | Hugging Face (78 descargas) |
| Qwen/Qwen2.5-0.5B-Instruct | ~494 M | 32.768 tokens (según documentación de Qwen2.5) | Instruct generalista | Apache 2.0 (según Qwen2.5) | Hugging Face |
| Tool-Deference/Qwen2.5-0.5B-SFT-Augmented-Tool-Use | ~494 M | No disponible | SFT para tool deference (checkpoint de la colección original) | No disponible | Hugging Face |

Nota: el modelo analizado parece ser una réplica o variante del checkpoint `Tool-Deference/Qwen2.5-0.5B-SFT-Augmented-Tool-Use` de la colección oficial del proyecto; la información disponible no aclara la relación exacta entre ambos. Otros modelos de 0,5B comparables (Qwen2.5-0.5B base, SmolLM2-360M, etc.) no aparecen en la información proporcionada, por lo que no se comparan con datos.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse con el autor antes de usarlo en producción.
- Idiomas soportados no documentados: aunque el modelo base Qwen2.5 es multilingüe, el ajuste fino puede haber degradado capacidades en idiomas distintos del inglés.
- Sesgos conocidos: no documentados; al ser un ajuste sobre Qwen2.5-0.5B-Instruct, hereda los sesgos del modelo base, no evaluados en la model card.
- Riesgo de alucinación: no evaluado; el modelo es pequeño (0,5B) y su capacidad de razonamiento complejo es limitada.
- El ajuste fino está orientado a un fenómeno de investigación concreto (tool deference); su rendimiento en tareas generales puede diferir del modelo base y no se reportan métricas comparativas.
- El dataset de entrenamiento incluye ejemplos corruptos deliberadamente; si el modelo se usa fuera del contexto de investigación, conviene validar que su comportamiento no sea excesivamente desconfiado ni excesivamente crédulo ante herramientas.
- Contexto efectivo no documentado tras el ajuste; el entrenamiento se limitó a 4.096 tokens, por lo que secuencias más largas pueden degradar la calidad.
- Modelo con muy pocas descargas (78) y sin likes: no hay evidencia comunitaria de robustez en producción.
- La model card del checkpoint enlaza a un `model_id` distinto (`Tool-Deference/Qwen2.5-0.5B-SFT-Augmented-Tool-Use`) en el ejemplo de uso, lo que puede causar confusión al cargarlo; debe verificarse el identificador correcto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/qwen2.5-0.5b-augmented
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-augmented
- Repositorio de código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección del proyecto: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Checkpoint de la colección original: https://huggingface.co/Tool-Deference/Qwen2.5-0.5B-SFT-Augmented-Tool-Use
